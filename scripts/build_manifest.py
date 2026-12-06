#!/usr/bin/env python3
"""
Scans the repository and generates AI_MANIFEST.md with full, explicit raw URLs
so AI assistants without directory-traversal permissions can read project files.
"""

import os
import subprocess
from pathlib import Path

IGNORE_DIRS = {".git", ".github", "__pycache__", "build", "dist", "node_modules"}
IGNORE_FILES = {"AI_MANIFEST.md", ".DS_Store"}


def get_raw_base_url() -> str:
    """Derives the https://githubusercontent.com base URL from the current git remote."""
    try:
        remote = subprocess.check_output(
            ["git", "config", "--get", "remote.origin.url"], text=True
        ).strip()
        branch = subprocess.check_output(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"], text=True
        ).strip()

        if remote.startswith("git@github.com:"):
            repo_path = remote.removeprefix("git@github.com:").removesuffix(".git")
        elif "https://github.com" in remote:
            repo_path = remote.split("https://github.com")[1].removesuffix(".git")
        else:
            return "https://githubusercontent.com<USER>/<REPO>/main"

        return f"https://githubusercontent.com{repo_path}/{branch}"
    except Exception:
        return "https://githubusercontent.com<USER>/<REPO>/main"


def build_manifest():
    root = Path(__file__).resolve().parent.parent
    base_url = get_raw_base_url()
    entries = []

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in IGNORE_DIRS)
        for filename in sorted(filenames):
            if filename in IGNORE_FILES or filename.startswith("."):
                continue
            rel_path = (Path(dirpath) / filename).relative_to(root).as_posix()
            entries.append(f"- **{rel_path}**: {base_url}/{rel_path}")

    manifest_content = (
        "# AI Navigation Manifest\n"
        "Auto-generated directory of explicit raw URLs for AI session onboarding.\n\n"
        + "\n".join(entries)
        + "\n"
    )

    manifest_path = root / "AI_MANIFEST.md"
    manifest_path.write_text(manifest_content, encoding="utf-8")
    print(f"Updated {manifest_path} with {len(entries)} files.")


if __name__ == "__main__":
    build_manifest()
