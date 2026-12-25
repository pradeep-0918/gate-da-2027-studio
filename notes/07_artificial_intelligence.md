# AI — Artificial Intelligence
> **Historical GATE DA Weightage (2024–2026):** 9.4% (10M → 6M → 8M — high ROI!)

Compact syllabus with very predictable question archetypes: Search optimality & heuristic dominance, Minimax/Alpha-Beta exact bounds & cuts, Propositional/FOL logic traps, and Bayesian Network d-separation, Markov Blanket, Variable Elimination & Sampling.

---

## 1. Uninformed/Informed Search, A* & Alpha-Beta Pruning
**Tags:** `A* Consistency` · `Alpha-Beta` · `High ROI`  |  **Linked Practice Subtopic:** `Search (Uninformed & Informed)`

### Core Theory & Formulas
- **Uninformed Complexity** (branching $b$, shallowest goal $d$, max depth $m$):
  - BFS: time/space $O(b^d)$, optimal only for unit costs.
  - UCS: optimal for non-negative costs (≥ ε > 0).
  - DFS: space $O(bm)$, NOT complete in infinite trees, NOT optimal.
  - IDDFS: time $O(b^d)$, **space $O(bd)$**, optimal (unit costs) & complete!
- **A* Search ($f(n)=g(n)+h(n)$):**
  - **Admissible:** $0 \le h(n) \le h^*(n)$ (optimal for **tree** search). Always admissible combos of $h_1, h_2$: $\max(h_1, h_2)$ and $|h_1-h_2|$ (NOT $h_1+h_2$ or $h_1 h_2$!).
  - **Consistent (monotonic):** $h(u) \le c(u,v) + h(v)$ for every edge (implies admissible if $h(G)=0$, AND optimal for **graph** search with closed list!).
- **Alpha-Beta Pruning:** $\alpha$ = highest floor for MAX, $\beta$ = lowest ceiling for MIN. **Prune when $\alpha \ge \beta$** (pass updated $(\alpha, \beta)$ down!). Perfect ordering drops $O(b^d) \to O(b^{d/2})$ (effective branching $\sqrt{b}$).

### Worked Examples
- **Example 1 (Admissible ≠ Consistent):** `S→A(1), S→B(1), A→C(1), B→C(3), C→G(3)`, `h(A)=4`, others `0`. Admissible (`h(A)=4=h*(A)`), breaks consistency at `(A,C)` (`4 > 1+0`), causing closed-set A* to return suboptimal cost `7` instead of `5`!
- **Example 2 (2025 Q.43 Symbolic Cut):** Tree-1 prunes when $x \le 2$; Tree-2 prunes when $\min(5,y) \ge 2 \iff y \ge 2$.
- **Example 3 (3-Ply Both Cuts):** Remember `M3` passes its updated $\beta=8$ DOWN into `X6` so seeing `9` triggers a $\beta$-cut!

### All Exam Angles (How IITs Twist This)
- **'Tree' vs 'Graph' A* search:** Same admissible heuristic succeeds on tree search yet fails on closed-set graph search if inconsistent!
- **Expansion order trace (2025 Q.44):** Maintain explicit `(node, g, f)` priority queue table.
- **Inclusive tie cutoff:** `alpha >= beta` safely prunes ties without changing root value.

### Hidden Techniques & Speed Shortcuts
- **Heuristic Combination Check:** Test $h_1 = h_2 = h^*$ instantly — eliminates $h_1+h_2$ ($2h^*$), $h_1 h_2$ ($(h^*)^2$), and $h_1/h_2$ in 1 second!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Admissible ($h \le h^*$) | Consistent ($h(u)\le c + h(v)$) | Consistency $\implies$ Admissibility; reverse FALSE! |
| $\alpha$-cut (inside MIN) | $\beta$-cut (inside MAX) | MAX updates $\alpha$ (cuts remaining children of MAX if $\alpha\ge\beta$); MIN updates $\beta$ |
| A* ($g+h$) | Greedy Best-First ($h$) / UCS ($g$) | Zero $h$ reduces A* to UCS; zero $g$ reduces A* to Greedy |

