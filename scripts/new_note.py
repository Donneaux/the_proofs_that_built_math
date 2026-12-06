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
import sys
from pathlib import Path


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
