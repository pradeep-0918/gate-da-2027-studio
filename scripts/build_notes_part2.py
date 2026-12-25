"""
GATE 2027 DA Theory Notes & Pattern Playbook — Part 2 (Sections 5–8)
Exports 8 standalone printable Markdown files into notes/ AND bundles data/notes_all.js & .json.
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build_notes_part1 import NOTES_PART1

NOTES_PART2 = [
  {
    "section": "Database Management and Warehousing",
    "code": "DBMS",
    "weightage": "14.1% avg — SURGED to 21.2% in 2026 (7M → 11M → 18M!)",
    "file": "05_dbms_warehousing.md",
    "overview": "Fastest-growing section in GATE DA! Master ER-to-3NF table counting, FD closures, SQL 3-valued NULL logic, relational algebra & TRC, B+ tree byte math, and OLAP CUBE/ROLLUP + distributive/algebraic/holistic measures.",
    "concepts": [
      {
        "id": "dbms-er-nf",
        "title": "ER-to-Relational Mapping, FDs, Normal Forms & Decompositions",
        "tags": ["3NF vs BCNF", "Lossless", "ER Model"],
        "subtopic_link": "Normal Forms & FDs",
        "theory": (
          "- **Minimum 3NF Tables from ER:** 1:1 total participation → `1`; 1:N (total on N side) → `2` (FK on N side); M:N → `3` (bridge table); Weak entity → absorbs owner PK (no extra rel table); Multi-valued attr → **`+1` separate table** per attr.\n"
          "- **Candidate Key Search Algorithm:** Classify attributes into `L-only` (must be in every CK), `Neither` (must be in every CK), `R-only` (never in any minimal CK), `Both` (test combinations with core).\n"
          "- **Normal Form Ladder:**\n"
          "  - **1NF:** Atomic attributes.\n"
          "  - **2NF:** No non-prime attribute depends on a **proper subset** of any candidate key (no partial dep).\n"
          "  - **3NF:** For every non-trivial $X\\to Y$, **$X$ is a superkey OR $Y$ is prime** (every attr of $Y$ belongs to some CK). Always admits a **lossless + dependency-preserving** decomposition!\n"
          "  - **BCNF:** For every non-trivial $X\\to Y$, **$X$ is a superkey**. Always admits a **lossless** decomposition, NOT always dependency-preserving!\n"
          "- **Binary Lossless Join ($R_1, R_2$):** Lossless $\\iff (R_1\\cap R_2)\\to R_1$ OR $(R_1\\cap R_2)\\to R_2$ (common attr must be a superkey of at least one half!)."
        ),
        "examples": [
          "**Example 1 (2026 Q.61):** Strong $E_1, E_2$, total M:N $R_{12}$, multi-valued $A_{22}$ on $E_2$ → `E1`, `E2`, `R12`, `E2_A22` = **4** tables in 3NF.",
          "**Example 2 (Classic 3NF-not-BCNF):** $R(A,B,C,D)$, $F=\\{AB\\to C, C\\to D, D\\to A\\}$. CKs: `AB, BC, BD` (all 4 attrs are prime!). Thus **3NF holds**, yet $C\\to D$ and $D\\to A$ fail BCNF. Splitting into `ABC` and `CD` is **lossless** (`C→CD`), but **loses** `D→A`!",
          "**Example 3 (2-Attr Theorem):** ANY relation $R(A, B)$ with only 2 attributes is automatically in **BCNF**."
        ],
        "angles": [
          "**'Lossless vs Dep-Preserving' MSQ:** Check common-attribute closure for lossless; check projected FDs $(F_1\\cup F_2)^+ = F^+$ for dep preservation.",
          "**Armstrong's trap:** Decomposing RHS ($X\\to YZ \\implies X\\to Y$) is valid; decomposing LHS ($XY\\to Z \\implies X\\to Z$) is **INVALID**!",
          "**FK safety (2026 Q.26):** Parent insert & child delete NEVER violate FK; parent delete & child insert MAY violate."
        ],
        "tricks": [
          "**Non-Dep-Preserving Cost (2025 Q.16):** Any time a decomposition drops a FD, enforcing it requires extra **JOIN** operations on updates!"
        ],
        "terms": [
          ["3NF", "BCNF", "3NF allows prime RHS (`C→D` when `D` is prime) to keep dep preservation; BCNF forbids ALL non-superkey LHS"],
          ["Lossless join", "Dependency-preserving", "Independent properties! BCNF can be lossless yet drop dependencies"],
          ["`PRIMARY KEY`", "`FOREIGN KEY`", "PK = `UNIQUE + NOT NULL`; FK permits **both duplicates and `NULL`s** unless explicitly constrained!"]
        ]
      },
      {
        "id": "dbms-sql-ra",
        "title": "Relational Algebra, Tuple Calculus & SQL 3-Valued NULL Logic",
        "tags": ["SQL NULL", "RA Division", "TRC"],
        "subtopic_link": "SQL & Integrity Constraints",
        "theory": (
          "- **5 Primitive RA Ops:** $\\sigma, \\pi, \\cup, -, \\times$ (+ $\\rho$). Derived: $\\cap, \\bowtie, \\div$. **Set inclusion $A\\subseteq B \\iff A-B=\\emptyset$**.\n"
          "- **Division ($R(A,B)\\div S(B)$):** $\\pi_A(R) - \\pi_A((\\pi_A(R)\\times S) - R)$ — finds every `A` paired with **ALL** `B`s in `S`.\n"
          "- **SQL Logical Evaluation Order:** `FROM → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT`.\n"
          "- **3-Valued Logic (`TRUE / FALSE / UNKNOWN`):**\n"
          "  - `NULL = NULL` → `UNKNOWN`; `FALSE OR UNKNOWN` → `UNKNOWN`; `TRUE OR UNKNOWN` → `TRUE`; `FALSE AND UNKNOWN` → `FALSE`.\n"
          "  - **`NOT IN` Poison:** If the subquery emits **even one `NULL`**, `x NOT IN (..., NULL)` is NEVER `TRUE` (always `FALSE` or `UNKNOWN`)! Use **`NOT EXISTS`** instead."
        ),
        "examples": [
          "**Example 1 (`NOT IN` Trap):** `Emp` has `(eid=7, did=NULL, sal=50)`. `SELECT COUNT(*) FROM Dept WHERE did NOT IN (SELECT did FROM Emp)` returns **`0`** rows!",
          "**Example 2 (`GROUP BY` vs `COUNT(DISTINCT)`):** On `did = [10,10,20,20,30,NULL]`: `COUNT(did) = 5`, `COUNT(*) = 6`, `COUNT(DISTINCT did) = 3`, yet `GROUP BY did` emits **`4`** groups (lumps all `NULL`s into 1 group!).",
          "**Example 3 (2026 Q.60 Median SQL):** `COUNT(B.Balance > A.Balance) >= COUNT(C.Balance < A.Balance)` keeps lower half including median & ties."
        ],
        "angles": [
          "**Projection over Difference trap:** $\\pi_A(R-S) \\ne \\pi_A(R)-\\pi_A(S)$ under set semantics!",
          "**Natural Join shared-column trap (2026 Q.42):** Natural join matches **ALL** identically named columns (not just one!).",
          "**TRC safe vs unsafe:** `{t | ¬(t∈R)}` is unsafe (infinite result!)."
        ],
        "tricks": [
          "**Bag vs Set:** RA always deduplicates (set semantics); SQL preserves duplicates (bag semantics) unless `DISTINCT` or `UNION` (vs `UNION ALL`) is used."
        ],
        "terms": [
          ["`COUNT(*)`", "`COUNT(col)`", "`COUNT(*)` counts **all rows including `NULL`s**; `COUNT(col)`, `SUM`, `AVG`, `MIN`, `MAX` ignore `NULL`s"],
          ["`NOT IN (subquery)`", "`NOT EXISTS (subquery)`", "`NOT IN` breaks catastrophically on a single `NULL`; `NOT EXISTS` is immune!"],
          ["`WHERE`", "`HAVING`", "`WHERE` filters individual rows pre-group; `HAVING` filters groups post-aggregation"]
        ]
      },
      {
        "id": "dbms-btree-olap",
        "title": "B+ Trees, Indexing, Data Transformation & OLAP Warehousing",
        "tags": ["B+ Tree", "ROLLUP/CUBE", "Measures"],
        "subtopic_link": "File Org & B+ Trees",
        "theory": (
          "- **B+ Tree Capacity Formulas** (block $B$, search key $K$, block pointer $P$, record pointer $R$, sibling pointer $S$):\n"
          "  - **Non-leaf (internal) node:** $p\\cdot P + (p-1)\\cdot K \\le B \\implies p_{\\max} = \\lfloor (B+K)/(P+K) \\rfloor$ (ignore $R$!).\n"
          "  - **Leaf node:** $m(K + R) + S \\le B \\implies m_{\\max} = \\lfloor (B-S)/(K+R) \\rfloor$ (ignore $P$!).\n"
          "  - **Split rule:** Leaf splits **copy up** separator key; internal splits **push up** (remove from child) middle key.\n"
          "- **OLAP Operations:** Roll-up (aggregate up hierarchy), Drill-down (add finer detail), Slice (fix 1 dim), Dice (subcube range), Pivot (rotate axes).\n"
          "- **Row Counts (all combinations present, no `NULL`s):**\n"
          "  - `CUBE(D1, ..., Dk)`: $\\prod (|D_i|+1)$.\n"
          "  - `ROLLUP(D1, D2)`: $|D_1||D_2| + |D_1| + 1$.\n"
          "  - `A, ROLLUP(B, C)`: $|A||B||C| + |A||B| + |A|$ (NO grand total!).\n"
          "  - Concept hierarchies of lengths $L_1, \\dots, L_k$: $\\prod (L_i + 1)$ cuboids (2026 Q.43).\n"
          "- **Measures Categorization (2027 syllabus!):** **Distributive** (`SUM, COUNT, MIN, MAX`), **Algebraic** (`AVG, SD` — finite distributive summary), **Holistic** (`MEDIAN, MODE, RANK` — unbounded raw state!)."
        ),
        "examples": [
          "**Example 1 (2026 Q.32):** $B=4096, P=10, K=11, R=12$ (ignored!). $p_{\\max} = \\lfloor 4107/21 \\rfloor = 195$.",
          "**Example 2 (Partial ROLLUP):** `|A|=2, |B|=3, |C|=4`, `GROUP BY A, ROLLUP(B, C)` → $24 + 6 + 2 = \\mathbf{32}$ rows (NOT $33$!).",
          "**Example 3 (2024 Q.27 z-score):** Min & max are distractors — compute $(x - \\mu)/\\sigma$ only!"
        ],
        "angles": [
          "**Distractor pointer sizes:** Prompts deliberately list *both* block pointer and record pointer sizes — pick the right one for leaf vs internal!",
          "**Index selection (2024 Q.55):** Equality `=` works with Hash or B+ tree; range `>, <, BETWEEN, ORDER BY` requires B+ tree.",
          "**Dense vs Sparse:** Secondary index on non-ordering key MUST be dense!"
        ],
        "tricks": [
          "**Star vs Snowflake vs Galaxy:** Star = denormalized dims (fast, fewer joins); Snowflake = normalized dims (less space); Galaxy = multiple fact tables sharing conformed dims."
        ],
        "terms": [
          ["B+ Tree", "B-Tree", "B+ puts data pointers ONLY in leaves, links leaves, and duplicates separator keys → higher fanout & fast range scans"],
          ["`CUBE(A, B)`", "`ROLLUP(A, B)`", "`CUBE` gives all $2^k$ subsets; `ROLLUP` gives only $k+1$ prefixes (order matters!)"],
          ["Distributive / Algebraic / Holistic", "Additive / Semi-additive / Non-additive", "First triad = parallelizability across partitions; second triad = summability across dimensions (e.g., Balance is semi-additive!)"]
        ]
      }
    ]
  },
  {
    "section": "Machine Learning",
    "code": "ML",
    "weightage": "16.9% (15M → 14M → 14M — rock-steady!)",
    "file": "06_machine_learning.md",
    "overview": "Consistent top-3 pillar combining mathematical formulations (OLS, Lasso/Ridge, SVM margins, ReLU backprop, PCA eigen-variance) with crisp conceptual distinctions (generative vs discriminative, linkage choices, bias-variance, data leakage).",
    "concepts": [
      {
        "id": "ml-reg-logreg",
        "title": "Linear, Ridge, Lasso & Logistic Regression",
        "tags": ["Lasso/Ridge", "LogReg Convexity", "High-Yield"],
        "subtopic_link": "Linear & Ridge Regression",
        "theory": (
          "- **OLS:** $\\hat{\\beta} = (X^T X)^{-1} X^T y$ (needs full column rank $d$). Origin-only $y=wx$: $w^* = \\frac{\\sum x_i y_i}{\\sum x_i^2}$. Hat matrix $H = X(X^T X)^{-1} X^T$ (symmetric, idempotent, $\\text{trace}(H)=p$).\n"
          "- **Ridge ($L_2$) vs Lasso ($L_1$):**\n"
          "  - 1D orthonormal Ridge: $w^*_{L2} = \\frac{w_{\\text{OLS}}}{1+\\lambda}$ (smooth shrinkage, never exact 0, fixes multicollinearity since $X^T X + \\lambda I \\succ 0$ even when $d > n$).\n"
          "  - 1D orthonormal Lasso: $w^*_{L1} = \\text{sign}(w_{\\text{OLS}})\\max(|w_{\\text{OLS}}|-\\lambda, 0)$ (soft-thresholding → exact zeros via diamond corners!).\n"
          "- **Logistic Regression:** $\\hat{p} = \\sigma(w^T x + b)$; linear log-odds $\\ln\\frac{\\hat{p}}{1-\\hat{p}} = w^T x + b$. Gradient of single-sample NLL $+ \\frac{\\lambda}{2}\\|w\\|^2$: $(\\hat{p}-y)x + \\lambda w$. Hessian $X^T D X + \\lambda I$ (PSD when $\\lambda=0$, strictly PD when $\\lambda>0$!).\n"
          "- **LDA vs QDA:** Fisher LDA maximizes $\\frac{u^T S_B u}{u^T S_W u} \\implies S_W^{-1} S_B u^* = \\lambda u^*$, at most $C-1$ directions. Equal $\\Sigma_k \\implies$ linear (LDA); unequal $\\implies$ quadratic (QDA)."
        ),
        "examples": [
          "**Example 1 (1D Lasso vs Ridge):** $w_{\\text{OLS}}=3, \\lambda=1.2 \\implies w^*_{L1}=1.80$, $w^*_{L2}=3/2.2 \\approx 1.364$. At $\\lambda=4$: Lasso gives **`0`**, Ridge gives `0.6`!",
          "**Example 2 (2026 Q.55 custom hybrid):** Ridge regularizer paired with **MAE** loss — read the exact formula written in the prompt!",
          "**Example 3 (2025 Q.55 nearest centroid):** $\\|\\mu_r-x\\|^2 - \\|\\mu_g-x\\|^2$ cancels $\\|x\\|^2$, leaving a strictly **linear** classifier!"
        ],
        "angles": [
          "**Separable-data LogReg trap:** With $\\lambda=0$ on linearly separable data, $\\|(w,b)\\|\\to\\infty$ as NLL $\\to 0$ (no finite minimizer!).",
          "**Intercept penalty:** Never regularize the bias $b$ — shifts would distort predictions.",
          "**LDA dimension cap:** $C=5$ classes in $d=50$ yields at most **$4$** LDA components, NOT $50$."
        ],
        "tricks": [
          "**$L_1$ vs $L_2$ Loss:** Squared error optimal constant = **mean**; MAE optimal constant = **median**."
        ],
        "terms": [
          ["Generative (NB, LDA, GMM)", "Discriminative (LogReg, SVM)", "Generative models $P(x|y)P(y)$ (can sample $x$); discriminative models $P(y|x)$ or boundary directly"],
          ["Lasso ($L_1$)", "Ridge ($L_2$)", "$L_1$ performs sparse feature selection; $L_2$ shrinks correlated features smoothly together"],
          ["MAE / MSE", "$\\ell_1$ / $\\ell_2$ penalty", "Data loss vs weight penalty — mix-and-match is fair game (2026 Q.55!)"]
        ]
      },
      {
        "id": "ml-svm-dt-nb",
        "title": "SVM, Decision Trees, Naive Bayes, k-NN & Evaluation",
        "tags": ["SVM Margin", "Gini/IG", "CV & F1"],
        "subtopic_link": "SVM & Perceptron",
        "theory": (
          "- **Hard-Margin SVM:** Maximize total margin $\\frac{2}{\\|w\\|_2}$ (half-margin $= \\frac{1}{\\|w\\|_2}$) subject to $y_i(w^T x_i + b) \\ge 1$. Active constraints ($=1$) are **support vectors**; dropping non-SVs leaves $(w^*, b^*)$ unchanged!\n"
          "- **Soft-Margin SVM:** $\\min \\frac{1}{2}\\|w\\|^2 + C\\sum \\xi_i$, hinge loss $\\xi_i = \\max(0, 1 - y_i f(x_i))$. Regimes: $\\xi=0$ (outside margin), $0<\\xi<1$ (correct inside margin), $\\xi=1$ (on boundary), $\\xi>1$ (misclassified).\n"
          "- **Naive Bayes params ($C$ classes, $K$ binary features):** $(C-1) + CK$ independent params (linear vs exponential $C(2^K-1)+C-1$!). Use Laplace smoothing $\\frac{\\text{count}+1}{N_c + V}$.\n"
          "- **Decision Trees:** Entropy $H = -\\sum p_c \\log_2 p_c$ (max $1.0$); Gini $G = 1 - \\sum p_c^2$ (max $0.5$). C4.5 Gain Ratio $= \\text{IG}/\\text{SplitInfo}$ fixes ID3 high-cardinality bias.\n"
          "- **Bias–Variance & Metrics:** $\\mathbb{E}[\\text{MSE}] = \\text{Bias}^2 + \\text{Var} + \\sigma_\\varepsilon^2$. $F_1 = \\frac{2\\,TP}{2\\,TP+FP+FN}$ (harmonic mean!)."
        ),
        "examples": [
          "**Example 1 (2025 Q.53 SVM):** Class $+1$: `{(2,0),(0,2),(2,2)}`, Class $-1$: `{(0,0)}`. Line $x_1+x_2-1=0$ hits 3 SVs (`(0,0),(2,0),(0,2)`), $\\|w\\|=\\sqrt{2}$, margin $= 2/\\sqrt{2}=\\sqrt{2}$.",
          "**Example 2 (2026 Q.12 LOOCV):** 1000 samples, 100 held out for test → LOOCV makes **`900`** splits (never include test set!).",
          "**Example 3 (Gini vs IG):** Root `5Y/5N` split into `Low(2Y/2N), Med(3Y/0N), High(0Y/3N)` → IG $= 0.60$ bits, Gini Gain $= 0.30$."
        ],
        "angles": [
          "**Total vs half margin:** Always check whether prompt defines margin as $2/\\|w\\|$ or $1/\\|w\\|$.",
          "**Disjoint convex hulls = linearly separable** (instant 2D check for 2024 Q.53 & XOR!).",
          "**Scaling invariance:** Trees/RF need NO scaling; k-NN, k-Means, SVM, PCA **require** scaling!"
        ],
        "tricks": [
          "**LOOCV Variance Trap:** Despite low bias, LOOCV folds share $n-2$ samples (correlated models) so variance can *exceed* 5/10-fold CV!"
        ],
        "terms": [
          ["Precision $TP/(TP+FP)$", "Recall $TP/(TP+FN)$", "Precision penalizes False Positives (spam); Recall penalizes False Negatives (cancer)"],
          ["Accuracy", "Macro/Binary $F_1$", "On 99:1 skew, dummy classifier gets 99% accuracy yet **0%** Recall & $F_1$"],
          ["Polynomial kernel dim", "RBF kernel dim", "Degree-$d$ in $\\mathbb{R}^p$: $\\binom{p+d}{d}$; RBF: **infinite-dimensional**!"]
        ]
      },
      {
        "id": "ml-nn-cluster-pca",
        "title": "Neural Networks (MLP), Clustering & PCA",
        "tags": ["MLP/ReLU", "Clustering", "PCA Error"],
        "subtopic_link": "Clustering & PCA",
        "theory": (
          "- **MLP Parameter Count:** $\\sum_l (n_l n_{l+1} + n_{l+1})$ with biases (drop $+n_{l+1}$ if prompt says *no bias*!).\n"
          "- **Backprop through ReLU:** $\\text{ReLU}'(z) = \\mathbf{1}[z > 0]$ — a dead neuron ($z \\le 0$) zeros out all gradients passing through it!\n"
          "- **Clustering:** Euclidean $k$-means alternates nearest-centroid & mean update (monotonically lowers SSE to **local** min; Voronoi cells are **convex**!). $k$-medoids picks actual data points (robust to outliers, arbitrary distances). Hierarchical linkage: **Single** (`min`, chains), **Complete** (`max`, compact, outlier-sensitive), **Average** (`mean`).\n"
          "- **PCA:** Center data first! Eigenvectors of $\\Sigma = \\frac{1}{n}\\tilde{X}^T\\tilde{X}$ are pairwise **orthogonal** ($90^\\circ$). Explained variance ratio $= \\frac{\\sum_{i\\le k}\\lambda_i}{\\sum \\lambda_i}$. **Total SSE reconstruction error** $= \\sum_{i>k} \\mu_i(\\tilde{X}^T\\tilde{X}) = n\\sum_{i>k}\\lambda_i(\\Sigma)$."
        ),
        "examples": [
          "**Example 1 (2024 Q.43 Positive ReLU Collapse):** When all inputs & weights $> 0$, drop every ReLU and multiply weight matrices $W_3 W_2 W_1$ directly!",
          "**Example 2 (2026 Q.11 & 2025 Q.60 PCA):** Angle between any two distinct PCs = **$90^\\circ$**; variance along PC1 = **$\\lambda_1$**.",
          "**Example 3 (2024 Q.19 Voronoi Convexity):** If `[1,1]` and `[-1,1]` belong to Cluster 3 in Euclidean $k$-means, midpoint `[0,1]` MUST also belong to Cluster 3!"
        ],
        "angles": [
          "**Zero-init symmetry trap:** Setting all hidden weights to `0` keeps every neuron identical forever!",
          "**Linear-activation collapse:** Deep network without nonlinearities = single affine layer.",
          "**PCA centering vs scaling:** Centering is mandatory; scaling changes the resulting PCs!"
        ],
        "tricks": [
          "**Softmax Shift Invariance:** $\\text{softmax}(z - \\max z) = \\text{softmax}(z)$ — prevents overflow and solves `[2,2,2]` instantaneously (`1/3`)."
        ],
        "terms": [
          ["$k$-Means", "$k$-Medoids (PAM)", "Mean (Euclidean, outlier-sensitive) vs actual observed point (any metric, outlier-robust)"],
          ["Agglomerative (bottom-up)", "Divisive (top-down)", "Merge $n\\to 1$ vs Split $1\\to n$"],
          ["PCA", "LDA", "Unsupervised (max variance, up to $d$ axes) vs Supervised (max class separation, up to $C-1$ axes)"]
        ]
      }
    ]
  },
  {
    "section": "Artificial Intelligence",
    "code": "AI",
    "weightage": "9.4% (10M → 6M → 8M — high ROI!)",
    "file": "07_artificial_intelligence.md",
    "overview": "Compact syllabus with very predictable question archetypes: Search optimality & heuristic dominance, Minimax/Alpha-Beta exact bounds & cuts, Propositional/FOL logic traps, and Bayesian Network d-separation, Markov Blanket, Variable Elimination & Sampling.",
    "concepts": [
      {
        "id": "ai-search-ab",
        "title": "Uninformed/Informed Search, A* & Alpha-Beta Pruning",
        "tags": ["A* Consistency", "Alpha-Beta", "High ROI"],
        "subtopic_link": "Search (Uninformed & Informed)",
        "theory": (
          "- **Uninformed Complexity** (branching $b$, shallowest goal $d$, max depth $m$):\n"
          "  - BFS: time/space $O(b^d)$, optimal only for unit costs.\n"
          "  - UCS: optimal for non-negative costs (≥ ε > 0).\n"
          "  - DFS: space $O(bm)$, NOT complete in infinite trees, NOT optimal.\n"
          "  - IDDFS: time $O(b^d)$, **space $O(bd)$**, optimal (unit costs) & complete!\n"
          "- **A* Search ($f(n)=g(n)+h(n)$):**\n"
          "  - **Admissible:** $0 \\le h(n) \\le h^*(n)$ (optimal for **tree** search). Always admissible combos of $h_1, h_2$: $\\max(h_1, h_2)$ and $|h_1-h_2|$ (NOT $h_1+h_2$ or $h_1 h_2$!).\n"
          "  - **Consistent (monotonic):** $h(u) \\le c(u,v) + h(v)$ for every edge (implies admissible if $h(G)=0$, AND optimal for **graph** search with closed list!).\n"
          "- **Alpha-Beta Pruning:** $\\alpha$ = highest floor for MAX, $\\beta$ = lowest ceiling for MIN. **Prune when $\\alpha \\ge \\beta$** (pass updated $(\\alpha, \\beta)$ down!). Perfect ordering drops $O(b^d) \\to O(b^{d/2})$ (effective branching $\\sqrt{b}$)."
        ),
        "examples": [
          "**Example 1 (Admissible ≠ Consistent):** `S→A(1), S→B(1), A→C(1), B→C(3), C→G(3)`, `h(A)=4`, others `0`. Admissible (`h(A)=4=h*(A)`), breaks consistency at `(A,C)` (`4 > 1+0`), causing closed-set A* to return suboptimal cost `7` instead of `5`!",
          "**Example 2 (2025 Q.43 Symbolic Cut):** Tree-1 prunes when $x \\le 2$; Tree-2 prunes when $\\min(5,y) \\ge 2 \\iff y \\ge 2$.",
          "**Example 3 (3-Ply Both Cuts):** Remember `M3` passes its updated $\\beta=8$ DOWN into `X6` so seeing `9` triggers a $\\beta$-cut!"
        ],
        "angles": [
          "**'Tree' vs 'Graph' A* search:** Same admissible heuristic succeeds on tree search yet fails on closed-set graph search if inconsistent!",
          "**Expansion order trace (2025 Q.44):** Maintain explicit `(node, g, f)` priority queue table.",
          "**Inclusive tie cutoff:** `alpha >= beta` safely prunes ties without changing root value."
        ],
        "tricks": [
          "**Heuristic Combination Check:** Test $h_1 = h_2 = h^*$ instantly — eliminates $h_1+h_2$ ($2h^*$), $h_1 h_2$ ($(h^*)^2$), and $h_1/h_2$ in 1 second!"
        ],
        "terms": [
          ["Admissible ($h \\le h^*$)", "Consistent ($h(u)\\le c + h(v)$)", "Consistency $\\implies$ Admissibility; reverse FALSE!"],
          ["$\\alpha$-cut (inside MIN)", "$\\beta$-cut (inside MAX)", "MAX updates $\\alpha$ (cuts remaining children of MAX if $\\alpha\\ge\\beta$); MIN updates $\\beta$"],
          ["A* ($g+h$)", "Greedy Best-First ($h$) / UCS ($g$)", "Zero $h$ reduces A* to UCS; zero $g$ reduces A* to Greedy"]
        ]
      },
      {
        "id": "ai-logic-bn",
        "title": "Propositional/FOL Logic, Bayesian Networks & Inference",
        "tags": ["FOL Traps", "d-Separation", "VE & Sampling"],
        "subtopic_link": "Bayesian Networks & Inference",
        "theory": (
          "- **Logic Pillars:** $p\\to q \\equiv \\neg p\\lor q \\equiv \\neg q\\to\\neg p$. **Entailment $X\\models Y$** $\\iff X\\Rightarrow Y$ valid $\\iff X\\land\\neg Y$ unsatisfiable.\n"
          "- **FOL Rules:** Universal **`∀` pairs with `⇒`**; Existential **`∃` pairs with `∧`**. $\\exists x\\forall y\\,P(x,y) \\implies \\forall y\\exists x\\,P(x,y)$ (converse FALSE!). $\\exists$ distributes over `∨` (NOT `∧`); $\\forall$ distributes over `∧` (NOT `∨`).\n"
          "- **Resolution & Skolemization:** Resolution is sound & refutation-complete; resolve **one** complementary pair per step. Skolemization preserves **equisatisfiability** (not equivalence!).\n"
          "- **Bayesian Networks:** Joint $= \\prod_i P(X_i \\mid \\text{Pa}(X_i))$. **Markov Blanket:** $\\text{MB}(X) = \\text{Parents}(X) \\cup \\text{Children}(X) \\cup \\text{Co-parents of Children}(X)$.\n"
          "- **d-Separation Rules:**\n"
          "  - Chain (`A→B→C`) & Fork (`A←B→C`): **open** if `B` unobserved; **blocked** if `B` observed.\n"
          "  - Collider (`A→B←C`): **blocked** if `B` & all its descendants unobserved; **OPEN** if `B` or any descendant observed (**explaining away**!).\n"
          "- **Inference:** **Exact** = Enumeration, Variable Elimination (exp. in treewidth, poly on polytrees). **Approximate** = Prior, Rejection, Likelihood Weighting, Gibbs/MCMC (resamples $X_i \\sim P(X_i \\mid \\text{MB}(X_i))$)."
        ),
        "examples": [
          "**Example 1 (2026 Q.14):** 'Each king is a person' = $\\forall x(\\text{King}(x) \\Rightarrow \\text{Person}(x))$, **NOT** $\\forall x(\\text{King}(x)\\land\\text{Person}(x))$!",
          "**Example 2 (Descendant Collider):** `A→C←B`, `C→D`. Unconditionally `A ⊥ B`; given `{D}`, observing descendant `D` activates collider `C`, breaking independence!",
          "**Example 3 (2024 Q.24):** `P(U)P(V)P(W|U,V)P(X|W)P(Y|W)` → `U` and `V` are **NOT** conditionally independent given `W`."
        ],
        "angles": [
          "**2-element domain smasher:** Test every FOL validity MSQ on domain `{a, b}` with `P(a)=T, P(b)=F`!",
          "**'Except' sentences (2024 Q.54):** 'All balls are round except rugby balls' encodes **BOTH** `¬R ⇒ O` AND `R ⇒ ¬O`.",
          "**Exact vs Approximate MSQ (2025 Q.26):** Never confuse Variable Elimination (exact) with Gibbs/Rejection (approximate)."
        ],
        "tricks": [
          "**Moral-Graph Backup Trick:** Unsure about a tricky d-sep path? Keep ancestors of `{X, Y, Z}` → marry co-parents → drop arrows → delete `Z` → disconnected $\\iff$ d-separated!"
        ],
        "terms": [
          ["Valid / Satisfiable", "Unsatisfiable", "Valid = true in ALL models; Satisfiable = ≥1 model; Unsatisfiable = 0 models"],
          ["Implication $X\\to Y$", "Entailment $X\\models Y$", "Implication is a syntax formula; entailment says $X\\to Y$ is valid in ALL models"],
          ["Rejection Sampling", "Likelihood Weighting / Gibbs", "Rejection wastes rare-evidence samples; LW fixes evidence & weights; Gibbs resamples from MB"]
        ]
      }
    ]
  },
  {
    "section": "General Aptitude",
    "code": "GA",
    "weightage": "Fixed 15M (5×1M + 5×2M, all MCQ)",
    "file": "08_general_aptitude.md",
    "overview": "Guaranteed 15% of your total GATE score! High speed + zero silly mistakes here routinely adds +4 to +6 net marks over peers who ignore GA until the last week.",
    "concepts": [
      {
        "id": "ga-master",
        "title": "Verbal, Quantitative, Analytical & Spatial Mastery Playbook",
        "tags": ["15M Fixed", "Speed Tricks", "All 4 Sub-sections"],
        "subtopic_link": "Quantitative Aptitude",
        "theory": (
          "- **Verbal:** Subject-verb proximity (`Neither A nor B`), sound-based articles (`an M.Tech`, `a university`), correlatives (`Hardly...when`, `No sooner...than`), `prefer X to Y`, third conditional counterfactuals (`If had..., would have...` $\\implies$ did NOT happen!).\n"
          "- **Quantitative:** Successive $+r\\%/-r\\% \\implies -r^2/100\\%$; symmetric logs $n^{\\log m} = m^{\\log n}$; trailing zeros in $n! = \\sum \\lfloor n/5^k \\rfloor$; units digit cycle mod $4$; interior angle sum $= (n-2)\\cdot 180^\\circ$; inscribed angle $= \\frac{1}{2}$ central angle.\n"
          "- **Analytical:** `Only A are B` $\\implies B\\Rightarrow A$; clock angle $= |30H - 5.5M|$; rank from opposite end $= N - r + 1$; handshakes $= \\binom{n}{2}$; Pigeonhole worst-case $+1$.\n"
          "- **Spatial:** Painted $n\\times n\\times n$ cube: 3-face = `8`, 2-face = `12(n-2)`, 1-face = `6(n-2)²`, 0-face = `(n-2)³`. Euler polyhedron: $V - E + F = 2$. Paper fold cuts double per fold away from creases. Two perpendicular mirror reflections = $180^\\circ$ rotation."
        ),
        "examples": [
          "**Example 1 (2025 Q.9 Exponent Bypass):** $3^{x^2}=27\\cdot 9^x \\implies x^2-2x=3 \\implies 2^{x^2}/(2^x)^2 = 2^3$ directly without solving quadratic!",
          "**Example 2 (2026 Q.7 Unique Mode):** `[a,b,18,20,20]` sum 60 ⇒ `a+b=2`; `(1,1)` makes bimodal, so only `(0,2)` works → **`1`**!",
          "**Example 3 (2024 Q.10 Dual Cones):** Cross-section through both vertices has 4 equal sides = slant height $\\ell$ → **rhombus**!"
        ],
        "angles": [
          "**Valid-votes denominator trap (2024 Q.5):** Always subtract invalid votes before applying percentages!",
          "**Extreme-word inference trap (2024 Q.6):** Reject passage inferences using `all / never / essential / only` unless explicitly proved.",
          "**Unique-solution digit puzzles (2026 Q.9):** Bound the range first (sum `< 1000 ⇒ PQ ≤ 22`) and check last digits mod 10!"
        ],
        "tricks": [
          "**18-Minute GA Budget:** Finish Q.1–Q.10 in ≤18 minutes first or right after a quick win to bank 12–15 safe marks before heavy NATs!"
        ],
        "terms": [
          ["`Affect` (verb)", "`Effect` (noun)", "Influence vs Result"],
          ["`Principal` (chief/sum)", "`Principle` (rule)", "Main investigator vs Ethical rule"],
          ["Converse ($q\\to p$)", "Contrapositive ($\\neg q\\to\\neg p$)", "Only contrapositive preserves truth!"]
        ]
      }
    ]
  }
]

def to_markdown(sec_obj):
    lines = [
        f"# {sec_obj['code']} — {sec_obj['section']}",
        f"> **Historical GATE DA Weightage (2024–2026):** {sec_obj['weightage']}",
        f"\n{sec_obj['overview']}\n",
        "---\n"
    ]
    for i, c in enumerate(sec_obj["concepts"], 1):
        lines.append(f"## {i}. {c['title']}")
        lines.append(f"**Tags:** `{'` · `'.join(c['tags'])}`  |  **Linked Practice Subtopic:** `{c['subtopic_link']}`\n")
        lines.append("### Core Theory & Formulas")
        lines.append(c["theory"] + "\n")
        lines.append("### Worked Examples")
        for ex in c["examples"]:
            lines.append(f"- {ex}")
        lines.append("\n### All Exam Angles (How IITs Twist This)")
        for ag in c["angles"]:
            lines.append(f"- {ag}")
        lines.append("\n### Hidden Techniques & Speed Shortcuts")
        for tr in c["tricks"]:
            lines.append(f"- {tr}")
        lines.append("\n### Look-Alike Terms Decoder")
        lines.append("| Term A | Term B | Exact Difference / Trap |")
        lines.append("| :--- | :--- | :--- |")
        for row in c["terms"]:
            lines.append(f"| {row[0]} | {row[1]} | {row[2]} |")
        lines.append("\n---\n")
    return "\n".join(lines)

def main():
    all_notes = NOTES_PART1 + NOTES_PART2
    notes_dir = pathlib.Path(r"c:\New folder\gate-da-2027-hub\notes")
    data_dir = pathlib.Path(r"c:\New folder\gate-da-2027-hub\data")
    notes_dir.mkdir(parents=True, exist_ok=True)
    tot_concepts = 0
    for sec in all_notes:
        md = to_markdown(sec)
        (notes_dir / sec["file"]).write_text(md, encoding="utf-8")
        tot_concepts += len(sec["concepts"])
        print(f"  Wrote notes/{sec['file']} ({len(sec['concepts'])} concepts, {len(md)} chars)")
    # Save JSON + offline JS bundle
    (data_dir / "notes_all.json").write_text(json.dumps(all_notes, ensure_ascii=False, indent=2), encoding="utf-8")
    js = "window.GATE_NOTES = " + json.dumps(all_notes, ensure_ascii=False) + ";\n"
    (data_dir / "notes_all.js").write_text(js, encoding="utf-8")
    print(f"TOTAL: {len(all_notes)} sections, {tot_concepts} deep concept playbooks | notes_all.js ({len(js)/1024:.1f} KB)")

if __name__ == "__main__":
    main()
