# Blueprint: Chapters 0 & 1 — From Dehydrated ZF to Peano Arithmetic ($\mathbb{N}$)

**Status:** Draft Specification  
**Scope:** Chapter 0 (Set-Theoretic Bedrock) & Chapter 1 (Peano Certification & Natural Number Arithmetic)  
**Architectural Decision:** Include Chapter 0 using a minimal 6-axiom Zermelo–Fraenkel foundation (omitting Choice, which is never required to construct $\mathbb{C}$), construct the Von Neumann set $\omega$, prove all five Peano axioms as theorems, and seal set-theoretic internals behind an abstraction barrier by declaring $\mathbb{N} := \omega$.

---

## Pedagogical & Structural Strategy

* **The "Abstraction Barrier" Design:** Chapter 0 builds the raw machinery of sets and carves out $\omega$. Chapter 1 motivates Peano's axioms from intuitive counting requirements, proves $\omega$ satisfies every requirement, and issues **Def 1.2 ($\mathbb{N} := \omega$)**—formally forbidding any subsequent chapter from inspecting the internal set-membership structure of a natural number.
* **Dual-Audience Entry Points:**
  * *Linear Readers (The Learned):* Begin at **Def 0.1** for a zero-fluff derivation of arithmetic from six axioms.
  * *Non-Linear Readers (The Learner):* May skip directly to **Def 1.2** (or Chapter 2) and use the `[Requires: ...]` tags to drop back into Chapter 0/1 only if a foundational step feels ungrounded.

---

## Chapter 0: The Set-Theoretic Bedrock (Dehydrated ZF)

*Chapter Goal: Establish the formal language of first-order set theory, state the six irreducible axioms of dehydrated ZF, recover ergonomic set-building rules as theorems, and isolate the minimal inductive set $\omega$.*

### Section 0.1: Formal Language & Logic
* **Def 0.1 (Language of Set Theory $\mathcal{L}_\in$):** First-order predicate logic with equality ($=$) and a single primitive binary relation ($\in$). No primitive numbers, functions, or ordered pairs exist.
* **Notation 0.2 (Bounded Quantifiers):** Formal abbreviations:
  * $\forall x \in A \, \phi(x) \equiv \forall x \, (x \in A \rightarrow \phi(x))$
  * $\exists x \in A \, \phi(x) \equiv \exists x \, (x \in A \land \phi(x))$
  * *[Requires: Def 0.1]*

### Section 0.2: The Six Irreducible Axioms of Dehydrated ZF
* **Ax 0.1 (Extensionality):** $\forall A \forall B \, \big(\forall x (x \in A \leftrightarrow x \in B) \rightarrow A = B\big)$. *[Requires: Def 0.1]*
* **Ax 0.2 (Union):** $\forall \mathcal{F} \exists U \forall x \, \big(x \in U \leftrightarrow \exists A \in \mathcal{F} \, (x \in A)\big)$. *[Requires: Def 0.1, Notation 0.2]*
* **Ax 0.3 (Power Set):** $\forall A \exists P \forall B \, \big(B \in P \leftrightarrow \forall x \in B \, (x \in A)\big)$. *[Requires: Def 0.1, Notation 0.2]*
* **Ax 0.4 (Infinity):** Existence of at least one inductive set containing an empty root and closed under $x \mapsto x \cup \{x\}$ (stated purely in $\mathcal{L}_\in$). *[Requires: Def 0.1]*
* **Ax 0.5 (Axiom Schema of Replacement):** For any definable functional formula $\phi(x, y, \vec{p})$, the image of any set $A$ under $\phi$ is a set. *[Requires: Def 0.1, Notation 0.2]*
* **Ax 0.6 (Foundation / Regularity):** $\forall A \, \big(\exists x (x \in A) \rightarrow \exists x \in A \, \forall y \in x \, (y \notin A)\big)$. *[Requires: Def 0.1, Notation 0.2]*

### Section 0.3: Recovering Ergonomic Set Operations as Theorems
* **Thm 0.1 (Theorem of Specification / Separation):** For any set $A$ and formula $\phi(x)$, $\{x \in A \mid \phi(x)\}$ is a set. *[Requires: Ax 0.5]*
* **Thm 0.2 (Existence & Uniqueness of the Empty Set $\emptyset$):** Derived via Specification applied to any existing set with $x \neq x$; uniqueness follows from Extensionality. *[Requires: Ax 0.1, Thm 0.1]*
* **Thm 0.3 (Theorem of Pairing $\{a, b\}$):** Derived by applying Power Set twice to $\emptyset$ to obtain $\{\emptyset, \{\emptyset\}\}$, then mapping $\emptyset \mapsto a$ and $\{\emptyset\} \mapsto b$ via Replacement. *[Requires: Ax 0.3, Ax 0.5, Thm 0.2]*
* **Def 0.3 (Singletons, Binary Union, Intersection & Set Difference):** Definitions of $\{a\}$, $A \cup B$, $A \cap B$, and $A \setminus B$. *[Requires: Ax 0.2, Thm 0.1, Thm 0.3]*
* **Def 0.4 (Kuratowski Ordered Pairs, Relations & Functions):** Defining $(a, b) := \{\{a\}, \{a, b\}\}$, Cartesian products $A \times B$, and functions $f : A \to B$ strictly as sets of ordered pairs. *[Requires: Ax 0.3, Thm 0.1, Thm 0.3]*

