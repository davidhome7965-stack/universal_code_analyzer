# ═══════════════════════════════════════════════════
#  Universal File Scanner
# ═══════════════════════════════════════════════════

import os
import re
from pathlib import Path
from typing import Dict, List, Any

from app.database.languages import (
    LANGUAGE_MAP,
    CONFIG_FILE_MAP,
    IGNORE_DIRS,
    IGNORE_FILES,
    MAX_FILE_SIZE,
    MAX_FILES_TO_READ,  # ← YE LINE ADD KARO
)


class FileScanner:
    """Scans any folder/project and collects all file info"""

    def __init__(self, base_path: str):
        self.base_path = Path(base_path).resolve()
        self.files_info: List[Dict[str, Any]] = []
        self.config_files_found: List[Dict[str, Any]] = []
        self.language_stats: Dict[str, int] = {}
        self.total_files = 0
        self.total_size = 0
        self.folder_structure = ""
        self.important_files_content: Dict[str, str] = {}

    def scan(self) -> Dict[str, Any]:
        """Main scan method - returns complete scan result"""

        self._walk_directory()
        self._detect_languages()
        self._read_important_files()
        self._build_folder_tree()

        return {
            "base_path": str(self.base_path),
            "total_files": self.total_files,
            "total_size": self.total_size,
            "total_size_human": self._human_size(self.total_size),
            "files": self.files_info,
            "config_files": self.config_files_found,
            "language_stats": self.language_stats,
            "folder_structure": self.folder_structure,
            "important_files_content": self.important_files_content,
        }

    def _walk_directory(self):
        """Recursively walk through directory"""

        for root, dirs, files in os.walk(self.base_path):
            # Ignore directories
            dirs[:] = [d for d in dirs if d not in IGNORE_DIRS and not d.startswith(".")]

            for file in files:
                # Ignore files
                if file in IGNORE_FILES or file.startswith("."):
                    continue

                file_path = Path(root) / file
                rel_path = file_path.relative_to(self.base_path)

                try:
                    file_size = file_path.stat().st_size
                except OSError:
                    continue

                # Get extension
                ext = file_path.suffix.lower()

                # File info dict
                file_info = {
                    "name": file,
                    "path": str(rel_path),
                    "full_path": str(file_path),
                    "extension": ext,
                    "size": file_size,
                    "size_human": self._human_size(file_size),
                    "language": LANGUAGE_MAP.get(ext, {}).get("language", "Unknown"),
                    "icon": LANGUAGE_MAP.get(ext, {}).get("icon", "📄"),
                    "is_readable": file_size <= MAX_FILE_SIZE,
                }

                self.files_info.append(file_info)
                self.total_files += 1
                self.total_size += file_size

                # Check if config file
                if file in CONFIG_FILE_MAP:
                    file_info["config_info"] = CONFIG_FILE_MAP[file]
                    self.config_files_found.append(file_info)

    def _detect_languages(self):
        """Count files per language"""

        for file_info in self.files_info:
            lang = file_info["language"]
            if lang != "Unknown":
                self.language_stats[lang] = self.language_stats.get(lang, 0) + 1

        # Sort by count
        self.language_stats = dict(
            sorted(self.language_stats.items(), key=lambda x: x[1], reverse=True)
        )

    def _read_important_files(self):
        """Read content of important files for AI analysis"""

        # Priority files to read
        priority_files = [
            "README.md", "readme.md", "Readme.md",
            "package.json",
            "requirements.txt",
            "pyproject.toml",
            "setup.py",
            "go.mod",
            "Cargo.toml",
            "pom.xml",
            "build.gradle",
            "composer.json",
            "Gemfile",
            "pubspec.yaml",
            "Dockerfile",
            "docker-compose.yml",
            "docker-compose.yaml",
            "makefile", "Makefile",
            ".env.example", ".env.sample",
            "manage.py",
            "app.py", "main.py", "index.py",
            "server.js", "index.js", "app.js", "main.js",
            "main.go",
            "main.rs",
            "main.ts",
        ]

        files_read = 0

        # First read priority files
        for priority in priority_files:
            if files_read >= MAX_FILES_TO_READ:
                break
            for file_info in self.files_info:
                if file_info["name"] == priority and file_info["is_readable"]:
                    content = self._safe_read(file_info["full_path"])
                    if content:
                        self.important_files_content[file_info["path"]] = content
                        files_read += 1
                    break

        # Then read remaining code files (sorted by size - smaller first)
        if files_read < MAX_FILES_TO_READ:
            code_extensions = {".py", ".js", ".ts", ".jsx", ".tsx", ".go", ".rs", ".java", ".rb", ".php", ".cpp", ".c"}
            remaining = [
                f for f in self.files_info
                if f["extension"] in code_extensions
                and f["is_readable"]
                and f["path"] not in self.important_files_content
            ]
            remaining.sort(key=lambda x: x["size"])

            for file_info in remaining:
                if files_read >= MAX_FILES_TO_READ:
                    break
                content = self._safe_read(file_info["full_path"])
                if content:
                    self.important_files_content[file_info["path"]] = content
                    files_read += 1

    def _build_folder_tree(self, max_depth: int = 4):
        """Build visual folder tree"""

        lines = [f"📁 {self.base_path.name}/"]

        def walk(path: Path, prefix: str = "", depth: int = 0):
            if depth >= max_depth:
                return

            try:
                items = sorted(path.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))
            except PermissionError:
                return

            # Filter ignored
            items = [
                i for i in items
                if i.name not in IGNORE_DIRS
                and not i.name.startswith(".")
                and i.name not in IGNORE_FILES
            ]

            for i, item in enumerate(items):
                is_last = i == len(items) - 1
                connector = "└── " if is_last else "├── "

                if item.is_dir():
                    icon = "📁"
                    lines.append(f"{prefix}{connector}{icon} {item.name}/")
                    new_prefix = prefix + ("    " if is_last else "│   ")
                    walk(item, new_prefix, depth + 1)
                else:
                    ext = item.suffix.lower()
                    icon = LANGUAGE_MAP.get(ext, {}).get("icon", "📄")
                    name = item.name
                    if len(name) > 30:
                        name = name[:27] + "..."
                    lines.append(f"{prefix}{connector}{icon} {name}")

        walk(self.base_path)

        # Limit lines
        if len(lines) > 200:
            lines = lines[:200]
            lines.append("... (truncated)")

        self.folder_structure = "\n".join(lines)

    def _safe_read(self, file_path: str) -> str:
        """Safely read file content"""

        try:
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read(MAX_FILE_SIZE)
                return content
        except Exception:
            return ""

    @staticmethod
    def _human_size(size: int) -> str:
        """Convert bytes to human readable"""

        for unit in ["B", "KB", "MB", "GB"]:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"