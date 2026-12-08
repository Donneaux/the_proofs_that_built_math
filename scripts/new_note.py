#!/usr/bin/env python3
"""
Usage:
  python3 scripts/new_note.py <subdir> [title words...]
Creates the next sequentially numbered Markdown file in docs/<subdir>/,
opens it blank in $EDITOR (defaulting to vi), and stages it with git add.
"""

import os
import re
import subprocess
import stat
import sys
from pathlib import Path

def ensure_git_hooks(repo_root: Path) -> None:
    """Idempotently ensure executable bits and symlinks for repo Git hooks."""
    hooks_dir = repo_root / ".git" / "hooks"
    if not hooks_dir.is_dir():
        return

    hook_map = {
        "pre-commit": "../../scripts/build_manifest.py",
        "prepare-commit-msg": "../../scripts/prepare_commit_msg.py",
    }

    for hook_name, relative_target in hook_map.items():
        script_path = repo_root / "scripts" / Path(relative_target).name
        if not script_path.exists():
            continue

        # 1. Ensure the target script is executable (chmod +x)
        current_mode = script_path.stat().st_mode
        script_path.chmod(current_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

        # 2. Create or update the symlink if missing or pointing elsewhere
        hook_path = hooks_dir / hook_name
        if hook_path.is_symlink():
            if os.readlink(hook_path) == relative_target:
                continue
            hook_path.unlink()
        elif hook_path.exists():
            hook_path.unlink()

        hook_path.symlink_to(relative_target)



def get_next_number(target_dir: Path) -> int:
    max_num = -1
    for f in target_dir.glob("[0-9][0-9]_*.md"):
        match = re.match(r"^(\d+)_", f.name)
        if match:
            max_num = max(max_num, int(match.group(1)))
    return max_num + 1


def slugify(text: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip()).strip("_")
    return cleaned.upper() or "UNTITLED"


def main():
    root = Path(__file__).resolve().parent.parent
    subdir = sys.argv[1] if len(sys.argv) > 1 else "notes"
    target_dir = root / "docs" / subdir
    target_dir.mkdir(parents=True, exist_ok=True)

    if len(sys.argv) > 2:
        raw_title = " ".join(sys.argv[2:])
    else:
        raw_title = input(f"{subdir.capitalize()} description: ").strip()

    if not raw_title:
        print("Aborted: No description provided.")
        sys.exit(1)

    next_num = get_next_number(target_dir)
    slug = slugify(raw_title)
    filename = f"{next_num:02d}_{slug}.md"
    filepath = target_dir / filename

    filepath.touch()
    editor = os.environ.get("EDITOR") or os.environ.get("VISUAL") or "vi"
    subprocess.run([editor, str(filepath)])

    if not filepath.read_text(encoding="utf-8").strip():
        filepath.unlink()
        print(f"No content added; removed empty draft {filename}.")
    else:
        subprocess.run(["git", "add", str(filepath)], cwd=root, check=False)
        print(f"Saved and staged: docs/{subdir}/{filename}")


if __name__ == "__main__":
    main()
