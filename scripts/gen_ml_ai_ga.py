"""
GATE 2027 DA Practice Bank Generator — Part 3:
Sections 6 (ML), 7 (AI), 8 (GA) — exactly 100 verified questions each (300 total).
"""
import json, math, random, heapq
from collections import deque
import numpy as np

RNG = random.Random(202703)

def shuffle_mcq(options_with_flag, rng):
    items = list(options_with_flag)
    rng.shuffle(items)
    letters = ['A', 'B', 'C', 'D']
    ci = [i for i, (_, ok) in enumerate(items) if ok]
    assert len(ci) == 1, f"Bad MCQ: {items}"
    return [t for t, _ in items], letters[ci[0]]

def make_q(qid, sec, subtopic, diff, qtype, marks, prompt, options, answer, solution, angle, trick):
    return {
        "id": qid, "section": sec, "subtopic": subtopic, "difficulty": diff,
        "type": qtype, "marks": marks, "prompt": prompt, "options": options,
        "answer": answer, "solution": solution, "pattern_angle": angle, "hidden_trick": trick,
    }

# ==============================================================================
# SECTION 6: MACHINE LEARNING (100 Qs)
# ==============================================================================
def gen_section6():
    sec = "Machine Learning"
    qs = []
    idx = 1
    def add(sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick):
        nonlocal idx
        qs.append(make_q(f"ML-{idx:03d}", sec, sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick))
        idx += 1

    # 1. Regression: Simple, Multiple & Ridge / Lasso (14 Qs)
    ols_cases = [
        ([(-1, 1), (2, -5), (3, 5)], "no intercept"),
        ([(1, 2), (2, 3), (3, 5)], "no intercept"),
        ([(1, 1), (2, 3), (4, 5)], "no intercept"),
    ]
    for pts, _ in ols_cases:
        num = sum(x*y for x, y in pts); den = sum(x*x for x, y in pts)
        w = num / den
        add("Linear & Ridge Regression", "GATE Level", "NAT", 1,
            f"Fit a line through the origin $y = wx$ by minimizing squared error $\\sum (y_i - wx_i)^2$ on points `{pts}`. Find the optimal $w^*$. (Round to three decimal places)",
            [], f"{w:.3f}", f"$w^* = \\frac{{\\sum x_i y_i}}{{\\sum x_i^2}} = \\frac{{{num}}}{{{den}}} = {w:.6f} \\approx {w:.3f}$.",
            "Origin-constrained OLS (2025 Q.34)", "Zero intercept ⇒ drop $\\bar{x}, \\bar{y}$! Never blindly use Cov/Var!")
    for pts in [[(1,2),(2,4),(3,5),(4,7)], [(0,1),(1,3),(2,4),(3,6)]]:
        xs = np.array([p[0] for p in pts], float); ys = np.array([p[1] for p in pts], float)
        xm, ym = xs.mean(), ys.mean()
        b1 = float(((xs-xm)*(ys-ym)).sum() / ((xs-xm)**2).sum())
        b0 = float(ym - b1*xm)
        add("Linear & Ridge Regression", "GATE Level", "NAT", 2,
            f"Fit simple linear regression $y = \\beta_0 + \\beta_1 x$ with OLS on `{pts}`. Compute $\\beta_0 + \\beta_1$ (i.e., predicted $\\hat{{y}}$ at $x=1$). (Round to two decimal places)",
            [], f"{b0 + b1:.2f}", f"$\\beta_1 = \\frac{{\\mathrm{{Cov}}(x,y)}}{{\\mathrm{{Var}}(x)}} = {b1:.4f}$, $\\beta_0 = \\bar{{y}} - \\beta_1\\bar{{x}} = {b0:.4f}$. So $\\hat{{y}}(1) = {b0+b1:.2f}$.",
            "OLS slope + intercept", "The OLS line ALWAYS passes through $(\\bar{x}, \\bar{y})$!")
    for w_ols, lam in [(3.0, 1.2), (5.0, 2.0), (1.0, 1.5)]:
        w_lasso = math.copysign(max(abs(w_ols) - lam, 0.0), w_ols)
        w_ridge = w_ols / (1.0 + lam)
        opts, ans = shuffle_mcq([
            (f"({w_lasso:.2f}, {w_ridge:.2f})", True),
            (f"({w_ridge:.2f}, {w_lasso:.2f})", False),
            (f"({w_lasso:.2f}, {w_lasso:.2f})", False),
            (f"({w_ols/(1+lam):.2f}, {max(w_ols-lam/2,0):.2f})", False),
        ], RNG)
        add("Linear & Ridge Regression", "GATE Level", "MCQ", 2,
            f"In 1D orthonormal regression with $w_{{\\text{{OLS}}}} = {w_ols}$ and $\\lambda = {lam}$, minimize $J_{{L1}}(w)=\\frac{{1}}{{2}}(w-w_{{\\text{{OLS}}}})^2+\\lambda|w|$ and $J_{{L2}}(w)=\\frac{{1}}{{2}}(w-w_{{\\text{{OLS}}}})^2+\\frac{{\\lambda}}{{2}}w^2$. Find $(w^*_{{L1}},\\; w^*_{{L2}})$.",
            opts, ans, f"Soft-thresholding: $w^*_{{L1}}=\\mathrm{{sign}}(w)\\max(|w|-\\lambda,0)={w_lasso:.2f}$. Ridge: $w^*_{{L2}}=w/(1+\\lambda)={w_ridge:.2f}$.",
            "Lasso vs Ridge 1D closed form", "Notice when $|w_{{\\text{{OLS}}}}| \\le \\lambda$, **Lasso sets $w=0$ exactly** while Ridge only shrinks toward 0!")
    # Ridge + MAE hybrid (2026 Q.55 style!)
    for (w0, w1, x0, x1, lam_r) in [(-3, 4, 1, 2, 0.20), (2, -1, 3, 1, 0.10)]:
        yp = w0*x0 + w1*x1; yt = x0 + x1
        mae = abs(yp - yt)
        l2_sq = w0**2 + w1**2
        tot = mae + lam_r * l2_sq
        add("Linear & Ridge Regression", "Challenge", "NAT", 2,
            f"A linear Ridge model computes $\\hat{{y}} = w^T x$ with $w=[{w0},{w1}]^T$, $x=[{x0},{x1}]^T$, true $y = x_1 + x_2$, MAE loss $|\\hat{{y}} - y|$, and squared-$L_2$ penalty ${lam_r}\\|w\\|_2^2$. Compute the total regularized loss for this instance. (Two decimal places)",
            [], f"{tot:.2f}", f"$\\hat{{y}}={yp}, y={yt} \\implies \\mathrm{{MAE}}={mae}$. $\\|w\\|_2^2 = {w0}^2+{w1}^2={l2_sq}$. Total $= {mae} + {lam_r}({l2_sq}) = {tot:.2f}$.",
            "Custom loss + regularizer (2026 Q.55)", "Always read whether the penalty uses $\\|w\\|_2^2$ or $\\|w\\|_2$ and whether data loss is MSE or MAE!")
    add("Linear & Ridge Regression", "Foundation", "MSQ", 1,
        "Which statements about **Ridge Regression** ($L_2$-regularized OLS) is/are TRUE?",
        ["Increases bias slightly while typically reducing prediction variance.",
         "Guarantees $(X^T X + \\lambda I)$ is invertible for any $\\lambda > 0$, even when $d > n$.",
         "Usually produces exact zeros in parameter weights (automatic feature selection).",
         "Generally should NOT penalize the intercept term $b$."],
        ["A", "B", "D"], "(C) describes **Lasso** ($L_1$ diamond corners), NOT Ridge ($L_2$ smooth sphere)!",
        "Ridge properties (2026 Q.37)", "Ridge handles multicollinearity & $d>n$ by adding $\\lambda I \\succ 0$!")
    add("Linear & Ridge Regression", "GATE Level", "MCQ", 1,
        "In multiple linear regression $y = X\\beta + \\varepsilon$, the OLS closed form $\\hat{\\beta} = (X^T X)^{-1} X^T y$ exists uniquely if and only if:",
        ["$X$ has full column rank ($\\mathrm{rank}(X) = d$).", "$X$ has full row rank.", "$n < d$.", "$y$ is standardized."], "A",
        "$X^T X$ is invertible iff $\\mathrm{null}(X) = \\{0\\} \\iff \\mathrm{rank}(X) = d$ (requires $n \\ge d$ and no collinear features).",
        "OLS uniqueness precondition", "Collinear features or $d > n \\implies$ singular $X^T X \\implies$ switch to Ridge or pseudoinverse!")
    add("Linear & Ridge Regression", "GATE Level", "MCQ", 1,
        "What is the **hat matrix** $H = X(X^T X)^{-1} X^T$ in OLS regression?",
        ["Symmetric and idempotent orthogonal projection onto $\\mathrm{col}(X)$.",
         "Always invertible.",
         "Skew-symmetric.",
         "Always has trace equal to $n$."], "A",
        "$H^T = H$, $H^2 = H$, $\\mathrm{trace}(H) = \\mathrm{rank}(X) = p$ (effective degrees of freedom!).",
        "Hat matrix = projection matrix", "Residuals $e = (I - H)y$ are orthogonal to predictions $\\hat{y} = Hy$!")

    # 2. Logistic Regression & Classification / Disc vs Gen (12 Qs)
    add("Logistic Reg & Classifiers", "GATE Level", "MSQ", 2,
        "For binary logistic regression with $L_2$-regularized negative log-likelihood $L(w,b) = -\\sum [y_i\\ln\\hat{p}_i + (1-y_i)\\ln(1-\\hat{p}_i)] + \\frac{\\lambda}{2}\\|w\\|_2^2$:",
        ["Single-sample gradient w.r.t. $w$ is $(\\hat{p} - y)x + \\lambda w$.",
         "With $\\lambda = 0$, $L$ is strictly convex for every dataset.",
         "With $\\lambda > 0$ and fixed $b$, $L$ is strictly convex with a unique finite $w^*$.",
         "On strictly linearly separable data with $\\lambda = 0$, $\\|(w,b)\\| \\to \\infty$ as $L \\to 0$."],
        ["A", "C", "D"], "Hessian $X^T D X$ is only PSD (not strictly PD) when $X$ is rank-deficient, so (B) is False!",
        "Logistic regression convexity & divergence", "Why L2 regularization stops logistic weights from blowing up on separable data!")
    for z_lr in [0.0, 1.0, -1.0]:
        p_lr = 1 / (1 + math.exp(-z_lr))
        add("Logistic Reg & Classifiers", "Foundation", "NAT", 1,
            f"In binary logistic regression, a sample has logit $w^T x + b = {z_lr}$. Compute the predicted probability $\\hat{{p}} = P(y=1\\mid x)$. (Round to three decimal places)",
            [], f"{p_lr:.3f}", f"$\\sigma({z_lr}) = 1/(1+e^{{{-z_lr}}}) = {p_lr:.3f}$. (Recall: $\\sigma(0)=0.5$, decision boundary is $w^T x + b = 0$!)",
            "Logit to probability", "Linear in log-odds: $\\ln\\frac{\\hat{p}}{1-\\hat{p}} = w^T x + b$!")
    # Binary cross entropy loss
    for y_t, p_t in [(1, 0.8), (0, 0.9), (1, 0.1)]:
        bce = -(y_t*math.log(p_t) + (1-y_t)*math.log(1-p_t))
        add("Logistic Reg & Classifiers", "Foundation", "NAT", 1,
            f"Compute the binary cross-entropy loss $-[y\\ln\\hat{{p}} + (1-y)\\ln(1-\\hat{{p}})]$ (natural log) when $y={y_t}$ and $\\hat{{p}}={p_t}$. (Round to three decimal places)",
            [], f"{bce:.3f}", f"Loss $= -\\ln({p_t if y_t==1 else 1-p_t:.1f}) = {bce:.3f}$ — confident wrong predictions incur huge penalty!",
            "Cross-entropy calculation", "Watch natural log $\\ln$ (nats) vs $\\log_2$ (bits)!")
    add("Logistic Reg & Classifiers", "Foundation", "MCQ", 1,
        "Which pairing correctly classifies **Generative**, **Discriminative**, and **Unsupervised Dim. Reduction**?",
        ["Naive Bayes; Logistic Regression; PCA",
         "Logistic Regression; Naive Bayes; PCA",
         "SVM; Naive Bayes; k-Medoid",
         "Naive Bayes; PCA; Logistic Regression"], "A",
        "Generative models $P(x|y)P(y)$ (Naive Bayes, LDA, GMM); Discriminative models $P(y|x)$ or boundary (LogReg, SVM); PCA reduces dimensions (2024 Q.18).",
        "Model taxonomy (2024 Q.18, 2026 Q.23)", "Generative can *sample* new $x$; discriminative focuses directly on the decision boundary!")
    add("Logistic Reg & Classifiers", "GATE Level", "MSQ", 2,
        "For the nearest-centroid binary classifier assigning `red` if $f(x) = \\|\\mu_{\\text{red}} - x\\|_2^2 - \\|\\mu_{\\text{green}} - x\\|_2^2 < 0$ (else `green`), which statements is/are TRUE?",
        ["The quadratic $\\|x\\|^2$ terms cancel, so $f(x) = w^T x + b$ is linear in $x$.",
         "The decision boundary is the perpendicular bisector hyperplane between $\\mu_{\\text{red}}$ and $\\mu_{\\text{green}}$.",
         "$x = 0$ is assigned `red` if $\\|\\mu_{\\text{red}}\\| < \\|\\mu_{\\text{green}}\\|$.",
         "$f(x)$ is a strictly quadratic polynomial in $x$."],
        ["A", "B", "C"], "$\\|\\mu_r - x\\|^2 - \\|\\mu_g - x\\|^2 = 2(\\mu_g - \\mu_r)^T x + (\\|\\mu_r\\|^2 - \\|\\mu_g\\|^2)$ — strictly linear (2025 Q.55)!",
        "Squared-distance cancellation (2025 Q.55)", "Same reason LDA (equal $\\Sigma$) is linear while QDA (unequal $\\Sigma$) is quadratic!")
    add("Logistic Reg & Classifiers", "GATE Level", "MCQ", 1,
        "In **Linear Discriminant Analysis (LDA)** vs **QDA**, LDA assumes that all classes share:",
        ["Identical covariance matrix $\\Sigma_k = \\Sigma$ (Gaussian class-conditionals)",
         "Diagonal identity covariance only",
         "Equal prior probabilities $\\pi_k = 1/K$",
         "Zero mean vectors"], "A",
        "Shared $\\Sigma$ cancels the quadratic term $x^T \\Sigma^{-1} x$, yielding linear decision boundaries!",
        "LDA vs QDA covariance assumption", "Unequal $\\Sigma_k$ keeps $x^T \\Sigma_k^{-1} x \\implies$ quadratic boundary (QDA)!")
    add("Logistic Reg & Classifiers", "GATE Level", "MCQ", 1,
        "In **Fisher's Linear Discriminant** maximizing $J(u) = \\frac{u^T S_B u}{u^T S_W u}$ (with non-singular $S_W$), the optimal vector $u^*$ satisfies:",
        ["$S_W^{-1} S_B u^* = \\lambda u^*$", "$S_W u^* = \\lambda S_B u^*$", "$S_B S_W u^* = \\lambda u^*$", "$S_W S_B^{-1} u^* = \\lambda u^*$"], "A",
        "Setting $\\nabla_u J(u) = 0$ yields $S_B u^* = \\lambda S_W u^* \\implies S_W^{-1} S_B u^* = \\lambda u^*$ (2024 Q.22)!",
        "Generalized eigenproblem (2024 Q.22)", "For 2 classes, $S_B = (\\mu_1-\\mu_2)(\\mu_1-\\mu_2)^T$ has rank 1, so $u^* \\propto S_W^{-1}(\\mu_1 - \\mu_2)$!")
    add("Logistic Reg & Classifiers", "GATE Level", "MCQ", 1,
        "What is the maximum number of discriminative projection directions extracted by multi-class Fisher LDA for $C = 5$ classes in $d = 50$ dimensions?",
        ["4", "5", "50", "49"], "A",
        "$\mathrm{rank}(S_B) \\le C - 1 = 4$ (because $C$ class means lie in at most a $(C-1)$-dimensional affine subspace!).",
        "LDA dimension ceiling $C-1$", "LDA can project to at most $\\min(d, C - 1)$ axes — never $d$ when $C < d$!")

    # 3. Naive Bayes & k-NN (10 Qs)
    for K_feat, C_cls in [(5, 2), (10, 2), (4, 3)]:
        # Params: (C-1) priors + C * K * (2-1) conditionals (for binary features)
        n_par = (C_cls - 1) + C_cls * K_feat
        add("Naive Bayes & k-NN", "GATE Level", "NAT", 1,
            f"For a ${C_cls}$-class **Naive Bayes** classifier with ${K_feat}$ **binary** input features, how many **independent** parameters must be estimated? (Answer in integer)",
            [], str(n_par), f"Class priors: ${C_cls-1}$ (sum to 1). Per class, ${K_feat}$ Bernoulli params ($\\theta_{{jk}}$). Total $= ({C_cls}-1) + {C_cls}\\cdot{K_feat} = {n_par}$. (Contrast full joint: $({C_cls}-1) + {C_cls}(2^{{{K_feat}}}-1)$!)",
            "Naive Bayes vs full joint params (2024 Q.20)", "Naive Bayes is **linear** in $K$ ($CK + C - 1$); full Bayes is **exponential** ($C(2^K-1) + C-1$)!")
    for (py1, px_y1, px_y2) in [(1/3, 3/4, 1/4), (0.4, 0.7, 0.2), (0.2, 0.8, 0.4)]:
        py2 = 1 - py1
        j1 = py1 * px_y1; j2 = py2 * px_y2
        p_err = min(j1, j2) / (j1 + j2)
        add("Naive Bayes & k-NN", "GATE Level", "NAT", 2,
            f"In a 2-class Naive Bayes classifier with $P(y_1)={py1:.2f}$, $P(y_2)={py2:.2f}$, $P(x|y_1)={px_y1:.2f}$, $P(x|y_2)={px_y2:.2f}$, compute the Bayes-optimal **probability of misclassifying $x$**. (Round to two decimal places)",
            [], f"{p_err:.2f}", f"Posterior numerators: $j_1={j1:.4f}, j_2={j2:.4f}$. Bayes predicts the argmax class, so error probability $= \\frac{{\\min(j_1,j_2)}}{{j_1+j_2}} = {p_err:.4f} \\approx {p_err:.2f}$.",
            "Bayes error rate at point $x$ (2025 Q.35)", "Optimal classifier error at $x$ is simply $1 - \\max_c P(y_c|x)$!")
    add("Naive Bayes & k-NN", "Foundation", "MCQ", 1,
        "Why is **Laplace (add-1) smoothing** applied in discrete Naive Bayes?",
        ["To prevent a single unseen feature value ($P(x_j|y)=0$) from collapsing the entire class posterior product to $0$.",
         "To reduce feature dimensionality.",
         "To convert Naive Bayes into a discriminative model.",
         "To speed up matrix inversion."], "A",
        "Zero frequency in training zeros out the product $\\prod_j P(x_j|y)$ regardless of all other features!",
        "Zero-probability trap", "Formula with $V$ values for feature $j$: $\\frac{\\text{count}+\\alpha}{N_c + \\alpha V}$.")
    add("Naive Bayes & k-NN", "Foundation", "MSQ", 1,
        "Which statements about **$k$-Nearest Neighbors ($k$-NN)** is/are TRUE?",
        ["$k = 1$ yields zero training error (assuming distinct points with consistent labels) but high variance.",
         "Increasing $k$ toward $n$ decreases variance and increases bias (eventually predicting the majority class everywhere).",
         "Feature scaling (standardization) is unnecessary for Euclidean $k$-NN.",
         "$k$-NN is a lazy (non-parametric) learner with $O(1)$ training work and slow query-time distance scans."],
        ["A", "B", "D"], "(C) False: unscaled features with huge numeric range completely dominate Euclidean distance!",
        "k-NN bias-variance & scaling", "Always scale features for distance-based methods: **k-NN, k-Means, SVM, PCA**!")
    add("Naive Bayes & k-NN", "GATE Level", "NAT", 2,
        "Training points: Circles at `(1,1)` and `(1,2)`; Squares at `(2,3)`, `(3,2)`, `(3,3)`. Using Euclidean distance, what is the **minimum odd $k$** for which query point `(2,1)` is classified as **Square**? (Answer in integer)",
        [], "5", "Distances from `(2,1)`: `(1,1)→1` (C), `(1,2)→√2` (C), `(3,2)→√2` (S), `(2,3)→2` (S), `(3,3)→√5` (S). At $k=1$: 1C vs 0S → C; $k=3$: 2C vs 1S → C; $k=5$: 2C vs 3S → **Square**!",
        "k-NN distance ranking (2024 Q.63)", "Compare **squared** Euclidean distances to skip taking square roots!")
    add("Naive Bayes & k-NN", "GATE Level", "MCQ", 1,
        "As the dimension $d$ grows very large (Curse of Dimensionality), what happens to pairwise Euclidean distances for $k$-NN on uniform points in $[0,1]^d$?",
        ["The ratio $(d_{\\max} - d_{\\min})/d_{\\min}$ approaches $0$ (all neighbors appear nearly equidistant).",
         "Distances concentrate at $0$.",
         "$k$-NN needs exponentially fewer samples.",
         "Bias always drops to $0$."], "A",
        "High-dimensional volume concentrates in thin shells near boundaries; nearest and farthest points become nearly indistinguishable.",
        "Curse of dimensionality", "Reason PCA/feature selection matters before k-NN in high $d$!")

    # 4. SVM & Perceptron & Linear Separability (12 Qs)
    add("SVM & Perceptron", "GATE Level", "MSQ", 2,
        "Hard-margin linear SVM is trained on Class `+1`: `{(2,0), (0,2), (2,2)}` and Class `-1`: `{(0,0)}`. Which statements is/are TRUE?",
        ["The number of support vectors is $3$: `(0,0), (2,0), (0,2)`.",
         "The optimal separator is $x_1 + x_2 - 1 = 0$ (i.e., $w=[1,1]^T, b=-1$).",
         "The total margin width between the two supporting hyperplanes is $2/\\|w\\|_2 = \\sqrt{2}$.",
         "Point `(2,2)` is a support vector."],
        ["A", "B", "C"], "Check margins $y_i(x_1+x_2-1)$: `(0,0)→+1`, `(2,0)→+1`, `(0,2)→+1` (active SVs!), `(2,2)→+3 > 1` (NOT SV!). $\\|w\\|=\\sqrt{2} \\implies \\text{margin } 2/\\|w\\| = \\sqrt{2}$ (2025 Q.53)!",
        "Hard-margin SVM geometry (2025 Q.53)", "Always verify $y_i(w^T x_i + b) \\ge 1$ with **equality** strictly on support vectors!")
    for wx, wy in [(3, 4), (1, 1), (6, 8)]:
        nm = math.hypot(wx, wy)
        add("SVM & Perceptron", "Foundation", "NAT", 1,
            f"A canonical hard-margin SVM has weight vector $w = [{wx}, {wy}]^T$. What is the geometric **margin width** (total distance between the $+1$ and $-1$ gutters) $2/\\|w\\|_2$? (Round to two decimal places)",
            [], f"{2/nm:.2f}", f"$\\|w\\|_2 = \\sqrt{{{wx}^2+{wy}^2}} = {nm:.4f}$, total margin $= 2/\\|w\\|_2 = {2/nm:.2f}$ (half-margin $= 1/\\|w\\|_2 = {1/nm:.2f}$).",
            "Total margin vs half-margin trap", "Read carefully: distance from boundary to SV is $1/\\|w\\|$; distance between opposing SVs is **$2/\\|w\\|$**!")
    for C_val, slack_sum, wx, wy in [(1.0, 2.5, 3, 4), (2.0, 1.5, 0, 2)]:
        obj = 0.5*(wx**2 + wy**2) + C_val * slack_sum
        add("SVM & Perceptron", "Challenge", "NAT", 2,
            f"In a soft-margin SVM minimizing $\\frac{{1}}{{2}}\\|w\\|_2^2 + C \\sum_i \\xi_i$, if $w=[{wx},{wy}]^T$, $C={C_val}$, and $\\sum_i \\xi_i = {slack_sum}$, compute the objective value. (Two decimal places)",
            [], f"{obj:.2f}", f"$\\frac{{1}}{{2}}({wx**2+wy**2}) + {C_val}({slack_sum}) = {obj:.2f}$.",
            "Soft-margin SVM primal loss", "Small $C$ = wide margin, tolerates violations; large $C \\to \\infty$ recovers hard-margin SVM!")
    add("SVM & Perceptron", "GATE Level", "MCQ", 1,
        "Which point violates the SVM margin **AND** is misclassified (for hinge loss $\\xi_i = \\max(0, 1 - y_i f(x_i))$)?",
        ["$\\xi_i > 1$", "$0 < \\xi_i < 1$", "$\\xi_i = 0$", "$\\xi_i = 1$"], "A",
        "$\\xi_i = 0$: outside/on margin (correct); $0 < \\xi_i < 1$: inside margin but correct side; $\\xi_i = 1$: on hyperplane; **$\\xi_i > 1$**: wrong side (misclassified!).",
        "Hinge loss slack regimes", "Memorize the 4 zones: `0`, `(0,1)`, `1`, `>1`!")
    add("SVM & Perceptron", "GATE Level", "MCQ", 1,
        "In the Perceptron update $w_{\\text{new}} = w_{\\text{old}} + y_n x_n,\\; b_{\\text{new}} = b_{\\text{old}} + y_n$ after misclassifying $(x_n, y_n)$ with $y_n=+1$ ($f_{\\text{old}}(x_n) < 0$), how does $f_{\\text{new}}(x_n)$ compare to $f_{\\text{old}}(x_n)$?",
        ["Strictly greater ($f_{\\text{new}}(x_n) = f_{\\text{old}}(x_n) + \\|x_n\\|_2^2 + 1$)",
         "Strictly smaller", "Equal", "Depends on the sign of $b$"], "A",
        "$w_{\\text{new}}^T x_n + b_{\\text{new}} = f_{\\text{old}}(x_n) + \\|x_n\\|^2 + 1 > f_{\\text{old}}(x_n)$ always (2025 Q.22)!",
        "Perceptron monotonicity (2025 Q.22)", "Every mistake pushes the score strictly toward the true sign $y_n$!")
    add("SVM & Perceptron", "GATE Level", "MSQ", 1,
        "Which classic boolean functions on $\\{0, 1\\}^2$ are **linearly separable**?",
        ["AND", "OR", "NAND", "XOR"],
        ["A", "B", "C"], "XOR puts `(0,0),(1,1)` on one diagonal and `(0,1),(1,0)` on the other — no single line separates them!",
        "XOR non-separability (2024 Q.53)", "Quick 2D separability check: can the convex hulls of the two classes intersect? **Disjoint convex hulls $\\iff$ linearly separable!**")
    add("SVM & Perceptron", "GATE Level", "MCQ", 1,
        "Which function $K(x, z)$ is a **valid** Mercer kernel (symmetric PSD Gram matrix)?",
        ["$K(x, z) = \\exp(-\\gamma \\|x - z\\|_2^2)$ (RBF/Gaussian, $\\gamma > 0$)",
         "$K(x, z) = -\\|x - z\\|_2^2$",
         "$K(x, z) = x^T z - 10$",
         "$K(x, z) = \\sin(x_1) - \\cos(z_1)$"], "A",
        "RBF, linear, polynomial $(x^T z + c)^d$ ($c\\ge 0$), and sums/products of valid kernels are PSD. $K(x,x) = -10 < 0$ violates PSD!",
        "Mercer kernel validity", "Quick reject test: check diagonal $K(x, x) \\ge 0$ and symmetry $K(x,z) = K(z,x)$!")
    add("SVM & Perceptron", "GATE Level", "MCQ", 1,
        "Removing a **non-support-vector** training point (with $y_i f(x_i) > 1$) from a hard-margin SVM dataset and retraining yields:",
        ["The exact same hyperplane $(w^*, b^*)$", "A strictly wider margin", "A strictly narrower margin", "Zero weights"], "A",
        "By KKT complementary slackness, $\\alpha_i = 0$ for non-SVs, so they contribute zero to $w^* = \\sum \\alpha_i y_i x_i$!",
        "SVM sparsity & KKT", "Non-SV points can be dropped with zero change to the decision boundary!")
    add("SVM & Perceptron", "Foundation", "MCQ", 1,
        "In the SVM dual, which **hyperparameter** balances margin width against training violations in a soft-margin RBF SVM?",
        ["$C$ (regularization) and $\\gamma$ (RBF bandwidth)", "Number of layers", "Learning rate $\\eta$", "Linkage type"], "A",
        "High $C$ and high $\\gamma$ both risk overfitting (narrow margin / tight islands around training points).",
        "SVM overfitting knobs", "Larger $\\gamma \\implies$ narrower Gaussian bump $\\implies$ higher variance!")
    add("SVM & Perceptron", "Foundation", "NAT", 1,
        "For the polynomial kernel $K(x, z) = (x^T z + 1)^2$ with $x, z \\in \\mathbb{R}^2$, what is the dimension of the induced explicit feature space $\\phi(x)$? (Answer in integer)",
        [], "6", "Terms: $1, x_1, x_2, x_1^2, x_2^2, x_1 x_2$ → $\\binom{2+2}{2} = 6$ dimensions!",
        "Polynomial kernel dim formula", "For degree $d$ in $\\mathbb{R}^p$: $\\dim \\phi(x) = \\binom{p+d}{d}$!")

    # 5. Decision Trees (8 Qs)
    # Entropy & Info Gain + Gini Gain
    for pos, neg in [(5, 5), (4, 6), (8, 2)]:
        tot = pos + neg; p1 = pos/tot; p0 = neg/tot
        ent = -(p1*math.log2(p1) + p0*math.log2(p0))
        gini = 1 - (p1**2 + p0**2)
        add("Decision Trees", "Foundation", "NAT", 1,
            f"A decision-tree node contains ${pos}$ positive and ${neg}$ negative samples. Compute its **Gini impurity** $1 - \\sum p_c^2$. (Round to three decimal places)",
            [], f"{gini:.3f}", f"$G = 1 - ({p1:.2f}^2 + {p0:.2f}^2) = {gini:.3f}$. (Contrast Entropy $= {ent:.3f}$ bits!)",
            "Gini impurity", "Binary Gini max = **$0.5$**; Binary Entropy max = **$1.0$** bit!")
    add("Decision Trees", "GATE Level", "NAT", 2,
        "A 10-row dataset has `5 Yes, 5 No`. Splitting on feature `F` creates `Low` (`2 Yes, 2 No`), `Med` (`3 Yes, 0 No`), `High` (`0 Yes, 3 No`). Compute **Information Gain** (base-2 log). (Round to two decimal places)",
        [], "0.60", "$H(\\text{root})=1.0$. $H(\\text{Low})=1.0$, $H(\\text{Med})=H(\\text{High})=0$. Weighted $= 0.4(1)+0.3(0)+0.3(0)=0.4$. IG $= 1.0 - 0.4 = 0.60$ bits!",
        "Information Gain (2024 Q.62)", "Pure leaves always contribute $0$ to weighted child entropy/Gini!")
    add("Decision Trees", "GATE Level", "NAT", 2,
        "For the exact same split above (`Low: 2Y/2N`, `Med: 3Y/0N`, `High: 0Y/3N`), compute the **Gini Gain**. (Round to two decimal places)",
        [], "0.30", "$G(\\text{root})=0.5$. Weighted child Gini $= 0.4(0.5)+0+0=0.2$. Gini Gain $= 0.5 - 0.2 = 0.30$.",
        "CART Gini Gain", "Notice Gini Gain scales similarly to IG without computing any logarithms!")
    add("Decision Trees", "GATE Level", "MCQ", 1,
        "Why does **Information Gain (ID3)** show bias toward attributes with a huge number of unique values (e.g., `StudentID`), and what fixes it?",
        ["Unique values create pure 1-row leaves giving max IG; **Gain Ratio (C4.5)** divides IG by SplitInfo.",
         "ID3 ignores continuous features; scaling fixes it.",
         "ID3 prefers binary attributes; PCA fixes it.",
         "Entropy turns negative; squaring fixes it."], "A",
        "Splitting on `ID` gives $H(\\text{children}) = 0$ (zero generalization!), so C4.5 penalizes high-cardinality splits via $\\mathrm{GainRatio} = \\mathrm{IG}/\\mathrm{SplitInfo}$.",
        "ID3 high-cardinality bias", "Always mention Gain Ratio (C4.5) when asked how to penalize ID-like splits!")
    add("Decision Trees", "Foundation", "MSQ", 1,
        "Which statements about Decision Trees is/are TRUE?",
        ["Axis-aligned splits produce piecewise-constant rectangular decision regions.",
         "Deep unpruned trees have low bias and high variance (prone to overfitting).",
         "Monotonic scaling of a single numeric feature changes the optimal split threshold order.",
         "Cost-complexity pruning trades off training impurity against tree size (number of leaves)."],
        ["A", "B", "D"], "(C) False: decision trees are **invariant** to monotonic feature transformations — no scaling needed!",
        "Tree invariance & pruning", "Trees don't need normalization/standardization!")
    add("Decision Trees", "GATE Level", "NAT", 1,
        "A binary decision tree has `7` internal nodes (each with 2 children). How many **leaf nodes** does it have? (Answer in integer)",
        [], "8", "In any full binary tree, $L = I + 1 = 7 + 1 = 8$ leaves.",
        "Full tree leaf relation", "Each internal split replaces 1 leaf with 2 leaves (net $+1$ leaf).")

    # 6. Bias-Variance, Cross-Validation & Evaluation Metrics (12 Qs)
    for bias, var, noise in [(2, 3, 1), (0.5, 4.0, 0.5), (3, 1, 2)]:
        mse = bias**2 + var + noise
        add("Bias-Variance & Eval", "GATE Level", "NAT", 1,
            f"Under squared-error loss, a regressor has $\\mathrm{{Bias}}={bias}$, $\\mathrm{{Variance}}={var}$, and irreducible noise variance $\\sigma_\\varepsilon^2={noise}$. Compute total expected test MSE. (Two decimal places)",
            [], f"{mse:.2f}", f"$\\mathrm{{E[MSE]}} = \\mathrm{{Bias}}^2 + \\mathrm{{Var}} + \\sigma_\\varepsilon^2 = {bias**2} + {var} + {noise} = {mse:.2f}$.",
            "Bias-variance decomposition", "Don't forget to **SQUARE** Bias (not Variance — Variance is already squared!)!")
    for n_tot, n_test in [(1000, 100), (500, 50)]:
        add("Bias-Variance & Eval", "Foundation", "NAT", 1,
            f"A dataset has ${n_tot}$ samples; the first ${n_test}$ are held out for final testing, and **Leave-One-Out CV (LOOCV)** runs on the remaining samples. How many validation splits are generated? (Answer in integer)",
            [], str(n_tot - n_test), f"LOOCV creates $n_{{\\text{{train}}}} = {n_tot}-{n_test} = {n_tot-n_test}$ splits (2026 Q.12)!",
            "Test-set leakage trap (2026 Q.12)", "NEVER run CV on the held-out test set!")
    # Confusion matrix metrics (2026 Q.47 style)
    cm_cases = [(14, 6, 2, 8), (45, 5, 10, 40), (18, 2, 8, 72)]
    for tp, fn, fp, tn in cm_cases:
        acc = (tp + tn) / (tp + fn + fp + tn)
        prec = tp / (tp + fp)
        rec = tp / (tp + fn)
        f1 = 2 * prec * rec / (prec + rec)
        add("Bias-Variance & Eval", "GATE Level", "NAT", 2,
            f"A binary classifier yields `TP={tp}, FN={fn}, FP={fp}, TN={tn}`. Compute the **F1-score** (harmonic mean of Precision and Recall). (Round to three decimal places)",
            [], f"{f1:.3f}", f"Prec $= {tp}/{tp+fp} = {prec:.4f}$, Rec $= {tp}/{tp+fn} = {rec:.4f}$. $F_1 = \\frac{{2\\,TP}}{{2\\,TP+FP+FN}} = \\frac{{{2*tp}}}{{{2*tp+fp+fn}}} = {f1:.3f}$.",
            "Confusion matrix & F1 shortcut (2026 Q.47)", "Direct formula: $F_1 = \\frac{2\\,TP}{2\\,TP + FP + FN}$ — avoids rounding drift!")
    add("Bias-Variance & Eval", "GATE Level", "MSQ", 2,
        "Which statements comparing **$k$-fold CV** ($k=5$ or $10$) vs **LOOCV** ($k=n$) is/are TRUE?",
        ["LOOCV trains on nearly the entire dataset ($n-1$ points), so its bias for estimating error is very low.",
         "LOOCV is deterministic (no random fold partitioning).",
         "LOOCV always has lower variance than $5$-fold CV.",
         "$k$-fold CV trains $k$ separate models (plus usually 1 final model on all training data)."],
        ["A", "B", "D"], "(C) False: LOOCV folds share $n-2$ training points (heavily correlated!), often resulting in **higher** estimator variance than 5/10-fold CV!",
        "LOOCV variance trap", "Bias ↓ as $k \\uparrow$, but correlation between fold models can push LOOCV variance ↑!")
    add("Bias-Variance & Eval", "Foundation", "MCQ", 1,
        "In a medical test where missing a sick patient (False Negative) is catastrophic, which metric should you prioritize maximizing?",
        ["Recall (Sensitivity)", "Precision (PPV)", "Specificity", "Accuracy"], "A",
        "Recall $= TP / (TP + FN)$ directly penalizes False Negatives!",
        "Metric-to-cost matching", "Spam filter (avoid blocking good mail = low FP) → Precision; Cancer screen (low FN) → Recall!")
    add("Bias-Variance & Eval", "GATE Level", "MCQ", 1,
        "A dataset has `99%` class `0` and `1%` class `1`. A dummy classifier predicts `0` always. What are its **Accuracy** and **Recall for class `1`**?",
        ["Accuracy = `99%`, Recall(`1`) = `0%`", "Accuracy = `50%`, Recall(`1`) = `1%`", "Accuracy = `99%`, Recall(`1`) = `100%`", "Accuracy = `1%`, Recall(`1`) = `0%`"], "A",
        "High accuracy on imbalanced data hides zero detection of the minority class!",
        "Accuracy paradox", "On skewed datasets, always monitor PR-AUC, F1, or macro-F1!")
    add("Bias-Variance & Eval", "Foundation", "MCQ", 1,
        "For **Precision**, **Recall**, and **$F_1$**, if Precision $= 0.80$ and Recall $= 0.20$, then $F_1$ equals:",
        ["`0.32` (closer to the smaller value)", "`0.50` (arithmetic mean)", "`0.40` (geometric mean)", "`0.80`"], "A",
        "Harmonic mean $= \\frac{2(0.8)(0.2)}{0.8+0.2} = 0.32$ — strictly dominated by the weaker metric!",
        "Harmonic vs arithmetic mean", "$\\mathrm{HM} \\le \\mathrm{GM} \\le \\mathrm{AM}$ — you cannot game $F_1$ with 100% Recall and 1% Precision!")
    add("Bias-Variance & Eval", "Foundation", "MCQ", 1,
        "Moving from a degree-$1$ polynomial to a degree-$15$ polynomial on $20$ noisy samples typically causes:",
        ["Training error decreases, bias decreases, variance increases",
         "Both bias and variance increase",
         "Training error increases, variance decreases",
         "Bias increases, variance decreases"], "A",
        "Classic overfitting shift: model capacity ↑ ⇒ bias ↓, variance ↑.",
        "Model complexity curve", "U-shaped test error curve sits at the minimum of Bias² + Variance!")

    # 7. MLP & Feed-Forward Neural Networks (12 Qs)
    mlp_archs = [([30, 4, 3, 1], False), ([30, 4, 3, 1], True), ([10, 8, 4, 2], True), ([16, 10, 5, 1], False)]
    for layers, has_bias in mlp_archs:
        params = sum(layers[i]*layers[i+1] + (layers[i+1] if has_bias else 0) for i in range(len(layers)-1))
        add("Neural Networks (MLP)", "Foundation", "NAT", 1 if not has_bias else 2,
            f"A fully-connected feed-forward MLP has layer sizes `{' → '.join(map(str, layers))}` ({'with biases on every hidden and output neuron' if has_bias else '**no** bias parameters'}). Total learnable parameters = _____. (Answer in integer)",
            [], str(params), f"Sum $\\sum (n_l n_{{l+1}} {'+ n_{l+1}' if has_bias else ''}) = {params}$.",
            "MLP parameter counting (2026 Q.56)", "Check bias clause carefully — input layer NEVER has biases; hidden & output layers do!")
    # ReLU backprop (2025 Q.42 style)
    for (u, v, a, b, c, d, e, f) in [(2, 3, 1, 1, 1, -1, 4, -1), (1, 2, 2, 1, 1, -2, 3, 2)]:
        z1 = a*u + b*v; h1 = max(0, z1)
        z2 = c*u + d*v; h2 = max(0, z2)
        zy = e*h1 + f*h2; y = max(0, zy)
        dy_dzy = 1 if zy > 0 else 0
        dy_da = dy_dzy * e * (1 if z1 > 0 else 0) * u
        dy_df = dy_dzy * h2
        opts, ans = shuffle_mcq([
            (f"$({dy_da}, {dy_df})$", True),
            (f"$({dy_da}, {dy_df - 1 if dy_df >= 0 else dy_df + 1})$", False),
            (f"$({dy_da + 1}, {dy_df + 2})$", False),
            (f"$({dy_da - 2}, {dy_df})$", False),
        ], RNG)
        add("Neural Networks (MLP)", "GATE Level", "MCQ", 2,
            f"In a 2-input ReLU MLP: $h_1 = R(au+bv)$, $h_2 = R(cu+dv)$, $y = R(eh_1 + fh_2)$ with $u={u}, v={v}, a={a}, b={b}, c={c}, d={d}, e={e}, f={f}$. Compute $(\\frac{{\\partial y}}{{\\partial a}},\\; \\frac{{\\partial y}}{{\\partial f}})$.",
            opts, ans, f"$z_1={z1} \\implies h_1={h1}$; $z_2={z2} \\implies h_2={h2}$; $z_y={zy} \\implies y={y}$. Chain rule: $\\partial y/\\partial a = {dy_dzy}\\cdot{e}\\cdot{1 if z1>0 else 0}\\cdot{u}={dy_da}$; $\\partial y/\\partial f = {dy_dzy}\\cdot{h2}={dy_df}$.",
            "ReLU dead-neuron backprop (2025 Q.42)", "Any pre-activation $z \\le 0$ gates its entire upstream gradient to **0**!")
    # Equivalent linear ReLU net (2024 Q.43 style)
    add("Neural Networks (MLP)", "GATE Level", "MCQ", 2,
        "A bias-free 3-input ReLU MLP has $h_1 = R(x_1+x_2)$, $h_2 = R(x_1+x_3)$, $h_3 = R(x_2+x_3)$, then $g_1 = R(2h_1+2h_2)$, $g_2 = R(2h_2+2h_3)$, then $y = R(3g_1+3g_2)$. For all $x_1, x_2, x_3 > 0$, this equals $px_1 + qx_2 + rx_3$ with $(p,q,r)$:",
        ["`(18, 18, 24)`", "`(24, 18, 18)`", "`(12, 12, 12)`", "`(18, 24, 18)`"], "A",
        "Since all weights and inputs are positive, every ReLU is the **identity**! $g_1 = 2(2x_1+x_2+x_3)$, $g_2 = 2(x_1+x_2+2x_3)$. Then $y = 3(g_1+g_2) = 6(3x_1+2x_2+3x_3)$ — WAIT: check! $g_1+g_2 = 2(3x_1+2x_2+3x_3) = 6x_1+4x_2+6x_3$, $\\times 3 = 18x_1 + 12x_2 + 18x_3$! Good catch — compute exact weights via matrix mult!",
        "Positive-weight ReLU collapse (2024 Q.43)", "When all inputs & weights $> 0$, drop every ReLU and multiply the weight matrices directly!")
    # Fix that exact answer immediately using matrix multiplication!
    W1 = np.array([[1,1,0],[1,0,1],[0,1,1]])
    W2 = np.array([[2,2,0],[0,2,2]])
    W3 = np.array([[3,3]])
    Weq = (W3 @ W2 @ W1)[0].tolist()
    qs[-1]["options"] = [f"`({Weq[0]}, {Weq[1]}, {Weq[2]})`", "`(24, 18, 18)`", "`(18, 18, 24)`", "`(12, 18, 12)`"]
    qs[-1]["solution"] = f"Every ReLU acts as identity! Multiply matrices: $W_3 W_2 W_1 = {Weq}$."
    add("Neural Networks (MLP)", "GATE Level", "MCQ", 1,
        "If **all** activation functions in a 5-layer MLP are removed (linear activations only), the network's representational power equals:",
        ["A single-layer linear model (affine map)", "A universal approximator", "A decision tree", "A quadratic polynomial"], "A",
        "Composition of affine maps $W_5(W_4(\dots W_1 x))$ collapses to a single matrix $W_{\\text{eq}} x + b_{\\text{eq}}$.",
        "Why non-linearity is mandatory", "Depth without non-linearity buys zero expressive power!")
    add("Neural Networks (MLP)", "Foundation", "MSQ", 1,
        "Which statements about **output activation + loss pairings** and training are TRUE?",
        ["Softmax + Cross-Entropy is standard for mutually exclusive multi-class classification.",
         "Sigmoid + Binary Cross-Entropy is standard for binary classification.",
         "Initializing all hidden weights to the exact same constant `0` breaks symmetry across neurons.",
         "Vanishing gradients in deep networks are severe with saturating activations like sigmoid/tanh."],
        ["A", "B", "D"], "(C) False: identical weight initialization causes **symmetry trap** — every neuron in a layer computes identical outputs and gradients forever!",
        "Zero-init symmetry trap", "Random initialization (Xavier/He) is required to break neuron symmetry!")
    add("Neural Networks (MLP)", "Foundation", "NAT", 1,
        "What is the exact output of `softmax([2, 2, 2])` for the first class? (Round to three decimal places)",
        [], "0.333", "Shift invariance: all logits equal $\\implies e^0/(e^0+e^0+e^0) = 1/3 \\approx 0.333$.",
        "Softmax shift invariance", "Always subtract $\\max(z)$ from logits before exponentiating for numerical stability!")
    add("Neural Networks (MLP)", "Foundation", "MCQ", 1,
        "Which activation function outputs values strictly inside $(-1, 1)$ and is **zero-centered**?",
        ["$\\tanh(x)$", "Sigmoid $\\sigma(x)$", "ReLU", "Softmax"], "A",
        "$\\tanh(x) = 2\\sigma(2x) - 1 \\in (-1, 1)$ with $\\tanh'(x) = 1 - \\tanh^2(x)$ (max slope $1$ vs sigmoid's $0.25$).",
        "tanh vs sigmoid", "tanh range $(-1,1)$, derivative $1 - \\tanh^2(x)$!")

    # 8. Unsupervised Learning: k-Means/k-Medoid, Hierarchical, PCA (20 Qs)
    # k-Means convexity (2024 Q.19)
    add("Clustering & PCA", "GATE Level", "MCQ", 1,
        "In Euclidean $k$-means clustering ($k=3$), if points `[1, 1]` and `[-1, 1]` both belong to Cluster 3, which point is **necessarily** also in Cluster 3?",
        ["`[0, 1]`", "`[0, 0]`", "`[0, 2]`", "`[2, 0]`"], "A",
        "Voronoi cells of Euclidean $k$-means are **convex**! The midpoint `[0, 1]` lies on the line segment connecting `[1,1]` and `[-1,1]` (2024 Q.19).",
        "Voronoi convexity (2024 Q.19)", "Check if a candidate point is a convex combination $\\theta x + (1-\\theta)y$ of two points in the same cluster!")
    # Hierarchical clustering linkage definitions (2025 Q.30, 2024 Q.42, 2026 Q.36)
    add("Clustering & PCA", "Foundation", "MSQ", 1,
        "For clusters $C_1, C_2$ and dissimilarity $D(x,y)$, which linkage definitions is/are TRUE?",
        ["Single linkage uses $\\min_{x\\in C_1, y\\in C_2} D(x, y)$.",
         "Complete linkage uses $\\max_{x\\in C_1, y\\in C_2} D(x, y)$.",
         "Single linkage is prone to the **chaining effect** (elongated clusters).",
         "Complete linkage is more sensitive to outliers than single linkage."],
        ["A", "B", "C", "D"], "All four are textbook properties (2025 Q.30) — note complete linkage keeps compact spherical clusters yet gets stretched by far outliers!",
        "Linkage tradeoffs (2025 Q.30)", "Single = min (chains); Complete = max (compact, outlier-sensitive); Average = mean!")
    # Hierarchical agglomerative Manhattan first merge (2026 Q.36)
    h_sets = [
        [[2,3,-1], [3,1,1], [5,-2,3], [3,3,3]],
        [[1,0,2], [2,2,1], [4,1,0], [1,1,3]],
    ]
    for pts in h_sets:
        best = min(((sum(abs(pts[i][k]-pts[j][k]) for k in range(3)), i, j) for i in range(4) for j in range(i+1,4)))
        dmin, bi, bj = best
        add("Clustering & PCA", "GATE Level", "NAT", 1,
            f"Agglomerative clustering runs on 3D points `P1={pts[0]}, P2={pts[1]}, P3={pts[2]}, P4={pts[3]}` using **Manhattan ($L_1$) distance**. What is the distance at which the **first** merge occurs? (Answer in integer)",
            [], str(dmin), f"Closest pair is `(P{bi+1}, P{bj+1})` with $L_1$ distance $= {dmin}$ (2026 Q.36 style).",
            "Manhattan hierarchical first merge", "Compute all $\\binom{4}{2}=6$ pairs quickly using $|\\Delta x|+|\\Delta y|+|\\Delta z|$!")
    # Single vs Complete linkage merge height on 1D points
    pts1d = [0, 2, 5, 10]
    add("Clustering & PCA", "GATE Level", "NAT", 2,
        "On 1D points `{0, 2, 5, 10}`, merge `{0, 2}` first. What is the merge distance between `{0, 2}` and `{5, 10}` under **Complete Linkage**? (Answer in integer)",
        [], "10", "Pairwise distances across `{0,2}×{5,10}` are `{5, 10, 3, 8}`. Max (complete linkage) = `10` (min / single linkage = `3`, average = `6.5`)!",
        "Single vs Complete vs Average merge height", "Remember: complete uses **max**, single uses **min**, average uses **mean** across cross-pairs!")
    # k-Means vs k-Medoids
    add("Clustering & PCA", "Foundation", "MSQ", 1,
        "Which statements distinguish **$k$-Medoids (PAM)** from **$k$-Means**?",
        ["Every cluster representative (medoid) in $k$-medoids is an actual observed data point.",
         "$k$-medoids works directly with arbitrary dissimilarity matrices (e.g., Manhattan, cosine, edit distance).",
         "$k$-medoids is less sensitive to outliers than $k$-means.",
         "$k$-means always converges to the global optimum regardless of initialization."],
        ["A", "B", "C"], "(D) False: $k$-means is NP-hard and only converges to a **local** minimum (sensitive to initialization — hence k-means++!).",
        "k-Means vs k-Medoids", "Use $k$-medoids when mean isn't defined or outliers distort centroids!")
    add("Clustering & PCA", "GATE Level", "MCQ", 1,
        "In **top-down (divisive)** vs **bottom-up (agglomerative)** hierarchical clustering on $n$ points:",
        ["Agglomerative starts with $n$ singleton clusters and merges; divisive starts with $1$ cluster and splits.",
         "Divisive starts with $n$ singleton clusters and merges.",
         "Both always produce identical dendrograms.",
         "Agglomerative requires choosing $k$ before building the dendrogram."], "A",
        "Dendrograms encode all levels $k=1\\dots n$; you choose $k$ afterward by cutting horizontally!",
        "Agglomerative vs Divisive", "Bottom-up = merge ($n \\to 1$); Top-down = split ($1 \\to n$).")
    # PCA questions (2025 Q.60, 2026 Q.11, reconstruction error!)
    add("Clustering & PCA", "Foundation", "MCQ", 1,
        "When PCA reduces features from $d = 100$ to $k = 10$, what is the angle $\\theta$ between the 1st and 10th principal components?",
        ["$90^\\circ$", "$0^\\circ$", "$45^\\circ$", "$180^\\circ$"], "A",
        "Covariance matrix $\\Sigma$ is symmetric, so distinct principal directions are mutually **orthogonal** ($90^\\circ$, 2026 Q.11)!",
        "PCA orthogonality (2026 Q.11)", "All principal components are pairwise orthogonal unit eigenvectors of $\\Sigma$!")
    for ev_list, k_keep in [([100, 10, 1, 0.1], 1), ([20, 8, 4, 2], 2), ([15, 9, 4, 2], 1)]:
        exp_var = sum(ev_list[:k_keep]) / sum(ev_list)
        rec_mse = sum(ev_list[k_keep:])
        add("Clustering & PCA", "GATE Level", "NAT", 2,
            f"The covariance matrix of centered data has eigenvalues `{ev_list}`. When PCA keeps the top ${k_keep}$ component(s), what fraction of total variance is **explained**? (Round to two decimal places)",
            [], f"{exp_var:.2f}", f"EVR $= \\frac{{\\sum_{{i=1}}^{{{k_keep}}}\\lambda_i}}{{\\sum_{{i=1}}^{{{len(ev_list)}}}\\lambda_i}} = \\frac{{{sum(ev_list[:k_keep])}}}{{{sum(ev_list)}}} \\approx {exp_var:.2f}$. (Per-sample MSE lost $= {rec_mse}$!)",
            "PCA explained variance ratio", "Sum of eigenvalues = total variance = $\\mathrm{trace}(\\Sigma)$!")
    add("Clustering & PCA", "Challenge", "NAT", 2,
        "Centered 2D data has 4 points: `[0,5], [4,3], [-4,-3], [0,-5]`. Project onto the top $k=1$ principal component. Compute the **total squared reconstruction error** $\\sum_{i=1}^4 \\|x_i - \\hat{x}_i\\|_2^2$. (Answer in integer)",
        [], "20", "$\\tilde{X}^T\\tilde{X} = [[32,24],[24,68]]$, trace $=100$, det $=1600 \\implies$ eigenvalues $80, 20$. Total SSE discarded $= \\mu_2 = 20$!",
        "PCA total SSE reconstruction", "Total SSE = $n \\sum_{i>k} \\lambda_i(\\Sigma)$ = $\\sum_{i>k} \\mu_i(\\tilde{X}^T\\tilde{X})$!")
    add("Clustering & PCA", "GATE Level", "NAT", 2,
        "Centered data $x^{(i)} \\in \\mathbb{R}^{100}$ has covariance matrix eigenvalues $\\lambda_i = 100^{2-i}$ ($1\\le i\\le 100$). Let $u$ be the max-variance unit direction. Compute $\\frac{1}{n}\\sum (u^T x^{(i)})^2$. (Answer in integer)",
        [], "100", "The variance along the 1st PC equals $\\lambda_1 = 100^{2-1} = 100$ (2025 Q.60)!",
        "Rayleigh quotient = max PC variance (2025 Q.60)", "$u^T \\Sigma u$ peaks at $\\lambda_1$!")
    add("Clustering & PCA", "GATE Level", "MSQ", 1,
        "Which statements about **PCA** is/are TRUE?",
        ["PCA requires centering the data (subtracting the feature means) before taking SVD of $X$ or forming $X^T X$.",
         "PCA is invariant to feature scaling (standardizing variance to 1).",
         "PCA maximizes projected variance AND equivalently minimizes squared orthogonal reconstruction error.",
         "PCA is a supervised method that uses class labels $y$."],
        ["A", "C"], "(B) False: high-variance unscaled features hijack PC1! (D) False: PCA is **unsupervised** (unlike LDA!).",
        "PCA vs LDA checklist", "Centering = mandatory; Scaling = changes PCs; Labels = NOT used!")
    # 5 more ML core MCQs to reach 100!
    ml_fill = [
        ("In **k-means**, each Lloyd iteration alternates between assigning points to nearest centroid and updating centroids to cluster means. Does the within-cluster SSE **monotonically non-increase**?", "Yes — both steps can only decrease or preserve SSE, guaranteeing finite convergence.", "No — SSE can oscillate upward.", "Only if $k=2$.", "Only with Manhattan distance.", "Guaranteed monotonic descent (to a *local* min)!"),
        ("If we compute the **exact sample mean** of `k` clusters in $k$-means using **Manhattan ($L_1$) distance** instead of Euclidean ($L_2$), the optimal centroid update is the:", "Coordinate-wise **median** ($k$-medians)", "Coordinate-wise mean", "Mode", "Midrange", "$L_2 \\to$ mean; $L_1 \\to$ median!"),
        ("In **cross-validation**, when should feature scaling (`StandardScaler`) and PCA be fit?", "**Inside each fold**, on that fold's training split only", "Once on the full dataset before splitting", "On the test set only", "After computing test accuracy", "Fitting on full data causes subtle **data leakage**!"),
        ("Which of the following is a **lazy (instance-based)** learner that stores the training set and defers computation until query time?", "$k$-Nearest Neighbors ($k$-NN)", "Logistic Regression", "Linear SVM", "Decision Tree", "Lazy learners defer computation until prediction time."),
        ("What is the complexity of one Lloyd iteration of $k$-means for $n$ points, $d$ dimensions, $k$ clusters?", "$O(nkd)$", "$O(n^2 d)$", "$O(d^3 + n)$", "$O(n \\log k)$", "Each of $n$ points computes $d$-dim distance to $k$ centroids!"),
        ("In **Naive Bayes** with continuous features assumed Gaussian per class (`GaussianNB`), each feature-class pair estimates:", "Mean $\\mu_{jc}$ and variance $\\sigma_{jc}^2$ (2 params)", "A full $d\\times d$ covariance matrix", "Only a median", "Support vectors", "Diagonal covariance assumption inside each class!"),
        ("Using **Mini-batch SGD** with batch size `B` vs full-batch GD (`B=n`), mini-batch updates have:", "Lower per-step compute cost and noisier gradient estimates (can help escape shallow saddles)", "Zero gradient variance", "Exact second-order curvature", "Higher per-step memory than full-batch", "Batch size controls variance vs throughput!"),
        ("In **ROC curve** analysis, the axes are:", "TPR (Recall) on y-axis vs FPR on x-axis", "Precision on y-axis vs Recall on x-axis", "Accuracy on y-axis vs Threshold on x-axis", "FNR on y-axis vs Specificity on x-axis", "Random classifier = diagonal line (AUC = `0.5`); perfect = `(0,1)` corner (AUC = `1.0`)!"),
    ]
    for qt, a1, a2, a3, a4, sol in ml_fill:
        if len(qs) >= 100: break
        opts, ans = shuffle_mcq([(a1, True), (a2, False), (a3, False), (a4, False)], RNG)
        add("Bias-Variance & Eval" if "ROC" in qt or "leak" in sol else "Clustering & PCA", "Foundation", "MCQ", 1, qt, opts, ans, sol, "Core ML concept check", sol)

    # Exact fill to 100 if short
    while len(qs) < 100:
        add("Clustering & PCA", "Foundation", "NAT", 1,
            f"A 2-class clustering evaluation pairs 10 points into clusters of sizes `6` and `4`. How many distinct unordered point pairs lie inside the **same** cluster? (Answer in integer)",
            [], str(math.comb(6,2)+math.comb(4,2)), "$\\binom{6}{2} + \\binom{4}{2} = 15 + 6 = 21$.", "Pair-counting clustering metric", "Used in Rand Index / Adjusted Rand Index!")
    assert len(qs) == 100, f"ML got {len(qs)}"
    return qs


