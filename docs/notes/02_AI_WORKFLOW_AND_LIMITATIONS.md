# AI Collaboration Architecture: Constraints & Solutions

## Purpose
Writing *The Proofs That Built Math* is a long-term project spanning many disconnected sessions. This document records the technical constraints discovered when pairing a browser-based AI assistant with a GitHub repository, and documents the automated workflow built to overcome them.

---

## 1. Discovered AI Limitations
1. **No Persistent Memory Across Sessions:** Each new chat session starts with a blank slate regarding project history, stylistic rules, and completed proofs unless explicitly re-onboarded.
2. **No Directory Traversal or Relative Path Guessing:** For security reasons, the AI cannot browse repository folders, list directory contents, or construct new URLs from relative paths (such as `./docs/01_SESSION_LOG.md`), even when given a base repository URL.
3. **No Access to Private Repositories:** The AI cannot authenticate into private GitHub repos; files must be publicly accessible to be read.
4. **Search-Index Latency on Background Fetches:** When the AI attempts to open a link in the background that was not directly open in the user's browser tab, its web reader relies on Google's search index. Brand-new GitHub commits are not indexed immediately, causing background link-hops to fail until indexed.
5. **Active-Tab Context Injection Works Immediately:** Any public webpage actively open in the user's browser tab (or pasted directly) is injected straight into the AI's context window with zero indexing delay.

---

## 2. The Engineering Solution: Auto-Bundled `AI_MANIFEST.md`
To keep human authoring effortless ("lazy" workflow with standard relative organization) while giving the AI immediate, complete context in a single step, we built a portable, zero-dependency build pipeline inside the repository:

```text
[Edit docs/ or chapters/] ──► [git commit] ──► [.git/hooks/pre-commit]
                                                        │
[Open AI_MANIFEST.md in browser] ◄─── [scripts/build_manifest.py updates AI_MANIFEST.md]
```

### How It Works
* **Single Source of Truth (`docs/`):** Human contributors edit clean, modular files (`00_MISSION_AND_CHARTER.md`, `01_SESSION_LOG.md`, etc.) without ever manually typing or maintaining full URLs.
* **Dynamic Manifest Script (`scripts/build_manifest.py`):**
  1. Inspects `git config` to automatically resolve the current GitHub repository and branch URLs (remaining portable if the repo is forked or renamed).
  2. Walks the repository tree and generates full, explicit `https://github.com...` links for every file.
  3. **Context Auto-Bundling:** Reads the full text of `docs/00_MISSION_AND_CHARTER.md` and the top snapshot + latest entry of `docs/01_SESSION_LOG.md`, compiling them directly into `AI_MANIFEST.md`.
* **Zero-Click Automation (`Makefile` + Git Hook):** Running `make setup-hooks` once installs a `.git/hooks/pre-commit` script that executes `build_manifest.py` and stages `AI_MANIFEST.md` automatically on every `git commit`.

---

## 3. Standard Session Ritual
* **Starting a Session:** Open `AI_MANIFEST.md` on GitHub in your active browser tab and prompt the AI to read the page and pick up at the **Exact Next Step**.
* **Ending a Session:** Ask the AI to draft the new session entry for `docs/01_SESSION_LOG.md`, paste it in, and run `git commit` (which automatically updates `AI_MANIFEST.md` for next time).
