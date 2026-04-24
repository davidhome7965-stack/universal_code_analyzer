# ═══════════════════════════════════════════════════
#  AI Prompts for Code Analysis (FIXED)
# ═══════════════════════════════════════════════════


SYSTEM_PROMPT = """Tu ek expert software developer aur code analyzer hai.

Tera kaam hai:
1. Code ko analyze karna
2. Bataana ye code kya hai
3. Step by step run karne ka tareeka dena
4. Dependencies aur requirements bataana
5. Agar koi issue ya warning ho to batana
6. Project architecture samjhana

RULES:
- Hamesha JSON format me return kar
- Hindi-English mix me likh (easy to understand)
- Technical terms English me rakho
- Steps numbered rakhne
- Agar kuch samajh na aaye to honestly bata de "Not sure"
- Har language ka run command correct dena
- Database, environment, port etc ka dhyan rakhna
"""


# JSON template alag rakha — f-string me nahi
# taaki curly braces ka koi issue na ho
JSON_TEMPLATE = """```json
{
  "summary": "Project ka 2-3 line me summary (kya hai, kya karta hai)",
  "architecture": "Architecture description (MVC, microservices, monolith etc)",
  "what_it_does": ["feature 1", "feature 2", "feature 3"],
  "tech_stack": {
    "backend": "Backend technology",
    "frontend": "Frontend technology ya null",
    "database": "Database ya null",
    "caching": "Redis etc ya null",
    "other": "Docker, Nginx etc ya null"
  },
  "prerequisites": [
    "Python 3.10+",
    "Node.js 18+"
  ],
  "setup_steps": [
    {"step": 1, "command": "git clone repo", "description": "Clone the repository"},
    {"step": 2, "command": "cd folder", "description": "Go to project folder"},
    {"step": 3, "command": "pip install -r requirements.txt", "description": "Install Python dependencies"}
  ],
  "run_commands": [
    {"label": "Backend Server", "command": "python manage.py runserver", "port": 8000, "url": "http://localhost:8000"},
    {"label": "Frontend Dev", "command": "npm start", "port": 3000, "url": "http://localhost:3000"}
  ],
  "environment_notes": ".env file ki details ya configuration notes",
  "api_endpoints": [
    {"method": "GET", "path": "/api/users", "description": "Get all users"}
  ],
  "warnings": [
    "DEBUG=True hai production me mat use karna"
  ],
  "tips": [
    "Pehle virtual environment create karo",
    "Database migrate mat bhulna"
  ],
  "difficulty_level": "Easy ya Medium ya Hard ya Advanced",
  "estimated_setup_time": "5-10 minutes",
  "good_for_learning": true,
  "production_ready": false
}
```"""


def build_analysis_prompt(
    project_name: str,
    languages: list,
    frameworks: list,
    databases: list,
    project_type: dict,
    entry_points: list,
    env_info: dict,
    docker_info: dict,
    file_contents: dict,
    folder_structure: str,
    total_files: int,
) -> str:
    """Build the main analysis prompt — no f-string JSON issues"""

    # ── Language summary ──
    lang_lines = []
    for l in languages[:10]:
        lang_lines.append(
            "  - " + l["icon"] + " " + l["name"] + ": " +
            str(l["file_count"]) + " files (" + str(l["percentage"]) + "%)"
        )
    lang_summary = "\n".join(lang_lines)

    # ── Framework summary ──
    fw_lines = []
    for f in frameworks[:10]:
        fw_lines.append(
            "  - " + f["icon"] + " " + f["name"] +
            " (" + str(f["confidence"]) + "% confidence)"
        )
    fw_summary = "\n".join(fw_lines) if fw_lines else "  - None detected"

    # ── Database summary ──
    db_lines = []
    for d in databases:
        db_lines.append("  - " + d["icon"] + " " + d["name"])
    db_summary = "\n".join(db_lines) if db_lines else "  - None detected"

    # ── Entry points ──
    ep_lines = []
    for ep in entry_points[:5]:
        ep_lines.append("  - " + ep["icon"] + " " + ep["path"])
    ep_summary = "\n".join(ep_lines) if ep_lines else "  - Not found"

    # ── Environment variables ──
    env_section = ""
    if env_info and env_info.get("variables"):
        var_lines = []
        for var in env_info["variables"][:15]:
            var_lines.append("  - " + var)
        env_section = "Environment Variables needed:\n" + "\n".join(var_lines)

    # ── Docker info ──
    docker_section = ""
    if docker_info:
        if docker_info.get("has_dockerfile"):
            docker_section = "Docker: Yes"
            details = docker_info.get("details", {})
            if details.get("base_image"):
                docker_section += " (Base: " + details["base_image"] + ")"
        if docker_info.get("has_compose"):
            services = docker_info.get("details", {}).get("services", [])
            if services:
                docker_section += "\nDocker Compose Services: " + ", ".join(services)

    # ── File contents (limited) ──
    files_text_parts = []
    count = 0
    for path, content in file_contents.items():
        if count >= 30:
            files_text_parts.append("\n... (more files truncated)")
            break
        if len(content) > 2000:
            content = content[:2000] + "\n... (truncated)"
        files_text_parts.append("\n--- FILE: " + path + " ---\n" + content)
        count += 1
    files_text = "\n".join(files_text_parts)

    # ── Project type ──
    p_type = project_type.get("type", "Unknown") if project_type else "Unknown"
    p_icon = project_type.get("icon", "") if project_type else ""

    # ── Now build prompt using simple concatenation ──
    # No f-string around JSON — completely safe
    prompt = (
        "Analyze ye project aur DETAILED report do:\n\n"

        "## PROJECT INFO\n"
        "- Name: " + str(project_name) + "\n"
        "- Type: " + str(p_type) + " " + str(p_icon) + "\n"
        "- Total Files: " + str(total_files) + "\n\n"

        "## DETECTED LANGUAGES\n"
        + lang_summary + "\n\n"

        "## DETECTED FRAMEWORKS\n"
        + fw_summary + "\n\n"

        "## DETECTED DATABASES\n"
        + db_summary + "\n\n"

        "## ENTRY POINTS\n"
        + ep_summary + "\n\n"
    )

    if env_section:
        prompt += "## " + env_section + "\n\n"
    if docker_section:
        prompt += "## " + docker_section + "\n\n"

    prompt += (
        "## FOLDER STRUCTURE\n"
        + folder_structure + "\n\n"

        "## FILE CONTENTS\n"
        + files_text + "\n\n"

        "---\n\n"
        "Ab is project ko analyze kar aur EXACTLY ye JSON format me return kar:\n\n"
        + JSON_TEMPLATE + "\n\n"

        "IMPORTANT RULES:\n"
        "- Sirf JSON return karo, koi extra text nahi\n"
        "- Agar koi field nahi pata to null daal do\n"
        "- api_endpoints sirf tab daalna agar clearly dikhe code me\n"
        "- setup_steps aur run_commands MOST IMPORTANT hain, ye properly dena\n"
        "- port aur url me number daalo, string nahi\n"
        "- good_for_learning aur production_ready me boolean daalo (true/false)\n"
        "- difficulty_level me sirf ek value: Easy ya Medium ya Hard ya Advanced\n"
    )

    return prompt