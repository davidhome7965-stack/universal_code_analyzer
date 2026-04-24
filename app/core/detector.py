# ═══════════════════════════════════════════════════
#  Language & Framework Detector
# ═══════════════════════════════════════════════════

import re
from pathlib import Path
from typing import Dict, List, Any, Optional

from app.database.languages import LANGUAGE_MAP, CONFIG_FILE_MAP
from app.database.frameworks import FRAMEWORK_RULES, DATABASE_RULES


class Detector:
    """Detects languages, frameworks, databases from scan results"""

    def __init__(self, scan_result: Dict[str, Any]):
        self.scan = scan_result
        self.files = scan_result.get("files", [])
        self.config_files = scan_result.get("config_files", [])
        self.language_stats = scan_result.get("language_stats", {})
        self.file_contents = scan_result.get("important_files_content", {})
        self.base_path = scan_result.get("base_path", "")

    def detect_all(self) -> Dict[str, Any]:
        """Run all detections and return complete result"""

        languages = self._detect_languages()
        frameworks = self._detect_frameworks()
        databases = self._detect_databases()
        project_type = self._detect_project_type(languages, frameworks)
        entry_points = self._find_entry_points(languages)
        env_files = self._detect_env_files()
        docker_info = self._detect_docker()
        readme_content = self._get_readme()

        return {
            "languages": languages,
            "frameworks": frameworks,
            "databases": databases,
            "project_type": project_type,
            "entry_points": entry_points,
            "env_files": env_files,
            "docker": docker_info,
            "readme": readme_content,
            "has_tests": self._has_tests(),
            "has_ci_cd": self._has_ci_cd(),
        }

    # ── Language Detection ──

    def _detect_languages(self) -> List[Dict[str, Any]]:
        """Detailed language info with percentages"""

        total_code_files = sum(self.language_stats.values())
        if total_code_files == 0:
            return []

        languages = []

        for lang_name, count in self.language_stats.items():
            percentage = round((count / total_code_files) * 100, 1)

            # Find the extension for this language
            ext = None
            color = "#666666"
            icon = "📄"
            run_cmd = ""
            install_cmd = ""

            for extension, info in LANGUAGE_MAP.items():
                if info.get("language") == lang_name:
                    ext = extension
                    color = info.get("color", "#666666")
                    icon = info.get("icon", "📄")
                    run_cmd = info.get("run_command", "")
                    install_cmd = info.get("install_command", "")
                    break

            languages.append({
                "name": lang_name,
                "extension": ext,
                "icon": icon,
                "color": color,
                "file_count": count,
                "percentage": percentage,
                "run_command": run_cmd,
                "install_command": install_cmd,
            })

        return languages

    # ── Framework Detection ──

    def _detect_frameworks(self) -> List[Dict[str, Any]]:
        """Detect frameworks using multiple rules"""

        detected = []

        for fw_name, fw_info in FRAMEWORK_RULES.items():
            score = 0
            max_score = len(fw_info["detection"])
            matched_rules = []

            for rule in fw_info["detection"]:
                rule_type = rule["type"]
                file_pattern = rule["file"]
                pattern = rule.get("pattern", "")

                if rule_type == "exists":
                    if self._file_exists(file_pattern):
                        score += 1
                        matched_rules.append(rule)

                elif rule_type == "contains":
                    content = self._get_file_content(file_pattern)
                    if content and pattern.lower() in content.lower():
                        score += 1
                        matched_rules.append(rule)

            # Need at least 1 match
            if score >= 1:
                confidence = round((score / max_score) * 100)
                detected.append({
                    "name": fw_name,
                    "language": fw_info["language"],
                    "icon": fw_info["icon"],
                    "confidence": confidence,
                    "run_command": fw_info["run_command"],
                    "setup_steps": fw_info["setup_steps"],
                    "matched_rules": len(matched_rules),
                })

        # Sort by confidence
        detected.sort(key=lambda x: x["confidence"], reverse=True)
        return detected

    # ── Database Detection ──

    def _detect_databases(self) -> List[Dict[str, Any]]:
        """Detect databases from dependencies"""

        detected = []

        # Combine all dependency file content
        all_content = ""
        for path in ["requirements.txt", "package.json", "pyproject.toml", "Pipfile", "Gemfile", "composer.json", "go.mod", "Cargo.toml"]:
            content = self._get_file_content(path)
            if content:
                all_content += content + "\n"

        all_content_lower = all_content.lower()

        for db_name, db_info in DATABASE_RULES.items():
            for pattern in db_info["patterns"]:
                if pattern.lower() in all_content_lower:
                    detected.append({
                        "name": db_name,
                        "icon": db_info["icon"],
                        "default_port": db_info["default_port"],
                    })
                    break

        return detected

    # ── Project Type Detection ──

    def _detect_project_type(
        self,
        languages: List[Dict],
        frameworks: List[Dict],
    ) -> Dict[str, Any]:
        """Determine project type"""

        lang_names = [l["name"].lower() for l in languages]
        fw_names = [f["name"].lower() for f in frameworks]

        project_type = "Unknown"
        type_icon = "❓"
        description = ""

        # Check patterns
        if any("python" in l for l in lang_names) and any(f in fw_names for f in ["django", "flask", "fastapi"]):
            if any(f in fw_names for f in ["react", "vue.js", "angular", "next.js", "svelte"]):
                project_type = "Full-Stack Web Application"
                type_icon = "🌐"
                description = "Backend + Frontend separated project"
            else:
                project_type = "Backend Web Application"
                type_icon = "🔧"
                description = "Server-side web application"

        elif any("javascript" in l or "typescript" in l for l in lang_names):
            if any(f in fw_names for f in ["react", "vue.js", "angular", "next.js", "svelte"]):
                project_type = "Frontend Web Application"
                type_icon = "🎨"
                description = "Client-side web application"
            elif "express.js" in fw_names or "nestjs" in fw_names:
                if any(f in fw_names for f in ["react", "vue.js", "angular"]):
                    project_type = "Full-Stack Web Application"
                    type_icon = "🌐"
                else:
                    project_type = "Backend API Server"
                    type_icon = "🔧"
                    description = "REST API / Backend service"
            elif "electron" in fw_names:
                project_type = "Desktop Application"
                type_icon = "💻"
                description = "Cross-platform desktop app"
            elif "react native" in fw_names:
                project_type = "Mobile Application"
                type_icon = "📱"
                description = "Cross-platform mobile app"

        elif "dart (flutter)" in [l.lower() for l in lang_names] or "flutter" in fw_names:
            project_type = "Mobile Application"
            type_icon = "📱"
            description = "Cross-platform mobile app (Flutter)"

        elif any("java" in l for l in lang_names):
            if "spring boot" in fw_names:
                project_type = "Backend API Server"
                type_icon = "🔧"
                description = "Java Spring Boot application"
            else:
                project_type = "Java Application"
                type_icon = "☕"

        elif "go" in lang_names:
            project_type = "Backend Service"
            type_icon = "🔵"
            description = "Go backend service"

        elif "rust" in lang_names:
            project_type = "Rust Application"
            type_icon = "🦀"
            description = "Rust systems/application"

        elif "php" in lang_names:
            if "laravel" in fw_names:
                project_type = "Full-Stack Web Application"
                type_icon = "🌐"
                description = "PHP Laravel application"
            else:
                project_type = "PHP Application"
                type_icon = "🐘"

        elif "ruby" in lang_names:
            if "ruby on rails" in fw_names:
                project_type = "Full-Stack Web Application"
                type_icon = "🌐"
                description = "Ruby on Rails application"
            else:
                project_type = "Ruby Application"
                type_icon = "💎"

        elif "c#" in [l.lower() for l in lang_names]:
            project_type = ".NET Application"
            type_icon = "💜"

        elif "c++" in [l.lower() for l in lang_names] or "c" in lang_names:
            project_type = "Systems/Application (C/C++)"
            type_icon = "⚙️"

        elif "docker" in fw_names and len(lang_names) == 0:
            project_type = "Infrastructure / DevOps"
            type_icon = "🐳"

        elif "terraform" in fw_names:
            project_type = "Infrastructure as Code"
            type_icon = "🏗️"

        elif any("sql" in l.lower() for l in lang_names):
            project_type = "Database Scripts"
            type_icon = "🗄️"

        # Fallback
        if project_type == "Unknown" and languages:
            top_lang = languages[0]["name"]
            project_type = f"{top_lang} Project"
            type_icon = languages[0]["icon"]

        return {
            "type": project_type,
            "icon": type_icon,
            "description": description,
        }

    # ── Entry Point Detection ──

    def _find_entry_points(self, languages: List[Dict]) -> List[Dict[str, Any]]:
        """Find likely entry point files"""

        entry_files = []

        # Common entry point filenames by language
        entry_names = {
            "Python": ["manage.py", "app.py", "main.py", "server.py", "wsgi.py", "asgi.py", "index.py"],
            "JavaScript": ["index.js", "server.js", "app.js", "main.js", "src/index.js"],
            "TypeScript": ["index.ts", "server.ts", "app.ts", "main.ts", "src/index.ts"],
            "JavaScript (React JSX)": ["index.jsx", "App.jsx", "src/index.jsx", "src/App.jsx"],
            "TypeScript (React TSX)": ["index.tsx", "App.tsx", "src/index.tsx", "src/App.tsx"],
            "Go": ["main.go", "cmd/main.go", "cmd/server/main.go"],
            "Rust": ["main.rs", "src/main.rs"],
            "Java": ["Main.java", "Application.java", "src/main/java"],
            "PHP": ["index.php", "public/index.php", "server.php"],
            "Ruby": ["config.ru", "app.rb"],
            "Dart (Flutter)": ["lib/main.dart"],
            "C": ["main.c"],
            "C++": ["main.cpp", "main.cc"],
            "C#": ["Program.cs", "Startup.cs"],
        }

        for lang_info in languages:
            lang_name = lang_info["name"]
            candidates = entry_names.get(lang_name, [])

            for candidate in candidates:
                for file_info in self.files:
                    if file_info["name"] == candidate or file_info["path"].endswith(candidate):
                        entry_files.append({
                            "path": file_info["path"],
                            "name": file_info["name"],
                            "language": lang_name,
                            "icon": lang_info["icon"],
                            "run_command": lang_info.get("run_command", "").replace("{file}", file_info["name"]),
                        })
                        break

        return entry_files

    # ── Env File Detection ──

    def _detect_env_files(self) -> Dict[str, Any]:
        """Check for environment files"""

        has_env = False
        has_example = False
        env_vars = []

        for file_info in self.files:
            name = file_info["name"]
            if name == ".env":
                has_env = True
            elif name in (".env.example", ".env.sample", ".env.template"):
                has_example = True
                # Read env example to extract variable names
                content = self.file_contents.get(file_info["path"], "")
                if content:
                    env_vars = self._parse_env_vars(content)

        return {
            "has_env": has_env,
            "has_example": has_example,
            "variables": env_vars,
            "warning": has_env and not has_example and "⚠️ .env file found but no .env.example",
            "note": not has_env and has_example and "📋 .env.example found - create .env from it",
        }

    def _parse_env_vars(self, content: str) -> List[str]:
        """Extract environment variable names from .env file"""

        vars_list = []
        for line in content.split("\n"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                var_name = line.split("=")[0].strip()
                vars_list.append(var_name)
        return vars_list[:30]  # Max 30

    # ── Docker Detection ──

    def _detect_docker(self) -> Dict[str, Any]:
        """Detect Docker setup"""

        has_dockerfile = False
        has_compose = False
        docker_info = {}

        for file_info in self.files:
            if file_info["name"] == "Dockerfile":
                has_dockerfile = True
                content = self.file_contents.get(file_info["path"], "")
                if content:
                    docker_info["base_image"] = self._extract_base_image(content)
                    docker_info["exposed_ports"] = self._extract_ports(content)

            elif file_info["name"] in ("docker-compose.yml", "docker-compose.yaml"):
                has_compose = True
                content = self.file_contents.get(file_info["path"], "")
                if content:
                    docker_info["services"] = self._extract_services(content)

        return {
            "has_dockerfile": has_dockerfile,
            "has_compose": has_compose,
            "details": docker_info,
        }

    @staticmethod
    def _extract_base_image(content: str) -> Optional[str]:
        match = re.search(r"FROM\s+([\w./:_-]+)", content, re.IGNORECASE)
        return match.group(1) if match else None

    @staticmethod
    def _extract_ports(content: str) -> List[str]:
        matches = re.findall(r"EXPOSE\s+([\d\s/]+)", content, re.IGNORECASE)
        ports = []
        for match in matches:
            ports.extend(match.strip().split())
        return ports

    @staticmethod
    def _extract_services(content: str) -> List[str]:
        matches = re.findall(r"^\s+(\w+):\s*$", content, re.MULTILINE)
        return [m for m in matches if m not in ("version", "services", "volumes", "networks")]

    # ── Tests & CI/CD Detection ──

    def _has_tests(self) -> Dict[str, Any]:
        """Check if project has tests"""

        test_patterns = [
            "test_", "_test.", "tests/", "test/", "spec_", "_spec.",
            "pytest", "unittest", "jest", "mocha", "vitest",
            "testing", ".test.", ".spec.", "__tests__",
        ]

        test_files = []
        for file_info in self.files:
            path_lower = file_info["path"].lower()
            name_lower = file_info["name"].lower()
            for pattern in test_patterns:
                if pattern.lower() in path_lower or pattern.lower() in name_lower:
                    test_files.append(file_info["path"])
                    break

        return {
            "has_tests": len(test_files) > 0,
            "test_file_count": len(test_files),
            "test_files": test_files[:10],
        }

    def _has_ci_cd(self) -> Dict[str, Any]:
        """Check for CI/CD configuration"""

        ci_files = [
            ".github/workflows/",  # GitHub Actions
            ".gitlab-ci.yml",      # GitLab CI
            "Jenkinsfile",         # Jenkins
            ".circleci/",          # CircleCI
            "travis.yml",          # Travis CI
            "azure-pipelines.yml", # Azure DevOps
            ".travis.yml",
        ]

        found = []
        for file_info in self.files:
            for ci_path in ci_files:
                if ci_path in file_info["path"]:
                    found.append(file_info["path"])
                    break

        return {
            "has_ci_cd": len(found) > 0,
            "ci_files": found,
        }

    # ── Helper Methods ──

    def _file_exists(self, pattern: str) -> bool:
        """Check if a file matching pattern exists"""

        if "*" in pattern:
            # Wildcard match (e.g., *.py)
            ext = pattern.replace("*", "")
            return any(f["extension"] == ext for f in self.files)
        else:
            return any(f["name"] == pattern for f in self.files)

    def _get_file_content(self, pattern: str) -> Optional[str]:
        """Get content of a file matching pattern"""

        for file_info in self.files:
            if "*" in pattern:
                ext = pattern.replace("*", "")
                if file_info["extension"] == ext:
                    return self.file_contents.get(file_info["path"])
            else:
                if file_info["name"] == pattern:
                    return self.file_contents.get(file_info["path"])
        return None

    def _get_readme(self) -> Optional[str]:
        """Get README content"""

        for name in ["README.md", "readme.md", "Readme.md", "README.rst", "README.txt", "README"]:
            content = self._get_file_content(name)
            if content:
                # Limit to 3000 chars
                return content[:3000] + ("..." if len(content) > 3000 else "")
        return None