# ═══════════════════════════════════════════════════
#  Git Repository Handler
#  - Public repos (HTTPS)
#  - Private repos (SSH)
#  - Zip download fallback
# ═══════════════════════════════════════════════════

import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path
from typing import Dict, Any, Optional
from urllib.parse import urlparse

import requests


class GitHandler:
    """Handles all git operations"""

    def __init__(self, temp_dir: str = "temp"):
        self.temp_dir = Path(temp_dir).resolve()
        self.temp_dir.mkdir(parents=True, exist_ok=True)

    # ── URL Detection ──

    @staticmethod
    def is_git_url(input_str: str) -> bool:
        """Check if input is a git URL"""

        patterns = [
            r"^https?://github\.com/[\w.-]+/[\w.-]+",
            r"^https?://gitlab\.com/[\w.-]+/[\w.-]+",
            r"^https?://bitbucket\.org/[\w.-]+/[\w.-]+",
            r"^git@github\.com:[\w.-]+/[\w.-]+",
            r"^git@gitlab\.com:[\w.-]+/[\w.-]+",
            r"^git@bitbucket\.org:[\w.-]+/[\w.-]+",
            r"^ssh://git@[\w.-]+/[\w.-]+/[\w.-]+",
            r"^https?://[\w.-]+/[\w.-]+/[\w.-]+\.git",
            r"^https?://[\w.-]+/[\w.-]+/[\w.-]+",
        ]

        for pattern in patterns:
            if re.match(pattern, input_str.strip()):
                return True

        # Last check: ends with .git
        if input_str.strip().endswith(".git"):
            return True

        return False

    @staticmethod
    def detect_git_type(url: str) -> str:
        """Detect if URL is HTTPS, SSH, or other"""

        url = url.strip()

        if url.startswith("git@") or url.startswith("ssh://"):
            return "ssh"
        elif url.startswith("http://") or url.startswith("https://"):
            return "https"
        else:
            return "unknown"

    @staticmethod
    def get_repo_name(url: str) -> str:
        """Extract repository name from URL"""

        url = url.strip().rstrip("/")

        # Remove .git suffix
        if url.endswith(".git"):
            url = url[:-4]

        # Get last part
        if "@" in url:
            # SSH: git@github.com:user/repo
            parts = url.split(":")[-1].split("/")
        else:
            # HTTPS: https://github.com/user/repo
            parts = url.split("/")

        return parts[-1] if parts else "unknown-repo"

    @staticmethod
    def get_platform(url: str) -> str:
        """Detect Git platform"""

        url = url.lower()

        if "github.com" in url or "github" in url:
            return "GitHub"
        elif "gitlab.com" in url or "gitlab" in url:
            return "GitLab"
        elif "bitbucket.org" in url or "bitbucket" in url:
            return "Bitbucket"
        else:
            return "Other"

    # ── Clone Operations ──

    def clone_repo(
        self,
        url: str,
        branch: Optional[str] = None,
        depth: int = 1,
    ) -> Dict[str, Any]:
        """Clone a git repository"""

        url = url.strip()
        repo_name = self.get_repo_name(url)
        git_type = self.detect_git_type(url)
        platform = self.get_platform(url)

        # Create unique folder
        import uuid
        unique_id = str(uuid.uuid4())[:8]
        clone_dir = self.temp_dir / f"{repo_name}_{unique_id}"

        result = {
            "success": False,
            "url": url,
            "repo_name": repo_name,
            "clone_path": str(clone_dir),
            "git_type": git_type,
            "platform": platform,
            "branch": branch,
            "method": None,
            "error": None,
        }

        # Try different methods based on type
        if git_type == "ssh":
            result = self._clone_ssh(url, clone_dir, branch, depth, result)
        elif git_type == "https":
            # Try git clone first, then zip fallback
            result = self._clone_https(url, clone_dir, branch, depth, result)

        if result["success"]:
            # Verify clone
            if not any(clone_dir.iterdir()):
                result["success"] = False
                result["error"] = "Clone directory is empty"
                shutil.rmtree(clone_dir, ignore_errors=True)

        return result

    def _clone_ssh(
        self,
        url: str,
        clone_dir: Path,
        branch: Optional[str],
        depth: int,
        result: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Clone via SSH"""

        cmd = ["git", "clone"]

        if branch:
            cmd.extend(["--branch", branch])

        cmd.extend(["--depth", str(depth)])
        cmd.extend([url, str(clone_dir)])

        try:
            process = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=120,
                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
            )

            if process.returncode == 0:
                result["success"] = True
                result["method"] = "ssh_clone"
            else:
                result["error"] = process.stderr.strip() or process.stdout.strip()
        except subprocess.TimeoutExpired:
            result["error"] = "Clone timed out (120s)"
        except FileNotFoundError:
            result["error"] = "Git is not installed. Install git first."
        except Exception as e:
            result["error"] = str(e)

        return result

    def _clone_https(
        self,
        url: str,
        clone_dir: Path,
        branch: Optional[str],
        depth: int,
        result: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Clone via HTTPS - try git clone, then zip download"""

        # Method 1: Git clone
        cmd = ["git", "clone"]

        if branch:
            cmd.extend(["--branch", branch])

        cmd.extend(["--depth", str(depth)])
        cmd.extend([url, str(clone_dir)])

        try:
            process = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=120,
                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
            )

            if process.returncode == 0:
                result["success"] = True
                result["method"] = "https_clone"
                return result

        except subprocess.TimeoutExpired:
            pass
        except FileNotFoundError:
            result["error"] = "Git is not installed."
        except Exception as e:
            pass

        # Method 2: Zip download (GitHub/GitLab/Bitbucket)
        zip_result = self._download_zip(url, clone_dir, branch, result)
        if zip_result["success"]:
            return zip_result

        # Method 3: Try with .git suffix
        if not url.endswith(".git"):
            url_git = url + ".git"
            cmd[-2] = url_git
            try:
                process = subprocess.run(
                    cmd,
                    capture_output=True,
                    text=True,
                    timeout=120,
                    env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
                )
                if process.returncode == 0:
                    result["success"] = True
                    result["method"] = "https_clone_git_suffix"
                    return result
            except Exception:
                pass

        if not result["error"]:
            result["error"] = f"Failed to clone. Tried git clone and zip download."

        return result

    def _download_zip(
        self,
        url: str,
        clone_dir: Path,
        branch: Optional[str],
        result: Dict[str, Any],
    ) -> Dict[str, Any]:
        """Download repository as zip (GitHub, GitLab, Bitbucket)"""

        platform = self.get_platform(url)

        # Clean URL for API
        clean_url = url.rstrip("/").replace(".git", "")

        # Extract owner/repo
        if "@" in clean_url:
            parts = clean_url.split(":")[-1].split("/")
        else:
            parts = clean_url.split("/")[-2:]

        if len(parts) < 2:
            result["error"] = "Could not parse repository URL"
            return result

        owner, repo = parts[0], parts[1]

        # Build zip URL based on platform
        if platform == "GitHub":
            zip_url = f"https://github.com/{owner}/{repo}/archive/refs/heads/{branch or 'main'}.zip"
            alt_url = f"https://github.com/{owner}/{repo}/archive/refs/heads/master.zip"
        elif platform == "GitLab":
            zip_url = f"https://gitlab.com/{owner}/{repo}/-/archive/{branch or 'main'}/{repo}-{branch or 'main'}.zip"
            alt_url = f"https://gitlab.com/{owner}/{repo}/-/archive/master/{repo}-master.zip"
        elif platform == "Bitbucket":
            zip_url = f"https://bitbucket.org/{owner}/{repo}/get/{branch or 'main'}.zip"
            alt_url = f"https://bitbucket.org/{owner}/{repo}/get/master.zip"
        else:
            result["error"] = "Zip download not supported for this platform"
            return result

        # Try primary URL
        for download_url in [zip_url, alt_url]:
            try:
                response = requests.get(
                    download_url,
                    timeout=60,
                    allow_redirects=True,
                    headers={"User-Agent": "Universal-Code-Analyzer/1.0"},
                )

                if response.status_code == 200 and len(response.content) > 1000:
                    # Save and extract
                    clone_dir.mkdir(parents=True, exist_ok=True)
                    zip_path = clone_dir.parent / f"{clone_dir.name}.zip"

                    with open(zip_path, "wb") as f:
                        f.write(response.content)

                    # Extract zip
                    try:
                        with zipfile.ZipFile(zip_path, "r") as zf:
                            zf.extractall(clone_dir.parent)

                        # Find extracted folder (usually repo-branch)
                        extracted_items = list(clone_dir.parent.iterdir())
                        for item in extracted_items:
                            if item.is_dir() and item.name.startswith(repo) and item != clone_dir:
                                # Move contents to clone_dir
                                if clone_dir.exists():
                                    shutil.rmtree(clone_dir)
                                item.rename(clone_dir)
                                break

                        result["success"] = True
                        result["method"] = "zip_download"
                        return result

                    except zipfile.BadZipFile:
                        continue
                    finally:
                        if zip_path.exists():
                            zip_path.unlink()

            except requests.RequestException:
                continue

        result["error"] = "Zip download failed"
        return result

    # ── Cleanup ──

    def cleanup(self, clone_path: str):
        """Remove cloned directory"""

        try:
            path = Path(clone_path)
            if path.exists():
                shutil.rmtree(path)
        except Exception:
            pass

    def cleanup_all(self):
        """Remove all temp directories"""

        try:
            shutil.rmtree(self.temp_dir, ignore_errors=True)
            self.temp_dir.mkdir(parents=True, exist_ok=True)
        except Exception:
            pass