---

## 2. Propositional/FOL Logic, Bayesian Networks & Inference
**Tags:** `FOL Traps` · `d-Separation` · `VE & Sampling`  |  **Linked Practice Subtopic:** `Bayesian Networks & Inference`

### Core Theory & Formulas
- **Logic Pillars:** $p\to q \equiv \neg p\lor q \equiv \neg q\to\neg p$. **Entailment $X\models Y$** $\iff X\Rightarrow Y$ valid $\iff X\land\neg Y$ unsatisfiable.
- **FOL Rules:** Universal **`∀` pairs with `⇒`**; Existential **`∃` pairs with `∧`**. $\exists x\forall y\,P(x,y) \implies \forall y\exists x\,P(x,y)$ (converse FALSE!). $\exists$ distributes over `∨` (NOT `∧`); $\forall$ distributes over `∧` (NOT `∨`).
- **Resolution & Skolemization:** Resolution is sound & refutation-complete; resolve **one** complementary pair per step. Skolemization preserves **equisatisfiability** (not equivalence!).
- **Bayesian Networks:** Joint $= \prod_i P(X_i \mid \text{Pa}(X_i))$. **Markov Blanket:** $\text{MB}(X) = \text{Parents}(X) \cup \text{Children}(X) \cup \text{Co-parents of Children}(X)$.
- **d-Separation Rules:**
  - Chain (`A→B→C`) & Fork (`A←B→C`): **open** if `B` unobserved; **blocked** if `B` observed.
  - Collider (`A→B←C`): **blocked** if `B` & all its descendants unobserved; **OPEN** if `B` or any descendant observed (**explaining away**!).
- **Inference:** **Exact** = Enumeration, Variable Elimination (exp. in treewidth, poly on polytrees). **Approximate** = Prior, Rejection, Likelihood Weighting, Gibbs/MCMC (resamples $X_i \sim P(X_i \mid \text{MB}(X_i))$).

### Worked Examples
- **Example 1 (2026 Q.14):** 'Each king is a person' = $\forall x(\text{King}(x) \Rightarrow \text{Person}(x))$, **NOT** $\forall x(\text{King}(x)\land\text{Person}(x))$!
- **Example 2 (Descendant Collider):** `A→C←B`, `C→D`. Unconditionally `A ⊥ B`; given `{D}`, observing descendant `D` activates collider `C`, breaking independence!
- **Example 3 (2024 Q.24):** `P(U)P(V)P(W|U,V)P(X|W)P(Y|W)` → `U` and `V` are **NOT** conditionally independent given `W`.

### All Exam Angles (How IITs Twist This)
- **2-element domain smasher:** Test every FOL validity MSQ on domain `{a, b}` with `P(a)=T, P(b)=F`!
- **'Except' sentences (2024 Q.54):** 'All balls are round except rugby balls' encodes **BOTH** `¬R ⇒ O` AND `R ⇒ ¬O`.
- **Exact vs Approximate MSQ (2025 Q.26):** Never confuse Variable Elimination (exact) with Gibbs/Rejection (approximate).

### Hidden Techniques & Speed Shortcuts
- **Moral-Graph Backup Trick:** Unsure about a tricky d-sep path? Keep ancestors of `{X, Y, Z}` → marry co-parents → drop arrows → delete `Z` → disconnected $\iff$ d-separated!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Valid / Satisfiable | Unsatisfiable | Valid = true in ALL models; Satisfiable = ≥1 model; Unsatisfiable = 0 models |
| Implication $X\to Y$ | Entailment $X\models Y$ | Implication is a syntax formula; entailment says $X\to Y$ is valid in ALL models |
| Rejection Sampling | Likelihood Weighting / Gibbs | Rejection wastes rare-evidence samples; LW fixes evidence & weights; Gibbs resamples from MB |

---
