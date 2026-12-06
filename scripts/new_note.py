#!/usr/bin/env python3
"""
Creates the next sequentially numbered Markdown note in docs/
and opens it in $EDITOR (defaulting to vi).
"""

import os
import re
import subprocess
import sys
from datetime import date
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
    docs_dir = root / "docs"
    docs_dir.mkdir(exist_ok=True)

    # Accept description from CLI args or prompt interactively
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

    header = f"# {raw_title.strip()}\n> **Date:** {date.today().isoformat()}\n\n"
    filepath.write_text(header, encoding="utf-8")

    editor = os.environ.get("EDITOR") or os.environ.get("VISUAL") or "vi"
    subprocess.run([editor, str(filepath)])

    # Check if user actually added content below the header
    final_content = filepath.read_text(encoding="utf-8").strip()
    if final_content == header.strip():
        filepath.unlink()
        print(f"No content added; removed empty draft {filename}.")
    else:
        print(f"Saved: docs/{filename}")


if __name__ == "__main__":
    main()
