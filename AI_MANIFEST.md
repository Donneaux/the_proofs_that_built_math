# AI Master Onboarding Manifest
> **How to use:** Open this single page in your browser when starting an AI session. It links to all directory sub-manifests and selectively transcludes the Charter, latest Session Handoff Log, and most recent project note.

---

## Directory Sub-Manifests
- https://github.comDonneaux/the_proofs_that_built_math/blob/main/docs/MANIFEST.md
- https://github.comDonneaux/the_proofs_that_built_math/blob/main/docs/blueprints/MANIFEST.md
- https://github.comDonneaux/the_proofs_that_built_math/blob/main/docs/notes/MANIFEST.md
- https://github.comDonneaux/the_proofs_that_built_math/blob/main/scripts/MANIFEST.md

## Root Files
- https://github.comDonneaux/the_proofs_that_built_math/blob/main/Makefile
- https://github.comDonneaux/the_proofs_that_built_math/blob/main/README.md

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

## Latest Project Note (`docs/notes/04_WORKFLOW_REFINEMENTS_AND_MANIFEST_ARCHITECTURE.md`)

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
