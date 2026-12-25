"""
GATE DA 2027 Studio v5 — Deep Notes Variation-Matched Examples (Part 3: ML=16, AI=8, GA=10)
Output: data/atlas_deep_v5/{ml,ai,ga}.js -> window.GATE_ATLAS_EXTRA
"""
import json, math, pathlib

OUT = pathlib.Path(r"c:\New folder\gate-da-2027-hub\data\atlas_deep_v5")
OUT.mkdir(parents=True, exist_ok=True)

def E(var_ex, extra_pts, chk):
    return {"varExamples": var_ex, "extraPoints": extra_pts, "checklist": chk}

# Exact numeric helpers for ML examples
def sig(z): return 1.0 / (1.0 + math.exp(-z))
def ent(p): return 0.0 if p in (0, 1) else -(p*math.log2(p) + (1-p)*math.log2(1-p))

ML = {
"ml-reg-clf": E([
    ("NAT (Confusion Matrix Metrics)", "TP=40, FP=10, FN=20, TN=30: Prec `= 40/50 = 0.80`, Recall `= 40/60 = 0.667`, **F1** `= 2(0.8)(2/3)/(0.8+2/3) = 80/110 = 0.727`, Spec `= 30/40 = 0.75`, Acc `= 70/100 = 0.70`!"),
    ("MCQ (Accuracy Paradox)", "99% negative fraud dataset: constant `'always 0'` model scores **`99%` accuracy**, `0%` recall, `F1 = 0`, `ROC-AUC = 0.50`! Use **PR-AUC / F1 / MCC** instead!"),
    ("MCQ (Negative `R²` / MSE vs MAE)", "`R² = 1 − SSE/SST` can be **STRICTLY NEGATIVE** on test data (or un-intercepted OLS!) when predictions are worse than predicting constant `ȳ`! **MAE** resists outliers; **MSE** penalizes large errors quadratically!"),
    ("MSQ (Generative vs Discriminative)", "**Generative** (models `P(X|Y)P(Y)`): Naive Bayes, LDA, QDA, GMM, HMM. **Discriminative** (models `P(Y|X)` directly): Logistic Reg, SVM, Decision Tree, k-NN, MLP!"),
    ("NAT (ROC-AUC Pair Interpretation)", "AUC equals `P(score(pos) > score(neg))`. With 2 positives `[0.9, 0.4]` and 2 negatives `[0.6, 0.3]`: winning pairs `(0.9>0.6, 0.9>0.3, 0.4>0.3)` = **`3/4 = 0.75`**!")
], [
    "Trap: **F1** is the **harmonic mean** of Precision & Recall (strictly `≤` arithmetic mean, crushed when either is low!).",
    "Balanced Accuracy `= (TPR + TNR)/2` equals `0.50` for any constant dummy classifier.",
    "Always match metric to business cost: medical screening prioritizes **Recall**; spam filter prioritizes **Precision**!"
], ["Did I put `FP` (not `FN`!) in Precision denominator?", "Can `R²` go negative on test data? YES!"]),

"ml-simple-lr": E([
    ("NAT (No-Intercept OLS)", "Fit `y = w·x` through origin on `{(1,2), (2,5), (3,6)}`: `w = Σxy / Σx² = (2+10+18)/(1+4+9) = 30/14 = 2.1429`! (No centering needed when no intercept!)"),
    ("NAT (Reverse Regression Slopes)", "Given `b_{yx} = 0.8` and `b_{xy} = 0.45`: `r = √(0.8×0.45) = √0.36 =` **`+0.60`** (sign matches both slopes! Notice `R² = b_{yx}·b_{xy} = 0.36`!)."),
    ("MSQ (Residual Guarantees)", "OLS **WITH** intercept guarantees: (1) `∑eᵢ = 0`, (2) `∑xᵢeᵢ = 0`, (3) line passes through `(x̄, ȳ)`, (4) `ŷ ⊥ e`! **WITHOUT** intercept: `∑eᵢ = 0` is **NOT** guaranteed!"),
    ("MCQ (OLS vs PCA Error)", "**OLS** minimizes **vertical** errors `(yᵢ − ŷᵢ)²` (asymmetric in `x, y`); **PCA** minimizes **perpendicular** orthogonal errors (symmetric!)!"),
    ("NAT (Intercept + Slope Shortcut)", "`x̄=4, ȳ=10, Cov(x,y)=6, Var(x)=3` → slope `w₁ = 6/3 = 2`, intercept `w₀ = 10 − 2(4) = 2` → **`ŷ = 2 + 2x`**!")
], [
    "In 1D OLS with intercept, **`R² = r²`** (exact square of Pearson correlation!) — fails when intercept is dropped!",
    "Doubling `x` units halves slope `w₁` while keeping predictions `ŷ` and `R²` 100% identical!",
    "Extreme high-leverage `x` outlier pulls the OLS line wildly because squared error grows quadratically."
], ["Did I check whether intercept `w₀` is included?", "Sign of `r` must match sign of `b_{yx}` and `b_{xy}`!"]),

"ml-multi-lr": E([
    ("NAT (Normal Eq & `tr(H)`)", "`X` has `n=100` rows, `d=5` features + `1` intercept col (`p=6`, full rank). Hat matrix `H = X(XᵀX)⁻¹Xᵀ` is `100×100`, symmetric, idempotent: **`tr(H) = rank(H) = 6`** (`= Σ h_{ii}`, avg leverage `0.06`!)."),
    ("MCQ (Collinearity / `d > n`)", "If `d > n` (more features than samples) OR exact duplicate feature cols exist, `XᵀX` is **singular** (not invertible!) — fix via **Ridge (`XᵀX + λI`)** or pseudoinverse `X⁺`!"),
    ("MCQ (Adding Noise Feature)", "Adding ANY random column to training data **never lowers `R²`** (strictly increases or ties `R²` on train!), while **Adjusted `R²`** penalizes useless columns (`1 − (1−R²)(n−1)/(n−p−1)`)!"),
    ("MSQ (Hat Matrix & MLE Link)", "Minimizing RSS `||y − Xw||²` equals **MLE under Gaussian noise `ε ~ N(0, σ²I)`**! Note: `H` satisfies `H² = H, Hᵀ = H`, `e = (I − H)y` with `Var(e) = σ²(I − H)`!"),
    ("NAT (Effective DF of Residual)", "With `n = 20` samples and `p = 4` params (incl. intercept), unbiased noise variance estimator is **`s² = SSE / (n − p) = SSE / 16`**!")
], [
    "In **Ridge**, `tr(H_λ) = Σ σᵢ² / (σᵢ² + λ) < p` — smooth fractional effective degrees of freedom!",
    "Leverage `0 ≤ h_{ii} ≤ 1` (and `≥ 1/n` when intercept present); high `h_{ii}` warns of influential outlier!",
    "Multicollinearity inflates **variance of `ŵ`** (unstable huge opposite weights) without hurting training `R²`!"
], ["Did I include `+1` for the intercept column in `p`?", "Did I use `n − p` for unbiased `s²`?"]),

"ml-ridge-lasso": E([
    ("NAT (1D Lasso Soft-Threshold)", "Objective `½(w−4)² + λ|w|`: at `λ = 1.5`, `w* = sgn(4)·max(0, 4 − 1.5) =` **`2.5`**! At **`λ = 5`**, `4 − 5 < 0` → **`w* = 0`** (exact zero sparsity!)."),
    ("NAT (1D Ridge Shrinkage)", "Objective `½(w−4)² + (λ/2)w²`: at `λ = 1.5`, `w* = 4 / (1 + 1.5) = 1.6`! At `λ = 5`, `w* = 4 / 6 = 0.667` (shrinks smoothly, **NEVER** hits exact zero!)."),
    ("MCQ (Geometry & MAP Priors)", "**L1 Lasso** = diamond constraint + **Laplace** prior (sparse corners!); **L2 Ridge** = circle constraint + **Gaussian** prior (smooth shrinkage, closed-form `(XᵀX+λI)⁻¹Xᵀy`!)."),
    ("MSQ (Effect of `λ` & Scaling)", "Raising `λ`: **increases Bias, decreases Variance**, raises train MSE! **ALWAYS standardize features** before Ridge/Lasso — otherwise large-unit features get unfairly tiny penalty!"),
    ("MCQ (Correlated Features Split)", "On two identical correlated features `x₁ ≈ x₂`: **Ridge** splits weight equally (`0.5, 0.5`); **Lasso** arbitrarily picks one (`1, 0`) — **Elastic Net (`L1+L2`)** fixes both!")
], [
    "Trap: Watch factor **`½`** inside `λ/2 ||w||₂²` vs `λ ||w||₂²`! Without `½` on loss (`(w−z)² + λw²`), solution is `z / (1 + λ)`; with `(w−z)² + λ|w|`, threshold shifts by **`λ/2`**!",
    "Never regularize the **intercept / bias `w₀`** (otherwise model shifts predictions toward 0!).",
    "Ridge ALWAYS makes `XᵀX + λI` strictly Positive Definite (for `λ > 0`) — invertible even when `d ≫ n`!"
], ["Did I check the exact factor `½` in front of RSS and `λ`?", "Did I standardize features first & exclude bias `w₀`?"]),

"ml-logreg": E([
    ("NAT (BCE Loss & Gradient)", f"For `y=1, z=0` (`p=σ(0)=0.5`): BCE `= −ln(0.5) = {math.log(2):.4f}`; gradient `∂L/∂z = p − y = 0.5 − 1 = −0.5`! For `x=3`, `∂L/∂w = (p−y)x = −1.5`!"),
    ("NAT (Threshold Shift)", "Decision boundary `wᵀx + b = ln(τ / (1−τ))`! For `τ = 0.5`: logit `= 0`; for strict **`τ = 0.8`**: logit `= ln(4) ≈ +1.386` (shifts parallel — stays **linear**!)."),
    ("MCQ (Why BCE Over MSE)", "BCE + sigmoid is **strictly convex** in `w` (unique global min!) and gradient **`(p − y)x` cancels `σ'(z)`** (no saturation stall!). MSE + sigmoid is **non-convex** with vanishing `p(1−p)` plateaus!"),
    ("MCQ (Separable Data Behavior)", "On **linearly separable** data with **no regularization**, MLE weights diverge **`||w|| → ∞`** (sigmoid becomes a hard step!). Adding **L2 penalty** keeps `w` finite!"),
    ("NAT (Odds Ratio Interpretation)", "If weight `w_j = ln(2) ≈ 0.693`, raising feature `x_j` by `+1` **multiplies the odds** `p/(1−p)` by **`e^{w_j} = 2×`** (NOT adds `+0.693` to probability!).")
], [
    "Logistic Regression is a **linear classifier** (log-odds is linear in `x`!).",
    "Multiclass extension = **Softmax + Categorical Cross-Entropy** (`∂L/∂z_k = p_k − y_k`, exact same clean formula!).",
    "Output probabilities are well-calibrated under log-loss (unlike raw SVM margins!)."
], ["Remember clean gradient **`∂L/∂z = p − y`**!", "Did I convert `τ → ln(τ/(1−τ))` for non-0.5 threshold?"]),

"ml-knn": E([
    ("NAT (Euclidean / Manhattan Vote)", "Query `(2, 3)` vs `A(0,0)[+]`, `B(2,2)[−]`, `C(5,3)[−]`: L2 dists `= √13(3.6), 1, 3`; L1 dists `= 5, 1, 3`! For `k=1` → `−`; `k=3` → `−` (2 vs 1!)."),
    ("MCQ (Effect of `k` on Bias-Var)", "**`k = 1`**: `0%` train error (memorizes noise!), **low bias, huge variance** (jagged boundary!). **`k = n`**: predicts majority class always, **huge bias, zero variance**!"),
    ("MCQ (Lazy Learner Costs)", "k-NN training cost = **`O(1)`** (just stores dataset!), prediction cost = **`O(n·d)`** brute force (slow inference, huge memory!)."),
    ("MSQ (Scaling & High-d Curse)", "Always **standardize features** (otherwise salary dominates age!). In high `d`, distances concentrate (`(d_max − d_min)/d_min → 0`) — nearest neighbor becomes no closer than average point!"),
    ("NAT (LOOCV Error of 1-NN)", "On alternating 1D points `0[+], 1[−], 2[+], 3[−]`: **`1-NN` train error = `0%`**, yet **`LOOCV` error = `100%`** (every point's neighbor is opposite class!).")
], [
    "Use **odd `k`** for binary classification to avoid exact 50-50 ties!",
    "Distance-weighted k-NN weights votes by **`1 / dᵢ`** (or `1 / dᵢ²`) so closer points dominate.",
    "KD-trees speed low-`d` (`d ≤ 15`) queries to `O(log n)`, yet degrade back to `O(n)` in high `d`!"
], ["Did I check feature scales before picking L2/L1?", "Remember **`k=1` → 0% train error, HIGH variance**!"]),

"ml-nb": E([
    ("NAT (Gaussian NB Param Count)", "Binary classes (`K=2`), `d=10` continuous features: priors `= K−1 = 1` (plus `2×10 = 20` means + `2×10 = 20` variances) = **`41` parameters**! (Shared full-cov LDA needs way more: `K−1 + Kd + d(d+1)/2`!)"),
    ("NAT (Laplace Smoothing)", "Class `Spam` has `20` total tokens, word `'win'` seen `0` times, vocab `|V| = 100`, `α = 1`: smoothed `P('win'|Spam) = (0 + 1) / (20 + 100×1) = 1/120 ≈ 0.0083`! (Never `0`!)"),
    ("NAT (1D Bayes Optimal Error)", "Equal priors `0.5/0.5`, `X|0 ~ U[0,2]`, `X|1 ~ U[1,3]`: overlap `[1,2]` has tied density `0.5`; min Bayes error `= 0.5 × 0.5 =` **`0.25`**!"),
    ("MSQ (Cond. Indep & Calibration)", "Naive Bayes assumes features are **conditionally independent GIVEN `Y`** (`Xᵢ ⊥ Xⱼ | Y`, NOT marginally!). Despite 'naive' assumption, ranking/accuracy stays strong — **probabilities push wildly toward `0/1` (poor calibration!)**."),
    ("MCQ (Log-Sum Underflow Fix)", "Multiply `1000` tiny probabilities → float underflow to **`0.0`**! Always sum **`log P(Y) + Σ log P(Xᵢ | Y)`** instead!")
], [
    "Laplace denominator adds **`α·|V|`** (vocab size for Multinomial NB; `#categories` for Categorical NB!).",
    "Binary Gaussian NB with **shared variance** reduces to a **linear** boundary; with **unequal variances** → **quadratic** boundary!",
    "Notice: Naive Bayes is **zero-iteration** closed-form training (`O(n·d)`!)."
], ["Did I add `α·|V|` (NOT just `α`!) in Laplace denominator?", "Conditional independence is GIVEN `Y`, NOT marginal!"]),

"ml-lda": E([
    ("NAT (Max LDA Components)", "Dataset has `n=500, d=20, K=4` classes: max LDA projection axes `= min(K−1, d) =` **`3`**! (Contrast **PCA** allows up to `min(n−1, d) = 20`!)"),
    ("NAT (Shared-Σ Param Count)", "`K=3, d=4`: priors `K−1=2`, means `Kd=12`, **shared** covariance `d(d+1)/2 = 10` → **`24`**! (QDA has **separate** `Σ_k` per class → `K×10 = 30` cov params!)"),
    ("MCQ (LDA vs QDA vs PCA)", "**PCA:** unsupervised, max total variance. **LDA:** supervised, max **`(between-class) / (within-class)`**, **linear** boundary (shared `Σ`). **QDA:** separate `Σ_k` → **quadratic** boundary!"),
    ("MCQ (Fisher Criterion)", "1D Fisher projection maximizes `J(w) = (wᵀS_Bw)/(wᵀS_Ww) ⇒ w* ∝ S_W⁻¹(μ₁ − μ₂)`!"),
    ("MCQ (When PCA Beats LDA)", "With tiny sample size per class (`n_k < d`), `S_W` becomes singular (needs regularization or PCA first!).")
], [
    "`S_B` has rank at most **`K − 1`** (since `K` class means span at most a `(K−1)`-D hyperplane!) → hence max `K−1` LDA axes!",
    "If classes share **different means along the same low-variance axis**, **LDA nails it** while **PCA blindly throws it away**!",
    "For binary `K=2`, LDA gives exact **`1` single axis** (`w ∝ Σ⁻¹(μ₁ − μ₂)`)."
], ["Did I cap LDA components at **`K − 1`**?", "LDA = shared `Σ` (linear); QDA = per-class `Σ_k` (quadratic)!"]),

"ml-svm": E([
    ("NAT (Margin & Half-Margin)", "Hyperplane `3x₁ + 4x₂ − 5 = 0` (`||w|| = 5`): **half-margin** `1/||w|| = 0.20`; **total margin** `2/||w|| = 0.40`! Scaling `(w,b) → (10w,10b)` leaves geometric margin unchanged when canonical `y_i(wᵀx_i+b)≥1`!"),
    ("NAT (Polynomial Kernel Dim)", "Kernel `K(x,z) = (xᵀz + 1)^p` for `d=3, p=2`: exact feature dim `= C(d+p, p) = C(5,2) =` **`10`**! (Homogeneous `(xᵀz)^p` without `+1`: `C(d+p−1, p) = C(4,2) = 6`!)"),
    ("MCQ (`C` & RBF `γ` Tuning)", "Huge **`C`** (tiny slack tolerance) → **narrow margin, overfits!** Huge RBF **`γ`** (`e^{-γ||x−z||²}`) → spiky islands around each point, **overfits!** Tiny `C` / tiny `γ` → underfits!"),
    ("MSQ (Support Vector & Mercer Props)", "Only points **ON or INSIDE/WRONG side** of margin (`α_i > 0`) are **Support Vectors**! Deleting ANY non-SV point (`α_i = 0`) leaves hyperplane **100% IDENTICAL**! Kernel matrix `K` must be **symmetric PSD (Mercer)**!"),
    ("NAT (Dual Prediction Sign)", "Given `Σ α_i y_i = 0` and SVs `x₁(α=1,y=+1), x₂(α=1,y=−1)`, test `x` via **`sgn(Σ α_i y_i K(x_i, x) + b)`** — no explicit `w` needed!")
], [
    "In **Soft-margin SVM**, SVs with `0 < α_i < C` lie **EXACTLY on the margin** (`y_i f(x_i) = 1`); SVs with **`α_i = C`** violate the margin (`ξ_i ≥ 0`)!",
    "Hard-margin optimization minimizes `½||w||²` (strictly convex QP → unique global optimum!).",
    "RBF kernel corresponds to an **infinite-dimensional** feature space!"
], ["Did I answer **Total** margin `2/||w||` vs **Half** margin `1/||w||`?", "Did I use `C(d+p, p)` for inhomogeneous `(xᵀz+1)^p`?"]),

"ml-trees": E([
    ("NAT (Information Gain & Gini Gain)", f"Parent `[5+, 5−]` (`H=1, Gini=0.5`). Split → Left `[4+, 1−]` (`H={ent(0.8):.3f}, G={2*0.8*0.2:.2f}`), Right `[1+, 4−]` (same!). **IG** `= 1 − {ent(0.8):.3f} = {1-ent(0.8):.3f}`; **Gini Gain** `= 0.5 − 0.32 = 0.18`!"),
    ("MCQ (Tree Depth & Pruning)", "Growing unrestricted depth hits `0%` train error (massive variance / overfitting!). **Cost-complexity pruning (`α·|T|`)** trims weak leaves back to optimal validation score!"),
    ("MCQ (Monotonic Feature Scaling)", "Monotonic transforms (`log x, 100x+5, z-score, min-max`) leave **Decision Tree splits & accuracy 100% IDENTICAL** (only relative order matters!)."),
    ("MCQ (ID3 High-Cardinality Trap)", "**ID3 (Information Gain)** wildly prefers unique ID columns (`RollNo`, `TransactionID` → `IG = max`!)! **C4.5** fixes this via **Gain Ratio `IG / SplitInfo`**!"),
    ("NAT (Binary Split Max Depth)", "To separate `n=16` distinct points using axis-aligned splits, balanced min height = `4`; degenerate max depth = `15`.")
], [
    "Note: **`Entropy ∈ [0, 1]`** (binary), **`Gini ∈ [0, 0.5]`** (binary), **`Misclass Error ∈ [0, 0.5]`**! Use **`log₂`** for Entropy (bits)!",
    "**Gini** and **Entropy** are strictly concave (strictly reward purity gains!), whereas **Classification Error** can give `0` gain on helpful splits!",
    "One-node binary split is called a **Decision Stump** (classic base learner for AdaBoost!)."
], ["Did I weight child impurities by `n_child / n_parent`?", "Did I use **`log₂`** (not `ln`) for Entropy?"]),

"ml-bv": E([
    ("NAT (`Bias² + Var + σ²`)", "Given `E[f̂(x)]=4.2`, true `f(x)=5.0`, `Var(f̂)=0.36`, noise `σ²=0.25`: `Bias²=(−0.8)²=0.64`, **Total MSE** `= 0.64 + 0.36 + 0.25 =` **`1.25`**!"),
    ("MCQ (Train/Val Curve Diagnosis)", "Train error `24%`, Val error `26%` → **High Bias (Underfit)** (add features / deeper model!). Train error `1%`, Val error `22%` → **High Variance (Overfit)** (add data / regularize / prune!)."),
    ("MCQ (Bagging vs Boosting)", "**Bagging (Random Forest):** deep trees averaged in parallel → crushes **Variance**! **Boosting (AdaBoost/GBM):** shallow stumps chained sequentially on residuals → crushes **Bias**!"),
    ("MSQ (Hyperparameter Direction)", "Increasing `k` in k-NN, `λ` in Ridge, `d` pruning, or decreasing `C`/`γ` in SVM / tree depth **ALL increase Bias & decrease Variance**!"),
    ("NAT (Averaging `T` Indep Models)", "If `T=25` independent models each have `Var=0.5`, average variance = **`0.5 / 25 = 0.02`**! With pairwise correlation `ρ = 0.2`: `ρσ² + (1−ρ)σ²/T = 0.1 + 0.016 = 0.116` (why Random Forest picks random feature subsets `√d` to cut `ρ`!).")
], [
    "No model on Earth can beat **irreducible noise `σ²`** (`Bayes error`)!",
    "Adding more **training rows `n`** lowers **Variance** (does NOT cure structural Bias of a linear model on a circle!).",
    "Bias–Variance is computed over repeated random training sets `D`."
], ["Did I remember to **square** Bias (`(E[f̂] − f)²`)?", "Bagging → Variance↓; Boosting → Bias↓!"]),

"ml-cv": E([
    ("NAT (Total Fits / Fold Size)", "`n=1000` samples, **`5-fold` CV** + `4` hyperparams (`λ`): `5 × 4 =` **`20`** fold fits + **`1` final refit** on all `1000` = **`21`** total fits!"),
    ("MSQ (LOOCV Properties)", "`LOOCV` (`k = n`): **nearly unbiased** (`n−1` train data!), **deterministic** (zero split randomness!), **HIGH variance** (all `n` models share `n−2` identical rows → heavily correlated!) & `n×` expensive!"),
    ("MCQ (Preprocessing Leakage)", "Running `StandardScaler`, `PCA`, `SMOTE`, or feature selection **BEFORE** splitting CV folds leaks validation stats into train → **inflated fake accuracy**! Put everything inside a **`Pipeline`**!"),
    ("MCQ (Specialized Splits)", "Imbalanced classes → **`StratifiedKFold`**; Time series → **`TimeSeriesSplit` (expanding window, never shuffle future into past!)**; Repeated users/patients → **`GroupKFold`**!"),
    ("NAT (LOOCV Shortcut for OLS)", "Closed-form OLS shortcut: `LOOCV_MSE = (1/n) Σ (eᵢ / (1 − h_{ii}))²` — computed from **1 SINGLE fit** using hat diagonals `h_{ii}`!")
], [
    "Trap: **Test set** must stay untouched in a vault until the very end — tune hyperparameters on **CV / Val**, evaluate ONCE on Test!",
    "Typical sweet spot in practice: **`k = 5` or `10`** balances bias, variance, and compute.",
    "Never use random shuffle CV on stock prices or multi-visit patient records!"
], ["Did I include the `+1` final refit when asked total fits?", "Check for preprocessing leakage BEFORE fold split!"]),

"ml-mlp": E([
    ("NAT (MLP Trainable Params)", "Architecture `4 → 8 → 6 → 3` with biases: `(4×8+8) + (8×6+6) + (6×3+3) = 40 + 54 + 21 =` **`115`** params! (No biases: `32+48+18 = 98`!)"),
    ("NAT (Scalar ReLU Backprop)", "Input `x=2`, `w₁=3, b₁=−4 → z₁=2, a₁=ReLU(2)=2`, `w₂=5 → ŷ=10`, target `y=8`, `L=½(ŷ−y)²`: `∂L/∂ŷ = 2`, `∂L/∂w₂ = 2×2 = 4`, `∂L/∂w₁ = 2×5×1×2 =` **`20`**!"),
    ("NAT (Softmax Probability)", f"Logits `[0, ln 2, ln 3]` → `e^z = [1, 2, 3]`, sum `= 6` → probabilities **`[1/6, 2/6, 3/6]`** = `[0.167, 0.333, 0.500]`! (Adding `+100` to all logits changes output by **0** — shift-invariance!)"),
    ("MCQ (No Activation / XOR)", "A `10`-layer MLP with **linear/identity activations** collapses algebraically to a **single linear layer** (`W_L...W_1 x`) — **cannot solve XOR**! Need nonlinear activation (`ReLU/tanh`)!"),
    ("MCQ (Dead ReLU vs Vanishing)", "**Sigmoid/tanh:** vanishing gradients in deep nets (`|σ'| ≤ 0.25`). **ReLU:** units stuck at `z < 0` emit `0` grad permanently (**dead ReLU** → LeakyReLU/ELU fixes it!).")
], [
    "Universal Approximation Theorem: **1 hidden layer** with enough nonlinear units approximates any continuous function on a compact set (depth gives exponential efficiency!).",
    "Weight counting rule per layer `n_in → n_out`: **`n_out × (n_in + 1)`** (incl. bias).",
    "Numerical stability trick for Softmax: subtract **`max(z)`** from all logits before `exp(...)`!"
], ["Did I include biases (`+ n_out` per layer)?", "Did I check `ReLU'(z) = 0` for `z < 0` in backprop?"]),

"ml-kmeans": E([
    ("MSQ (Convergence & Global Opt)", "Lloyd's k-Means **always terminates** in finite steps (`SSE` strictly decreases each step), **ONLY guarantees a LOCAL minimum** (depends heavily on initialization → use **k-Means++**!)."),
    ("MCQ (k-Means vs k-Medoids)", "**k-Means:** centroid = mean (may not be a data point! sensitive to outliers!). **k-Medoids (PAM):** center = actual dataset point (works with ANY custom distance metric & resists outliers!)."),
    ("MCQ (Shape & Scaling Failure)", "k-Means creates **convex Voronoi cells** — **fails** on concentric circles, moons, elongated ellipses, and unequal-variance clusters! Always scale features first!"),
    ("NAT (1-Step Lloyd Update)", "Points `{0, 2, 10, 12}`, init `μ₁=1, μ₂=11`: assign `C₁={0,2}, C₂={10,12}` → new `μ₁=1, μ₂=11`, **`SSE = 1+1+1+1 = 4`** (converged!)."),
    ("MCQ (Elbow vs `k=n` Trap)", "Training SSE **always decreases to `0`** at `k = n`! Pick `k` using **Elbow method** or **Silhouette score `∈ [−1, +1]`** (`(b−a)/max(a,b)` — higher is better!).")
], [
    "Total complexity per Lloyd iteration: **`O(n · k · d)`** (fast & linear in `n`!).",
    "k-Means++ spaces initial seeds proportional to **`D(x)²`** (slashes chance of bad local minima!).",
    "Silhouette score **`≈ 1`** = well separated; `0` = on boundary; `< 0` = wrong cluster!"
], ["Did I remember k-Means optimizes **LOCAL** minimum only?", "Does `SSE` drop monotonically to `0` at `k = n`?"]),

"ml-hier": E([
    ("NAT (Merge Height NAT)", "Clusters `A={1, 2}` and `B={5, 10}` (1D distances: `|2−5|=3, |1−5|=4, |2−10|=8, |1−10|=9`): **Single** `= 3`, **Complete** `= 9`, **Average** `= (3+4+8+9)/4 = 6.0`!"),
    ("MCQ (Chaining vs Compact)", "**Single linkage** (`min`) suffers **chaining** (long snakes) yet finds arbitrary shapes! **Complete linkage** (`max`) makes tight spherical clusters yet breaks on outliers! **Ward's** minimizes within-cluster SSE!"),
    ("MCQ (Top-Down vs Bottom-Up)", "**Agglomerative (bottom-up):** starts with `n` singletons, merges closest pair (`n−1` steps!). **Divisive (top-down):** starts with `1` giant cluster, splits recursively!"),
    ("MCQ (Cutting Dendrogram)", "Cutting dendrogram horizontally at height `h` yields exact cluster count = **`#vertical lines crossed`**! (No need to pre-specify `k` before building the tree!)"),
    ("MCQ (Inversion Trap)", "Single, Complete, Average, and Ward linkages produce **monotonic** merge heights (zero inversions!); **Centroid / Median** linkage can suffer **height inversions**!")
], [
    "Total merges in agglomerative clustering of `n` points = **`n − 1`**; **no random seed** (deterministic!).",
    "Naive time complexity `O(n³)` (`O(n² log n)` with heaps), space `O(n²)` distance matrix!",
    "Ward's method is the hierarchical cousin of k-Means (merges pair causing smallest `ΔSSE`)."
], ["Did I take `min` (Single), `max` (Complete), or `mean` (Average) of ALL cross-pairs?", "Count **vertical lines crossed** for `k`!"]),

"ml-pca": E([
    ("NAT (EVR & Recon SSE via SVD)", "Centered `X` has covariance eigenvalues **`[9, 4, 2, 1]`** (total `= 16`). Keeping top `k=2`: **EVR** `= (9+4)/16 =` **`81.25%`**; avg recon **MSE** `= 2+1 = 3.0` (`SSE = n × 3` or `(n−1) × 3`!)!"),
    ("MSQ (Centering & Scaling)", "**ALWAYS mean-center `X`** before SVD/PCA (otherwise PC1 points at the mean cloud offset!). **Standardize (`÷ σ`)** when features have mixed units (rupees vs age — else rupees steals `99.9%` variance!)."),
    ("MCQ (PCA vs LDA)", "**PCA:** unsupervised, orthogonal axes, maximizes total variance (`≤ d` components). **LDA:** supervised, maximizes class separation (`≤ K−1` axes, need NOT be orthogonal!)."),
    ("MCQ (Total Variance Invariance)", "Any orthogonal rotation of coordinates leaves **total variance `tr(Σ) = Σλᵢ`** **100% invariant**! (Sum of original feature variances == sum of ALL PC variances!)"),
    ("NAT (Sign Ambiguity)", "If `v₁` is a unit PC1 eigenvector, then **`−v₁` is equally valid** — flipping eigenvector sign leaves projected variance & reconstruction 100% identical!")
], [
    "Sample cov matrix `Σ = (1/(n−1)) X_cᵀ X_c` ⇒ `λᵢ = σᵢ² / (n − 1)` (links SVD directly to PCA!).",
    "Max projected variance **≡** Min orthogonal reconstruction error (Pythagorean theorem!).",
    "Correlation-matrix PCA = Covariance PCA performed on **standardized (z-score)** data!"
], ["Did I **center** `X` first?", "Check whether prompt asks `EVR = Σ_{i≤k} λᵢ / Σλᵢ` vs `lost variance = Σ_{i>k} λᵢ`!"]),
}