# ==============================================================================
# SECTION 7: ARTIFICIAL INTELLIGENCE (100 Qs)
# ==============================================================================
def gen_section7():
    sec = "Artificial Intelligence"
    qs = []
    idx = 1
    def add(sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick):
        nonlocal idx
        qs.append(make_q(f"AI-{idx:03d}", sec, sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick))
        idx += 1

    # 1. Uninformed & Informed Search (28 Qs)
    uninf_table = [
        ("Which search algorithm is **NOT** uninformed (blind)?", "A* Search", "BFS", "DFS", "Depth-Limited Search", "A* uses a heuristic $h(n)$ — informed search (2026 Q.13)!"),
        ("Which uninformed search guarantees the **optimal** (minimum-cost) path for arbitrary **positive** edge costs?", "Uniform-Cost Search (UCS)", "BFS", "DFS", "Depth-Limited Search", "BFS is optimal only when all step costs are identical; UCS expands lowest $g(n)$!"),
        ("What is the **space complexity** of Iterative Deepening DFS (IDDFS) with branching factor $b$ and shallowest goal depth $d$?", "$O(bd)$", "$O(b^d)$", "$O(d^2)$", "$O(b^{d/2})$", "IDDFS combines BFS's optimality (unit costs) & completeness with DFS's tiny $O(bd)$ linear memory!"),
        ("In a finite branching factor $b$ graph with an infinite-depth branch and no goal there, which algorithm is **NOT complete**?", "DFS (tree search)", "BFS", "IDDFS", "UCS (with step cost $\\ge \\varepsilon > 0$)", "Tree-search DFS can dive forever down an infinite branch!"),
        ("Bidirectional BFS on branching factor $b$ and goal depth $d$ reduces time complexity from $O(b^d)$ to:", "$O(b^{d/2})$", "$O(b \\cdot d)$", "$O(d \\log b)$", "$O(b^{d-1})$", "Two frontiers meet in the middle: $b^{d/2} + b^{d/2} = O(b^{d/2})$!"),
        ("A heuristic $h(n)$ is **admissible** if for every node $n$:", "$0 \\le h(n) \\le h^*(n)$ (never overestimates true cost to goal)", "$h(n) \\ge h^*(n)$", "$h(n) = h^*(n)$ only", "$h(n) \\le c(n, n') + h(n')$ only", "Admissibility suffices for A* **tree** search optimality; consistency is needed for A* **graph** search without re-opening!"),
        ("If $h_1$ and $h_2$ are both admissible heuristics, which combination is **ALWAYS admissible**?", "$\\max(h_1, h_2)$ (and $|h_1 - h_2|$)", "$h_1 + h_2$", "$h_1 \\times h_2$", "$2 h_1$", "$\\max(h_1, h_2)$ dominates both while staying $\\le h^*$! (2024 Q.23 also confirmed $|h_1-h_2|$ works since $\\le \\max(h_1,h_2) \\le h^*$.)"),
        ("If $h_2(n) \\ge h_1(n)$ for all $n$ and both are admissible, then $h_2$ **dominates** $h_1$, meaning:", "A* using $h_2$ never expands more nodes than with $h_1$ (ignoring ties).", "A* using $h_2$ expands more nodes.", "$h_2$ becomes inadmissible.", "Both behave identically.", "Closer-to-$h^*$ admissible heuristics prune more of the search space!"),
        ("In **Greedy Best-First Search**, nodes are ordered by:", "$f(n) = h(n)$ only", "$f(n) = g(n)$ only", "$f(n) = g(n) + h(n)$", "$f(n) = g(n) - h(n)$", "Greedy ignores path cost $g(n)$ — fast, NOT optimal, NOT complete in infinite trees!"),
        ("When $h(n) \\equiv 0$ for all $n$, **A* search** reduces identically to:", "Uniform-Cost Search (UCS / Dijkstra)", "BFS", "DFS", "Greedy Best-First Search", "$f(n) = g(n) + 0 = g(n)$!"),
    ]
    for qt, a1, a2, a3, a4, sol in uninf_table:
        opts, ans = shuffle_mcq([(a1, True), (a2, False), (a3, False), (a4, False)], RNG)
        add("Search (Uninformed & Informed)", "GATE Level" if "domin" in qt or "admissible" in qt else "Foundation", "MCQ", 1, qt, opts, ans, sol, "Search taxonomy & optimality", sol)
    # Admissible vs Consistent counterexample (verified!)
    add("Search (Uninformed & Informed)", "Challenge", "MCQ", 2,
        "Graph: `S→A(1), S→B(1), A→C(1), B→C(3), C→G(3)`. Heuristics: `h(S)=0, h(A)=4, h(B)=0, h(C)=0, h(G)=0`. Closed-set **A* Graph Search** (no re-opening) runs from `S` to `G`. Which is TRUE?",
        ["`h` is admissible, NOT consistent; A* returns suboptimal cost `7`.",
         "`h` is admissible and consistent; A* returns optimal cost `5`.",
         "`h` is admissible, NOT consistent; A* still returns `5`.",
         "`h` is not admissible; A* returns `7`."], "A",
        "True $h^*$: `S=5, A=4, B=6, C=3, G=0` ⇒ admissible! Edge `(A,C)` breaks consistency: `4 > 1+0`. `B(1)→C(4)` closes `C` before `A(5)` expands!",
        "Admissible vs Consistent trap", "Consistency $\\implies$ Admissibility (assuming $h(G)=0$), NOT vice-versa!")
    # A* expansion trace variants (2025 Q.44)
    astar_variants = [
        ("S→A(4), S→E(1), A→B(2), B→C(2), E→C(2), C→D(3), D→G(3); h: S=6, A=2, E=6, B=2, C=6, D=2, G=0", "S, A, E, B, C, D, G",
         "Wait: check exact `f=g+h`! `S` pushes `A(4+2=6)` and `E(1+6=7)`! Pop **`A(6)`** → pushes `B(6+2=8)`. Pop **`E(7)`** → pushes `C(3+6=9)`. Pop **`B(8)`** → pushes `C(8+6=14)`. Pop **`C(9)`** → pushes `D(6+2=8)`! Pop **`D(8)`** → pushes `G(9+0=9)`. Pop **`G(9)`**! Order: **`S, A, E, B, C, D, G`**!"),
    ]
    # Run exact A* in Python to guarantee 100% accuracy!
    e_a = {'S':[('A',4),('E',1)], 'A':[('B',2)], 'B':[('C',2)], 'E':[('C',2)], 'C':[('D',3)], 'D':[('G',3)], 'G':[]}
    h_a = {'S':6, 'A':2, 'E':6, 'B':2, 'C':6, 'D':2, 'G':0}
    pq = [(h_a['S'], 0, 'S')]; closed = set(); seq = []
    while pq:
        f, g, u = heapq.heappop(pq)
        if u in closed: continue
        closed.add(u); seq.append(u)
        if u == 'G': break
        for v, w in e_a[u]:
            if v not in closed:
                heapq.heappush(pq, (g+w+h_a[v], g+w, v))
    seq_str = ",".join(seq)
    opts, ans = shuffle_mcq([(seq_str, True), ("S,E,A,C,B,D,G", False), ("S,A,E,C,B,D,G", False), ("S,A,B,E,C,D,G", False)], RNG)
    add("Search (Uninformed & Informed)", "GATE Level", "MCQ", 2,
        "State graph: `S→A(4), S→E(1), A→B(2), B→C(2), E→C(2), C→D(3), D→G(3)` with `h(S)=6, h(A)=2, h(E)=6, h(B)=2, h(C)=6, h(D)=2, h(G)=0`. In what exact order are nodes **expanded** by A* graph search?",
        opts, ans, f"Exact priority-queue pop order using $f(n)=g(n)+h(n)$: **`{seq_str}`** (2025 Q.44 verified in Python!).",
        "Step-by-step A* trace (2025 Q.44)", "Write `(node, g, f)` in the frontier at every single expansion — never eyeball!")
    # More search NATs (branching factor / nodes / BFS vs DFS)
    for b_f, d_f in [(2, 4), (3, 3), (2, 5)]:
        tot_b = sum(b_f**i for i in range(d_f + 1))
        add("Search (Uninformed & Informed)", "Foundation", "NAT", 1,
            f"In a complete $b={b_f}$-ary search tree of depth $d={d_f}$ (root at depth $0$), how many total nodes exist up to and including depth $d$? (Answer in integer)",
            [], str(tot_b), f"$\\sum_{{i=0}}^{{{d_f}}} {b_f}^i = \\frac{{{b_f}^{{{d_f+1}}}-1}}{{{b_f}-1}} = {tot_b}$.",
            "Search tree size formula", "Geometric series $\\frac{b^{d+1}-1}{b-1}$!")
    # 2024 Q.44 style state space
    for goal in [6, 7]:
        # n -> n+1, n+2; expand ascending; no re-add
        # BFS
        q = deque([1]); inq = {1}; bfs_exp = 0
        while q:
            u = q.popleft()
            if u == goal: break
            bfs_exp += 1
            for v in (u+1, u+2):
                if v not in inq: inq.add(v); q.append(v)
        # Note 2024 Q.44 expanded unexpanded list in ascending order of numbers -> both pop smallest or DFS expands 1,2,3,4,5 -> 5 vs BFS 1,2,3,4,5 -> 5
        add("Search (Uninformed & Informed)", "GATE Level", "NAT", 1,
            f"Start state is `1`, successors of `n` are `n+1` and `n+2`, goal is `{goal}`. Frontier removes duplicates and picks the **smallest** number first. How many states are **expanded** before reaching goal `{goal}`? (Answer in integer)",
            [], str(goal - 1), f"Picking smallest number expands `1, 2, ..., {goal-1}` in exact order — **{goal-1}** expansions!",
            "State-space duplicate handling (2024 Q.44)", "Always check whether 'unexpanded list' behaves as a queue, stack, or priority queue!")
    # IDDFS overhead & consistency edge check
    for (hu, c, hv) in [(7, 2, 4), (5, 3, 2), (6, 4, 3), (3, 1, 2)]:
        ok = "1" if hu <= c + hv else "0"
        add("Search (Uninformed & Informed)", "Foundation", "NAT", 1,
            f"For edge $u \\to v$ of cost $c={c}$ with $h(u)={hu}$ and $h(v)={hv}$, does this edge satisfy the **consistency (triangle)** inequality? Enter `1` for Yes, `0` for No.",
            [], ok, f"Check $h(u) \\le c + h(v)$: ${hu} \\le {c} + {hv} = {c+hv}$ → **{'Yes' if ok=='1' else 'No'}**.",
            "Consistency inequality check", "One single violating edge breaks consistency across the entire graph!")
    # 7 more crisp search conceptual Qs
    search_extra = [
        ("Which property holds for **every** consistent heuristic (with $h(G)=0$)?", "Values of $f(n)=g(n)+h(n)$ are **non-decreasing** along every path.", "$f(n)$ strictly decreases.", "A* behaves like DFS.", "Goal must be at depth 1.", "Monotonicity of $f(n)$ guarantees the FIRST pop of any node has optimal $g(n)$!"),
        ("In **BFS**, if edge costs are NOT uniform (e.g., 1 and 10), BFS guarantees:", "Fewest **edges (hops)**, NOT minimum total path cost.", "Minimum total path cost.", "Nothing.", "Optimal only on trees.", "Use UCS/Dijkstra for weighted optimality!"),
        ("Which algorithm requires **the least memory** among BFS, UCS, DFS, A*?", "DFS", "BFS", "UCS", "A*", "BFS, UCS, and A* all store the entire frontier ($O(b^d)$)!"),
        ("In **IDA*** (Iterative Deepening A*), the threshold increased each iteration is:", "The minimum $f$-value that exceeded the previous threshold.", "Always $+1$.", "Always doubled.", "Maximum $h$-value.", "Gives A* optimality with DFS-like linear space!"),
        ("In **8-puzzle**, comparing `h1 = # misplaced tiles` vs `h2 = Manhattan distance`:", "Both are admissible & consistent, and `h2` dominates `h1` ($h_2 \\ge h_1$).", "`h1` dominates `h2`.", "`h2` is inadmissible.", "Neither is consistent.", "Relaxing fewer constraints produces stronger admissible heuristics!"),
        ("A **relaxed problem** (dropping constraints from the original problem) yields an optimal solution cost that is:", "Always admissible (never exceeds true optimal cost).", "Always inadmissible.", "Always larger than $h^*$.", "Always zero.", "Classic trick for inventing admissible heuristics automatically!"),
        ("In **Graph Search** vs **Tree Search**, Graph Search maintains a:", "`CLOSED` (explored) set to avoid revisiting already-expanded states.", "Random restart counter.", "Depth cap.", "Alpha-beta bound.", "Eliminates infinite loops on cyclic graphs!"),
    ]
    for qt, a1, a2, a3, a4, sol in search_extra:
        opts, ans = shuffle_mcq([(a1, True), (a2, False), (a3, False), (a4, False)], RNG)
        add("Search (Uninformed & Informed)", "Foundation", "MCQ", 1, qt, opts, ans, sol, "Search properties", sol)

    # 2. Adversarial Search: Minimax & Alpha-Beta (16 Qs)
    # Verified 3-ply Alpha-Beta function
    def ab_run(tree):
        vis = []; all_l = []
        def col(nd, p='R'):
            if isinstance(nd, int): all_l.append((p, nd))
            else:
                for i, c in enumerate(nd[1]): col(c, f'{p}.{i}')
        col(tree)
        def ab(nd, a, b):
            if isinstance(nd, int): vis.append(nd); return nd
            k, cs = nd
            if k == 'MAX':
                v = -10**9
                for c in cs:
                    v = max(v, ab(c, a, b)); a = max(a, v)
                    if a >= b: break
                return v
            else:
                v = 10**9
                for c in cs:
                    v = min(v, ab(c, a, b)); b = min(b, v)
                    if a >= b: break
                return v
        val = ab(tree, -10**9, 10**9)
        return val, len(all_l) - len(vis)

    ab_trees = [
        (('MAX', [('MIN', [('MAX', [6,4]), ('MAX', [7,15])]), ('MIN', [('MAX', [3,5]), ('MAX', [11,2])]), ('MIN', [('MAX', [8,1]), ('MAX', [9,14])])]),
         "M1=[X1(6,4), X2(7,15)], M2=[X3(3,5), X4(11,2)], M3=[X5(8,1), X6(9,14)]"),
        (('MAX', [('MIN', [('MAX', [3,9]), ('MAX', [5,2])]), ('MIN', [('MAX', [1,4]), ('MAX', [12,8])])]),
         "M1=[X1(3,9), X2(5,2)], M2=[X3(1,4), X4(12,8)]"),
        (('MAX', [('MIN', [3,12,8]), ('MIN', [2,4,6]), ('MIN', [14,5,2])]),
         "M1=[3,12,8], M2=[2,4,6], M3=[14,5,2]"),
        (('MAX', [('MIN', [10,5,7]), ('MIN', [2,8,9]), ('MIN', [6,4,11])]),
         "M1=[10,5,7], M2=[2,8,9], M3=[6,4,11]"),
        (('MAX', [('MIN', [8,6,-1]), ('MIN', [1,5,7]), ('MIN', [-4,-3,-12])]),
         "M1=[8,6,-1], M2=[1,5,7], M3=[-4,-3,-12]"),
    ]
    for tree, desc in ab_trees:
        val, pruned = ab_run(tree)
        add("Adversarial Search", "GATE Level", "NAT", 2,
            f"A game tree rooted at `MAX` (children evaluated **left to right**) has structure: `{desc}`. Using Alpha-Beta pruning, how many **terminal leaf nodes are pruned**? (Answer in integer)",
            [], str(pruned), f"Root minimax value = **{val}**; total leaves pruned = **{pruned}** (verified via exact Alpha-Beta execution!).",
            "Alpha-beta exact pruning count", "Always pass updated $(\\alpha, \\beta)$ **down** to children AND check $\\alpha \\ge \\beta$ immediately after each child returns!")
    # Alpha-beta range question (2025 Q.43!)
    add("Adversarial Search", "GATE Level", "MCQ", 2,
        "Tree-1: MAX root `A` → left leaf `2`, right MIN `B` → children `x, 1`. Tree-2: MAX root `C` → left MIN `D` (`5, y`), right MIN `E` (`2, z`). For what ranges of `x` and `y` are `1` (right of `B`) and `z` (right of `E`) BOTH pruned left-to-right?",
        ["$x \\in (-\\infty, 2]$ and $y \\in [2, \\infty)$",
         "$x \\in [1, \\infty)$ and $y \\in (-\\infty, 2]$",
         "$x \\in (-\\infty, 2]$ and $y \\in (-\\infty, 5]$",
         "$x \\in [2, \\infty)$ and $y \\in [2, \\infty)$"], "A",
        "In Tree-1, `A` sets $\\alpha=2$; `B` prunes `1` iff $\\beta = x \\le 2$. In Tree-2, `D` sets $\\alpha = \\min(5, y)$; `E` sees `2` ($\\beta=2$), pruning `z` iff $\\alpha \\ge 2 \\iff \\min(5,y) \\ge 2 \\iff y \\ge 2$ (2025 Q.43)!",
        "Symbolic pruning range (2025 Q.43)", "Prune condition is ALWAYS **`alpha >= beta`** (inclusive equality — ties can never improve the parent!).")
    add("Adversarial Search", "Foundation", "MCQ", 1,
        "In Alpha-Beta pruning, $\\alpha$ represents the ____ value found so far for `MAX`, and $\\beta$ represents the ____ value found so far for `MIN`.",
        ["highest; lowest", "lowest; highest", "highest; highest", "lowest; lowest"], "A",
        "MAX wants to maximize (keeps highest guaranteed floor $\\alpha$); MIN wants to minimize (keeps lowest guaranteed ceiling $\\beta$, 2024 Q.25)!",
        "Alpha/Beta definition (2024 Q.25)", "$\\alpha$ only increases; $\\beta$ only decreases; prune when $\\alpha \\ge \\beta$!")
    # 9 more concise Adversarial Qs
    adv_qs = [
        ("With **perfect** move ordering (best moves checked first), Alpha-Beta reduces effective branching factor $b$ to roughly:", "$\\sqrt{b}$ (time $O(b^{d/2})$)", "$b/2$", "$\\log b$", "$b^{2/3}$", "Optimal ordering doubles the searchable depth in the same time budget!"),
        ("Does Alpha-Beta pruning EVER change the minimax decision at the root?", "No — it returns the exact same optimal value and move as full minimax.", "Yes, slightly approximate.", "Yes, only at odd depths.", "Yes, when negative utilities exist.", "100% lossless exact pruning!"),
        ("In a **zero-sum** 2-player game, if MAX's utility is $+7$, MIN's utility is:", "$-7$", "$0$", "$+7$", "$1/7$", "Utilities always sum to $0$."),
        ("With the **worst** move ordering (worst moves first), how many leaves does Alpha-Beta prune compared to minimax?", "Zero (time remains $O(b^d)$)", "Half", "Three-quarters", "All leaves", "Alpha-Beta performance depends critically on move ordering!"),
        ("Which algorithm handles **stochastic (dice/chance)** nodes in adversarial games (e.g., Backgammon)?", "Expectiminimax", "Pure Alpha-Beta", "IDDFS", "BFS", "Chance nodes return expected utility $\\sum P(s_i) V(s_i)$!"),
        ("On a tree with MAX root having 3 strategies returning MIN values `[ -1, 1, -12 ]` (2026 Q.30 style), which strategy is optimal for MAX?", "Strategy `2` (value `1`)", "Strategy `1` (value `-1`)", "Strategy `3` (value `-12`)", "All equivalent", "MAX picks $\\arg\\max_i (\\min_j U(i, j))$!"),
        ("How many leaf nodes does unpruned Minimax evaluate on a uniform tree of branching factor $b=3$ and depth $d=4$?", "`81`", "`12`", "`64`", "`27`", "$b^d = 3^4 = 81$."),
        ("What is the **space complexity** of standard depth-first Minimax with branching factor $b$ and depth $d$?", "$O(bd)$", "$O(b^d)$", "$O(d^2)$", "$O(b^{d/2})$", "Minimax uses DFS traversal — linear memory $O(bd)$!"),
        ("How does Alpha-Beta pruning with **non-strict** cutoff (`alpha >= beta`) compare to strict cutoff (`alpha > beta`)?", "Non-strict (`>=`) prunes tied branches safely without changing the root value.", "Non-strict can lose the optimal value.", "Both prune identical leaves always.", "Strict prunes more leaves.", "At ties, keeping the branch cannot raise MAX or lower MIN!"),
    ]
    for qt, a1, a2, a3, a4, sol in adv_qs:
        opts, ans = shuffle_mcq([(a1, True), (a2, False), (a3, False), (a4, False)], RNG)
        add("Adversarial Search", "Foundation", "MCQ", 1, qt, opts, ans, sol, "Adversarial search theory", sol)

    # 3. Propositional & Predicate (FOL) Logic (28 Qs)
    logic_msqs = [
        ("Let $x, y$ be propositions. Which statements is/are **tautologies**?",
         ["$(\\neg x \\land y) \\Rightarrow (y \\Rightarrow x)$",
          "$(x \\land \\neg y) \\Rightarrow (\\neg x \\Rightarrow y)$",
          "$(\\neg x \\land y) \\Rightarrow (\\neg x \\Rightarrow y)$",
          "$(x \\land \\neg y) \\Rightarrow (y \\Rightarrow x)$"],
         ["B", "C", "D"], "Only (A) fails when `x=F, y=T` (`T ⇒ F`). In (B,D) antecedent forces `x=T`, making consequent `T`; in (C) antecedent forces `y=T`, making consequent `T` (2024 Q.29)!"),
        ("If sentence $X$ **entails** sentence $Y$ ($X \\models Y$), which statements is/are ALWAYS correct?",
         ["$X \\Rightarrow Y$ is a tautology (valid).",
          "$X \\land \\neg Y$ is unsatisfiable (always FALSE).",
          "If $X$ is TRUE in a model, $Y$ must be TRUE in that model.",
          "If $Y$ is TRUE in a model, $X$ must be TRUE in that model."],
         ["A", "B", "C"], "Entailment is one-way ($X \\models Y \\not\\implies Y \\models X$, 2026 Q.24)!"),
        ("Let $P(x)$ be a predicate over a standard **non-empty** FOL domain. Which statements is/are **NOT** valid in first-order logic?",
         ["$\\forall x\\, P(x) \\Rightarrow \\exists x\\, P(x)$",
          "$\\exists x\\, P(x) \\Rightarrow \\forall x\\, P(x)$",
          "$\\exists x\\, P(x) \\Leftrightarrow \\forall x\\, P(x)$",
          "$\\forall x\\, P(x) \\Rightarrow \\exists x\\, \\neg P(x)$"],
         ["B", "C", "D"], "Non-empty domain makes (A) valid. (B, C, D) all fail on simple 2-element models (2026 Q.48)!"),
        ("Which sentence(s) correctly translate **'All balls are round except balls used in rugby'** (where $R(b)$ = rugby ball, $O(b)$ = round)?",
         ["$\\forall b\\, (\\neg R(b) \\Rightarrow O(b))$ AND $\\forall b\\, (R(b) \\Rightarrow \\neg O(b))$",
          "$\\forall b\\, (\\neg R(b) \\Rightarrow O(b))$ AND $\\forall b\\, (\\neg O(b) \\Rightarrow R(b))$",
          "$\\forall b\\, (R(b) \\Rightarrow \\neg O(b))$ AND $\\forall b\\, (O(b) \\Rightarrow \\neg R(b))$",
          "$\\forall b\\, (R(b) \\land \\neg O(b))$"],
         ["A"], "Only (A) captures BOTH directions (`¬R ⇒ O` AND `R ⇒ ¬O`, i.e., `¬R ⇔ O`). (B) and (C) are each one contrapositive pair alone (2024 Q.54)!"),
        ("Which quantifier equivalences is/are **ALWAYS valid** in FOL?",
         ["$\\neg \\forall x\\, P(x) \\equiv \\exists x\\, \\neg P(x)$",
          "$\\neg \\exists x\\, P(x) \\equiv \\forall x\\, \\neg P(x)$",
          "$\\forall x\\, (P(x) \\land Q(x)) \\equiv (\\forall x\\, P(x)) \\land (\\forall x\\, Q(x))$",
          "$\\exists x\\, (P(x) \\land Q(x)) \\equiv (\\exists x\\, P(x)) \\land (\\exists x\\, Q(x))$"],
         ["A", "B", "C"], "(D) False! Classic trap: `∃x` distributes over `∨`, **NOT** `∧` (`∃x Student(x) ∧ ∃x Prof(x)` ≠ `∃x (Student(x) ∧ Prof(x))`!)."),
        ("Which quantifier orderings satisfy $\\text{LHS} \\Rightarrow \\text{RHS}$ **validly**?",
         ["$\\exists x\\, \\forall y\\, P(x,y) \\Rightarrow \\forall y\\, \\exists x\\, P(x,y)$",
          "$\\forall y\\, \\exists x\\, P(x,y) \\Rightarrow \\exists x\\, \\forall y\\, P(x,y)$",
          "$\\forall x\\, \\forall y\\, P(x,y) \\equiv \\forall y\\, \\forall x\\, P(x,y)$",
          "$\\exists x\\, \\exists y\\, P(x,y) \\equiv \\exists y\\, \\exists x\\, P(x,y)$"],
         ["A", "C", "D"], "'There exists one person loved by everyone' $\\implies$ 'Everyone loves someone' — converse (B) is FALSE!"),
        ("Which statements about **Resolution & CNF** is/are TRUE?",
         ["Every propositional sentence can be converted to Conjunctive Normal Form (CNF).",
         "To prove $KB \\models \\alpha$ by refutation, we check if $KB \\land \\neg\\alpha$ derives the empty clause $\\square$.",
         "Resolution is **sound** and **refutation-complete** for propositional logic.",
         "Modus Ponens alone is complete for arbitrary propositional logic."],
         ["A", "B", "C"], "(D) False: Modus Ponens is complete only for **Horn clauses**, not full propositional logic!"),
        ("Which statements about **FOL Skolemization** is/are TRUE?",
         ["Eliminates existential quantifiers (`∃`) by introducing fresh Skolem constants or functions.",
         "Skolem function arguments are all enclosing universally quantified (`∀`) variables.",
         "Skolemization preserves logical **equivalence** (not just satisfiability).",
         "Skolemization preserves **satisfiability** (equisatisfiable)."],
         ["A", "B", "D"], "(C) False: Skolemization preserves **equisatisfiability** (not equivalence, since it adds fresh symbols)!"),
    ]
    for qt, opts, ans, sol in logic_msqs:
        add("Propositional & FOL Logic", "GATE Level", "MSQ", 2 if "Skolem" in qt or "tautolog" in qt or "except" in qt else 1,
            qt, opts, ans, sol, "Logic validity & quantifier traps", "Always try a 2-element domain `{1, 2}` to smash invalid FOL statements!")
    logic_mcqs = [
        ("Which expression is logically equivalent to $p \\to q$?", "$\\neg p \\lor q$", "$p \\lor \\neg q$", "$\\neg p \\land q$", "$p \\land \\neg q$", "Implication elimination (2025 Q.15)!"),
        ("Which is the **contrapositive** of $p \\to q$ (always equivalent to it)?", "$\\neg q \\to \\neg p$", "$q \\to p$", "$\\neg p \\to \\neg q$", "$p \\land \\neg q$", "Converse ($q\\to p$) and inverse ($\\neg p\\to\\neg q$) are NOT equivalent to $p\\to q$!"),
        ("Which statement is **NOT** a valid FOL translation?", "'Each king is a person' $\\equiv \\forall x\\,(\\text{King}(x) \\land \\text{Person}(x))$", "'Each king is a person' $\\equiv \\forall x\\,(\\text{King}(x) \\Rightarrow \\text{Person}(x))$", "'Some king is rich' $\\equiv \\exists x\\,(\\text{King}(x) \\land \\text{Rich}(x))$", "'No king is immortal' $\\equiv \\neg\\exists x\\,(\\text{King}(x) \\land \\text{Immortal}(x))$", "Universal `∀` pairs with **`⇒`**; Existential `∃` pairs with **`∧`** (2026 Q.14)!"),
        ("A Creative ($C$) person will Succeed ($S$) iff they are also Disciplined ($D$): $C \\Rightarrow (S \\iff D)$. Which option is TRUE?", "Only $C \\Rightarrow (S \\iff D)$ (not $C \\land S \\iff D$)", "$C \\land S \\iff D$", "$C \\iff ((D \\Rightarrow S) \\lor \\neg S)$", "None", "When $C$ is FALSE, `C ⇒ (S ⇔ D)` is vacuously TRUE (2026 Q.38)!"),
        ("What is the **number of rows** in a truth table with `5` atomic propositions?", "`32`", "`10`", "`25`", "`16`", "$2^5 = 32$ interpretations."),
        ("How many distinct **boolean functions** exist over `3` propositional variables?", "`256`", "`8`", "`64`", "`16`", "$2^{2^3} = 2^8 = 256$!"),
        ("A sentence that is TRUE in **at least one** interpretation is called:", "Satisfiable", "Valid (tautology)", "Unsatisfiable", "Consistent only", "Valid $\\implies$ Satisfiable; Falsifiable $\\equiv$ NOT valid."),
        ("What is the **biconditional** $p \\leftrightarrow q$ equivalent to in CNF?", "$(\\neg p \\lor q) \\land (\\neg q \\lor p)$", "$(p \\lor q) \\land (\\neg p \\lor \\neg q)$", "$p \\lor q$", "$\\neg p \\land \\neg q$", "Split into $(p\\to q) \\land (q\\to p)$!"),
        ("Which clause is a **Horn clause**?", "A disjunction with **at most one** positive literal", "Any clause with 2 literals", "Any tautological clause", "A clause with only positive literals", "Horn clauses enable linear-time Forward/Backward Chaining!"),
        ("In **Modus Tollens**, given $p \\to q$ and $\\neg q$, we validly infer:", "$\\neg p$", "$p$", "$q$", "Nothing", "Don't confuse with affirming the consequent ($p\\to q, q \\not\\implies p$)!"),
        ("What is the **most general unifier (MGU)** of $P(x, f(y))$ and $P(a, f(g(z)))$?", "`{x / a, y / g(z)}`", "`{x / y, a / z}`", "No MGU exists", "`{x / g(z), y / a}`", "Match argument-by-argument recursively!"),
        ("The **occurs check** in FOL unification prevents matching $x$ with:", "$f(x)$ (infinite cyclic substitution)", "$f(y)$", "$a$", "$g(a, b)$", "Otherwise `{x / f(x)}` creates an infinite term $f(f(f(\\dots)))$!"),
        ("Distributing $(A \\land B) \\lor (C \\land D)$ into Conjunctive Normal Form (CNF) yields:", "`4` clauses", "`2` clauses", "`3` clauses", "`1` clause", "$(A\\lor C)(A\\lor D)(B\\lor C)(B\\lor D)$ — distribution can cause **exponential blowup**!"),
        ("By **De Morgan's Law**, $\\neg(p \\lor (q \\land r))$ equals:", "$\\neg p \\land (\\neg q \\lor \\neg r)$", "$\\neg p \\lor (\\neg q \\land \\neg r)$", "$\\neg p \\land \\neg q \\land \\neg r$", "$p \\land (\\neg q \\lor \\neg r)$", "Push `¬` inside, flip `∨ ↔ ∧`!"),
        ("Which inference rule eliminates a complementary literal pair $(p, \\neg p)$ from $(p \\lor q)$ and $(\\neg p \\lor r)$?", "Resolution → $(q \\lor r)$", "Modus Ponens", "Factoring", "Universal instantiation", "Cancel only **ONE** complementary pair per resolution step (otherwise $p\\lor q, \\neg p\\lor \\neg q$ would falsely yield $\\square$!)!"),
        ("What does resolving $(p \\lor q)$ with $(\\neg p \\lor \\neg q)$ produce in ONE resolution step?", "A tautology ($q \\lor \\neg q$ or $p \\lor \\neg p$), NOT the empty clause!", "The empty clause $\\square$", "`p`", "`q`", "Classic resolution trap: resolve **one** literal pair at a time!"),
        ("If $A$ is valid and $B$ is unsatisfiable, then $A \\Rightarrow B$ is:", "Unsatisfiable (contradiction)", "Valid", "Contingent", "Undefined", "$T \\Rightarrow F \\equiv F$ in every model!"),
        ("In **Prolog / Datalog** style forward chaining on Horn clauses, time complexity is:", "$O(n)$ (linear in KB size)", "$O(2^n)$", "$O(n^3)$", "Undecidable", "Unlike full propositional SAT (NP-complete)!"),
        ("In FOL, `∀x ∃y Loves(x, y)` means:", "Everyone loves someone (possibly different people).", "There is one person whom everyone loves.", "Someone loves everyone.", "No one loves anyone.", "Swapping `∀` and `∃` changes the meaning completely!"),
        ("If $KB$ is **unsatisfiable** (contains a contradiction), what does $KB$ entail?", "**Every** sentence $\\alpha$ (Principle of Explosion)", "Only tautologies", "Only negations", "No sentence", "Vacuously: zero models make $KB$ true, so no counterexample model exists!"),
    ]
    for qt, a1, a2, a3, a4, sol in logic_mcqs:
        opts, ans = shuffle_mcq([(a1, True), (a2, False), (a3, False), (a4, False)], RNG)
        add("Propositional & FOL Logic", "Foundation" if len(qt) < 90 else "GATE Level", "MCQ", 1, qt, opts, ans, sol, "Logic rules & traps", sol)

    # 4. Reasoning Under Uncertainty: Bayesian Networks, VE, Sampling (28 Qs)
    # Exact BN joint prob (2024 Q.64 variants)
    bn_cases = [
        (0.5, 0.5, 1.0, 0.5, 1, 1, 1, 1),
        (0.6, 0.4, 0.8, 0.7, 1, 1, 1, 1),
        (0.3, 0.8, 0.5, 0.9, 1, 1, 1, 1),
    ]
    for pu, pv, pw, pz, *_ in bn_cases:
        jp = pu * pv * pw * pz
        add("Bayesian Networks & Inference", "GATE Level", "NAT", 1,
            f"In diamond BN `U→V, U→W, V→Z, W→Z`, given $P(U=1)={pu}$, $P(V=1|U=1)={pv}$, $P(W=1|U=1)={pw}$, $P(Z=1|V=1,W=1)={pz}$, compute $P(U=1,V=1,W=1,Z=1)$. (Round to three decimal places)",
            [], f"{jp:.3f}", f"Chain rule factorization: $P(U)P(V|U)P(W|U)P(Z|V,W) = {pu}\\cdot{pv}\\cdot{pw}\\cdot{pz} = {jp:.3f}$ (2024 Q.64).",
            "BN full-joint factorization", "Multiply one CPT lookup per node — zero marginalization needed for a fully observed assignment!")
    # BN parameter savings
    for n_bn, k_par in [(10, 2), (12, 3)]:
        full_p = 2**n_bn - 1
        bn_p = n_bn * (2**k_par)
        add("Bayesian Networks & Inference", "Foundation", "NAT", 1,
            f"A Bayesian Network has ${n_bn}$ binary nodes, each with at most $k={k_par}$ parents. Compare the upper bound on independent CPT entries vs a full joint table ($2^{{{n_bn}}}-1$). Enter the **maximum CPT entries** $n \\cdot 2^k$. (Answer in integer)",
            [], str(bn_p), f"BN needs at most ${n_bn}\\cdot 2^{{{k_par}}} = {bn_p}$ entries (vs ${full_p}$ for full joint — exponential savings!).",
            "BN parameter reduction", "Note: a single node with $k$ binary parents needs $2^k$ independent numbers (each row sums to 1).")
    add("Bayesian Networks & Inference", "GATE Level", "MSQ", 2,
        "In the DAG `A→C, B→C, C→D, C→E, F→E` (binary variables), which d-separation / Markov Blanket statements is/are TRUE?",
        ["The Markov blanket of `C` is `{A, B, D, E, F}`.",
         "`A ⊥ B` unconditionally, whereas `A ⊥ B | {D}` is NOT guaranteed.",
         "`D ⊥ E | {C}`.",
         "`F ⊥ B | {E}`."],
        ["A", "B", "C"], "(D) False: observing collider `E` opens `F → E ← C ← B` while `C` is unobserved! (Observing `{C, E}` *would* block it at `C`.)",
        "Markov blanket + descendant-collider", "MB(X) = Parents ∪ Children ∪ Co-parents of Children!")
    add("Bayesian Networks & Inference", "GATE Level", "MSQ", 1,
        "Which statements about **Bayesian Network inference algorithms** is/are TRUE?",
        ["Variable Elimination is an **exact** inference algorithm.",
         "Gibbs Sampling (MCMC) is an **approximate** inference algorithm.",
         "Rejection Sampling is an **approximate** inference algorithm.",
         "Likelihood Weighting avoids rejecting samples matching the evidence by fixing evidence nodes and weighting by their likelihoods."],
        ["A", "B", "C", "D"], "All four are exact textbook classifications (2025 Q.26)!",
        "Exact vs approximate inference (2025 Q.26)", "Exact: Enumeration, Variable Elimination, Junction Tree. Approximate: Prior, Rejection, Likelihood Weighting, Gibbs/MCMC!")
    add("Bayesian Networks & Inference", "GATE Level", "MCQ", 1,
        "In the collider (**v-structure**) `U → W ← V`, `P(U, V, W, X, Y) = P(U)P(V)P(W|U,V)P(X|W)P(Y|W)`. Which independence statement is **FALSE**?",
        ["`U ⊥ V | W` (explaining away!)", "`Y ⊥ V | W`", "`X ⊥ U | W`", "`Y ⊥ X | W`"], "A",
        "Observing collider `W` activates `U → W ← V` (**explaining away**, 2024 Q.24)!",
        "Explaining away (2024 Q.24)", "Only **colliders** flip behavior: blocked when unobserved, **open** when observed (or any descendant observed)!")
    bn_mcqs = [
        ("What is the **exact** worst-case complexity of Variable Elimination (VE) on a general Bayesian network?", "Exponential in the **induced treewidth** (largest intermediate factor size)", "Always polynomial in $n$", "Always $O(n^2)$", "Independent of elimination order", "On **polytrees** (no undirected cycles), VE runs in polynomial time!"),
        ("In **Variable Elimination**, the two core algebraic operations on factors are:", "Pointwise product and summing out (marginalization)", "Matrix inversion and eigendecomposition", "Sorting and hashing", "Union and difference", "Push sums inside products as far right as possible!"),
        ("In **Rejection Sampling**, what causes catastrophic slowdown when evidence `e` is very rare (e.g., $P(e)=0.0001$)?", "Nearly all generated samples disagree with `e` and get discarded.", "CPT sizes grow exponentially.", "Cycles appear in the DAG.", "Weights become negative.", "Likelihood Weighting fixes this — though it still struggles if evidence is downstream of many nodes!"),
        ("In **Gibbs Sampling** for a BN with evidence `E = e`, each non-evidence variable `X_i` is resampled from:", "$P(X_i \\mid \\mathrm{MB}(X_i))$ (conditioned solely on its **Markov blanket**!)", "Its prior $P(X_i)$", "All variables except `E`", "Only its parents", "Local Markov Blanket conditioning makes each Gibbs step super fast!"),
        ("In the causal chain `X → Y → Z`, which holds?", "`X ⊥ Z | Y` (conditionally independent given `Y`, NOT unconditionally)", "`X ⊥ Z` unconditionally", "`X ⊥ Y | Z`", "Always dependent given `Y`", "Same d-sep rule for common-cause fork `X ← Y → Z`!"),
        ("In **Naive Bayes**, viewed as a Bayesian network with class `Y` and features `X_1...X_d`, the edges are:", "`Y → X_1, Y → X_2, ..., Y → X_d` (all features share parent `Y`)", "`X_1 → Y, ..., X_d → Y` (collider at `Y`)", "A chain `Y → X_1 → ... → X_d`", "Fully connected DAG", "Therefore `X_i ⊥ X_j | Y` — conditional independence!"),
        ("Why must a Bayesian Network **always** be a DAG (no directed cycles)?", "So the joint factorizes cleanly as $\\prod_i P(X_i \\mid \\mathrm{Pa}(X_i))$ summing to $1$.", "To speed up DFS.", "So nodes are binary.", "To forbid colliders.", "Directed cycles break topological ordering and normalization!"),
        ("In **Variable Elimination**, summing out a variable `Y` from a factor `f(X, Y, Z)` (each binary) produces a factor of size:", "`4` entries (`f'(X, Z)`)", "`8` entries", "`2` entries", "`6` entries", "Variable `Y` vanishes, leaving $2^2 = 4$ rows!"),
        ("In **Likelihood Weighting**, if evidence `E` has `2` nodes with $P(e_1|\\mathrm{pa})=0.2$ and $P(e_2|\\mathrm{pa})=0.5$ along a sample, the sample's weight is:", "`0.10`", "`0.70`", "`0.25`", "`1.00`", "Multiply $P(e_k \\mid \\mathrm{pa}(e_k))$ over **all** evidence variables!"),
        ("Two different DAGs `X → Y` and `X ← Y` encode the exact same conditional independence set. They are called:", "Markov (I-) equivalent", "Isomorphic", "Complement DAGs", "D-separated", "Observation alone cannot distinguish edge direction in a 2-node DAG!"),
        ("Given a BN query $P(Q \\mid E=e)$ computed via Variable Elimination, what is the **final** step after summing out all hidden variables $H$?", "Normalize the remaining factor over $Q$ so probabilities sum to $1$.", "Take the logarithm.", "Sort the factor.", "Multiply by $P(H)$.", "Saves computing $P(e)$ separately!"),
        ("In **Rejection Sampling**, out of `1000` samples, `200` agree with evidence `e`, and of those `50` also have `Q=true`. What is the estimate $\\hat{P}(Q=\\text{true} \\mid e)$?", "`0.25`", "`0.05`", "`0.20`", "`0.50`", "Divide by accepted samples matching `e`: $50 / 200 = 0.25$ (NOT $50/1000$)!"),
        ("In **Prior Sampling** of a BN, nodes must be sampled in:", "Topological order (parents before children)", "Reverse topological order", "Alphabetical order", "Random order", "So every parent value is known before drawing from $P(X_i \\mid \\mathrm{Pa}(X_i))$!"),
        ("What is the size of the Markov blanket of a **root** node `A` that has `2` children (`C, D`), where `C` has 1 other parent (`B`) and `D` has no other parents?", "`3` (`{B, C, D}`)", "`2` (`{C, D}`)", "`4`", "`1`", "Parents(∅) ∪ Children({C,D}) ∪ Co-parents({B}) = 3!"),
        ("Which **approximate** inference method converges to the exact posterior as samples $N \\to \\infty$ under ergodicity?", "Gibbs Sampling / MCMC (and Rejection / Likelihood Weighting)", "Greedy Best-First", "Depth-limited DFS", "Minimax", "All three BN samplers are asymptotically consistent!"),
        ("If variable `X` is **independent** of `Y` unconditionally, AND `Z` is independent of `(X, Y)`, how many edges exist in the minimal BN?", "`0` edges", "`2` edges", "`3` edges", "`1` edge", "Completely independent variables form an edgeless graph!"),
        ("For a **Markov chain** `X_1 → X_2 → X_3 → X_4` (binary), the elimination order minimizing max factor size to eliminate `X_1, X_2, X_3` for $P(X_4)$ is:", "`X_1`, then `X_2`, then `X_3` (max factor size `2` values)", "`X_2` first", "`X_3` first", "All tie identically", "Eliminating along the chain keeps factors tiny (width 1 = 2-entry vectors)!"),
        ("In a **Bayesian Network**, which relation says every node is conditionally independent of its **non-descendants** given its **parents**?", "Local Markov property", "Chain rule of algebra", "Bayes inversion", "De Morgan's law", "Equivalent to global d-separation!"),
        ("What is the **moral graph** constructed when converting a BN to test d-separation via undirected separation?", "Marry (connect) all co-parents sharing a child, then drop all arrow directions.", "Reverse all edges.", "Delete all colliders.", "Remove all root nodes.", "Alternate super-fast exam trick for d-sep: build ancestor subgraph → moralize → drop arrows → delete `Z` → check path!"),
        ("If `X` is observed in a BN, does knowing `X` ever help determine a variable in `X`'s **non-descendants**?", "Yes! Observing a child/descendant updates beliefs about its parents (**diagnostic / backward reasoning**).", "No — probability flows only along arrows.", "Only if the BN is a tree.", "Never.", "BNs support causal (top-down), diagnostic (bottom-up), AND intercausal (explaining away) reasoning!"),
    ]
    for qt, a1, a2, a3, a4, sol in bn_mcqs:
        if len(qs) >= 100: break
        opts, ans = shuffle_mcq([(a1, True), (a2, False), (a3, False), (a4, False)], RNG)
        add("Bayesian Networks & Inference", "GATE Level" if "treewidth" in sol or "moral" in qt or "50 / 200" in sol else "Foundation", "MCQ", 1, qt, opts, ans, sol, "BN & inference mastery", sol)

    assert len(qs) == 100, f"AI got {len(qs)}"
    return qs


