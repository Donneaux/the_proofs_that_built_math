# AI Master Onboarding Manifest
> **How to use:** Open this single page in your browser when starting an AI session. It links to all directory sub-manifests and selectively transcludes the Charter, latest Session Handoff Log, and most recent project note.

---

## Directory Sub-Manifests
- **`docs/MANIFEST.md`**: https://github.comDonneaux/the_proofs_that_built_math/blob/main/docs/MANIFEST.md
- **`docs/notes/MANIFEST.md`**: https://github.comDonneaux/the_proofs_that_built_math/blob/main/docs/notes/MANIFEST.md
- **`scripts/MANIFEST.md`**: https://github.comDonneaux/the_proofs_that_built_math/blob/main/scripts/MANIFEST.md

## Root Files
- **Makefile**: https://github.comDonneaux/the_proofs_that_built_math/blob/main/Makefile
- **README.md**: https://github.comDonneaux/the_proofs_that_built_math/blob/main/README.md

---

# Project Charter: The Proofs That Built Math

## 1. The Mission Statement (Public-Facing Pitch)
> **The Proofs That Built Math** is a dual-purpose foundational mathematics textbook designed to carry readers on an unbroken, uncompromisingly rigorous journey from the **axiomatic definition of natural numbers** to a complete, non-circular proof of **Euler’s formula ($e^{i\theta} = \cos\theta + i\sin\theta$)** and the polar representation of complex numbers. Built both as an **exhilarating, watertight intellectual exercise for seasoned mathematicians** and a **self-calibrating guide for active learners**, the book invites students to skim or skip forward until they hit genuine confusion—and then drop straight into rigorous, ground-up mastery from that exact point forward.

## 2. Core Pedagogical Pillars (The "Rules" of the Book)
* **Dual-Audience Design ("Read Straight Through" vs. "Skip Until Confused"):**
  * *For the Learned:* Crisp, uncompromising, no-fluff rigor that reads like a masterclass in architectural deduction.
  * *For the Learner:* Designed to be skimmed past familiar territory until a concept breaks intuition or feels ungrounded—at which point the text slows down into active, constructive mastery.
* **Rigor Level:** Extreme formal rigor. Every theorem is proved from previously established axioms or lemmas; zero "proof left to the reader" gaps on core dependencies; zero circular definitions (e.g., $\sin x$ and $\cos x$ cannot be defined via triangles before geometry is rigorously arithmetized).
* **Self-Calibrating Navigation (Backwards Signposting):** Every major definition and theorem must carry explicit **Dependency Tags** (e.g., *[Requires: Def 3.4 Supremum, Thm 4.2 Cauchy Criterion]*) so a reader who hits a wall knows the exact earlier lemma to trace back to.
* **Tone & Voice:** Precise, intellectually energizing, transparent about *why* every lemma exists, and free of condescending filler.

## 3. Scope & Success Criteria
* **The Grand Arc (High-Level Roadmap):**
  1. Logic, Sets & Peano Arithmetic ($\mathbb{N}$)
  2. Algebraic Extensions: Integers ($\mathbb{Z}$) & Rationals ($\mathbb{Q}$)
  3. Completeness & The Real Numbers ($\mathbb{R}$)
  4. The Complex Field ($\mathbb{C}$) & Topology of $\mathbb{R}/\mathbb{C}$
  5. Sequences, Series & Epsilon-Delta Limits
  6. Differentiation, Integration & Differential Equations / Power Series
  7. Rigorous Construction of $\exp(z)$, $\cos(x)$, $\sin(x)$, and $\pi$
  8. Capstone: Proof of Euler’s Formula & Polar Form of Complex Numbers
* **Definition of "Done":** A completely self-contained manuscript where every single line of the proof of Euler's formula traces back cleanly to Chapter 1 axioms without logical gaps, supported by clear dependency signposting for non-linear readers.

---

# Session & Milestone Log

## Current Project Snapshot
* **Current Phase:** Phase 1 — Charter, Architectural Roadmap & Production Setup
* **Completed Artifacts:**
  * `README.md` (Public pitch & repository quickstart)
  * `docs/00_MISSION_AND_CHARTER.md` (Book Mission Statement, dual-audience rules & scope)
  * `docs/01_SESSION_LOG.md` (Session milestone tracking)
  * `docs/02_AI_WORKFLOW_AND_LIMITATIONS.md` (Architecture of the AI onboarding manifest)
  * `scripts/build_manifest.py` & `Makefile` (Automated manifest generator & Git hook)
* **Completed Chapters:** None yet.
* **Active Architectural Decisions Needed:**
  1. Choice of construction for $\mathbb{R}$ (Dedekind cuts vs. Cauchy sequences of $\mathbb{Q}$).
  2. Choice of rigorous pathway to $\exp$, $\sin$, $\cos$, and Euler's formula (Power series + Cauchy product vs. Differential equations $y'' + y = 0$ + uniqueness).
  3. Whether to include a Chapter 0 covering formal logic and set theory before Peano arithmetic.

---

### Session 1 — December 6, 2026
* **Accomplished Today:**
  * **Defined Project Identity:** Locked in the title ***The Proofs That Built Math*** and established the book's core mission: an unbroken, zero-circularity deductive journey from the axiomatic definition of natural numbers ($\mathbb{N}$) to a complete proof of Euler's formula ($e^{i\theta} = \cos\theta + i\sin\theta$) and complex polar form.
  * **Established Dual-Audience Mechanics:** Designed the textbook to serve both as a crisp, exhilarating intellectual exercise for seasoned mathematicians and a "skip until confused, then actively read" diagnostic path for learners (supported by explicit backwards-dependency tags).
  * **Initialized Public Repository:** Created and pushed `Donneaux/the_proofs_that_built_math` via SSH, establishing the core folder layout (`docs/`, `scripts/`, `chapters/`).
  * **Engineered AI Continuity Workflow:** Built a portable Python manifest generator and Git `pre-commit` hook (`scripts/build_manifest.py` + `Makefile`) to preserve context across long-term writing sessions without manual overhead.
* **Key Decisions Made (Do Not Re-Litigate):**
  * **Title:** *The Proofs That Built Math*.
  * **Zero Circularity:** Geometric intuition cannot substitute for proof; $\exp$, $\sin$, $\cos$, and $\pi$ must be constructed analytically.
  * **Dual-Audience Structure:** Must support linear reading for experts and non-linear "skip-until-confused" entry for learners via backwards-dependency signposting.
  * **Self-Contained Tooling:** All workflow scripts live inside the repository so they travel with the project for any human or AI contributor.
* **Exact Next Step (Start Here Next Time):**
  * Decide on the foundational mathematical pathway (construction of $\mathbb{R}$ and analytical construction of $\exp/\sin/\cos$) and draft the **Master Chapter & Dependency Map** (`docs/03_DEPENDENCY_MAP.md`).

---

## Latest Project Note (`docs/notes/03_AUTOMATED_NOTE_CREATION_WORKFLOW.md`)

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
