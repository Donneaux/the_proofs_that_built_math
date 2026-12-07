# Directory Manifest: `docs/notes/`
> Auto-generated directory index with explicit URLs.

- https://github.comDonneaux/the_proofs_that_built_math/blob/main/docs/notes/01_SESSION_LOG.md
- https://github.comDonneaux/the_proofs_that_built_math/blob/main/docs/notes/02_AI_WORKFLOW_AND_LIMITATIONS.md
- https://github.comDonneaux/the_proofs_that_built_math/blob/main/docs/notes/03_AUTOMATED_NOTE_CREATION_WORKFLOW.md
- https://github.comDonneaux/the_proofs_that_built_math/blob/main/docs/notes/04_WORKFLOW_REFINEMENTS_AND_MANIFEST_ARCHITECTURE.md

---

## Recent Notes (Transcluded)

### File: `docs/notes/04_WORKFLOW_REFINEMENTS_AND_MANIFEST_ARCHITECTURE.md`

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

### File: `docs/notes/03_AUTOMATED_NOTE_CREATION_WORKFLOW.md`

## Purpose
As *The Proofs That Built Math* grows across dozens of writing sessions, project decisions, architectural roadblocks, and proof-design notes need to be captured cleanly without friction. Manually checking `docs/` to figure out the next sequential filename (`03_...`, `04_...`) adds unnecessary overhead.

`scripts/new_note.py` (invoked via `make note`) automates sequential numbering, formatting, and editor launching so taking project notes is effortless.

---

## How It Works
1. **Automatic Sequential Numbering:** Scans `docs/` for all existing files matching `NN_*.md`, finds the highest two-digit prefix, and increments it by `1` (zero-padded to two digits, e.g., `03_`).
2. **Filename Normalization:** Converts the plain-English description into clean `UPPER_SNAKE_CASE` (e.g., `"Automated Note Creation Workflow"` becomes `docs/03_AUTOMATED_NOTE_CREATION_WORKFLOW.md`).
3. **Pre-Populated Header & Editor Launch:** Writes a standard Markdown title and ISO date header (`YYYY-MM-DD`) to the new file, then launches `$EDITOR` (falling back to `$VISUAL`, then `vi`) so the note body can be pasted or drafted immediately.
4. **Empty-Draft Cleanup:** If the editor is closed without adding any text below the generated header, the script automatically deletes the blank draft so the repository never accumulates empty placeholder files.
5. **Manifest Integration:** On the next `git commit`, the repository's `pre-commit` hook runs `scripts/build_manifest.py` and automatically indexes the new note in `AI_MANIFEST.md`.

---

## Usage
* **Interactive Mode:**
  ```bash
  make note
  ```
  Prompts for `Note description:`, creates the next numbered `.md` file in `docs/`, and opens your default editor.
* **Direct CLI Mode:**
  ```bash
  make note TITLE="Dependency Map"
  ```
  Skips the prompt and immediately creates and opens `docs/NN_DEPENDENCY_MAP.md`.
