#!/usr/bin/env python3
"""
Creates the next sequentially numbered Markdown note in docs/,
opens it blank in $EDITOR (defaulting to vi), and stages it with git add.
"""

import os
import re
import subprocess
import sys
from pathlib import Path


def get_next_number(docs_dir: Path) -> int:
    max_num = -1
    for f in docs_dir.glob("[0-9][0-9]_*.md"):
        match = re.match(r"^(\d+)_", f.name)
        if match:
            max_num = max(max_num, int(match.group(1)))
    return max_num + 1


def slugify(text: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", text.strip()).strip("_")
    return cleaned.upper() or "UNTITLED_NOTE"


def main():
    root = Path(__file__).resolve().parent.parent
    docs_dir = root / "docs" / "notes"
    docs_dir.mkdir(exist_ok=True)

    if len(sys.argv) > 1:
        raw_title = " ".join(sys.argv[1:])
    else:
        raw_title = input("Note description: ").strip()

    if not raw_title:
        print("Aborted: No description provided.")
        sys.exit(1)

    next_num = get_next_number(docs_dir)
    slug = slugify(raw_title)
    filename = f"{next_num:02d}_{slug}.md"
    filepath = docs_dir / filename

    # Create an empty file so the editor starts completely blank
    filepath.touch()

    editor = os.environ.get("EDITOR") or os.environ.get("VISUAL") or "vi"
    subprocess.run([editor, str(filepath)])

    # Delete if left empty; otherwise stage with git add
    final_content = filepath.read_text(encoding="utf-8").strip()
    if not final_content:
        filepath.unlink()
        print(f"No content added; removed empty draft {filename}.")
    else:
        subprocess.run(["git", "add", str(filepath)], cwd=root, check=False)
        print(f"Saved and staged: docs/notes/{filename}")


if __name__ == "__main__":
    main()
