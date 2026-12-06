# Part $\mathbb{B}$: Boolean Logic, Sets, Quantifiers & Functions
> **Date:** 2026-12-06

## Purpose
Part $\mathbb{B}$ establishes the zero-circularity deductive foundation required before Chapter 1 can state the Peano Axioms ($\forall n \in \mathbb{N}$, $S : \mathbb{N} \to \mathbb{N}$, $P \subseteq \mathbb{N}$). Every logical connective, set relation, quantifier rule, and function property used later in the book is constructed explicitly here.

## Strict Notation Guardrail
* **Use $\mathbb{B} := \{\bot, \top\}$, never $\{0, 1\}$:** Because $0$ and $1$ are not constructed until Part $\mathbb{N}$ (and because Boolean disjunction $\top \lor \top = \top$ differs from arithmetic addition $1 + 1 = 2$), $\mathbb{B}$ uses $\bot$ (False) and $\top$ (True) exclusively to prevent symbol collision.

---

## Section-by-Section Breakdown

### Section 0.1: Propositions & The Boolean Domain ($\mathbb{B}$)
* **Core Objects:** Declarative statements taking an unambiguous truth value in $\mathbb{B} = \{\bot, \top\}$ (governed by the Laws of Non-Contradiction and Excluded Middle).
* **Algebraic Structure:** Introduces $(\mathbb{B}, \land, \lor, \neg, \bot, \top)$ as the two-element Boolean algebra—the first rung of the book's algebraic ladder.

### Section 0.2: Truth-Functional Operators & Propositional De Morgan's Laws
* **Operators as Functions:** Defines unary negation ($\neg : \mathbb{B} \to \mathbb{B}$) and binary connectives ($\land, \lor, \implies, \iff : \mathbb{B} \times \mathbb{B} \to \mathbb{B}$) via exhaustive truth tables.
* **Core Proof Engines:** Proves tautological equivalences required throughout the textbook:
  * Double Negation: $\neg\neg P \iff P$
  * Contraposition: $(P \implies Q) \iff (\neg Q \implies \neg P)$
  * Proof by Contradiction: $(\neg P \implies \bot) \implies P$
* **De Morgan's Laws (Tier 1 — Propositional):** Proved directly via 4-row truth tables:
  * $\neg(P \land Q) \iff (\neg P \lor \neg Q)$
  * $\neg(P \lor Q) \iff (\neg P \land \neg Q)$

### Section 0.3: Predicates ($\cong$ Set Membership) & Set De Morgan's Laws
* **The Predicate–Set Isomorphism:** Defines a predicate on a domain $U$ as a function $P : U \to \mathbb{B}$. Establishes set membership ($x \in S$) as isomorphic to predicate truth ($P(x) = \top$) via **Restricted Comprehension**:
  $$S := \{x \in U \mid P(x)\}$$
  *(Includes a concise note on Russell's Paradox explaining why comprehension must always be bounded by an existing domain $U$.)*
* **Set Relations Derived From Operators:**
  * Subset ($A \subseteq B$): $\forall x \in U,\, (x \in A \implies x \in B)$
  * Set Equality ($A = B$): $(A \subseteq B) \land (B \subseteq A)$ (Extensionality)
  * Empty Set ($\emptyset$): $\{x \in U \mid x \neq x\}$
  * Union ($A \cup B$), Intersection ($A \cap B$), and Relative Complement ($U \setminus A$).
* **De Morgan's Laws (Tier 2 — Set-Theoretic):** Deduced in two lines by applying Tier 1 directly to membership predicates:
  * $U \setminus (A \cap B) = (U \setminus A) \cup (U \setminus B)$
  * $U \setminus (A \cup B) = (U \setminus A) \cap (U \setminus B)$

### Section 0.4: Quantifiers ($\forall, \exists$) & Generalized De Morgan's Laws
* **Variable Binding:** Introduces universal quantification ($\forall x \in U,\, P(x)$) and existential quantification ($\exists x \in U,\, P(x)$) to convert open predicates back into propositions in $\mathbb{B}$.
* **De Morgan's Laws (Tier 3 — Quantifier Negation):** Lifts Tier 1 to arbitrary domains (framing $\forall$ as generalized $\land$ and $\exists$ as generalized $\lor$):
  * $\neg(\forall x \in U,\, P(x)) \iff \exists x \in U,\, \neg P(x)$
  * $\neg(\exists x \in U,\, P(x)) \iff \forall x \in U,\, \neg P(x)$

### Section 0.5: Ordered Pairs, Relations & Functions (The Bridge to Part $\mathbb{N}$)
* **Ordered Pairs & Cartesian Products:** Defines $(a, b) := \{\{a\}, \{a, b\}\}$ (Kuratowski's set-theoretic construction), proves $(a, b) = (c, d) \iff (a = c \land b = d)$, and defines $A \times B := \{(a, b) \mid a \in A \land b \in B\}$.
* **Binary Relations:** Defines a relation $R$ from $A$ to $B$ as any subset $R \subseteq A \times B$ (laying groundwork for equivalence relations and order relations in Parts $\mathbb{Z}$–$\mathbb{R}$).
* **Functions (The Vertical Line Test):** Defines a function $f : A \to B$ as a relation $f \subseteq A \times B$ satisfying:
  1. *Existence:* $\forall a \in A,\, \exists b \in B,\, (a, b) \in f$
  2. *Uniqueness (Vertical Line Test):* $\forall a \in A,\, \forall b_1, b_2 \in B,\, ((a, b_1) \in f \land (a, b_2) \in f) \implies b_1 = b_2$
* **Injectivity (The Horizontal Line Test):** Defines $f$ as injective if $f(a_1) = f(a_2) \implies a_1 = a_2$—providing the exact prerequisite required by Peano Axiom 4 for the successor function $S : \mathbb{N} \to \mathbb{N}$.

