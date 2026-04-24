# ═══════════════════════════════════════════════════
#  FastAPI Server Entry Point
# ═══════════════════════════════════════════════════

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pathlib import Path

from app.api.routes import router

app = FastAPI(
    title="Universal Code Analyzer",
    description="Kisi bhi code ko analyze karo - Language, Framework, Run Commands sab kuch",
    version="1.0.0",
)

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "app" / "static"

# Mount static files
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

# Include API routes
app.include_router(router)


@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve main UI page"""
    index_path = BASE_DIR / "app" / "templates" / "index.html"
    return HTMLResponse(index_path.read_text(encoding="utf-8"))