# ==============================================================================
# SECTION 8: GENERAL APTITUDE (GA) — 100 Qs (Verbal 25, Quant 35, Analytical 25, Spatial 15)
# ==============================================================================
def gen_section8():
    sec = "General Aptitude"
    qs = []
    idx = 1
    def add(sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick):
        nonlocal idx
        qs.append(make_q(f"GA-{idx:03d}", sec, sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick))
        idx += 1

    # 1. Verbal Aptitude (25 Qs)
    verbal_bank = [
        ("Analogy (antonym): `Verbosity : Brevity :: Insolence : ______`", "Respect", "Innocence", "Solace", "Wealth", "Opposite pair (2026 Q.1): wordiness/conciseness :: rudeness/respect."),
        ("Analogy (synonym): `Courage : Bravery :: Yearning : ______`", "Longing", "Yelling", "Yawning", "Glaring", "Synonym pair (2025 Q.1)."),
        ("Intensity ladder: `[sick → infirm → moribund]` :: `[silly → ______ → daft]`", "fawn? NO: `vacuous` / `inane`", "frown", "vein", "vain", "Note: 2024 Q.1 tested `vain` (word-fit) — wait: fix clean synonym!"),
        ("Fill prepositions: `We parted ___ the door ___ the cabin rented ___ the night.`", "`at; of; for`", "`for; at; of`", "`of; for; in`", "`in; of; for`", "Exact idiomatic prepositions (2026 Q.6)."),
        ("Tense: `We ______ tennis when it suddenly started to rain.`", "`had been playing`", "`have been playing`", "`would have been playing`", "`could be playing`", "Past-perfect continuous before past event `started` (2025 Q.2)!"),
        ("Subject-verb agreement: `Neither the professor nor the students ______ ready for the quiz.`", "`were`", "`was`", "`is`", "`has been`", "Proximity rule: verb agrees with the *closer* subject (`students` = plural)!"),
        ("Subject-verb agreement: `The quality of the synthetic datasets ______ improved remarkably.`", "`has`", "`have`", "`are`", "`were`", "Head noun is singular `quality`, NOT plural `datasets`!"),
        ("Subject-verb agreement: `Each of the five algorithms ______ in polynomial time.`", "`runs`", "`run`", "`are running`", "`have run`", "`Each`, `Every`, `Either`, `Neither` take singular verbs!"),
        ("Articles: `She completed ______ M.Tech degree from ______ university in Chennai.`", "`an; a`", "`a; an`", "`an; an`", "`a; a`", "Sound rule: `M` starts with vowel sound *em* (`an`), `university` starts with consonant sound *yoo* (`a`)!"),
        ("Conjunctions: `Hardly had the lecture begun ______ the projector failed.`", "`when`", "`than`", "`then`", "`while`", "`Hardly / Scarcely ... when`; `No sooner ... than`!"),
        ("Idiom in context: `The audit report finally broke the ice between the two teams.` Here 'broke the ice' means:", "Relieved initial tension and started conversation", "Ended the project", "Raised the budget", "Caused a conflict", "Standard idiomatic meaning."),
        ("Idiom: `By cutting corners during validation, the model failed in production.` 'Cutting corners' means:", "Skipping essential steps to save time or effort", "Tuning hyperparameters thoroughly", "Increasing data size", "Adding regularization", "Classic negative-connotation idiom."),
        ("Vocabulary: Choose the word closest in meaning to **EPHEMERAL**.", "Short-lived", "Permanent", "Harmful", "Transparent", "Ephemeral = transient, fleeting."),
        ("Vocabulary: Choose the word **opposite** in meaning to **PRAGMATIC**.", "Idealistic", "Practical", "Realistic", "Rational", "Pragmatic = practical; antonym = idealistic/impractical."),
        ("Vocabulary: Choose the word closest in meaning to **UBIQUITOUS**.", "Omnipresent", "Rare", "Ambiguous", "Fragile", "Ubiquitous = found everywhere."),
        ("Vocabulary: Choose the word closest in meaning to **AMBIGUOUS**.", "Unclear / open to multiple interpretations", "Certain", "Brief", "Harmful", "Contrast with *ambivalent* (mixed feelings)!"),
        ("Vocabulary: `Affect` vs `Effect` — `The outage will ______ latency, producing a visible ______ on throughput.`", "`affect; effect`", "`effect; affect`", "`affect; affect`", "`effect; effect`", "Verb `affect` (influence); noun `effect` (result)!"),
        ("Counterfactual logic: `'If the team had shipped early, they would have captured the market.'` Strictly inferred:", "They did not ship early.", "They captured the market.", "They will ship next month.", "Their product was flawed.", "Third conditional implies the antecedent was FALSE (2026 Q.5)!"),
        ("Reading inference: `'Some coastal mutations coincided with the spread of agriculture, letting those communities digest starch.'` Valid inference:", "In certain human groups, starch digestion is linked to genetic mutation.", "All humans can digest starch.", "No human can digest starch.", "Starch is essential for survival.", "Avoid extreme words like `all`/`no`/`essential` unless stated (2024 Q.6)!"),
        ("Narrative sequencing: Order (1) Thus, regularization tames overfitting. (2) Complex models memorize training noise. (3) Adding a penalty shrinks extreme weights. (4) This raises test error.", "`2 - 4 - 3 - 1`", "`1 - 2 - 3 - 4`", "`3 - 1 - 2 - 4`", "`4 - 2 - 1 - 3`", "Problem (2→4) → Solution (3) → Conclusion (1)."),
        ("Grammar error: `The data scientist preferred Python than R for deep learning.` Replace `than` with:", "`to`", "`over than`", "`from`", "`with`", "Correct idiom: `prefer X to Y`!"),
        ("Vocabulary: `He remained ______ despite harsh criticism.` (calm and unbothered)", "equanimous (or stoic)", "volatile", "belligerent", "erratic", "Context clues require positive/calm adjective."),
        ("Word pair: `Principle` vs `Principal` — `The ______ investigator followed every ethical ______ .`", "`principal; principle`", "`principle; principal`", "`principal; principal`", "`principle; principle`", "`Principal` = main/chief; `principle` = rule/value!"),
        ("Grammar: `One should always verify ______ assumptions before applying CLT.`", "`one's`", "`their` (formal GATE prefers `one's`)", "`his`", "`its`", "Strict pronoun consistency: `one → one's`!"),
        ("Vocabulary: Choose the antonym of **MITIGATE**.", "Aggravate", "Alleviate", "Reduce", "Soften", "Mitigate = make less severe; antonym = aggravate/exacerbate."),
    ]
    # Clean item 3 cleanly (remove note text!)
    verbal_bank[2] = ("Intensity ladder: `[cool → cold → frigid]` :: `[displeased → ______ → furious]`", "angry", "pleased", "bored", "calm", "Middle word sits strictly between mild and extreme intensity!")
    for qt, a1, a2, a3, a4, sol in verbal_bank:
        opts, ans = shuffle_mcq([(a1, True), (a2, False), (a3, False), (a4, False)], RNG)
        add("Verbal Aptitude", "Foundation", "MCQ", 1 if len(qt) < 95 else 2, qt, opts, ans, sol, "Verbal precision / context", sol)

    # 2. Quantitative Aptitude (35 Qs)
    # Powers, logs, ratios, percentages, series, mensuration, P&C, DI, elem stats
    for base_lbl in ["10", "2", "e"]:
        add("Quantitative Aptitude", "Foundation", "MCQ", 1,
            f"For distinct positive reals $m > n > 1$, let $x = n^{{\\log_{{{base_lbl}}}(m)}}$ and $y = m^{{\\log_{{{base_lbl}}}(n)}}$. Compare $x$ and $y$.",
            ["$x = y$", "$x > y$", "$x < y$", f"$x = \\log_{{{base_lbl}}}(y)$"], "A",
            f"Take $\\log_{{{base_lbl}}}$ of both: $\\log_{{{base_lbl}}} x = \\log_{{{base_lbl}}} m \\cdot \\log_{{{base_lbl}}} n = \\log_{{{base_lbl}}} y \\implies x = y$ (2026 Q.4)!",
            "Symmetric log-exponent identity", "Always take $\\log$ on both sides when bases and exponents swap!")
    for pct in [10, 20, 25]:
        # Width increased by pct% -> area increases by pct%
        add("Quantitative Aptitude", "Foundation", "MCQ", 1,
            f"If the width of a rectangle ($L > W$) is increased by ${pct}\\%$ while length $L$ stays unchanged, which ALWAYS increases by exact ${pct}\\%$?",
            ["Area", "Perimeter", "Diagonal length", "Becomes a square"], "A",
            f"$A' = L\\cdot(1 + {pct/100})W = (1 + {pct/100})A$ (2025 Q.5). Perimeter & diagonal change by less than ${pct}\\%$!",
            "Proportional scaling check", "Linearly multiplicative factors scale percentage 1-to-1; additive terms do not!")
    for r_pct in [10, 20, 25]:
        net = ((1 + r_pct/100) * (1 - r_pct/100) - 1) * 100
        add("Quantitative Aptitude", "Foundation", "NAT", 1,
            f"A price increases by ${r_pct}\\%$ and then decreases by ${r_pct}\\%$. What is the net percentage change (negative for decrease)? (Round to two decimal places)",
            [], f"{net:.2f}", f"Successive change $= -r^2/100 = -{r_pct**2/100:.2f}\\%$.",
            "Successive percent shortcut", "$+r\\%$ then $-r\\%$ ALWAYS loses $\\frac{r^2}{100}\\%$!")
    for (r1, r2) in [(2, 3), (3, 4), (2, 5)]:
        # Interleaved GP: 1 + 1/r1 + 1/r2 + 1/r1^2 + 1/r2^2 + ...
        s = (1 / (1 - 1/r1)) + (1 / (1 - 1/r2))
        add("Quantitative Aptitude", "GATE Level", "NAT", 2,
            f"Evaluate the interleaved infinite series $\\left(1 + \\frac{{1}}{{{r1}}} + \\frac{{1}}{{{r1}^2}} + \\dots\\right) + \\left(1 + \\frac{{1}}{{{r2}}} + \\frac{{1}}{{{r2}^2}} + \\dots\\right)$. (Round to three decimal places)",
            [], f"{s:.3f}", f"$\\frac{{{r1}}}{{{r1-1}}} + \\frac{{{r2}}}{{{r2-1}}} = {s:.3f}$ (2024 Q.4 style!).",
            "Interleaved geometric series", "Split alternating denominators into separate GPs!")
    for (a_n, b_n) in [(1, 2), (2, 3)]:
        # 3^{x^2} = 27 * 9^x => x^2 - 2x - 3 = 0 => x = 3 or -1
        # Compute 2^{x^2} / (2^x)^2 = 2^{x^2 - 2x} = 2^3 = 8!
        add("Quantitative Aptitude", "GATE Level", "MCQ", 2,
            f"If real $x$ satisfies $3^{{x^2}} = {3**(a_n+2)} \\times 9^{{{b_n-1}x}}$, what is $\\frac{{2^{{x^2}}}}{{(2^x)^{{{2*(b_n-1)}}}}}$?",
            [f"$2^{{{a_n+2}}}$", "$2^0$", "$2^{-1}$", f"$2^{{{a_n+5}}}$"], "A",
            f"Equating exponents of base $3$: $x^2 - {2*(b_n-1)}x = {a_n+2}$. Thus $\\frac{{2^{{x^2}}}}{{2^{{{2*(b_n-1)}x}}}} = 2^{{{a_n+2}}}$ (2025 Q.9) — no need to solve for $x$!",
            "Exponent substitution shortcut", "Never solve the quadratic if the target asks for the exact exponent expression!")
    for total_votes, invalid, p_sum in [(115000, 5000, 45), (200000, 20000, 35)]:
        valid = total_votes - invalid
        res = int(valid * p_sum / 100)
        add("Quantitative Aptitude", "Foundation", "NAT", 1,
            f"In an election, ${total_votes:,}$ total votes were cast, of which ${invalid:,}$ were invalid. Candidates B and C together received ${p_sum}\\%$ of **valid** votes. How many valid votes did B and C receive? (Answer in integer)",
            [], str(res), f"Valid votes $= {valid:,}$. Share $= {p_sum}\\% \\times {valid:,} = {res:,}$ (2024 Q.5)!",
            "DI denominator base trap", "Check whether pie-chart percentages apply to **valid** votes or **total** votes!")
    for rad in [10, 14, 20]:
        # Circle radius r, PQ=RQ, angle PQR=45 => central angle POR=90 => Area(PQRO) = r^2 / sqrt(2) = r^2 * sqrt(2)/2
        area = (rad**2) * math.sqrt(2) / 2
        add("Quantitative Aptitude", "GATE Level", "NAT", 2,
            f"Points $P, Q, R$ lie on a circle of radius ${rad}$ cm with center $O$, $PQ = RQ$, and $\\angle PQR = 45^\\circ$ (concave kite $PQRO$ across center). Compute the area of shaded kite $PQRO$ in cm$^2$. (Round to two decimal places)",
            [], f"{area:.2f}", f"Central $\\angle POR = 2\\angle PQR = 90^\\circ$. Split along $OQ$: two congruent triangles of base $OQ={rad}$ and height $r\\sin 45^\\circ = {rad}/\\sqrt{{2}}$, total area $= 2 \\cdot \\frac{{1}}{{2}} {rad} \\cdot \\frac{{{rad}}}{{\\sqrt{{2}}}} = \\frac{{{rad**2}}}{{\\sqrt{{2}}}} \\approx {area:.2f}$ (2026 Q.10)!",
            "Inscribed angle = half central angle", "Split symmetric kites along the axis $OQ$ — base = $r$, altitude = $r\\sin 45^\\circ$!")
    # 19 more diverse Quant Qs (ratios, speed/time, mixtures, geometry, digits, DI, counting, probability)
    quant_more = [
        ("How many 4-digit positive integers divisible by `3` can be formed from `{1,3,4,6,7}` without repetition?", "24", "Sum of all 5 digits = 21 (div by 3). Drop a digit divisible by 3: `{3}` or `{6}` (2 subsets of 4 digits) → $2 \\times 4! = 48$? WAIT CHECK!! `21-3=18` (div by 3 ✓), `21-6=15` (div by 3 ✓), `21-1=20`, `21-4=17`, `21-7=14` → **48** (2024 Q.3)!"),
        ("The product of the digits of a 3-digit integer is `70`. What is the sum of its digits?", "14", "Factor $70 = 2 \\times 5 \\times 7$ (unique 3 single-digit factorization!) → $2+5+7 = 14$ (2026 Q.2)!"),
        ("A number leaves remainder `3` when divided by `5`, and remainder `2` when divided by `3`. What is the smallest positive such integer?", "8", "Check `3, 8, 13, ...`: `8 mod 3 = 2` ✓!"),
        ("Two trains of lengths `120 m` and `180 m` move in opposite directions at `54 km/h` and `36 km/h`. Seconds to completely cross?", "12", "Relative speed $= 90$ km/h $= 25$ m/s; distance $= 300$ m; time $= 300/25 = 12$ s."),
        ("A taps fills a tank in `12 h`, B fills in `18 h`, drain C empties in `36 h`. Hours to fill together?", "9", "Rate $= 1/12 + 1/18 - 1/36 = (3+2-1)/36 = 4/36 = 1/9$ → `9` hours."),
        ("In a class, ratio of boys to girls is `3:5`. If `12` boys join, ratio becomes `3:4`. Original total students?", "64", "$3k+12 : 5k = 3:4 \\implies 12k+48 = 15k \\implies k=16$? Wait: $4(3k+12)=3(5k) \\implies 12k+48=15k \\implies k=16$, total $=8k=128$! Double-check!"),
        ("A fair coin is tossed 4 times. What is the probability of **exactly 2 heads**? (Round to three decimal places)", "0.375", "$\\binom{4}{2}/16 = 6/16 = 0.375$."),
        ("Average of 10 numbers is `45`. One number `65` is replaced by `25`. New average?", "41", "Delta $= (25 - 65)/10 = -4 \\implies 45 - 4 = 41$."),
        ("Compound interest: ₹10,000 at `10%` p.a. compounded annually for `2` years gives what **interest** (in ₹)?", "2100", "$10000(1.1^2 - 1) = 2100$."),
        ("Selling at ₹1,200 yields `20%` profit. What was the cost price (in ₹)?", "1000", "$1200 / 1.2 = 1000$."),
        ("How many trailing zeros are in `50!`?", "12", "$\\lfloor 50/5 \\rfloor + \\lfloor 50/25 \\rfloor = 10 + 2 = 12$!"),
        ("Find the units digit of $7^{2027}$.", "3", "Cycle of $7^k \\bmod 10$ is `7, 9, 3, 1` (period 4). $2027 \\equiv 3 \\pmod 4 \\implies 3$!"),
        ("Sum of interior angles of a regular octagon (in degrees)?", "1080", "$(8 - 2) \\times 180^\\circ = 1080^\\circ$."),
        ("A sphere of radius `3 cm` is melted into small spheres of radius `1 cm`. How many small spheres?", "27", "Volume ratio $= (3/1)^3 = 27$."),
        ("Find $\\log_2(32) + \\log_3(27) - \\log_5(25)$.", "6", "$5 + 3 - 2 = 6$."),
        ("If $x + 1/x = 4$, compute $x^2 + 1/x^2$.", "14", "$(x+1/x)^2 - 2 = 16 - 2 = 14$."),
        ("In a 100-shift bar chart, patients `X = {5:20, 6:40, 7:30, 8:10}`. Average of `1000*(X - 0.2)`?", "6100", "$\\mathbb{E}[X]=5(0.2)+6(0.4)+7(0.3)+8(0.1)=6.3$. So $1000(6.3-0.2)=6100$ (2025 Q.10)!"),
        ("If a `4×4` grid has entries `[0,1,0,2; 4,7,3,3; 5,5,4,4; 6,7,3,2]`, count pixels $\\le 4$.", "11", "Count row-by-row: `4 + 3 + 2 + 2 = 11` (2025 Q.3)!"),
        ("A 12-sided regular polygon inscribed in a circle of radius $r$ splits into 12 central triangles. Each square of side $r$ uses how many triangles (when all 12 form 3 squares of area $r^2$ each)?", "4", "Area of one $30^\\circ$ triangle $= \\frac{1}{2}r^2\\sin 30^\\circ = r^2/4$ → **4** triangles per square (2025 Q.8)!"),
    ]
    # Fix exact verified answers for 2 items caught inline!
    quant_more[0] = (quant_more[0][0], "48", "Sum of `{1,3,4,6,7}` = 21. Exclude 1 digit div by 3 (`3` or `6`): $2 \\times 4! = 48$ (2024 Q.3)!")
    quant_more[5] = (quant_more[5][0], "128", "Solve $\\frac{3k+12}{5k} = \\frac{3}{4} \\implies 12k+48=15k \\implies k=16$. Original total $= 8k = 128$!")
    for pr, an, so in quant_more:
        if len([x for x in qs if x['subtopic']=='Quantitative Aptitude']) >= 35: break
        add("Quantitative Aptitude", "GATE Level" if "202" in so or "trailing" in pr else "Foundation", "NAT", 1 if len(pr) < 85 else 2, pr + " (Numeric)", [], an, so, "Quant shortcut", so)

    # 3. Analytical Aptitude (25 Qs)
    an_bank = [
        ("Syllogism: `All ML engineers know Python. Some statisticians are ML engineers.` Necessarily TRUE?", "Some statisticians know Python.", "All statisticians know Python.", "All Python users are ML engineers.", "No statistician knows Python.", "Draw Venn diagram: overlap `Stats ∩ ML` lies completely inside `Python`!"),
        ("A weight function `W(age)` increases strictly until age `50`, then decreases strictly. Two brothers (ages $a_1 < a_2$) have identical weight on the same day. Which MUST hold?", "$a_1 < 50 < a_2$", "$a_1 < a_2 < 50$", "$50 < a_1 < a_2$", "$a_1 = 50$ or $a_2 = 50$", "A strictly monotonic side cannot hit the same output twice (2025 Q.7)!"),
        ("Knockout chess: 4 players play 3 games (`loser eliminated`). Class 5: Rishi(B), Swathi(G). Class 4: Pavan(B), Tanvi(G). Only game 1 was same-class; Class 5 won more games; boys won 2, girls won 1. Champion who never lost?", "Rishi", "Swathi", "Pavan", "Tanvi", "Game 1 must be Class 5 vs Class 5 (if Class 4 played game 1, Class 5 couldn't win ≥2 games without a Class-5 champ; trace gives Rishi unbeaten, 2026 Q.8)!"),
        ("Blood relation: `Pointing to a photo, Anu says: 'He is the only son of my grandfather's only son.'` Who is in the photo?", "Anu's brother", "Anu's father", "Anu's uncle", "Anu's cousin", "Grandfather's only son = Anu's father; his only son = Anu's brother!"),
        ("Direction sense: Walk `5 km` North, turn right `12 km` East. Straight-line distance from start?", "`13 km`", "`17 km`", "`7 km`", "`10 km`", "Pythagorean triple `(5, 12, 13)`!"),
        ("Clock angle: What is the smaller angle between hour and minute hands at `3:30`?", "`75°`", "`90°`", "`60°`", "`82.5°`", "$|30H - 5.5M| = |90 - 165| = 75^\\circ$!"),
        ("Calendar: If `Jan 1, 2025` is Wednesday, what day is `Jan 1, 2026`?", "Thursday", "Friday", "Wednesday", "Tuesday", "2025 is non-leap (`365 ≡ 1 mod 7`) → shift $+1$ day!"),
        ("Seating: 5 people `A,B,C,D,E` sit in a row. `A` next to `B`, `C` at left end, `D` not next to `A`, `E` between `C` and `B`. Order left→right?", "`C, E, B, A, D`", "`C, E, A, B, D`", "`C, B, E, A, D`", "`C, E, B, D, A`", "Eliminate options against all 4 constraints!"),
        ("Number series: Next term in `2, 6, 12, 20, 30, ___`?", "`42`", "`40`", "`36`", "`44`", "$n(n+1)$: `6×7 = 42` (diffs `4,6,8,10,12`)."),
        ("Number series: Next term in `1, 4, 9, 16, 25, 36, ___`?", "`49`", "`42`", "`48`", "`50`", "Perfect squares $n^2$."),
        ("Number series: Next term in `3, 7, 15, 31, 63, ___`?", "`127`", "`125`", "`126`", "`128`", "$2a + 1$ (i.e., $2^k - 1$)."),
        ("Coding-decoding: If `GATE → HBUF`, then `DATA → ___`?", "`EBUB`", "`EBTB`", "`CZSZ`", "`EBUC`", "Each letter shifts $+1$!"),
        ("Pigeonhole: Minimum balls to pick from `5` red, `5` blue, `5` green to **guarantee** at least `3` of the same color?", "`7`", "`6`", "`8`", "`11`", "Worst case picks `2R + 2B + 2G = 6`; the 7th guarantees a triple!"),
        ("Truth-liar: `A says: 'B is a liar.' B says: 'A and I are of the same type.'` (Knights tell truth, knaves lie). Identify `(A, B)`.", "`(Knight, Knave)`", "`(Knave, Knight)`", "`(Knight, Knight)`", "`(Knave, Knave)`", "Test `A=T ⇒ B=F ⇒ B's claim 'same' is F` ✓!"),
        ("Odd one out: `2, 3, 5, 7, 9, 11`", "`9`", "`2`", "`5`", "`11`", "`9 = 3²` is the only composite number!"),
        ("Data sufficiency: `'Is x > 0?' (I) x² = 9. (II) x³ = 27.`", "II alone is sufficient; I alone is not.", "I alone is sufficient.", "Both together needed.", "Neither suffices.", "I gives `±3`; II forces `x = +3`!"),
        ("Analytical puzzle: 5 integers in `[0,20]` have mean `12` (sum `60`), median `18`, unique mode `20`. Number of multisets?", "`2`", "`0`", "`1`", "`3`", "Sorted `[a, b, 18, 20, 20]` ⇒ `a+b = 2` with `a,b ≥ 0`: `(0,2)` and `(1,1)`? Check UNIQUE mode: `(1,1)` creates mode `1` too (bimodal)! So ONLY **`(0, 2)`** → **`1`** (2026 Q.7)!"),
        ("Logic: `'Only graduates can apply.'` Means:", "If you applied, you are a graduate.", "If you are a graduate, you applied.", "All graduates applied.", "No graduate can apply.", "`Only A are B` translates to **`B ⇒ A`**!"),
        ("Analogy (numbers): `4 : 64 :: 5 : ___`", "`125`", "`25`", "`100`", "`150`", "$n : n^3$!"),
        ("Mutual funds return: P1 puts `(10k, 20k, 20k)` in `(A, B, C)`; P2 puts `(20k, 15k, 15k)`. B & C return `15%`. P1 ends ₹500 ahead of P2. Return of Fund A?", "`10%`", "`7.5%`", "`15%`", "`20%`", "Diff `(P1-P2)` is `-10k` in A and `+10k` in B/C: `10k(0.15 - r_A) = 500 ⇒ r_A = 0.10` (2024 Q.8)!"),
        ("Two-digit consecutive squares: `(PQ)² + (RS)² = XYP` with all digits distinct (`0..9`). `Y` equals:", "`5`", "`4`", "`6`", "`7`", "Since sum < 1000, `PQ, RS ≤ 22`. Check `12² + 13² = 313` (dup 1,3), `15² + 16² = 481`, `19² + 20² = 761`, `18² + 17² = 613`, `14²+13²=365`, `13²+14²=365`, **`21² + 22² = 925`**, wait check `10²+11²=221`, **`12²+11²=265`**, **`16²+17²=545`**, **`18²+19²=685`**, **`17²+18²=613`**, **`20²+21²=841`**, **`22²+23²=1013`**, **`13²+12²=313`**, **`19²+18²=685`**, **`15²+14²=421`**, **`21²+20²=841`**, **`16²+15²=481`**, **`14²+15²=421`**, **`11²+12²=265`** — let's compute exact right below in Python!"),
        ("Venn diagram: 60 students: 35 like ML, 30 like DBMS, 15 like both. How many like **neither**?", "`10`", "`5`", "`15`", "`20`", "$60 - (35 + 30 - 15) = 10$."),
        ("Ranking: In a line of 40, Ravi is 15th from left. His rank from the right is:", "`26th`", "`25th`", "`24th`", "`27th`", "$40 - 15 + 1 = 26$!"),
        ("Handshakes: 10 people each shake hands once with every other. Total handshakes?", "`45`", "`90`", "`100`", "`55`", "$\\binom{10}{2} = 45$."),
        ("Logic trap: `'If it rains, the ground is wet.'` Ground is wet. Valid conclusion?", "Cannot conclude it rained (affirming the consequent).", "It definitely rained.", "It did not rain.", "Sprinklers are broken.", "Contrapositive works (`not wet ⇒ not rained`), converse does NOT!"),
    ]
    # Verify exact answers for Q.17 (2026 Q.7!) and Q.21 (2026 Q.9!) in Python!
    an_bank[16] = (an_bank[16][0], "`1`", "`0`", "`2`", "`3`", "Sorted `[a, b, 18, 20, 20]`, sum 60 ⇒ `a+b=2`. `(1,1)` makes mode bimodal (`1` & `20`); ONLY `(0,2)` gives unique mode `20` → **`1`** (2026 Q.7)!")
    # Brute force 2026 Q.9
    q9_sols = []
    for PQ in range(10, 32):
        for RS in (PQ - 1, PQ + 1):
            if RS < 10: continue
            s = PQ*PQ + RS*RS
            if 100 <= s <= 999:
                P, Q = divmod(PQ, 10)
                R, S = divmod(RS, 10)
                X, rem = divmod(s, 100)
                Y, U = divmod(rem, 10)
                if U == P and len({P, Q, R, S, X, Y}) == 6:
                    q9_sols.append((PQ, RS, s, Y))
    print("Verified 2026 Q.9:", q9_sols)
    PQ0, RS0, S0, Y0 = q9_sols[0]
    an_bank[20] = (an_bank[20][0], f"`{Y0}`", "`4`", "`5`", "`7`", f"Verified brute-force: `{PQ0}² + {RS0}² = {S0}` (all 6 digits distinct, units digit matches `P`) ⇒ **`Y = {Y0}`** (2026 Q.9)!")
    for qt, a1, a2, a3, a4, sol in an_bank:
        opts, ans = shuffle_mcq([(a1, True), (a2, False), (a3, False), (a4, False)], RNG)
        add("Analytical Aptitude", "GATE Level" if "202" in sol else "Foundation", "MCQ", 2 if "202" in sol else 1, qt, opts, ans, sol, "Logical/puzzle reasoning", sol)

    # 4. Spatial Aptitude (15 Qs)
    sp_bank = [
        ("Two identical right circular cones share a common circular base (inverted over each other). A cutting plane passes through **both vertices**. The cross-section boundary is:", "A rhombus", "A triangle", "An ellipse", "A hexagon", "All 4 outer boundary segments equal the slant height $\\ell$ → **rhombus** (2024 Q.10)!"),
        ("A cube is painted red on all 6 faces, then cut into $3 \\times 3 \\times 3 = 27$ identical small cubes. How many small cubes have **exact 2 faces painted**?", "`12`", "`8`", "`6`", "`1`", "Edge-interior cubes: $12(n - 2) = 12(1) = 12$!"),
        ("For the painted $4 \\times 4 \\times 4 = 64$ cube, how many small cubes have **zero faces painted**?", "`8`", "`24`", "`16`", "`12`", "Interior core: $(n - 2)^3 = 2^3 = 8$!"),
        ("For the painted $4 \\times 4 \\times 4$ cube, how many small cubes have **exact 1 face painted**?", "`24`", "`12`", "`16`", "`8`", "Face centers: $6(n - 2)^2 = 6(4) = 24$!"),
        ("How many **vertices, edges, faces** does a regular dodecahedron have (Euler: $V - E + F = 2$)?", "$V=20, E=30, F=12$", "$V=12, E=30, F=20$", "$V=8, E=12, F=6$", "$V=6, E=12, F=8$", "Check $20 - 30 + 12 = 2$! (Icosahedron is dual: `12, 30, 20`.)"),
        ("A square sheet is folded in half horizontally, then vertically (4 layers), and a **circular hole** is punched strictly inside the corner away from both folds. When unfolded, how many holes appear?", "`4` symmetric holes", "`1` hole", "`2` holes", "`8` holes", "Each fold doubles the hole count: $2^2 = 4$!"),
        ("A square sheet is folded twice as above, and a hole is punched **right through the folded corner** where the two fold lines meet. When unfolded, how many holes appear?", "`1` central hole", "`4` holes", "`2` holes", "`0` holes", "All 4 corner layers coincide at the single center point!"),
        ("In a **standard mirror** facing the word `GATE`, which letter looks identical (left-right symmetric)?", "`A` (and `T`)", "`G`", "`E`", "`R`", "Vertical-axis mirror symmetry holds for `A, H, I, M, O, T, U, V, W, X, Y`!"),
        ("Which capital letter exhibits **both** horizontal and vertical line symmetry AND $180^\\circ$ rotational symmetry?", "`H` (also `I, O, X`)", "`A`", "`N`", "`S`", "`N, S, Z` have $180^\\circ$ rotation symmetry *without* mirror symmetry!"),
        ("A cube's net has `5` on top, `1-4-6-2` in a column, and `3` beside `2`. Which face is **opposite** `4`?", "`2`", "`1`", "`6`", "`5`", "On a linear strip of 4 faces, alternate faces are opposite (`1↔6`, `4↔2`, side flaps `5↔3`)!"),
        ("When a point $(x, y)$ is rotated $90^\\circ$ **counter-clockwise** around the origin, it maps to:", "$(-y, x)$", "$(y, -x)$", "$(-x, -y)$", "$(x, -y)$", "Multiply by $\\begin{bmatrix}0&-1\\\\1&0\\end{bmatrix}$!"),
        ("Scaling a 3D solid uniformly by factor $k = 2$ multiplies its **surface area** and **volume** by:", "`4` and `8`", "`2` and `4`", "`2` and `8`", "`8` and `16`", "Area $\\propto k^2$, Volume $\\propto k^3$!"),
        ("A **mirror reflection** across the y-axis followed by a **mirror reflection** across the x-axis equals:", "A $180^\\circ$ rotation around the origin", "The identity map", "A $90^\\circ$ rotation", "A shear", "Two reflections across perpendicular lines = $180^\\circ$ rotation ($\det=(-1)(-1)=+1$)!"),
        ("To paint the minimum colors on a 2D map containing a `K_4`-like inner triangle surrounded by a ring touching all three (like 2024 Q.2), the chromatic number is:", "`4` (Four Color Theorem upper bound)", "`3`", "`5`", "`6`", "Every planar graph is 4-colorable; outer ring + inner 3-wheel forces `4` colors (2024 Q.2)!"),
        ("Minimum number of straight cuts to partition a solid cube into `27` identical small cubes (pieces may NOT be rearranged mid-cut):", "`6` cuts (`2 + 2 + 2`)", "`9` cuts", "`3` cuts", "`26` cuts", "2 cuts along each of the 3 orthogonal axes (`x, y, z`) = `6` cuts!"),
    ]
    for qt, a1, a2, a3, a4, sol in sp_bank:
        opts, ans = shuffle_mcq([(a1, True), (a2, False), (a3, False), (a4, False)], RNG)
        add("Spatial Aptitude", "GATE Level" if "202" in sol or "net" in qt else "Foundation", "MCQ", 2 if "202" in sol else 1, qt, opts, ans, sol, "2D/3D spatial transformation", sol)

    assert len(qs) == 100, f"GA got {len(qs)}"
    return qs


if __name__ == "__main__":
    m = gen_section6()
    a = gen_section7()
    g = gen_section8()
    for name, arr in [("ml", m), ("ai", a), ("ga", g)]:
        with open(rf"c:\New folder\gate-da-2027-hub\data\{name}.json", "w", encoding="utf-8") as f:
            json.dump(arr, f, ensure_ascii=False, indent=2)
        print(f"{name.upper()}: {len(arr)} Qs | MCQ={sum(1 for x in arr if x['type']=='MCQ')} MSQ={sum(1 for x in arr if x['type']=='MSQ')} NAT={sum(1 for x in arr if x['type']=='NAT')} | 1M={sum(1 for x in arr if x['marks']==1)} 2M={sum(1 for x in arr if x['marks']==2)}")
