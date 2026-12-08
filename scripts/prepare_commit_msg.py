#!/usr/bin/env python3
"""
Smart prepare-commit-msg hook for 'the_proofs_that_built_math'.
Inspects staged files and prepopulates a conventional commit header
when running a plain `git commit`.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

def is_allow_empty() -> bool:
    """Check if the parent `git commit` command explicitly passed --allow-empty."""
    try:
        ppid = str(os.getppid())
        result = subprocess.run(
            ["ps", "-o", "args=", "-p", ppid],
            capture_output=True,
            text=True,
            check=False,
        )
        return "--allow-empty" in result.stdout.split()
    except OSError:
        return False

def get_staged_changes() -> list[tuple[str, str]]:
    """Return a list of (status, filepath) tuples for staged files."""
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-status"],
        capture_output=True,
        text=True,
        check=True,
    )
    changes = []
    for line in result.stdout.strip().splitlines():
        if not line:
            continue
        parts = line.split("\t")
        status = parts[0][0]  # 'A', 'M', 'D', 'R', etc.
        filepath = parts[-1]  # handles renames cleanly
        changes.append((status, filepath))
    return changes


def action_verb(statuses: set[str]) -> str:
    """Choose a concise verb based on git status codes."""
    if statuses == {"A"}:
        return "add"
    if statuses == {"D"}:
        return "remove"
    return "update"


def extract_title(filepath: str) -> str | None:
    """Read the first Markdown H1 heading from a staged file, if available."""
    path = Path(filepath)
    if path.suffix != ".md" or not path.exists():
        return None
    try:
        with path.open("r", encoding="utf-8") as f:
            for _ in range(15):
                line = f.readline()
                if not line:
                    break
                if line.startswith("# "):
                    title = line[2:].strip()
                    # Strip common prefixes like 'Blueprint: ' or 'Chapter 0: '
                    title = re.sub(r"^(Blueprint|Chapter \d+):\s*", "", title)
                    return title.lower()
    except OSError:
        return None
    return None


def suggest_header(changes: list[tuple[str, str]]) -> str:
    """Generate a conventional commit header tailored to repo paths."""
    # Ignore auto-generated MANIFEST.md files when determining primary intent
    non_manifest = [(s, p) for s, p in changes if Path(p).name != "MANIFEST.md"]
    target = non_manifest if non_manifest else changes

    statuses = {s for s, _ in target}
    paths = [p for _, p in target]
    verb = action_verb(statuses)

    # 1. Single primary file staged -> hyper-specific header
    if len(paths) == 1:
        p = paths[0]
        name = Path(p).name
        stem = Path(p).stem
        title = extract_title(p)

        if p.startswith("chapters/"):
            ch_match = re.search(r"ch(\d+)", stem)
            scope = f"ch{ch_match.group(1)}" if ch_match else "chapters"
            desc = title if title else stem.replace("_", " ")
            return f"feat({scope}): {verb} {desc}"

        if p.startswith("docs/blueprints/"):
            desc = title if title else stem.replace("_", " ")
            return f"docs(blueprint): {verb} {desc}"

        if p.startswith("docs/notes/"):
            if name == "01_SESSION_LOG.md":
                return "docs(log): update session milestone log"
            desc = title if title else stem.replace("_", " ")
            return f"docs(notes): {verb} {desc}"

        if p.startswith("docs/"):
            desc = title if title else stem.replace("_", " ")
            return f"docs: {verb} {desc}"

        if p.startswith("scripts/") or name == "Makefile":
            return f"build(tooling): {verb} {name}"

        if name == "README.md":
            return "docs(readme): update repository overview"

    # 2. Multiple files staged -> group by top-level directory
    categories = set()
    for p in paths:
        if p.startswith("chapters/"):
            categories.add("chapters")
        elif p.startswith("docs/blueprints/"):
            categories.add("blueprints")
        elif p.startswith("docs/notes/"):
            categories.add("notes")
        elif p.startswith("docs/"):
            categories.add("docs")
        elif p.startswith("scripts/") or p == "Makefile":
            categories.add("tooling")
        else:
            categories.add("repo")

    if categories == {"chapters"}:
        return f"feat(chapters): {verb} manuscript chapters ({len(paths)} files)"
    if categories == {"blueprints"}:
        return f"docs(blueprint): {verb} architectural blueprints ({len(paths)} files)"
    if categories <= {"notes", "docs"}:
        return f"docs: {verb} project documentation and notes"
    if categories == {"tooling"}:
        return f"build(tooling): {verb} repository automation scripts"
    if "chapters" in categories:
        return f"feat(manuscript): {verb} chapter content and supporting docs"

    return f"chore: {verb} {len(paths)} files"


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(0)

    commit_msg_file = Path(sys.argv[1])
    commit_source = sys.argv[2] if len(sys.argv) > 2 else ""

    # Only prepopulate on a standard `git commit` (skip -m, -F, merge, squash, --amend)
    if commit_source:
        sys.exit(0)

    changes = get_staged_changes()
    if not changes:
        if is_allow_empty():
            sys.exit(0)
        print("⚠️  No net changes to commit (index matches HEAD). Aborting.", file=sys.stderr)
        sys.exit(1)

    header = suggest_header(changes)
    existing_content = commit_msg_file.read_text(encoding="utf-8")

    # Prepend the suggested header above Git's default comment block
    new_content = f"{header}\n\n{existing_content}"
    commit_msg_file.write_text(new_content, encoding="utf-8")


if __name__ == "__main__":
    main()