AI = {
"ai-uninformed": E([
    ("MSQ (Completeness/Optimality/Space)", "**BFS:** Complete ✓, Optimal (unit step costs only!), **`O(b^d)` space**! **DFS:** Incomplete on infinite/cyclic graphs, NOT optimal, **`O(bm)` linear space**! **IDS:** Complete ✓, Optimal (unit cost!), **`O(bd)` linear space**!"),
    ("NAT (Node / Leaf Counting)", "Tree with branching `b=3`, depth `d=3`: nodes at depth `3` = `3³ = 27`; total nodes `0..3` = `(3⁴−1)/2 = 40`!"),
    ("MCQ (Weighted Edge Trap)", "Graph `S→G(100)` (1 edge) vs `S→A(1)→B(1)→G(1)` (cost `3`): **BFS** returns **`S→G` (cost 100 — SUBOPTIMAL!)**; **UCS** pops by cumulative `g(n)` and finds cost **`3`**!"),
    ("MCQ (Pop vs Generate Test)", "**UCS & A*** MUST perform the **Goal Test when POPPING from the frontier**, NOT when generating — generating `G(100)` first would miss the cheaper `G(3)` waiting in the queue!"),
    ("NAT (IDS Overhead Ratio)", "With `b=4`, re-expanding shallow depths inside IDS costs only `≈ b/(b−1) = 1.33×` of BFS — **tiny time penalty for massive memory savings**!")
], [
    "Trap: **UCS** is optimal whenever every edge cost **`c ≥ ε > 0`** (even with non-uniform real weights — fails on negative edges!).",
    "Bidirectional BFS cuts `O(b^d)` dramatically down to **`O(2·b^{d/2})`**!",
    "Remember: `DFS` space = `O(bm)` (stores frontier siblings along 1 path); `BFS` space = `O(b^d)` (kills RAM first, NOT CPU!)."
], ["Did I test Goal on **POP** for UCS/A* (not generate)?", "Remember BFS is optimal ONLY for uniform step costs!"]),

"ai-informed": E([
    ("NAT (A* Pop Count / Order)", "Compute `f(n) = g(n) + h(n)` for every frontier node; **always expand smallest `f`**, tie-break by smaller `h` (or alphabetically as specified) — stop when **`G` is POPPED**!"),
    ("MCQ (Consistency Triangle Check)", "Edge `A→B` cost `c=2`, `h(A)=6, h(B)=3`: check `h(A) ≤ c + h(B) ⇒ 6 ≤ 2+3 = 5` **FALSE** → **NOT consistent!** (Even if `h` is still admissible!)"),
    ("MSQ (Admissible vs Consistent)", "**Consistent ⇒ Admissible** (always, assuming `h(G)=0`!). Converse is **FALSE**! With **consistent `h`**, A* Graph-Search pops every node at most **once** with optimal `g`!"),
    ("MCQ (Combining Heuristics)", "If `h₁, h₂` are admissible: **`max(h₁, h₂)`** is admissible AND **dominates** both (expands fewer nodes!). `h₁ + h₂` can **break admissibility**; `0.5(h₁+h₂)` is admissible yet weaker than `max`!"),
    ("MCQ (Greedy Best-First Trap)", "Greedy uses **`f(n) = h(n)`** (ignores `g(n)`!): fast yet **neither complete (without closed set) nor optimal**!")
], [
    "**Zero heuristic `h ≡ 0`** turns A* directly into **UCS**; exact `h = h*` visits straight optimal path only!",
    "In **Tree-Search**, admissibility alone guarantees optimality; in **Graph-Search** (closed set), you need **consistency** (or re-opening closed nodes!).",
    "Classic admissible 8-puzzle heuristics: `h₁ = misplaced tiles ≤ h₂ = Manhattan distance ≤ h*` (`h₂` dominates `h₁`!)."
], ["Did I check `h(u) ≤ c(u,v) + h(v)` on **EVERY** directed edge?", "Use `max(h₁, h₂)`, NEVER `h₁ + h₂`!"]),

"ai-adversarial": E([
    ("NAT (3-Ply Pruned Leaf Count)", "Root MAX, children MIN₁ `[6, 12], [3, 9]` → MIN₁=9, sets **`α = 9`**. MIN₂ sees `[4, 2]→4` → **`β = 4 ≤ α = 9`** → **PRUNE `[11, 8]`!** Exact `2` leaves pruned!"),
    ("NAT (Root Minimax Value)", "Wait: MIN always picks `min`, MAX always picks `max`! Never average unless node is **Expectimax (chance node)**!"),
    ("MCQ (Best vs Worst Complexity)", "Full Minimax = **`O(b^m)`**. Alpha-Beta **worst** ordering = **`O(b^m)`**; **perfect** ordering = **`O(b^{m/2})`** (doubles searchable depth for free!)."),
    ("MCQ (Pruning Side Effects)", "Alpha-Beta **NEVER changes the root minimax value or optimal move**! (It only skips provably irrelevant branches!)"),
    ("MCQ (Monotonic Utility Transform)", "Applying strictly increasing `f(u) = 2u + 5` leaves Minimax choice unchanged; **Expectimax** needs **linear** (`au+b, a>0`) transforms only!")
], [
    "Cutoff condition: **`α ≥ β`**! Pass **`(α, β)` DOWN** to children; update **`α = max` at MAX**, **`β = min` at MIN**!",
    "Never pass `α, β` sideways to siblings from a child without going back through the parent!",
    "Reordering moves **best-first** achieves the `O(b^{m/2})` speedup!"
], ["Did I check **`α ≥ β`** (inclusive `≥`, NOT just `>`!) for pruning?", "Did I traverse **LEFT → RIGHT** in exact depth-first order?"]),

"ai-prop-logic": E([
    ("NAT (Truth-Table / Model Count)", "Formula `A ∨ B ∨ C` over `3` vars: `2³ = 8` rows; only `(F,F,F)` is false → **`7` models**! Over `4` vars (`A,B,C,D`), double to **`14`** models!"),
    ("MCQ (Tautology / Satisfiability)", "**Valid (Tautology):** true in ALL `2ⁿ` rows (`P ∨ ¬P`). **Satisfiable:** true in `≥1` row. **Unsatisfiable (Contradiction):** true in `0` rows (`P ∧ ¬P`). `α ⊨ β ⟺ (α ∧ ¬β)` is **unsatisfiable**!"),
    ("MCQ (Horn Clause Definition)", "A **Horn clause** is a disjunction of literals with **AT MOST `1` positive literal** (`¬A ∨ ¬B ∨ C ≡ A ∧ B → C`, or fact `C`, or goal `¬A ∨ ¬B`). Solvable in **linear `O(size)` time**!"),
    ("MSQ (CNF & Resolution)", "Eliminate `↔`, then `A→B ≡ ¬A∨B`, push `¬` inward (De Morgan), distribute `∨` over `∧`! **Resolution rule:** resolve **ONLY 1 complementary pair per step** (`(A∨B)` & `(¬A∨C)` ⇒ `(B∨C)` — never cancel 2 pairs at once!)."),
    ("MCQ (Implication Truth Trap)", "`False → False` and `False → True` are **BOTH `TRUE`** (vacuous truth — only `True → False` is `FALSE`!).")
], [
    "Trap: resolving `(A ∨ B)` with `(¬A ∨ ¬B)` cancels **1 pair at a time** → gives tautology `B ∨ ¬B` (NOT empty clause `□`!).",
    "DPLL / SAT solving is **NP-complete** in general; **2-SAT** and **Horn-SAT** are polynomial (**`P`**)!",
    "Soundness: every derived formula is entailed. Completeness: resolution refutation derives `□` iff KB `∧ ¬α` is unsatisfiable!"
], ["Did I cancel ONLY ONE literal pair per resolution step?", "Remember `at most 1 positive literal` for Horn clauses!"]),

"ai-fol": E([
    ("MCQ (English → FOL Translation)", "'Every student likes **some** book' = `∀x (Student(x) → ∃y (Book(y) ∧ Likes(x,y)))`! **Swap quantifiers** `∃y ∀x` = 'There is **one single** book every student likes' (much stronger!)."),
    ("MCQ (MGU Unification & Occurs)", "Unify `P(x, f(x))` and `P(a, f(a))` → `{x/a}` ✓. Unify `P(x, x)` and `P(y, f(y))` → substitute `x=y` ⇒ `y = f(y)` **FAILS Occurs Check** (infinite loop `f(f(f(...)))`!)!"),
    ("MCQ (Skolem Function Arity)", "When removing `∃y` in CNF conversion: **arity = number of enclosing `∀` quantifiers**! Inside `∀x ∀z ∃y`, replace `y` with **`f(x, z)`** (binary!); with no enclosing `∀`, replace with constant **`c`**!"),
    ("MCQ (Decidability Status)", "Propositional logic entailment = **Decidable** (NP-complete). First-Order Logic (FOL) entailment = **Semi-decidable** (halts YES if valid, may loop forever if invalid!)."),
    ("MCQ (Negating Nested Quantifiers)", "`¬(∀x ∃y P(x,y))` ≡ **`∃x ∀y ¬P(x,y)`** (flip every quantifier & negate inside!).")
], [
    "Always pair **`∀` with `→`** and **`∃` with `∧`** in English→FOL!",
    "Standardize apart variables before unifying two separate clauses (rename `x` in clause 2 to `x₁`!).",
    "Skolemization preserves **satisfiability** (equisatisfiable!), NOT strict logical equivalence!"
], ["Did I check the **Occurs Check** (`x` inside `f(x)`)?", "Does Skolem arity match count of enclosing `∀`s?"]),

"ai-bn-dsep": E([
    ("MSQ (Bayes-Ball d-Separation)", "Path `A → C ← B` (**collider**!): **unobserved `C`** blocks `A ⊥ B`! Observing `C` **OR any descendant `D` of `C`** **OPENS** the path (explaining away!). Chain `A→C→B` & Fork `A←C→B`: opposite!"),
    ("MSQ (Markov Blanket Set)", "`MB(X) = Parents(X) ∪ Children(X) ∪ Co-parents(X)` (**other parents of `X`'s children!**). Given `MB(X)`, `X` is conditionally independent of **every other node** in the entire network!"),
    ("NAT (CPT Parameter Count)", "Boolean BN: `A` (0 par → `1`), `B` (0 par → `1`), `C` (par `A,B` → `2²=4`), `D` (par `C` → `2¹=2`). Total independent params **`= 1+1+4+2 = 8`** (full joint needs `2⁴−1 = 15`!)."),
    ("NAT (Chain-Rule Joint Eval)", "Factorization: `P(X₁,...,Xₙ) = ∏ P(Xᵢ | Parents(Xᵢ))` — multiply local CPT lookups only!"),
    ("MCQ (Non-Adjacent Ancestors Trap)", "Co-parents share a child, so observing the child makes them **dependent** — forgetting **co-parents** in `MB(X)` is the #1 GATE AI trap!")
], [
    "For **`k`-valued** discrete node with `p` parents each taking `k` values: independent CPT params = **`k^p · (k − 1)`** (NOT `k^{p+1}`!).",
    "Bayes Net must be a **DAG** (directed **acyclic** graph — cycles forbidden!).",
    "Missing edge encodes conditional independence (`d`-sep implies conditional indep; exact reverse can fail in rare tuned CPTs)."
], ["Did I include **co-parents** in `Markov Blanket`?", "Did I test if a **descendant** of a collider is observed?"]),

"ai-ve": E([
    ("NAT (Intermediate Factor Size)", "Eliminate `B` from `f₁(A,B), f₂(B,C), f₃(B,D)` (all binary): multiply all factors mentioning `B` → intermediate table **`f(A,B,C,D)`** has **`2⁴ = 16`** entries (sum out `B` → `f_new(A,C,D)` size `8`)!"),
    ("NAT (Evidence Restriction Size)", "Setting evidence `E = true` **slices** every factor containing `E`, cutting its variable count by `1` (table size **halved** for binary `E`!)!"),
    ("MCQ (Order & Exactness)", "**Variable Elimination is ALWAYS EXACT** regardless of elimination order — order changes **only runtime/memory** (treewidth!), NOT the final answer!"),
    ("MCQ (Star Hub Trap / Barren Node)", "In a star graph `H → L₁, L₂, ..., L_{10}`: eliminating leaves **first** gives tiny `O(1)` factors; eliminating hub **`H` first** creates a giant **`2^{11} = 2048`** table! **Barren nodes** (unobserved leaves not in query) can be dropped immediately!"),
    ("NAT (Final Normalization)", "After eliminating all hidden vars, divide final unnormalized factor `ψ(Q)` by `∑_q ψ(q)` so query probs sum to **`1`**!")
], [
    "Factoring constant/outside factors **out of the `∑`** is the entire magic of VE!",
    "Finding the *optimal* elimination order is **NP-hard** (use min-fill or min-degree heuristic in practice).",
    "On polytrees (no undirected cycles), VE runs in **linear time**!"
], ["Did I **restrict evidence FIRST** before summing?", "Did I normalize at the very end?"]),

"ai-sampling": E([
    ("NAT (Likelihood Weight `w`)", "BN `Rain→Sprinkler→Wet`, evidence `Sprinkler=T, Wet=T`. Sample `Rain=T` from prior, **fix** evidence nodes: weight **`w = P(Sprinkler=T | Rain=T) × P(Wet=T | S=T, R=T)`** (product of **evidence** CPT probs only!)."),
    ("MCQ (Rejection Waste vs LW)", "**Rejection sampling** discards every sample contradicting evidence (dies exponentially when evidence is rare!). **Likelihood Weighting** keeps **100%** of samples (fixes evidence & reweights)!"),
    ("MCQ (LW Leaf Weakness)", "LW samples parents **ignoring downstream evidence** — so when evidence sits deep at the **leaves** (very unlikely given prior!), a few lucky samples hog `99%` of weight → **huge variance**!"),
    ("MCQ (Gibbs Conditioning Set)", "**Gibbs sampling** resamples one non-evidence variable `Xᵢ` at a time from **`P(Xᵢ | MarkovBlanket(Xᵢ))`** (exact local MCMC transition; accepts **100%** of proposals!)."),
    ("MCQ (Exactness in Limit)", "Prior, Rejection, Likelihood Weighting, and Gibbs are ALL **consistent** (converge to exact posterior as `N → ∞` — Gibbs needs burn-in!).")
], [
    "Trap: In LW, do **NOT** multiply query/hidden node CPT probs into `w` (they are already sampled from their conditional CPT!) — multiply **ONLY evidence nodes**!",
    "Normalize LW estimate: `P̂(Q=q | e) = Σ_{Q=q} wᵢ / Σ_{all} wᵢ`!",
    "Gibbs fails to converge (loses ergodicity) when CPTs contain **deterministic `0/1` probabilities**!"
], ["Did I multiply **ONLY evidence node** probabilities into `w`?", "In Gibbs, sample from **`P(Xᵢ | MB(Xᵢ))`** (incl. co-parents!)."]),
}

