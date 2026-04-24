# ═══════════════════════════════════════════════════
#  Main Orchestrator - Sabko connect karta hai
# ═══════════════════════════════════════════════════

import json
import uuid
from pathlib import Path

from app.core.scanner import FileScanner
from app.core.detector import Detector
from app.git.handler import GitHandler
from app.ai.gemini_client import AIClient


class ProjectAnalyzer:
    def __init__(self):
        self.git_handler = GitHandler()
        self.ai_client = AIClient()
        self.temp_dir = Path("temp")
        self.reports_dir = Path("reports")
        self.temp_dir.mkdir(parents=True, exist_ok=True)
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def analyze(self, input_path: str) -> dict:
        is_git = self.git_handler.is_git_url(input_path)
        project_path = input_path
        clone_path = None

        # 1) Git Clone (agar URL hai)
        if is_git:
            print("[1/4] Cloning repository...")
            clone_result = self.git_handler.clone_repo(input_path)
            if not clone_result["success"]:
                return {
                    "success": False,
                    "error": "Git clone failed: " + str(clone_result.get("error", "Unknown error"))
                }
            project_path = clone_result["clone_path"]
            clone_path = clone_result["clone_path"]
        else:
            # Local folder check
            if not Path(project_path).exists():
                return {"success": False, "error": "Local path does not exist: " + input_path}

        try:
            # 2) Scan Files
            print("[2/4] Scanning files...")
            scanner = FileScanner(project_path)
            scan_result = scanner.scan()

            # 3) Detect Languages, Frameworks, DBs
            print("[3/4] Detecting technologies...")
            detector = Detector(scan_result)
            detection_result = detector.detect_all()

            # 4) AI Analysis
            print("[4/4] Running AI analysis...")
            ai_prompt_data = {
                "project_name": Path(project_path).name,
                "languages": detection_result["languages"],
                "frameworks": detection_result["frameworks"],
                "databases": detection_result["databases"],
                "project_type": detection_result["project_type"],
                "entry_points": detection_result["entry_points"],
                "env_info": detection_result["env_files"],
                "docker_info": detection_result["docker"],
                "file_contents": scan_result["important_files_content"],
                "folder_structure": scan_result["folder_structure"],
                "total_files": scan_result["total_files"],
            }
            ai_result = self.ai_client.analyze(ai_prompt_data)

            # Generate Report ID
            report_id = str(uuid.uuid4())[:8]

            final_report = {
                "report_id": report_id,
                "project_name": Path(project_path).name,
                "scan": scan_result,
                "detection": detection_result,
                "ai": ai_result,
                "is_git": is_git,
                "input_path": input_path,
            }

            # Save JSON report
            report_path = self.reports_dir / (report_id + ".json")
            with open(report_path, "w", encoding="utf-8") as f:
                json.dump(final_report, f, ensure_ascii=False, indent=2)

            print("✅ Analysis complete! Report ID:", report_id)
            return {"success": True, "report_id": report_id}

        except Exception as e:
            return {"success": False, "error": str(e)}

        finally:
            # Cleanup cloned repo
            if clone_path:
                print("Cleaning up cloned files...")
                self.git_handler.cleanup(clone_path)