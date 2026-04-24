# ═══════════════════════════════════════════════════
#  API Routes
# ═══════════════════════════════════════════════════

import json
from pathlib import Path
from fastapi import APIRouter, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from jinja2 import Template

from app.core.analyzer import ProjectAnalyzer

router = APIRouter()
analyzer = ProjectAnalyzer()
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"


@router.post("/api/analyze")
async def analyze_project(data: dict):
    """Analyze a project from Git URL or local path"""

    input_path = data.get("path", "").strip()

    if not input_path:
        raise HTTPException(status_code=400, detail="Path ya Git URL dedo")

    # Local path check
    if not analyzer.git_handler.is_git_url(input_path):
        if not Path(input_path).exists():
            raise HTTPException(status_code=400, detail="Ye local path exist nahi karta: " + input_path)

    # Run analysis
    result = analyzer.analyze(input_path)

    if not result.get("success"):
        raise HTTPException(status_code=500, detail=result.get("error", "Analysis fail ho gaya"))

    return JSONResponse(content=result)


@router.get("/report/{report_id}", response_class=HTMLResponse)
async def get_report(report_id: str):
    """Render HTML report"""

    report_path = Path("reports") / (report_id + ".json")

    if not report_path.exists():
        raise HTTPException(status_code=404, detail="Report nahi mila")

    with open(report_path, "r", encoding="utf-8") as f:
        report_data = json.load(f)

    template_path = TEMPLATES_DIR / "report.html"
    template_str = template_path.read_text(encoding="utf-8")

    # Render with Jinja2
    template = Template(template_str)
    html_content = template.render(
        r=report_data,
        ai=report_data.get("ai", {}).get("analysis") or {},
        detection=report_data.get("detection", {}),
        scan=report_data.get("scan", {}),
    )

    return HTMLResponse(content=html_content)