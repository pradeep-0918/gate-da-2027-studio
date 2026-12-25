# DBMS — Database Management and Warehousing
> **Historical GATE DA Weightage (2024–2026):** 14.1% avg — SURGED to 21.2% in 2026 (7M → 11M → 18M!)

Fastest-growing section in GATE DA! Master ER-to-3NF table counting, FD closures, SQL 3-valued NULL logic, relational algebra & TRC, B+ tree byte math, and OLAP CUBE/ROLLUP + distributive/algebraic/holistic measures.

---

## 1. ER-to-Relational Mapping, FDs, Normal Forms & Decompositions
**Tags:** `3NF vs BCNF` · `Lossless` · `ER Model`  |  **Linked Practice Subtopic:** `Normal Forms & FDs`

### Core Theory & Formulas
- **Minimum 3NF Tables from ER:** 1:1 total participation → `1`; 1:N (total on N side) → `2` (FK on N side); M:N → `3` (bridge table); Weak entity → absorbs owner PK (no extra rel table); Multi-valued attr → **`+1` separate table** per attr.
- **Candidate Key Search Algorithm:** Classify attributes into `L-only` (must be in every CK), `Neither` (must be in every CK), `R-only` (never in any minimal CK), `Both` (test combinations with core).
- **Normal Form Ladder:**
  - **1NF:** Atomic attributes.
  - **2NF:** No non-prime attribute depends on a **proper subset** of any candidate key (no partial dep).
  - **3NF:** For every non-trivial $X\to Y$, **$X$ is a superkey OR $Y$ is prime** (every attr of $Y$ belongs to some CK). Always admits a **lossless + dependency-preserving** decomposition!
  - **BCNF:** For every non-trivial $X\to Y$, **$X$ is a superkey**. Always admits a **lossless** decomposition, NOT always dependency-preserving!
- **Binary Lossless Join ($R_1, R_2$):** Lossless $\iff (R_1\cap R_2)\to R_1$ OR $(R_1\cap R_2)\to R_2$ (common attr must be a superkey of at least one half!).

### Worked Examples
- **Example 1 (2026 Q.61):** Strong $E_1, E_2$, total M:N $R_{12}$, multi-valued $A_{22}$ on $E_2$ → `E1`, `E2`, `R12`, `E2_A22` = **4** tables in 3NF.
- **Example 2 (Classic 3NF-not-BCNF):** $R(A,B,C,D)$, $F=\{AB\to C, C\to D, D\to A\}$. CKs: `AB, BC, BD` (all 4 attrs are prime!). Thus **3NF holds**, yet $C\to D$ and $D\to A$ fail BCNF. Splitting into `ABC` and `CD` is **lossless** (`C→CD`), but **loses** `D→A`!
- **Example 3 (2-Attr Theorem):** ANY relation $R(A, B)$ with only 2 attributes is automatically in **BCNF**.

### All Exam Angles (How IITs Twist This)
- **'Lossless vs Dep-Preserving' MSQ:** Check common-attribute closure for lossless; check projected FDs $(F_1\cup F_2)^+ = F^+$ for dep preservation.
- **Armstrong's trap:** Decomposing RHS ($X\to YZ \implies X\to Y$) is valid; decomposing LHS ($XY\to Z \implies X\to Z$) is **INVALID**!
- **FK safety (2026 Q.26):** Parent insert & child delete NEVER violate FK; parent delete & child insert MAY violate.

### Hidden Techniques & Speed Shortcuts
- **Non-Dep-Preserving Cost (2025 Q.16):** Any time a decomposition drops a FD, enforcing it requires extra **JOIN** operations on updates!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| 3NF | BCNF | 3NF allows prime RHS (`C→D` when `D` is prime) to keep dep preservation; BCNF forbids ALL non-superkey LHS |
| Lossless join | Dependency-preserving | Independent properties! BCNF can be lossless yet drop dependencies |
| `PRIMARY KEY` | `FOREIGN KEY` | PK = `UNIQUE + NOT NULL`; FK permits **both duplicates and `NULL`s** unless explicitly constrained! |

---

## 2. Relational Algebra, Tuple Calculus & SQL 3-Valued NULL Logic
**Tags:** `SQL NULL` · `RA Division` · `TRC`  |  **Linked Practice Subtopic:** `SQL & Integrity Constraints`

### Core Theory & Formulas
- **5 Primitive RA Ops:** $\sigma, \pi, \cup, -, \times$ (+ $\rho$). Derived: $\cap, \bowtie, \div$. **Set inclusion $A\subseteq B \iff A-B=\emptyset$**.
- **Division ($R(A,B)\div S(B)$):** $\pi_A(R) - \pi_A((\pi_A(R)\times S) - R)$ — finds every `A` paired with **ALL** `B`s in `S`.
- **SQL Logical Evaluation Order:** `FROM → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`.
- **3-Valued Logic (`TRUE / FALSE / UNKNOWN`):**
  - `NULL = NULL` → `UNKNOWN`; `FALSE OR UNKNOWN` → `UNKNOWN`; `TRUE OR UNKNOWN` → `TRUE`; `FALSE AND UNKNOWN` → `FALSE`.
  - **`NOT IN` Poison:** If the subquery emits **even one `NULL`**, `x NOT IN (..., NULL)` is NEVER `TRUE` (always `FALSE` or `UNKNOWN`)! Use **`NOT EXISTS`** instead.