### Section 0.4: Von Neumann Ordinals & Carving Out $\omega$
* **Def 0.5 (Von Neumann Zero & Successor Operator):** Define $0 := \emptyset$ and $S(x) := x \cup \{x\}$. *[Requires: Thm 0.2, Def 0.3]*
* **Def 0.6 (Inductive Set):** A set $I$ is inductive iff $0 \in I$ and $\forall x \in I \, (S(x) \in I)$. *[Requires: Def 0.5]*
* **Def 0.7 (The Minimal Inductive Set $\omega$):** Given an inductive set $I_0$ guaranteed by Infinity, define:
  $$\omega := \{x \in I_0 \mid \forall I \, (I \text{ is inductive} \rightarrow x \in I)\}$$
  *[Requires: Ax 0.4, Thm 0.1, Def 0.6]*
* **Lem 0.1 (Inductiveness & Minimality of $\omega$):** Prove $\omega$ is itself inductive and $\omega \subseteq I$ for every inductive set $I$. *[Requires: Def 0.7]*

---

## Chapter 1: Peano Arithmetic & Declaring $\mathbb{N}$

*Chapter Goal: Motivate the Peano axioms from our intuitive expectations of counting, prove that $\omega$ satisfies every axiom, declare $\mathbb{N} := \omega$, and construct addition, multiplication, and order.*

### Section 1.1: Inspiring the Peano Specification
* **Exposition 1.1 (Implementation vs. Interface):** Explain why raw nested braces like $\{\emptyset, \{\emptyset\}\}$ are noisy and why mathematics separates concrete set construction (Von Neumann) from abstract behavioral specification (Peano).
* **Def 1.1 (The Five Peano Requirements P1–P5):** Motivate each rule via failure modes (empty domains, dead ends, cyclic "clock" loops, merging branches, and unreachable "ghost" elements). *[Requires: Def 0.4]*

### Section 1.2: Certifying $\omega$ Against Peano's Specification
* **Thm 1.1 (Verification of P1 — Zero Exists):** $0 \in \omega$. *[Requires: Lem 0.1]*
* **Thm 1.2 (Verification of P2 — Closure Under Successor):** $\forall n \in \omega \, (S(n) \in \omega)$. *[Requires: Lem 0.1]*
* **Thm 1.3 (Verification of P3 — Zero Is Not a Successor):** $\forall n \in \omega \, (S(n) \neq 0)$. *[Requires: Thm 0.2, Def 0.5]*
* **Thm 1.4 (Verification of P4 — Injectivity of Successor):** $\forall m, n \in \omega \, (S(m) = S(n) \rightarrow m = n)$, proved using Foundation to forbid $m \in n \land n \in m$. *[Requires: Ax 0.6, Def 0.5]*
* **Thm 1.5 (Verification of P5 — Principle of Mathematical Induction):** If $K \subseteq \omega$ satisfies $0 \in K$ and $\forall n \in K \, (S(n) \in K)$, then $K = \omega$. *[Requires: Ax 0.1, Lem 0.1]*

### Section 1.3: Declaring $\mathbb{N}$ & Constructing Arithmetic
* **Def 1.2 (Declaration of $\mathbb{N}$ & The Abstraction Barrier):** Officially define $\mathbb{N} := \omega$. Establish the **Abstraction Rule**: no subsequent theorem in this text may inspect the set-theoretic elements of $n \in \mathbb{N}$; all proofs must proceed exclusively from P1–P5. *[Requires: Thm 1.1, Thm 1.2, Thm 1.3, Thm 1.4, Thm 1.5]*
* **Thm 1.6 (The Recursion Theorem on $\mathbb{N}$):** For any set $X$, $a \in X$, and function $g : \mathbb{N} \times X \to X$, there exists a unique function $f : \mathbb{N} \to X$ such that $f(0) = a$ and $f(S(n)) = g(n, f(n))$. *[Requires: Def 0.4, Thm 1.5]*
* **Def 1.3 & Thm 1.7 (Addition $+$ & Algebraic Laws):** Recursive definition of $m + n$, followed by inductive proofs of identity ($m + 0 = m$), associativity, and commutativity. *[Requires: Thm 1.5, Thm 1.6]*
* **Def 1.4 & Thm 1.8 (Multiplication $\cdot$ & Algebraic Laws):** Recursive definition of $m \cdot n$, followed by proofs of zero annihilation, identity ($m \cdot 1 = m$), distributivity, associativity, and commutativity. *[Requires: Thm 1.6, Thm 1.7]*
* **Def 1.5 & Thm 1.9 (Strict Order $<$ & Well-Ordering Principle):** Define $m < n \iff \exists k \in \mathbb{N} \setminus \{0\} \, (m + k = n)$; prove trichotomy, transitivity, and that every non-empty subset of $\mathbb{N}$ has a least element. *[Requires: Thm 1.5, Thm 1.7]*

