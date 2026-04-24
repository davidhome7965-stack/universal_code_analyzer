# ═══════════════════════════════════════════════════
#  AI Client — Google GenAI (New) + Groq (Fallback)
# ═══════════════════════════════════════════════════

import json
import os
import re
from typing import Dict, Any

from google import genai
from google.genai import types
from groq import Groq

from app.ai.prompts import SYSTEM_PROMPT, build_analysis_prompt


class AIClient:
    """Universal AI Client with multiple free providers"""

    def __init__(self):
        self.gemini_api_key = os.getenv("GEMINI_API_KEY", "")
        self.groq_api_key = os.getenv("GROQ_API_KEY", "")

        self.gemini_available = False
        self.groq_available = False

        self.gemini_client = None
        self.groq_client = None

        self._init_gemini()
        self._init_groq()

    def _init_gemini(self):
        if not self.gemini_api_key:
            return
        try:
            self.gemini_client = genai.Client(api_key=self.gemini_api_key)
            self.gemini_available = True
        except Exception as e:
            print("[Gemini Init Error]", str(e))
            self.gemini_available = False

    def _init_groq(self):
        if not self.groq_api_key:
            return
        try:
            self.groq_client = Groq(api_key=self.groq_api_key)
            self.groq_available = True
        except Exception as e:
            print("[Groq Init Error]", str(e))
            self.groq_available = False

    def is_available(self) -> bool:
        return self.gemini_available or self.groq_available

    def get_available_providers(self) -> list:
        providers = []
        if self.gemini_available:
            providers.append("Google Gemini")
        if self.groq_available:
            providers.append("Groq")
        return providers

    # ─────────────────────────────────────────
    #  MAIN ANALYZE METHOD
    # ─────────────────────────────────────────

    def analyze(self, analysis_data: Dict[str, Any]) -> Dict[str, Any]:
        prompt = build_analysis_prompt(**analysis_data)

        result = {
            "success": False,
            "provider": None,
            "analysis": None,
            "error": None,
        }

        # 1) Try Gemini
        if self.gemini_available:
            result = self._ask_gemini(prompt)
            if result["success"]:
                return result

        # 2) Try Groq
        if self.groq_available:
            result = self._ask_groq(prompt)
            if result["success"]:
                return result

        # 3) Fallback — no AI
        result["error"] = (
            "No AI provider available. "
            "Set GEMINI_API_KEY or GROQ_API_KEY in .env file."
        )
        result["analysis"] = self._fallback_analysis(analysis_data)
        result["success"] = True
        result["provider"] = "Fallback (No AI)"
        return result

    # ── Gemini (New SDK) ──

    def _ask_gemini(self, prompt: str) -> Dict[str, Any]:
        try:
            response = self.gemini_client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    temperature=0.2,
                    max_output_tokens=8192,
                ),
            )
            text = response.text
            if not text:
                return self._fail("Gemini", "Empty response")
            parsed = self._parse_json_response(text)
            return self._ok("Google Gemini", parsed, text)
        except Exception as e:
            return self._fail("Gemini", str(e))

    # ── Groq ──

    def _ask_groq(self, prompt: str) -> Dict[str, Any]:
        try:
            response = self.groq_client.chat.completions.create(
                model="llama-3.1-70b-versatile",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.2,
                max_tokens=8192,
            )
            text = response.choices[0].message.content
            if not text:
                return self._fail("Groq", "Empty response")
            parsed = self._parse_json_response(text)
            return self._ok("Groq (Llama 3.1)", parsed, text)
        except Exception as e:
            return self._fail("Groq", str(e))

    # ── JSON Parser ──

    def _parse_json_response(self, text: str) -> Dict[str, Any]:
        # 1) Direct parse
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        # 2) Extract from ```json ... ``` block
        match = re.search(r"```json\s*(.*?)\s*```", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(1).strip())
            except json.JSONDecodeError:
                pass

        # 3) Extract from ``` ... ``` block
        match = re.search(r"```\s*(.*?)\s*```", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(1).strip())
            except json.JSONDecodeError:
                pass

        # 4) Find first { to last }
        try:
            start = text.index("{")
            end = text.rindex("}") + 1
            return json.loads(text[start:end])
        except (ValueError, json.JSONDecodeError):
            pass

        return {
            "error": "Could not parse AI response as JSON",
            "raw": text[:500],
        }

    # ── Helpers ──

    def _ok(self, provider, analysis, raw_text) -> Dict[str, Any]:
        return {
            "success": True,
            "provider": provider,
            "analysis": analysis,
            "raw_text": raw_text,
            "error": None,
        }

    def _fail(self, provider, error) -> Dict[str, Any]:
        return {
            "success": False,
            "provider": provider,
            "analysis": None,
            "error": error,
        }

    # ── Fallback (No AI) ──

    def _fallback_analysis(self, data: Dict[str, Any]) -> Dict[str, Any]:
        languages = data.get("languages", [])
        frameworks = data.get("frameworks", [])
        databases = data.get("databases", [])
        project_type = data.get("project_type", {})
        entry_points = data.get("entry_points", [])
        env_info = data.get("env_info", {})
        docker_info = data.get("docker_info", {})

        lang_names = [l["name"] for l in languages[:3]]
        fw_names = [f["name"] for f in frameworks[:3]]

        parts = []
        if fw_names:
            parts.append(", ".join(fw_names) + " based")
        parts.append(project_type.get("type", "project"))
        if lang_names:
            parts.append("using " + ", ".join(lang_names))
        summary = " ".join(parts) + "."

        # Setup steps
        setup_steps = []
        step = 1

        if any("Python" in l["name"] for l in languages):
            setup_steps.append({"step": step, "command": "python -m venv venv", "description": "Create virtual environment"})
            step += 1
            setup_steps.append({"step": step, "command": "source venv/bin/activate", "description": "Activate virtual environment"})
            step += 1

        for lang in languages:
            cmd = lang.get("install_command", "")
            if cmd:
                setup_steps.append({"step": step, "command": cmd, "description": "Install " + lang["name"] + " dependencies"})
                step += 1
                break

        if env_info and env_info.get("has_example") and not env_info.get("has_env"):
            setup_steps.append({"step": step, "command": "cp .env.example .env", "description": "Create environment file"})
            step += 1

        if any(f["name"] == "Django" for f in frameworks):
            setup_steps.append({"step": step, "command": "python manage.py migrate", "description": "Run database migrations"})
            step += 1

        # Run commands
        run_commands = []
        for ep in entry_points[:3]:
            run_commands.append({
                "label": ep["language"] + " Server",
                "command": ep.get("run_command", ""),
                "port": 8000,
                "url": "http://localhost:8000",
            })

        if docker_info and docker_info.get("has_compose"):
            run_commands.append({
                "label": "Docker Compose",
                "command": "docker-compose up --build",
                "port": None,
                "url": None,
            })

        # Warnings
        warnings = []
        if env_info and env_info.get("warning"):
            warnings.append(env_info["warning"])

        backend = None
        frontend = None
        for l in languages:
            name = l["name"]
            if not backend and any(k in name for k in ["Python", "Go", "Java", "Rust", "PHP", "Ruby", "C#"]):
                backend = name
            if not frontend and any(k in name for k in ["JavaScript", "TypeScript", "Vue", "React", "Svelte"]):
                frontend = name

        return {
            "summary": summary,
            "architecture": project_type.get("description", "Could not determine"),
            "what_it_does": ["Analyze code files for detailed features"],
            "tech_stack": {
                "backend": backend,
                "frontend": frontend,
                "database": databases[0]["name"] if databases else None,
                "caching": next((d["name"] for d in databases if "Redis" in d["name"]), None),
                "other": "Docker" if docker_info and docker_info.get("has_dockerfile") else None,
            },
            "prerequisites": [l["name"] for l in languages[:5]],
            "setup_steps": setup_steps,
            "run_commands": run_commands,
            "environment_notes": (
                "Variables needed: " + ", ".join(env_info.get("variables", [])[:10])
                if env_info and env_info.get("variables")
                else "No special environment setup detected"
            ),
            "api_endpoints": [],
            "warnings": warnings,
            "tips": ["Read README.md for project-specific instructions"],
            "difficulty_level": "Medium",
            "estimated_setup_time": "5-15 minutes",
            "good_for_learning": True,
            "production_ready": False,
            "_note": "Basic analysis without AI. Add API keys for detailed analysis.",
        }