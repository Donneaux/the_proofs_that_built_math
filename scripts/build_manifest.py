#!/usr/bin/env python3
"""
Hierarchical Manifest Generator:
1. Creates a local MANIFEST.md in every content subdirectory with explicit GitHub URLs.
2. Compiles root AI_MANIFEST.md referencing all sub-manifests and selectively
   transcluding active context (Charter, latest Session Log, and latest Note).
"""

import os
import re
import subprocess
from pathlib import Path

IGNORE_DIRS = {".git", ".github", "__pycache__", "build", "dist", "node_modules"}
IGNORE_FILES = {"AI_MANIFEST.md", "MANIFEST.md", ".DS_Store"}


def get_base_url() -> str:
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
            return "https://github.com<USER>/<REPO>/blob/main"

        return f"https://github.com{repo_path}/blob/{branch}"
    except Exception:
        return "https://github.com<USER>/<REPO>/blob/main"


def extract_latest_session(session_log_path: Path) -> str:
    if not session_log_path.exists():
        return "_No session log found._"
    text = session_log_path.read_text(encoding="utf-8")
    parts = text.split("\n### Session ")
    if len(parts) <= 2:
        return text.strip()
    return (parts[0] + "\n### Session " + parts[1]).strip()


def get_numbered_notes(notes_dir: Path) -> list[Path]:
    if not notes_dir.exists():
        return []
    notes = []
    for f in notes_dir.glob("[0-9][0-9]_*.md"):
        match = re.match(r"^(\d+)_", f.name)
        if match and f.name != "01_SESSION_LOG.md":
            notes.append((int(match.group(1)), f))
    notes.sort(key=lambda pair: pair[0], reverse=True)
    return [pair[1] for pair in notes]


def build_sub_manifests(root: Path, base_url: str) -> list[str]:
    sub_manifest_links = []

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in IGNORE_DIRS)
        current_dir = Path(dirpath)
        if current_dir == root:
            continue

        # Collect all files under this subdirectory
        rel_entries = []
        for sub_root, sub_dirs, sub_files in os.walk(current_dir):
            sub_dirs[:] = sorted(d for d in sub_dirs if d not in IGNORE_DIRS)
            for fname in sorted(sub_files):
                if fname in IGNORE_FILES or fname.startswith("."):
                    continue
                rel_path = (Path(sub_root) / fname).relative_to(root).as_posix()
                rel_entries.append(f"- **{rel_path}**: {base_url}/{rel_path}")

        if not rel_entries:
            continue

        rel_dir = current_dir.relative_to(root).as_posix()
        manifest_file = current_dir / "MANIFEST.md"

        content = (
            f"# Directory Manifest: `{rel_dir}/`\n"
            f"> Auto-generated directory index with explicit URLs.\n\n"
            + "\n".join(rel_entries)
            + "\n"
        )

        # If this is docs/notes, transclude the 2 most recent numbered notes
        if rel_dir == "docs/notes":
            recent_notes = get_numbered_notes(current_dir)[:2]
            if recent_notes:
                content += "\n---\n\n## Recent Notes (Transcluded)\n"
                for note_path in recent_notes:
                    content += f"\n### File: `docs/notes/{note_path.name}`\n\n"
                    content += note_path.read_text(encoding="utf-8").strip() + "\n"

        manifest_file.write_text(content, encoding="utf-8")
        sub_manifest_links.append(
            f"- **`{rel_dir}/MANIFEST.md`**: {base_url}/{rel_dir}/MANIFEST.md"
        )

    return sub_manifest_links


def build_manifest():
    root = Path(__file__).resolve().parent.parent
    base_url = get_base_url()

    # 1. Build per-directory MANIFEST.md files
    sub_manifest_links = build_sub_manifests(root, base_url)

    # 2. Collect top-level root files
    root_entries = []
    for fname in sorted(os.listdir(root)):
        fpath = root / fname
        if fpath.is_file() and fname not in IGNORE_FILES and not fname.startswith("."):
            root_entries.append(f"- **{fname}**: {base_url}/{fname}")

    # 3. Selectively transclude active context
    charter_path = root / "docs" / "00_MISSION_AND_CHARTER.md"
    charter_text = (
        charter_path.read_text(encoding="utf-8").strip()
        if charter_path.exists()
        else "_No charter found._"
    )

    session_text = extract_latest_session(root / "docs" / "notes" / "01_SESSION_LOG.md")

    latest_notes = get_numbered_notes(root / "docs" / "notes")
    if latest_notes:
        latest_note_path = latest_notes[0]
        latest_note_section = (
            f"## Latest Project Note (`docs/notes/{latest_note_path.name}`)\n\n"
            + latest_note_path.read_text(encoding="utf-8").strip()
        )
    else:
        latest_note_section = "## Latest Project Note\n_No numbered notes found yet._"

    manifest_content = (
        "# AI Master Onboarding Manifest\n"
        "> **How to use:** Open this single page in your browser when starting an AI session. "
        "It links to all directory sub-manifests and selectively transcludes the Charter, "
        "latest Session Handoff Log, and most recent project note.\n\n"
        "---\n\n"
        "## Directory Sub-Manifests\n"
        + ("\n".join(sub_manifest_links) if sub_manifest_links else "_No subdirectories yet._")
        + "\n\n## Root Files\n"
        + "\n".join(root_entries)
        + "\n\n---\n\n"
        + charter_text
        + "\n\n---\n\n"
        + session_text
        + "\n\n---\n\n"
        + latest_note_section
        + "\n"
    )

    manifest_path = root / "AI_MANIFEST.md"
    manifest_path.write_text(manifest_content, encoding="utf-8")
    print(f"Updated AI_MANIFEST.md and {len(sub_manifest_links)} directory sub-manifests.")


if __name__ == "__main__":
    build_manifest()