### Worked Examples
- **Example 1 (`NOT IN` Trap):** `Emp` has `(eid=7, did=NULL, sal=50)`. `SELECT COUNT(*) FROM Dept WHERE did NOT IN (SELECT did FROM Emp)` returns **`0`** rows!
- **Example 2 (`GROUP BY` vs `COUNT(DISTINCT)`):** On `did = [10,10,20,20,30,NULL]`: `COUNT(did) = 5`, `COUNT(*) = 6`, `COUNT(DISTINCT did) = 3`, yet `GROUP BY did` emits **`4`** groups (lumps all `NULL`s into 1 group!).
- **Example 3 (2026 Q.60 Median SQL):** `COUNT(B.Balance > A.Balance) >= COUNT(C.Balance < A.Balance)` keeps lower half including median & ties.

### All Exam Angles (How IITs Twist This)
- **Projection over Difference trap:** $\pi_A(R-S) \ne \pi_A(R)-\pi_A(S)$ under set semantics!
- **Natural Join shared-column trap (2026 Q.42):** Natural join matches **ALL** identically named columns (not just one!).
- **TRC safe vs unsafe:** `{t | ¬(t∈R)}` is unsafe (infinite result!).

### Hidden Techniques & Speed Shortcuts
- **Bag vs Set:** RA always deduplicates (set semantics); SQL preserves duplicates (bag semantics) unless `DISTINCT` or `UNION` (vs `UNION ALL`) is used.

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| `COUNT(*)` | `COUNT(col)` | `COUNT(*)` counts **all rows including `NULL`s**; `COUNT(col)`, `SUM`, `AVG`, `MIN`, `MAX` ignore `NULL`s |
| `NOT IN (subquery)` | `NOT EXISTS (subquery)` | `NOT IN` breaks catastrophically on a single `NULL`; `NOT EXISTS` is immune! |
| `WHERE` | `HAVING` | `WHERE` filters individual rows pre-group; `HAVING` filters groups post-aggregation |

---

## 3. B+ Trees, Indexing, Data Transformation & OLAP Warehousing
**Tags:** `B+ Tree` · `ROLLUP/CUBE` · `Measures`  |  **Linked Practice Subtopic:** `File Org & B+ Trees`

### Core Theory & Formulas
- **B+ Tree Capacity Formulas** (block $B$, search key $K$, block pointer $P$, record pointer $R$, sibling pointer $S$):
  - **Non-leaf (internal) node:** $p\cdot P + (p-1)\cdot K \le B \implies p_{\max} = \lfloor (B+K)/(P+K) \rfloor$ (ignore $R$!).
  - **Leaf node:** $m(K + R) + S \le B \implies m_{\max} = \lfloor (B-S)/(K+R) \rfloor$ (ignore $P$!).
  - **Split rule:** Leaf splits **copy up** separator key; internal splits **push up** (remove from child) middle key.
- **OLAP Operations:** Roll-up (aggregate up hierarchy), Drill-down (add finer detail), Slice (fix 1 dim), Dice (subcube range), Pivot (rotate axes).
- **Row Counts (all combinations present, no `NULL`s):**
  - `CUBE(D1, ..., Dk)`: $\prod (|D_i|+1)$.
  - `ROLLUP(D1, D2)`: $|D_1||D_2| + |D_1| + 1$.
  - `A, ROLLUP(B, C)`: $|A||B||C| + |A||B| + |A|$ (NO grand total!).
  - Concept hierarchies of lengths $L_1, \dots, L_k$: $\prod (L_i + 1)$ cuboids (2026 Q.43).
- **Measures Categorization (2027 syllabus!):** **Distributive** (`SUM, COUNT, MIN, MAX`), **Algebraic** (`AVG, SD` — finite distributive summary), **Holistic** (`MEDIAN, MODE, RANK` — unbounded raw state!).

### Worked Examples
- **Example 1 (2026 Q.32):** $B=4096, P=10, K=11, R=12$ (ignored!). $p_{\max} = \lfloor 4107/21 \rfloor = 195$.
- **Example 2 (Partial ROLLUP):** `|A|=2, |B|=3, |C|=4`, `GROUP BY A, ROLLUP(B, C)` → $24 + 6 + 2 = \mathbf{32}$ rows (NOT $33$!).
- **Example 3 (2024 Q.27 z-score):** Min & max are distractors — compute $(x - \mu)/\sigma$ only!

### All Exam Angles (How IITs Twist This)
- **Distractor pointer sizes:** Prompts deliberately list *both* block pointer and record pointer sizes — pick the right one for leaf vs internal!
- **Index selection (2024 Q.55):** Equality `=` works with Hash or B+ tree; range `>, <, BETWEEN, ORDER BY` requires B+ tree.
- **Dense vs Sparse:** Secondary index on non-ordering key MUST be dense!

### Hidden Techniques & Speed Shortcuts
- **Star vs Snowflake vs Galaxy:** Star = denormalized dims (fast, fewer joins); Snowflake = normalized dims (less space); Galaxy = multiple fact tables sharing conformed dims.

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| B+ Tree | B-Tree | B+ puts data pointers ONLY in leaves, links leaves, and duplicates separator keys → higher fanout & fast range scans |
| `CUBE(A, B)` | `ROLLUP(A, B)` | `CUBE` gives all $2^k$ subsets; `ROLLUP` gives only $k+1$ prefixes (order matters!) |
| Distributive / Algebraic / Holistic | Additive / Semi-additive / Non-additive | First triad = parallelizability across partitions; second triad = summability across dimensions (e.g., Balance is semi-additive!) |

---
