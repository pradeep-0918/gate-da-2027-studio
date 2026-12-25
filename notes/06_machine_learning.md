# ML — Machine Learning
> **Historical GATE DA Weightage (2024–2026):** 16.9% (15M → 14M → 14M — rock-steady!)

Consistent top-3 pillar combining mathematical formulations (OLS, Lasso/Ridge, SVM margins, ReLU backprop, PCA eigen-variance) with crisp conceptual distinctions (generative vs discriminative, linkage choices, bias-variance, data leakage).

---

## 1. Linear, Ridge, Lasso & Logistic Regression
**Tags:** `Lasso/Ridge` · `LogReg Convexity` · `High-Yield`  |  **Linked Practice Subtopic:** `Linear & Ridge Regression`

### Core Theory & Formulas
- **OLS:** $\hat{\beta} = (X^T X)^{-1} X^T y$ (needs full column rank $d$). Origin-only $y=wx$: $w^* = \frac{\sum x_i y_i}{\sum x_i^2}$. Hat matrix $H = X(X^T X)^{-1} X^T$ (symmetric, idempotent, $\text{trace}(H)=p$).
- **Ridge ($L_2$) vs Lasso ($L_1$):**
  - 1D orthonormal Ridge: $w^*_{L2} = \frac{w_{\text{OLS}}}{1+\lambda}$ (smooth shrinkage, never exact 0, fixes multicollinearity since $X^T X + \lambda I \succ 0$ even when $d > n$).
  - 1D orthonormal Lasso: $w^*_{L1} = \text{sign}(w_{\text{OLS}})\max(|w_{\text{OLS}}|-\lambda, 0)$ (soft-thresholding → exact zeros via diamond corners!).
- **Logistic Regression:** $\hat{p} = \sigma(w^T x + b)$; linear log-odds $\ln\frac{\hat{p}}{1-\hat{p}} = w^T x + b$. Gradient of single-sample NLL $+ \frac{\lambda}{2}\|w\|^2$: $(\hat{p}-y)x + \lambda w$. Hessian $X^T D X + \lambda I$ (PSD when $\lambda=0$, strictly PD when $\lambda>0$!).
- **LDA vs QDA:** Fisher LDA maximizes $\frac{u^T S_B u}{u^T S_W u} \implies S_W^{-1} S_B u^* = \lambda u^*$, at most $C-1$ directions. Equal $\Sigma_k \implies$ linear (LDA); unequal $\implies$ quadratic (QDA).

### Worked Examples
- **Example 1 (1D Lasso vs Ridge):** $w_{\text{OLS}}=3, \lambda=1.2 \implies w^*_{L1}=1.80$, $w^*_{L2}=3/2.2 \approx 1.364$. At $\lambda=4$: Lasso gives **`0`**, Ridge gives `0.6`!
- **Example 2 (2026 Q.55 custom hybrid):** Ridge regularizer paired with **MAE** loss — read the exact formula written in the prompt!
- **Example 3 (2025 Q.55 nearest centroid):** $\|\mu_r-x\|^2 - \|\mu_g-x\|^2$ cancels $\|x\|^2$, leaving a strictly **linear** classifier!

### All Exam Angles (How IITs Twist This)
- **Separable-data LogReg trap:** With $\lambda=0$ on linearly separable data, $\|(w,b)\|\to\infty$ as NLL $\to 0$ (no finite minimizer!).
- **Intercept penalty:** Never regularize the bias $b$ — shifts would distort predictions.
- **LDA dimension cap:** $C=5$ classes in $d=50$ yields at most **$4$** LDA components, NOT $50$.

### Hidden Techniques & Speed Shortcuts
- **$L_1$ vs $L_2$ Loss:** Squared error optimal constant = **mean**; MAE optimal constant = **median**.

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Generative (NB, LDA, GMM) | Discriminative (LogReg, SVM) | Generative models $P(x|y)P(y)$ (can sample $x$); discriminative models $P(y|x)$ or boundary directly |
| Lasso ($L_1$) | Ridge ($L_2$) | $L_1$ performs sparse feature selection; $L_2$ shrinks correlated features smoothly together |
| MAE / MSE | $\ell_1$ / $\ell_2$ penalty | Data loss vs weight penalty — mix-and-match is fair game (2026 Q.55!) |

---

## 2. SVM, Decision Trees, Naive Bayes, k-NN & Evaluation
**Tags:** `SVM Margin` · `Gini/IG` · `CV & F1`  |  **Linked Practice Subtopic:** `SVM & Perceptron`

### Core Theory & Formulas
- **Hard-Margin SVM:** Maximize total margin $\frac{2}{\|w\|_2}$ (half-margin $= \frac{1}{\|w\|_2}$) subject to $y_i(w^T x_i + b) \ge 1$. Active constraints ($=1$) are **support vectors**; dropping non-SVs leaves $(w^*, b^*)$ unchanged!
- **Soft-Margin SVM:** $\min \frac{1}{2}\|w\|^2 + C\sum \xi_i$, hinge loss $\xi_i = \max(0, 1 - y_i f(x_i))$. Regimes: $\xi=0$ (outside margin), $0<\xi<1$ (correct inside margin), $\xi=1$ (on boundary), $\xi>1$ (misclassified).
- **Naive Bayes params ($C$ classes, $K$ binary features):** $(C-1) + CK$ independent params (linear vs exponential $C(2^K-1)+C-1$!). Use Laplace smoothing $\frac{\text{count}+1}{N_c + V}$.
- **Decision Trees:** Entropy $H = -\sum p_c \log_2 p_c$ (max $1.0$); Gini $G = 1 - \sum p_c^2$ (max $0.5$). C4.5 Gain Ratio $= \text{IG}/\text{SplitInfo}$ fixes ID3 high-cardinality bias.
- **Bias–Variance & Metrics:** $\mathbb{E}[\text{MSE}] = \text{Bias}^2 + \text{Var} + \sigma_\varepsilon^2$. $F_1 = \frac{2\,TP}{2\,TP+FP+FN}$ (harmonic mean!).

