/* ==========================================================================
   GATE DA 2027 Studio v11 — Comparators, Step-by-Step Proofs, Micro Checks,
   ROI Badges & Pre-Filled Mini-Solver Links
   ========================================================================== */
window.GATE_V11_DATA = {
  // 10 Side-by-Side "Confusable Concepts" Showdowns
  comparators: [
    {
      id: "cmp-eigen-svd", sec: "LA", title: "Eigenvalues vs SVD",
      left: "Eigenvalues (A = QΛQ⁻¹)", right: "SVD (A = UΣVᵀ)",
      topics: ["la-eigen", "la-svd"],
      rows: [
        ["Applies to", "Square `n×n` matrices only", "ANY `m×n` matrix (rectangular OK!)"],
        ["Basis orthogonality", "Orthogonal only if `A` is symmetric/normal", "`U` and `V` are ALWAYS orthonormal"],
        ["Values", "Can be negative or complex", "Singular values `σᵢ ≥ 0` always real"],
        ["Relation", "Roots of `det(A − λI) = 0`", "`σᵢ = √(λᵢ(AᵀA))`"],
        ["Best GATE use", "`det(p(A))`, `tr(Aᵏ)`, diagonalization", "Low-rank approx, `κ₂ = σ₁/σ_min`, PCA"],
      ],
      trap: "For a non-symmetric matrix, singular values are NOT `|λᵢ|` — always compute `√λ(AᵀA)`!"
    },
    {
      id: "cmp-ridge-lasso", sec: "ML", title: "Ridge (L₂) vs Lasso (L₁)",
      left: "Ridge Regression (L₂)", right: "Lasso Regression (L₁)",
      topics: ["ml-ridge-lasso", "ml-multi-lr"],
      rows: [
        ["Penalty", "`+λ ||w||₂²` (smooth sphere)", "`+λ ||w||₁` (diamond with corners)"],
        ["Exact zeros?", "No — shrinks smoothly toward 0", "YES — performs feature selection"],
        ["Closed form?", "YES: `(XᵀX + λI)⁻¹Xᵀy`", "No general closed form (1D soft-thresh)"],
        ["1D orthonormal sol", "`w_OLS / (1 + λ)`", "`sign(w)·max(|w| − λ, 0)`"],
        ["Collinear features", "Splits weight evenly across correlated cols", "Picks one, zeroes others arbitrarily"],
      ],
      trap: "Never penalize the intercept `w₀`! And Ridge fixes singular `XᵀX` (`λ > 0` makes it strictly PD)."
    },
    {
      id: "cmp-bcnf-3nf", sec: "DBMS", title: "BCNF vs 3NF",
      left: "BCNF", right: "3NF",
      topics: ["dbms-normal", "dbms-relmodel"],
      rows: [
        ["Condition for `X → A`", "`X` is a superkey (always!)", "`X` is a superkey **OR** `A` is prime"],
        ["Redundancy", "Zero FD-driven redundancy", "Allows tiny redundancy for prime RHS"],
        ["Lossless join?", "ALWAYS achievable", "ALWAYS achievable"],
        ["Dependency preserving?", "NOT always guaranteed!", "ALWAYS guaranteed!"],
        ["2-attribute table?", "ALWAYS in BCNF", "ALWAYS in 3NF"],
      ],
      trap: "Every BCNF table is 3NF, NOT vice versa! Classic split: `R(City, Street, Zip)` with `City,Street→Zip` and `Zip→City`."
    },
    {
      id: "cmp-me-indep", sec: "PS", title: "Mutually Exclusive vs Independent",
      left: "Mutually Exclusive (Disjoint)", right: "Independent Events",
      topics: ["ps-indep-me", "ps-axioms"],
      rows: [
        ["Equation", "`P(A ∩ B) = 0`", "`P(A ∩ B) = P(A)·P(B)`"],
        ["Conditional `P(A|B)`", "`0` (learning `B` rules OUT `A`!)", "`P(A)` (learning `B` changes nothing)"],
        ["Union `P(A ∪ B)`", "`P(A) + P(B)`", "`P(A) + P(B) − P(A)P(B)`"],
        ["Can both hold?", "ONLY if `P(A)=0` or `P(B)=0`", "Never for two positive-prob events!"],
        ["Intuition", "Same die roll: `{1}` and `{6}`", "Two separate coin flips: `H₁` and `T₂`"],
      ],
      trap: "Positive-prob disjoint events are maximally **dependent** — knowing `B` occurred guarantees `A` did NOT!"
    },
    {
      id: "cmp-sssp", sec: "PDSA", title: "BFS vs Dijkstra vs Bellman-Ford vs A*",
      left: "BFS / Dijkstra", right: "Bellman-Ford / A*",
      topics: ["pdsa-shortest-path", "ai-informed"],
      rows: [
        ["Edge weights", "BFS: unit · Dijkstra: `w ≥ 0`", "BF: ANY `w` (detects neg cycle) · A*: `w ≥ 0`"],
        ["Time complexity", "BFS `O(V+E)` · Dijkstra `O((V+E)log V)`", "BF `O(VE)` · A*: heuristic-guided"],
        ["Negative cycle?", "Loops/wrong answers silently", "BF detects on `V`-th relaxation pass!"],
        ["Zero-weight edge?", "Dijkstra handles `w = 0` safely", "Both handle `w = 0` safely"],
        ["Optimality condition", "First pop is final (for `w ≥ 0`)", "A* needs admissible (tree) / consistent (graph)"],
      ],
      trap: "Dijkstra fails on `< 0` edges (NOT `= 0`!). A* graph search needs **consistency** `h(u) ≤ c(u,v)+h(v)` to avoid re-expansion."
    },
    {
      id: "cmp-clf-metrics", sec: "ML", title: "Precision vs Recall vs Specificity",
      left: "Precision & F₁", right: "Recall & Specificity",
      topics: ["ml-reg-clf", "ml-logreg"],
      rows: [
        ["Formula", "`Prec = TP / (TP + FP)`", "`Rec = TP / (TP + FN)` · `Spec = TN / (TN + FP)`"],
        ["Denominator", "Predicted Positives (column sum)", "Actual Positives / Actual Negatives (row sums)"],
        ["Use when costly:", "False Alarms (spam filter, fraud block)", "Missed Cases (cancer screen, defect check)"],
        ["F₁ shortcut", "`2·TP / (2·TP + FP + FN)`", "Harmonic mean punishes extreme imbalance"],
        ["ROC Axes", "`FPR = 1 − Spec` (x-axis)", "`TPR = Recall` (y-axis)"],
      ],
      trap: "Check confusion-matrix orientation carefully — always verify whether rows are **Actual** or **Predicted**!"
    },
    {
      id: "cmp-sql-null", sec: "DBMS", title: "SQL NULL Traps: COUNT & NOT IN",
      left: "`COUNT(*)` / `NOT EXISTS`", right: "`COUNT(col)` / `NOT IN`",
      topics: ["dbms-sql", "dbms-ra"],
      rows: [
        ["NULL handling", "`COUNT(*)` counts ALL rows incl. NULL", "`COUNT(col)` SKIPS NULL rows"],
        ["Subquery with NULL", "`NOT EXISTS` stays safe (returns rows!)", "`NOT IN` returns **0 rows** if ANY NULL exists!"],
        ["`GROUP BY col`", "Merges ALL NULLs into **1 single group**", "—"],
        ["`WHERE col = NULL`", "Always `UNKNOWN` (0 rows!)", "Must write `WHERE col IS NULL`"],
        ["`AVG(col)`", "Divides by non-NULL count, NOT `COUNT(*)`", "`SUM(col)/COUNT(col)` ignores NULLs"],
      ],
      trap: "A single `NULL` anywhere inside `NOT IN (1, 2, NULL)` turns every row comparison into `UNKNOWN` → empty result!"
    },
    {
      id: "cmp-bv-mse", sec: "ML", title: "Bias² vs Variance vs Noise",
      left: "High Bias (Underfitting)", right: "High Variance (Overfitting)",
      topics: ["ml-bv", "ml-trees"],
      rows: [
        ["Symptom", "High train error AND high val error", "Low train error, HIGH val error (big gap)"],
        ["Cause", "Model too simple (e.g. linear on curve)", "Model too flexible (deep tree, tiny `k`)"],
        ["Fix", "More features, higher degree, lower `λ`", "More data, higher `λ`, pruning, bagging"],
        ["MSE identity", "`E[(y−ŷ)²] = Bias² + Var + σ²`", "Square **Bias**, NEVER square Variance!"],
        ["Effect of `λ ↑`", "Bias increases ↑", "Variance decreases ↓"],
      ],
      trap: "More training data slashes Variance, NOT irreducible noise `σ²` (and barely moves structural Bias)!"
    },
    {
      id: "cmp-mle-map", sec: "PS", title: "MLE vs MAP vs Full Bayes",
      left: "MLE (Frequentist)", right: "MAP / Full Bayes",
      topics: ["ps-bayes", "ml-nb"],
      rows: [
        ["Objective", "`argmax P(D | θ)`", "MAP: `argmax P(D | θ)·P(θ)`"],
        ["Prior?", "No prior (uniform implicitly)", "Includes prior `P(θ)` → acts as regularizer!"],
        ["Gaussian prior", "Unregularized OLS", "`L₂` Gaussian prior ⇒ **Ridge**!"],
        ["Laplace prior", "Unregularized OLS", "`L₁` Laplace prior ⇒ **Lasso**!"],
        ["As `n → ∞`", "Converges to true `θ`", "MAP converges to MLE (data swamps prior)"],
      ],
      trap: "MAP is still a **point estimate**; only full Bayesian inference integrates over the posterior predictive `P(θ|D)`."
    },
    {
      id: "cmp-search", sec: "AI", title: "BFS vs DFS vs IDS",
      left: "BFS / UCS", right: "DFS / IDS",
      topics: ["ai-uninformed", "pdsa-traversals"],
      rows: [
        ["Data structure", "FIFO Queue (BFS) / Min-Heap (UCS)", "LIFO Stack / Recursion"],
        ["Space complexity", "`O(bᵈ)` — exponential memory killer!", "DFS `O(bm)` · IDS `O(bd)` — linear!"],
        ["Complete?", "BFS: finite `b` · UCS: `ε > 0` costs", "DFS: NO in ∞ depth · IDS: YES!"],
        ["Optimal?", "BFS: unit costs · UCS: `c ≥ 0`", "DFS: NO · IDS: unit costs YES!"],
        ["Repeated work?", "Stores frontier + explored", "IDS re-expands top levels (~`b/(b−1)` overhead)"],
      ],
      trap: "For large branching factor `b`, IDS wastes very little work because the bottom level dominates total nodes!"
    },
  ],

  // 8 Step-by-Step Foldable Derivations (inside Notes & Atlas)
  derivations: {
    "ps-bayes": {
      title: "Derivation: Bayes Odds Form (`PostOdds = PriorOdds × LR`)",
      steps: [
        ["Step 1 · Write both posteriors", "`P(D|+) = P(+|D)P(D) / P(+)` and `P(Dᶜ|+) = P(+|Dᶜ)P(Dᶜ) / P(+)`."],
        ["Step 2 · Divide to cancel `P(+)`", "`P(D|+) / P(Dᶜ|+) = [P(D) / P(Dᶜ)] × [P(+|D) / P(+|Dᶜ)]`."],
        ["Step 3 · Read the two factors", "Left ratio = **Prior Odds**; Right ratio = **Likelihood Ratio `LR+ = Sens / FPR`**."],
      ],
      takeaway: "For `k` independent positive tests, just multiply `PriorOdds × (LR+)ᵏ` — skips computing `P(+)` altogether!"
    },
    "ps-cond-exp-var": {
      title: "Derivation: Law of Total Variance (EVE's Law)",
      steps: [
        ["Step 1 · Expand `Var(Y)`", "`Var(Y) = E[Y²] − (E[Y])²`."],
        ["Step 2 · Tower inside `E[Y²]`", "`E[Y²] = E[E[Y²|X]] = E[Var(Y|X) + (E[Y|X])²]`."],
        ["Step 3 · Subtract `(E[E[Y|X]])²`", "`Var(Y) = E[Var(Y|X)] + {E[(E[Y|X])²] − (E[E[Y|X]])²} = E[Var(Y|X)] + Var(E[Y|X])`."],
      ],
      takeaway: "Expectation of Conditional Variance + Variance of Conditional Expectation. Both terms are `≥ 0`!"
    },
    "la-svd": {
      title: "Derivation: Eckart–Young Rank-k Approximation Error",
      steps: [
        ["Step 1 · Write SVD sum", "`A = Σ_{i=1}^r σᵢ uᵢ vᵢᵀ` with orthonormal outer products."],
        ["Step 2 · Drop tail singular values", "`A − A_k = Σ_{i=k+1}^r σᵢ uᵢ vᵢᵀ`."],
        ["Step 3 · Use orthogonal invariance", "`||A − A_k||_F² = Σ_{i=k+1}^r σᵢ²` and `||A − A_k||₂ = σ_{k+1}`."],
      ],
      takeaway: "Dropped singular values directly measure energy lost in Frobenius (RMS) and spectral (worst-direction) norms!"
    },
    "co-opt-1d": {
      title: "Derivation: Gradient Descent Stability (`0 < η < 2/L`)",
      steps: [
        ["Step 1 · 1D quadratic model", "`f(w) = (L/2)w²` ⇒ gradient `f'(w) = Lw`."],
        ["Step 2 · Apply GD update", "`w_{t+1} = w_t − η(Lw_t) = (1 − ηL) w_t`."],
        ["Step 3 · Require contraction", "`|1 − ηL| < 1 ⇔ −1 < 1 − ηL < 1 ⇔ 0 < η < 2/L`."],
      ],
      takeaway: "Best step is `η = 1/L` (converges in 1 step!). Between `1/L` and `2/L`, iterates oscillate while shrinking."
    },
    "ml-multi-lr": {
      title: "Derivation: OLS Normal Equations `(XᵀX)w = Xᵀy`",
      steps: [
        ["Step 1 · Squared loss", "`J(w) = (Xw − y)ᵀ(Xw − y) = wᵀXᵀXw − 2wᵀXᵀy + yᵀy`."],
        ["Step 2 · Set gradient to 0", "`∇J(w) = 2XᵀXw − 2Xᵀy = 0`."],
        ["Step 3 · Solve for `w*`", "If `X` has full column rank, `XᵀX` is PD ⇒ `w* = (XᵀX)⁻¹Xᵀy`."],
      ],
      takeaway: "Residuals `r = y − Xw*` satisfy `Xᵀr = 0`: the error vector is orthogonal to the column space `Col(X)`!"
    },
    "ml-ridge-lasso": {
      title: "Derivation: 1D Orthonormal Lasso Soft-Thresholding",
      steps: [
        ["Step 1 · Objective (`xᵀx=1`)", "`L(w) = ½(w − w_OLS)² + λ|w|`."],
        ["Step 2 · Subgradient at 0", "`0 ∈ (w − w_OLS) + λ·∂|w|`. At `w=0`, `∂|0| = [−1, 1]`."],
        ["Step 3 · Solve 3 regions", "If `|w_OLS| ≤ λ`, `w*=0`! Otherwise shrink toward 0 by exactly `λ`."],
      ],
      takeaway: "That sharp kink `[−1, 1]` at `0` is why Lasso produces exact sparsity while Ridge only shrinks asymptotically!"
    },
    "ml-logreg": {
      title: "Derivation: Sigmoid + Binary Cross-Entropy Gradient",
      steps: [
        ["Step 1 · Chain rule", "`∂L/∂z = (∂L/∂p̂)·(∂p̂/∂z)` where `p̂ = σ(z)`."],
        ["Step 2 · Plug derivatives", "`∂L/∂p̂ = (p̂ − y) / [p̂(1−p̂)]` and `∂p̂/∂z = p̂(1−p̂)`."],
        ["Step 3 · Magical cancellation", "`p̂(1−p̂)` cancels cleanly ⇒ `∇_w L = (p̂ − y)·x`!"],
      ],
      takeaway: "Same clean `(prediction − truth)·x` gradient shape as Linear Regression, even though `σ(z)` is nonlinear!"
    },
    "ml-svm": {
      title: "Derivation: Hard-Margin SVM Width (`2 / ||w||`)",
      steps: [
        ["Step 1 · Canonical hyperplanes", "Margin boundaries: `wᵀx⁺ + b = +1` and `wᵀx⁻ + b = −1`."],
        ["Step 2 · Subtract equations", "`wᵀ(x⁺ − x⁻) = 2`."],
        ["Step 3 · Project onto unit normal", "Unit normal `n̂ = w / ||w||` ⇒ width `n̂ᵀ(x⁺ − x⁻) = 2 / ||w||`."],
      ],
      takeaway: "Maximizing `2/||w||` is identical to minimizing convex quadratic `½||w||²` subject to `yᵢ(wᵀxᵢ+b) ≥ 1`."
    },
    "ps-normal": {
      title: "Derivation: Standardizing Normal `Z = (X − μ) / σ`",
      steps: [
        ["Step 1 · Shift & scale", "Write `X = μ + σZ` where `Z ~ N(0, 1)`."],
        ["Step 2 · Probability event", "`P(X ≤ x) = P(μ + σZ ≤ x) = P(Z ≤ (x − μ)/σ) = Φ((x − μ)/σ)`."],
        ["Step 3 · Symmetry rule", "`Φ(−z) = 1 − Φ(z)` so `P(|Z| ≤ z) = 2Φ(z) − 1`."],
      ],
      takeaway: "Remember `Var(X ± Y) = σ_X² + σ_Y²` for independent RVs — variances always ADD!"
    },
    "ps-clt": {
      title: "Derivation: Standard Error `SE(X̄) = σ / √n`",
      steps: [
        ["Step 1 · Variance of sample sum", "For i.i.d. `Xᵢ`, `Var(Σ Xᵢ) = Σ Var(Xᵢ) = nσ²`."],
        ["Step 2 · Pull out `1/n`", "`Var(X̄) = Var((1/n)Σ Xᵢ) = (1/n²)(nσ²) = σ² / n`."],
        ["Step 3 · Take square root", "`SE(X̄) = √(σ²/n) = σ / √n`."],
      ],
      takeaway: "To halve SE or CI width, you must quadruple `n` (`4×` sample size rule)!"
    },
    "ps-ci": {
      title: "Derivation: Two-Sided Confidence Interval Width",
      steps: [
        ["Step 1 · Pivot inequality", "`P(−z_{α/2} ≤ (X̄ − μ)/(σ/√n) ≤ z_{α/2}) = 1 − α`."],
        ["Step 2 · Isolate `μ`", "`X̄ − z_{α/2}·SE ≤ μ ≤ X̄ + z_{α/2}·SE`."],
        ["Step 3 · Compute span", "`Width = High − Low = 2·z_{α/2}·σ / √n = 2·ME`."],
      ],
      takeaway: "Always check whether the exam asks for **Margin of Error** (`ME`) or **Total Width** (`2·ME`)."
    },
    "la-eigen": {
      title: "Derivation: Spectral Polynomial Mapping `p(A)v = p(λ)v`",
      steps: [
        ["Step 1 · Base eigen equation", "`Av = λv`."],
        ["Step 2 · Repeated multiply", "`A²v = A(λv) = λ²v`, by induction `Aᵏv = λᵏv`."],
        ["Step 3 · Linear combine", "For any polynomial `p`, `p(A)v = p(λ)v` ⇒ `det(p(A)) = Π p(λᵢ)`."],
      ],
      takeaway: "Never multiply out `A² + 2A` — just plug eigenvalues directly into `p(λ)`!"
    },
    "la-projection": {
      title: "Derivation: Orthogonal Projection Matrix `P = A(AᵀA)⁻¹Aᵀ`",
      steps: [
        ["Step 1 · Orthogonality condition", "Residual `b − Ax̂` is orthogonal to `Col(A)` ⇒ `Aᵀ(b − Ax̂) = 0`."],
        ["Step 2 · Solve normal eq", "`x̂ = (AᵀA)⁻¹Aᵀb` ⇒ `p = Ax̂ = A(AᵀA)⁻¹Aᵀ b = Pb`."],
        ["Step 3 · Key identities", "`Pᵀ = P` (symmetric) and `P² = P` (idempotent) ⇒ `tr(P) = rank(P) = dim(Col A)`."],
      ],
      takeaway: "Projection eigenvalues are strictly `1`s (on subspace) and `0`s (on orthogonal complement)!"
    },
    "la-quad-forms": {
      title: "Derivation: 2×2 Sylvester Positive-Definite Criterion",
      steps: [
        ["Step 1 · Symmetrize form", "`ax² + 2bxy + cy² = [x y] [[a, b], [b, c]] [x y]ᵀ`."],
        ["Step 2 · Complete the square", "`a(x + (b/a)y)² + (c − b²/a)y²`."],
        ["Step 3 · Force strictly positive", "Need `a > 0` AND `c − b²/a > 0 ⇔ ac − b² = det(A) > 0`."],
      ],
      takeaway: "Always HALVE the `xy` coefficient before putting it into the symmetric matrix!"
    },
    "co-single-var": {
      title: "Derivation: Sigmoid Derivative `σ'(z) = σ(z)(1 − σ(z))`",
      steps: [
        ["Step 1 · Write as power", "`σ(z) = (1 + e^{−z})⁻¹`."],
        ["Step 2 · Chain rule", "`σ'(z) = −(1 + e^{−z})⁻²·(−e^{−z}) = e^{−z}/(1+e^{−z})²`."],
        ["Step 3 · Factor into `σ`", "`[1/(1+e^{−z})]·[e^{−z}/(1+e^{−z})] = σ(z)·(1 − σ(z))`."],
      ],
      takeaway: "Peaks at `0.25` when `z = 0` — stacking many sigmoids shrinks gradients (`0.25^L` vanishing!)."
    },
    "co-taylor": {
      title: "Derivation: Maclaurin Coefficient `aₙ = f⁽ⁿ⁾(0) / n!`",
      steps: [
        ["Step 1 · Assume power series", "`f(x) = a₀ + a₁x + a₂x² + ... + aₙxⁿ + ...`."],
        ["Step 2 · Differentiate `n` times", "Every lower term vanishes; `xⁿ` differentiates to `n!·aₙ` at `x = 0`."],
        ["Step 3 · Solve for `aₙ`", "`aₙ = f⁽ⁿ⁾(0) / n!` (note `ln(1+x)` cancels `(n−1)! / n! = 1/n`)."],
      ],
      takeaway: "`eˣ` divides by `n!`, while `ln(1+x)` divides by `n` (with alternating signs)!"
    },
    "pdsa-trees": {
      title: "Derivation: Full Binary Tree `L = I + 1`",
      steps: [
        ["Step 1 · Count edges via nodes", "Any tree with `N = I + L` nodes has exact `N − 1 = I + L − 1` edges."],
        ["Step 2 · Count edges via children", "Every internal node spawns `2` children (leaves spawn `0`) ⇒ `Edges = 2I`."],
        ["Step 3 · Equate both", "`2I = I + L − 1 ⇒ L = I + 1 ⇒ Total = 2I + 1`."],
      ],
      takeaway: "General `k`-ary full tree proof works identically: `kI = I + L − 1 ⇒ L = (k−1)I + 1`!"
    },
    "pdsa-merge": {
      title: "Derivation: Merge Sort `O(n log n)` via Recursion Tree",
      steps: [
        ["Step 1 · Recurrence", "`T(n) = 2T(n/2) + (n − 1)`."],
        ["Step 2 · Work per level", "Level `i` has `2ⁱ` subarrays of size `n/2ⁱ` ⇒ `~n` work at every level."],
        ["Step 3 · Sum `log₂ n` levels", "`Total ≈ n·log₂ n` (same in best, average, and worst cases!)."],
      ],
      takeaway: "Merging two sorted lists of sizes `m, n` takes at most `m + n − 1` comparisons."
    },
    "dbms-relmodel": {
      title: "Derivation: Counting Superkeys with 2 Disjoint CKs",
      steps: [
        ["Step 1 · Single CK of size `k`", "Other `n − k` attrs can be in/out freely ⇒ `2^{n−k}` superkeys."],
        ["Step 2 · Two disjoint 1-attr CKs `A, B`", "`|SK(A)| = 2^{n−1}` and `|SK(B)| = 2^{n−1}`."],
        ["Step 3 · Inclusion–Exclusion", "`|SK(A) ∪ SK(B)| = 2^{n−1} + 2^{n−1} − 2^{n−2} = 3·2^{n−2}`."],
      ],
      takeaway: "Never just add `|SK(K₁)| + |SK(K₂)|` — always subtract supersets containing `K₁ ∪ K₂`!"
    },
    "dbms-indexing": {
      title: "Derivation: B+ Tree Internal Order vs Leaf Capacity",
      steps: [
        ["Step 1 · Internal node budget", "`p` block ptrs + `(p−1)` keys ≤ `B` ⇒ `p(P+K) − K ≤ B ⇒ p = ⌊(B+K)/(P+K)⌋`."],
        ["Step 2 · Leaf node budget", "`m` `(key, rec-ptr)` pairs + `1` sibling ptr ≤ `B` ⇒ `m = ⌊(B−P)/(K+R)⌋`."],
        ["Step 3 · Spot the distractor", "Internal nodes contain NO record pointers `R`!"],
      ],
      takeaway: "Add `+K` in the internal numerator; subtract `−P` once in the leaf numerator!"
    },
    "ml-bv": {
      title: "Derivation: Bias–Variance–Noise MSE Decomposition",
      steps: [
        ["Step 1 · True noisy label", "`y = f(x) + ε` with `E[ε] = 0`, `Var(ε) = σ²`."],
        ["Step 2 · Add & subtract `E[f̂(x)]`", "`E[(y − f̂)²] = E[(f − E[f̂])²] + E[(E[f̂] − f̂)²] + E[ε²]`."],
        ["Step 3 · Cross terms vanish", "`MSE = Bias² + Variance + σ²`."],
      ],
      takeaway: "Even an oracle model hits `σ²` irreducible noise; always square **Bias**, not Variance!"
    },
    "ml-pca": {
      title: "Derivation: PCA Variance Maximization → Eigenvector",
      steps: [
        ["Step 1 · Projected variance", "For unit vector `u` (`uᵀu=1`), `Var(Xu) = uᵀΣu`."],
        ["Step 2 · Lagrangian", "`L(u, λ) = uᵀΣu − λ(uᵀu − 1)`."],
        ["Step 3 · Set `∇_u L = 0`", "`2Σu − 2λu = 0 ⇒ Σu = λu`; max variance = largest eigenvalue `λ₁`!"],
      ],
      takeaway: "Explained Variance Ratio of top-`k` PCs = `(λ₁ + ... + λ_k) / trace(Σ)`."
    },
    "ai-informed": {
      title: "Derivation: Consistent Heuristic ⇒ Optimal A* Graph Search",
      steps: [
        ["Step 1 · Consistency inequality", "`h(u) ≤ c(u, v) + h(v)` for every edge `(u, v)`."],
        ["Step 2 · Prove `f(n)` non-decreasing", "`f(v) = g(u) + c(u,v) + h(v) ≥ g(u) + h(u) = f(u)`."],
        ["Step 3 · Consequence", "First time A* pops any node `n`, `g(n) = g*(n)` is guaranteed optimal (no re-open!)."],
      ],
      takeaway: "Consistent ⇒ Admissible (set `h(goal)=0` and telescope), NOT the reverse!"
    },
    "ga-arith": {
      title: "Derivation: 2-Year `CI − SI = P(r/100)²`",
      steps: [
        ["Step 1 · Expand 2-yr CI", "`CI = P(1 + R)² − P = 2PR + PR²` where `R = r/100`."],
        ["Step 2 · Subtract 2-yr SI", "`SI = 2PR` cancels completely!"],
        ["Step 3 · Leftover term", "`CI − SI = PR² = P(r/100)²` (interest earned on Year-1 interest!)."],
      ],
      takeaway: "For 3 years: `CI − SI = P·R²·(3 + R)` — saves 45 seconds of `(1+R)³` arithmetic!"
    },
  },

  // 18 Inline 1-Tap Micro Checks ("Stop & Verify" inside reading flow)
  microChecks: {
    "ps-bayes": { q: "If prevalence is `1%`, sensitivity `99%`, and false-positive rate `1%`, `P(D|+)` is closest to:", opts: ["99%", "50%"], a: 1, why: "TP = 0.0099 and FP = 0.0099 — equal branches give `50%`! Never skip the base rate." },
    "ps-indep-me": { q: "If `P(A)=0.4`, `P(B)=0.5`, and `A, B` are mutually exclusive, `P(A|B)` is:", opts: ["0", "0.4"], a: 0, why: "Disjoint ⇒ `P(A∩B)=0`, so knowing `B` happened kills `A` completely." },
    "ps-normal": { q: "For independent `X~N(0, 9)` and `Y~N(0, 16)`, `SD(X − Y)` equals:", opts: ["5", "1"], a: 0, why: "Variances ADD even for differences: `9 + 16 = 25 ⇒ SD = 5`." },
    "ps-tests": { q: "What does Statistical Power equal?", opts: ["1 − α", "1 − β"], a: 1, why: "`β` is Type-II error (missing real effect); Power = `1 − β`." },
    "la-eigen": { q: "A `3×3` matrix has `det(A) = 2`. What is `det(2A)`?", opts: ["4", "16"], a: 1, why: "Factor `2` pulls out from all `3` rows: `2³ × 2 = 16`." },
    "la-svd": { q: "If `σ = (10, 4, 2)`, Frobenius error `||A − A₁||_F` equals:", opts: ["6", "√20 ≈ 4.47"], a: 1, why: "Root-sum-of-squares of dropped values: `√(4² + 2²) = √20`." },
    "la-quad-forms": { q: "For `Q = 2x² + 6xy + cy²`, what off-diagonal entry goes in the symmetric matrix?", opts: ["6", "3"], a: 1, why: "Always halve the `xy` coefficient: `[[2, 3], [3, c]]`." },
    "co-opt-1d": { q: "On `L`-smooth quadratic `f(w)=(L/2)w²`, GD diverges once `η` exceeds:", opts: ["1/L", "2/L"], a: 1, why: "At `1/L` it converges in 1 step; oscillation blows up above `2/L`." },
    "pdsa-python": { q: "What does `-7 // 2` evaluate to in Python 3?", opts: ["-3", "-4"], a: 1, why: "Python floors toward `−∞`, NOT toward `0`." },
    "pdsa-shortest-path": { q: "Can Dijkstra fail on a graph with **zero-weight** (`w = 0`) edges?", opts: ["No, safe", "Yes, fails"], a: 0, why: "Dijkstra only breaks on **strictly negative** (`w < 0`) edges!" },
    "pdsa-quick": { q: "Naive Lomuto Quicksort on `n` **identical** keys takes:", opts: ["O(n log n)", "O(n²)"], a: 1, why: "Splits `0 : (n−1)` every call without 3-way partitioning." },
    "dbms-sql": { q: "If `S.x` contains `[1, NULL]`, `SELECT * FROM R WHERE x NOT IN (SELECT x FROM S)` returns:", opts: ["Rows ≠ 1", "0 rows"], a: 1, why: "`x <> NULL` is `UNKNOWN`, wiping the entire `NOT IN` filter!" },
    "dbms-normal": { q: "Does a **dependency-preserving** BCNF decomposition ALWAYS exist?", opts: ["Yes", "No"], a: 1, why: "Lossless BCNF always exists; dependency preservation is only guaranteed for **3NF**." },
    "dbms-indexing": { q: "For B+ Tree **internal** node max order `p`, do you include record pointer size `R`?", opts: ["No, ignore R", "Yes, add R"], a: 0, why: "Internal nodes hold only block pointers `P` and keys `K`: `⌊(B+K)/(P+K)⌋`." },
    "ml-ridge-lasso": { q: "1D orthonormal Lasso with `w_OLS = 1.5`, `λ = 2.0` gives `w* =`:", opts: ["0", "0.5"], a: 0, why: "`|w_OLS| ≤ λ` snaps Lasso cleanly to exact zero!" },
    "ml-svm": { q: "Hard-margin SVM has `w = (3, 4)`. What is the **total** margin width?", opts: ["0.2", "0.4"], a: 1, why: "`||w|| = 5`; total width = `2/5 = 0.4` (half-margin is `0.2`)." },
    "ml-bv": { q: "Adding more training data primarily slashes which error term?", opts: ["Variance", "Bias²"], a: 0, why: "Data calms overfitting variance; it cannot fix an underfitting model." },
    "ai-bn-dsep": { q: "In collider `X → Z ← Y`, observing `Z` makes `X` and `Y`:", opts: ["Independent", "Dependent (path opens!)"], a: 1, why: "Explaining-away activates the V-structure collider once `Z` or its descendant is observed." },
  },

  // Map Atlas topic IDs & Playbook note IDs -> Pre-filled Mini-Solver links
  solverLinks: {
    "ps-bayes": { solver: "bayes", label: "Plug into Bayes Tree Solver", preset: { prev: 0.05, sens: 0.92, spec: 0.90 } },
    "ps-indep-me": { solver: "bayes", label: "Test in Bayes Solver", preset: { prev: 0.20, sens: 0.85, spec: 0.80 } },
    "dbms-normal": { solver: "fd", label: "Check FDs & BCNF in Solver", preset: { attrs: "A,B,C,D", fds: "A->B, B->C, C->D", closureOf: "A" } },
    "dbms-relmodel": { solver: "fd", label: "Find Candidate Keys in Solver", preset: { attrs: "A,B,C,D,E", fds: "AB->C, C->D, D->E, E->A", closureOf: "AB" } },
    "dbms-indexing": { solver: "bplus", label: "Calculate B+ Order & Height", preset: { B: 4096, P: 6, K: 9, R: 8, N: 100000 } },
    "dbms-fileorg": { solver: "bplus", label: "Compute Blocking Factor & I/Os", preset: { B: 2048, P: 6, K: 8, R: 12, N: 50000 } },
    "dbms-bplus": { solver: "bplus", label: "Open B+ Tree Solver", preset: { B: 4096, P: 6, K: 9, R: 8, N: 100000 } },
    "la-eigen": { solver: "matrix", label: "Inspect Eigenvalues & Det", preset: { size: 2, vals: "4,1,2,3" } },
    "la-svd": { solver: "matrix", label: "Compute σᵢ, κ₂ & Norms", preset: { size: 2, vals: "3,1,1,3" } },
    "la-lu": { solver: "matrix", label: "Compute Doolittle L & U", preset: { size: 3, vals: "2,1,1,4,3,3,8,7,9" } },
    "la-det": { solver: "matrix", label: "Inspect Det, Rank & Trace", preset: { size: 3, vals: "2,1,0,1,3,1,0,1,2" } },
    "la-quad-forms": { solver: "matrix", label: "Check Symmetric Eigenvalues", preset: { size: 2, vals: "2,3,3,5" } },
    "la-systems": { solver: "matrix", label: "Check Rank & Nullity", preset: { size: 3, vals: "1,2,3,2,4,6,1,1,1" } },
    "la-rank-nullity": { solver: "matrix", label: "Compute Rank & Nullity", preset: { size: 3, vals: "1,2,3,2,4,6,1,1,1" } },
  },

  // ROI Badges by section
  roiMeta: {
    PS:   { label: "🔥 Very High ROI", marks: "19–21M/yr", mins: 7 },
    PDSA: { label: "🔥 High ROI",      marks: "14–20M/yr", mins: 6 },
    ML:   { label: "🔥 High ROI",      marks: "14–15M/yr", mins: 7 },
    DBMS: { label: "🔥 Surging ROI",   marks: "7→18M ↑",   mins: 6 },
    GA:   { label: "⭐ Guaranteed ROI", marks: "15M Fixed", mins: 5 },
    LA:   { label: "Core ROI",         marks: "8–12M/yr",  mins: 6 },
    AI:   { label: "Core ROI",         marks: "6–10M/yr",  mins: 5 },
    CO:   { label: "Embedded ROI",     marks: "2+6M emb.", mins: 5 },
  },

  // Quick helper: map section/topic -> relevant flowchart id
  flowchartFor(code, topicId) {
    if (["ps-discrete-pmfs", "ps-cont-unif-exp", "ps-normal", "ps-poisson", "ps-rv-overview"].includes(topicId)) return "dist";
    if (["ps-tests", "ps-ci", "ps-clt", "ps-t-chisq", "ps-inference"].includes(topicId)) return "test";
    if (["dbms-normal", "dbms-relmodel", "dbms-norm"].includes(topicId)) return "nf";
    if (["pdsa-shortest-path", "pdsa-traversals", "pdsa-graph-intro", "ai-uninformed", "ai-informed"].includes(topicId)) return "graph";
    if (["ml-ridge-lasso", "ml-logreg", "ml-svm", "ml-trees", "ml-knn", "ml-bv", "ml-reg-clf"].includes(topicId)) return "ml";
    return { PS: "dist", DBMS: "nf", PDSA: "graph", AI: "graph", ML: "ml" }[code] || "";
  },
};