GA = {
"ga-grammar": E([
    ("MCQ (Proximity Concord)", "*Neither the professor nor the **students were** present.* vs *Neither the students nor the **professor was** present.* (Verb matches **nearest** subject!)."),
    ("MCQ (Prepositions & Articles)", "*She is **proficient in** SQL*, *complies **with** rules*, *abstained **from** voting*, ***an** honest engineer*, ***a** university*, ***an** SQL query* (`'es-cue-el'` starts with vowel sound!)."),
    ("MCQ (Conditional Tense)", "Type 2 (hypothetical): *If I **were** you, I **would** practice daily.* Type 3 (past unreal): *If he **had studied**, he **would have passed**.*"),
    ("MSQ/MCQ (Error Spotting)", "Watch redundant pairs: *'revert back'* → `revert`, *'repeat again'* → `repeat`, *'cousin brother'* → `cousin`, *'fewer water'* → **`less` water** (uncountable)!"),
    ("MCQ (Collective & Plural-Form Nouns)", "*Mathematics **is** fascinating.* *The news **is** good.* *One of my teammates **is** late.* (All singular!).")
], [
    "Cross out prepositional phrases (`of ..., along with ..., together with ...`) to expose the true subject instantly!",
    "**`fewer`** for countable items (`fewer bugs`); **`less`** for uncountable (`less memory`, `less time`).",
    "`A number of students **are**` (plural) vs `The number of students **is**` (singular)!"
], ["Did I say `'a/an'` aloud to hear the vowel SOUND?", "Check `One of + plural noun + SINGULAR verb`!"]),

"ga-vocab": E([
    ("MCQ (Double-Blank Polarity)", "*Although the model appeared **parochial** (`−`), its predictions proved remarkably **robust** (`+`).* (Contrast word `Although` flips polarity!)."),
    ("MCQ (Homophone Distinction)", "`affect` (verb: influence) vs `effect` (noun: result); `elicit` (draw out) vs `illicit` (illegal); `principal` (chief/head) vs `principle` (rule/law); `stationery` (pens) vs `stationary` (still!)."),
    ("MCQ (Synonym vs Antonym)", "Root check: `loquacious` (talkative) ↔ **`taciturn / laconic`** (brief/silent)! `alleviate` (ease) ↔ **`aggravate`** (worsen)! Always re-read whether prompt asks **CLOSEST** or **OPPOSITE**!"),
    ("MCQ (Idiom in Context)", "`bite the bullet` (face difficulty bravely), `cut corners` (skip quality to save cost), `throw in the towel` (quit), `once in a blue moon` (very rarely)."),
    ("MCQ (Subtle Connotation)", "`frugal` (smartly thrifty, `+`) vs `stingy / miserly` (negatively cheap, `−`); `confident` (`+`) vs `arrogant` (`−`).")
], [
    "Mnemonic: `stationERy` = pap**er**; `principLE` = ru**le**; `complEment` = compl**e**te!",
    "Test both blanks **separately** — 1 blank usually eliminates 2–3 choices immediately.",
    "Watch double-negatives / `'least likely'` wording!"
], ["Did I double-check `synonym` vs `antonym`?", "Did I test blank polarity (`+`/`−`) before picking words?"]),

"ga-rc": E([
    ("MCQ (4-Sentence Para-Jumble)", "Anchor the opener (contains full noun, NO `'It/This/However/Hence'`), lock 1 mandatory `Noun → Pronoun` pair (`'Backprop'` → `'This algorithm'`), place conclusion marker (`'Therefore/Ultimately'`) last!"),
    ("MCQ (Inference / Main Idea)", "Reject options containing extreme words (**`always, never, only, every, must`**) unless the passage states them literally!"),
    ("MCQ (Strengthen / Weaken)", "To **weaken** `'Coffee caused better scores'`: pick **confounder** (*'Top scorers already slept 8h while drinking coffee'*) or **reverse causation**!"),
    ("MCQ (Author's Tone)", "Academic passages are almost always **`analytical, objective, cautious, measured`** — rarely `furious, euphoric, sarcastic`!"),
    ("MCQ (Paragraph Summary)", "Best summary captures **both** the core premise AND the author's conclusion/twist — never just 1 supporting example!")
], [
    "Stick strictly to the passage — ignore outside facts even if personally true!",
    "Watch transition connectors: `Moreover/Furthermore` = same direction; `However/Yet/Nevertheless` = pivot!",
    "Eliminate out-of-scope distractors mentioning new concepts absent from the passage."
], ["Did I avoid extreme `'always/only/never'` options?", "Did I rely purely on passage evidence?"]),

"ga-di": E([
    ("NAT/MCQ (Valid vs Total Base)", "`40,000` enrolled, `20%` absent → `32,000` cast, `10%` invalid → **`28,800` valid**! Winner gets `55%` of **valid** = `15,840`, loser `45%` = `12,960` → margin `= 2,880`!"),
    ("NAT (Pie Degree ↔ `%`)", "Sector `108°` = `108/3.6 =` **`30%`**! If total budget is `₹50 lakh`, value `= ₹15 lakh`. Ratio of `72°` to `108°` = **`2 : 3`** (no total needed!)."),
    ("MCQ (`pp` vs Relative `%`)", "Pass rate jumps `40% → 50%`: absolute = **`+10 percentage points`**, relative = `(50−40)/40 =` **`+25%`**! (Huge option trap!)"),
    ("MCQ (Trend / 2D-3D Plot Reading)", "On a **log-scale y-axis**, equal vertical steps mean **equal multiplicative factors** (`10 → 100 → 1000`), straight line = **exponential growth**!"),
    ("NAT (Two-Pie Comparison Trap)", "2025 total `₹100 Cr` (R&D `20%` = `20 Cr`); 2026 total `₹150 Cr` (R&D `18%` = **`27 Cr`**)! Share dropped (`−2 pp`), **yet rupee spend ROSE `+35%`**!")
], [
    "Always read **chart axis units** (`thousands`, `crores`, `log scale`, **truncated y-axis**!).",
    "Compound Annual Growth Rate: `(End / Start)^{1/n} − 1` (NOT plain `(End−Start)/(n·Start)`!).",
    "Verify whether ratio compares **same pie** (totals cancel!) or **two different pies** (totals MUST multiply!)."
], ["Did I read `'of valid'` vs `'of total'` carefully?", "Did I check axis units & scale?"]),

"ga-arith": E([
    ("NAT (Trains / Boats / Pipes LCM)", "Train `180 m` at `72 km/h` (`= 20 m/s`) crossing `220 m` bridge: `(180+220)/20 =` **`20 s`**! Pipes `A=12h, B=18h, Leak=36h` (`LCM=36 → +3,+2,−1`): net `4/h → 9 h`!"),
    ("NAT (2-yr & 3-yr CI − SI)", "At `P = ₹10,000, r = 10%`: 2-yr `CI−SI = 10000(0.01) =` **`₹100`**; 3-yr `CI−SI = 100×(3 + 0.1) =` **`₹310`**!"),
    ("NAT (Units Digit & Trailing Zeros)", "Units digit of `7^2028`: `28 % 4 = 0 → 7⁴ = 2401` → **`1`**! Trailing zeros in `100!`: `20 + 4 =` **`24`**!"),
    ("NAT (Mixtures & Logs)", "Mix `30%` and `70%` acid to get `45%`: `(70−45):(45−30) = 25:15 =` **`5 : 3`**! Log: `log_4(64) = log_{2²}(2⁶) = 6/2 =` **`3`**!"),
    ("NAT (Successive % / Discount)", "Marked `+40%` above CP, then `25%` discount: `40 − 25 − (40×25)/100 = 15 − 10 =` **`+5%` profit**!")
], [
    "Always convert `km/h → m/s` by **`× 5/18`** (`36→10, 54→15, 72→20, 90→25, 108→30` — memorize this 5-pair table!).",
    "Divisible by `72` ⇔ divisible by **`8` AND `9`** (split into coprime factors!).",
    "In `log` equations, always plug solved `x` back to confirm every argument `> 0`!"
], ["Did I use `rem 0 → power 4` for units digit?", "Did I convert `km/h` to `m/s`?"]),

"ga-comb-geom": E([
    ("NAT (Inscribed + Tangent Kite)", "Tangents `PA, PB` from external `P`; point `C` on major arc has `∠ACB = 55°`: central `∠AOB = 110°`, **`∠APB = 180° − 110° = 70°`**!"),
    ("NAT (3D Volume/Area Scaling)", "Cube side increases `+20%` (`k = 1.2`): Surface area `×1.44` (**`+44%`**), Volume `×1.728` (**`+72.8%`**)! Melt sphere `R=6` into `r=2` spheres → `(6/2)³ =` **`27` spheres**!"),
    ("NAT (Euler `V−E+F=2` & Handshakes)", "Octahedron (`V=6, F=8`): `E = 6+8−2 = 12`! 10 teams single round-robin = `C(10,2) =` **`45` matches**! Decagon diagonals = `10×7/2 = 35`!"),
    ("NAT (Bounded Integer Partitions)", "Ways to seat 5 boys & 3 girls with **no 2 girls adjacent**: place 5 boys first (`5! = 120`), pick 3 of 6 gaps (`C(6,3)=20`), arrange girls (`3!=6`) → **`14,400`**!"),
    ("NAT (Circle Chord Power)", "Two chords intersect at `P`: `PA=4, PB=9, PC=6` ⇒ `PD = 4×9/6 =` **`6`**!")
], [
    "Common solid ratios (same `r, h=r`): **Cone : Hemisphere : Cylinder = `1 : 2 : 3`**!",
    "Longest rod inside `a×b×c` room = `√(a² + b² + c²)`!",
    "Equilateral triangle of side `a`: inradius `= a/(2√3)`, circumradius `= a/√3` (`R = 2r`!)."
], ["Did I square `k` for Area and cube `k` for Volume?", "Did I use `n(n−3)/2` for diagonals?"]),

"ga-stat-prob": E([
    ("NAT (Harmonic Round-Trip Speed)", "Travel `d` at `30 km/h`, return `d` at `60 km/h`: avg `= 2(30)(60)/90 =` **`40 km/h`** (strictly `< 45`!). Equal *time* at `30, 60` → **`45 km/h`**!"),
    ("NAT (Deviation Mean / Weighted)", "Mean of 8 numbers is `50`. Entry `34` misread as `58` (`+24` too high): true mean `= 50 − 24/8 =` **`47`**!"),
    ("NAT (2-Set & 3-Set Venn)", "`U=100, A=55, B=45, C=40, AB=20, BC=15, CA=10, ABC=5`: union `= 140−45+5 = 100` (`0` neither!). Exact **two** `= (20+15+10) − 3(5) =` **`30`**!"),
    ("MCQ/NAT (2-Dice / Coins / Cards)", "Two fair dice: `P(sum = 8) = 5/36` (`2+6, 3+5, 4+4, 5+3, 6+2`); peak sum **`7`** (`6/36 = 1/6`). Standard 52 cards: `P(King or Heart) = (4+13−1)/52 = 16/52 = 4/13`!"),
    ("NAT (At Least One Six)", "Roll 3 fair dice: `P(≥1 six) = 1 − (5/6)³ = 1 − 125/216 = 91/216 ≈ 0.4213`!")
], [
    "2-dice sum counts: symmetric pyramid `2→1, 3→2, 4→3, 5→4, 6→5, 7→6, 8→5, ..., 12→1`!",
    "3-set Venn **'exact two'** subtracts **`3 × |A∩B∩C|`** (NOT `1×` or `2×`!).",
    "Weighted mean ALWAYS leans closer to the larger group."
], ["Did I subtract `3·|A∩B∩C|` for 'exact two'?", "Equal distance → HM; Equal time → AM!"]),

"ga-logic": E([
    ("MCQ (Syllogism Conclusion)", "'All cats are mammals. Some mammals fly.' Can we conclude 'Some cats fly'? **NO!** (Draw flying mammals disjoint from cats — disproved in 2 seconds!)."),
    ("MCQ (`only if` / Contrapositive)", "`A unless B` ≡ `¬B → A`! `A only if B` ≡ `A → B` ≡ `¬B → ¬A`! **`A if B`** ≡ `B → A`!"),
    ("MCQ (Word / Number Analogy)", "`2 : 10 :: 3 : ?` test `n³ + n`: `2³+2=10` → **`3³+3 = 30`**! Always check both pattern AND exact option fit (`n²+6` gives `15`)."),
    ("MCQ (Knights & Knaves / Truth-Liar)", "A says *'At least one of us is a Knave.'* If A=Knave → statement TRUE (contradiction!). So **A=Knight**, forcing **B=Knave**!"),
    ("MCQ (Assumption vs Conclusion)", "Valid assumption is **unstated yet REQUIRED** for argument to survive — apply the **Negation Test**: negate the option; if the argument collapses, it's the assumption!")
], [
    "Test every syllogism with **2 opposite minimal Venn diagrams** (nested vs barely overlapping) — catches fake `'must follow'` traps!",
    "Mnemonic: `'X **only if** Y'` puts arrow `X → Y`; `'X **if** Y'` puts arrow `Y → X`!",
    "No `All` follows from two `Some` premises!"
], ["Did I reverse the arrow on `if` vs `only if`?", "Did I try a counterexample Venn diagram?"]),

"ga-num-rel": E([
    ("NAT (Clock Angle & Coincidence)", "At `10:10`: `|300 − 55| = 245°` → fold `360 − 245 =` **`115°`**! First coincide after `3:00`: `M = 60(3)/11 = 16⁴/₁₁ min`!"),
    ("MCQ/NAT (Calendar Day-of-Week)", "`Feb 14, 2027` = **Sunday**. `2028` is **leap** (366 days, `+2` odd days; **DOES** cross Feb 29 between Feb 14 '27 & Feb 14 '28? **NO**! Feb 29, 2028 is AFTER Feb 14!) → `Feb 14, 2028` = **Monday** (`+1`), `Feb 14, 2029` = **Wednesday** (`+2`)!"),
    ("NAT (Pigeonhole Worst Case)", "Unequal box: `7` red, `5` green, `2` blue balls. Min to guarantee **`3` BLUE**? Impossible (only `2`!). Min to guarantee **`3` GREEN**: `7 + 2 + 3 =` **`12`**!"),
    ("MCQ (Seating / Direction / Blood)", "Blood relation: *'His mother is the only daughter of my father.'* (Male speaker): `'only daughter of my father'` = speaker's **sister** → person is speaker's **nephew**!"),
    ("NAT (Coding-Decoding Shift)", "Position letters `A=1..Z=26` (`EJOTY = 5,10,15,20,25`!): `CAT → 3,1,20` shifted `+2` → `ECV`!")
], [
    "Calendar trap: verify whether **`Feb 29`** actually falls **STRICTLY BETWEEN** start date and end date!",
    "Clock mirror image: subtract from **`11:60`** (for `12:xx`, use **`23:60`**!).",
    "In **facing outward** circular seating, left and right flip opposite to facing center!"
], ["Did I fold clock angle `> 180°` via `360 − θ`?", "Did I check if Feb 29 lies BETWEEN the two dates?"]),

"ga-spatial": E([
    ("NAT (Painted Cube / Cuboid)", "Cuboid **`5 × 4 × 3`** (`60` unit cubes): `0`-face `= 3×2×1 = 6`; `1`-face `= 2(6+3+2) = 22`; `2`-face `= 4(5+4+3−6) = 24`; `3`-face `= 8`. Verify **`6+22+24+8 = 60`** ✓!"),
    ("MCQ (Paper Folding & Punch)", "Fold square diagonally twice (4 triangular layers), snip 1 vertex **away** from center → check exact symmetric mirror reflection across BOTH diagonal creases!"),
    ("MCQ (Rotation vs Mirroring)", "Pick 3 distinct points `P→Q→R` on shape: if `CW` stays `CW` → **Rotation**; if `CW` flips **`CCW`** → **Mirror / Reflection**!"),
    ("MCQ (Cube Net / 2D-3D Views)", "On a standard die (`1↔6, 2↔5, 3↔4`), two opposite faces can **NEVER** touch on a corner view (e.g., seeing `2` and `5` simultaneously on an adjacent view is impossible!)."),
    ("NAT (Hidden Stacked Cubes)", "Count isometric stacks **column-by-column** (`height × 1`), multiplying visible roof height by 1 for each `(row, col)` footprint — never eyeball total faces!")
], [
    "Check **`3f + 2f + 1f + 0f == a·b·c`** on EVERY painted cube/cuboid problem!",
    "A hole punched **right on a fold crease** merges 2 mirrored halves into **1** single hole!",
    "For cube nets, skip 1 square in a straight row for opposite pairs; remaining two side flaps are ALWAYS opposite!"
], ["Did my painted cube/cuboid counts sum to `a·b·c`?", "Did I track CW vs CCW orientation to catch mirrors?"]),
}

def dump(code, data):
    path = OUT / f"{code.lower()}.js"
    js = "window.GATE_ATLAS_EXTRA = window.GATE_ATLAS_EXTRA || {}; Object.assign(window.GATE_ATLAS_EXTRA, " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ");\n"
    path.write_text(js, encoding="utf-8")
    print(f"  {code}: {len(data)} topics | {sum(len(v['varExamples']) for v in data.values())} varExamples | {path.stat().st_size/1024:.1f} KB")

assert len(ML) == 16 and len(AI) == 8 and len(GA) == 10
dump("ML", ML)
dump("AI", AI)
dump("GA", GA)
print("PART 3 DONE: 34 topics!")
