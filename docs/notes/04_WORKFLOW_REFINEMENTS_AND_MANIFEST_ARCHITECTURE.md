# Workflow Refinements and Manifest Architecture
> **Date:** 2026-12-06

## Purpose
This note records the iterative improvements made to the repository's note-taking and AI-onboarding scripts during Session 1 so the tooling remains effortless for human authors and unambiguous for AI assistants.

---

## 1. Note Script Refinements (`scripts/new_note.py`)
* **Blank-Slate Editor Launch:** Removed pre-populated title and date lines so `make note` opens a completely empty file in `$EDITOR` (`vi`), allowing clean copy-pasting of formatted Markdown blocks without manual cleanup.
* **Empty-Draft Guard:** If the editor is closed with no non-whitespace content, the temporary file is automatically deleted.
* **Automatic Git Staging:** Upon saving a non-empty note, the script automatically executes `git add` on the new file so it is ready for commit without extra commands.

## 2. Directory Organization (`docs/notes/`)
* **Separation of Charter and Logs:** Kept `docs/00_MISSION_AND_CHARTER.md` as the sole top-level permanent reference inside `docs/`, while migrating all sequentially numbered logs and notes (`01_*` and higher) into `docs/notes/`.
* **Updated Tool Paths:** Pointed `scripts/new_note.py` to generate files inside `docs/notes/` and updated `scripts/build_manifest.py` and `README.md` to match.

## 3. Hierarchical Manifests & Selective Transclusion (`scripts/build_manifest.py`)
* **Per-Directory `MANIFEST.md` Files:** Upgraded the manifest builder to generate a local `MANIFEST.md` inside every active subdirectory (`docs/`, `docs/notes/`, `scripts/`, and `chapters/` once populated) so context can be loaded modularly as the manuscript grows.
* **Selective Transclusion into Root `AI_MANIFEST.md`:** Configured the root manifest to link to all directory sub-manifests while embedding only the active startup context:
  1. The full Project Charter (`docs/00_MISSION_AND_CHARTER.md`).
  2. The Current Project Snapshot and latest entry from `docs/notes/01_SESSION_LOG.md`.
  3. The highest-numbered note in `docs/notes/`.
* **Bare URL Lists:** Removed redundant `- **filename**: url` prefixes in manifest lists in favor of clean, bare bulleted URLs to eliminate visual clutter and unnecessary tokens.