### Worked Examples
- **Example 1 (2025 Q.53 SVM):** Class $+1$: `{(2,0),(0,2),(2,2)}`, Class $-1$: `{(0,0)}`. Line $x_1+x_2-1=0$ hits 3 SVs (`(0,0),(2,0),(0,2)`), $\|w\|=\sqrt{2}$, margin $= 2/\sqrt{2}=\sqrt{2}$.
- **Example 2 (2026 Q.12 LOOCV):** 1000 samples, 100 held out for test → LOOCV makes **`900`** splits (never include test set!).
- **Example 3 (Gini vs IG):** Root `5Y/5N` split into `Low(2Y/2N), Med(3Y/0N), High(0Y/3N)` → IG $= 0.60$ bits, Gini Gain $= 0.30$.

### All Exam Angles (How IITs Twist This)
- **Total vs half margin:** Always check whether prompt defines margin as $2/\|w\|$ or $1/\|w\|$.
- **Disjoint convex hulls = linearly separable** (instant 2D check for 2024 Q.53 & XOR!).
- **Scaling invariance:** Trees/RF need NO scaling; k-NN, k-Means, SVM, PCA **require** scaling!

### Hidden Techniques & Speed Shortcuts
- **LOOCV Variance Trap:** Despite low bias, LOOCV folds share $n-2$ samples (correlated models) so variance can *exceed* 5/10-fold CV!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Precision $TP/(TP+FP)$ | Recall $TP/(TP+FN)$ | Precision penalizes False Positives (spam); Recall penalizes False Negatives (cancer) |
| Accuracy | Macro/Binary $F_1$ | On 99:1 skew, dummy classifier gets 99% accuracy yet **0%** Recall & $F_1$ |
| Polynomial kernel dim | RBF kernel dim | Degree-$d$ in $\mathbb{R}^p$: $\binom{p+d}{d}$; RBF: **infinite-dimensional**! |

---

## 3. Neural Networks (MLP), Clustering & PCA
**Tags:** `MLP/ReLU` · `Clustering` · `PCA Error`  |  **Linked Practice Subtopic:** `Clustering & PCA`

### Core Theory & Formulas
- **MLP Parameter Count:** $\sum_l (n_l n_{l+1} + n_{l+1})$ with biases (drop $+n_{l+1}$ if prompt says *no bias*!).
- **Backprop through ReLU:** $\text{ReLU}'(z) = \mathbf{1}[z > 0]$ — a dead neuron ($z \le 0$) zeros out all gradients passing through it!
- **Clustering:** Euclidean $k$-means alternates nearest-centroid & mean update (monotonically lowers SSE to **local** min; Voronoi cells are **convex**!). $k$-medoids picks actual data points (robust to outliers, arbitrary distances). Hierarchical linkage: **Single** (`min`, chains), **Complete** (`max`, compact, outlier-sensitive), **Average** (`mean`).
- **PCA:** Center data first! Eigenvectors of $\Sigma = \frac{1}{n}\tilde{X}^T\tilde{X}$ are pairwise **orthogonal** ($90^\circ$). Explained variance ratio $= \frac{\sum_{i\le k}\lambda_i}{\sum \lambda_i}$. **Total SSE reconstruction error** $= \sum_{i>k} \mu_i(\tilde{X}^T\tilde{X}) = n\sum_{i>k}\lambda_i(\Sigma)$.

### Worked Examples
- **Example 1 (2024 Q.43 Positive ReLU Collapse):** When all inputs & weights $> 0$, drop every ReLU and multiply weight matrices $W_3 W_2 W_1$ directly!
- **Example 2 (2026 Q.11 & 2025 Q.60 PCA):** Angle between any two distinct PCs = **$90^\circ$**; variance along PC1 = **$\lambda_1$**.
- **Example 3 (2024 Q.19 Voronoi Convexity):** If `[1,1]` and `[-1,1]` belong to Cluster 3 in Euclidean $k$-means, midpoint `[0,1]` MUST also belong to Cluster 3!

### All Exam Angles (How IITs Twist This)
- **Zero-init symmetry trap:** Setting all hidden weights to `0` keeps every neuron identical forever!
- **Linear-activation collapse:** Deep network without nonlinearities = single affine layer.
- **PCA centering vs scaling:** Centering is mandatory; scaling changes the resulting PCs!

### Hidden Techniques & Speed Shortcuts
- **Softmax Shift Invariance:** $\text{softmax}(z - \max z) = \text{softmax}(z)$ — prevents overflow and solves `[2,2,2]` instantaneously (`1/3`).

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| $k$-Means | $k$-Medoids (PAM) | Mean (Euclidean, outlier-sensitive) vs actual observed point (any metric, outlier-robust) |
| Agglomerative (bottom-up) | Divisive (top-down) | Merge $n\to 1$ vs Split $1\to n$ |
| PCA | LDA | Unsupervised (max variance, up to $d$ axes) vs Supervised (max class separation, up to $C-1$ axes) |

---
