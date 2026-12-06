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

