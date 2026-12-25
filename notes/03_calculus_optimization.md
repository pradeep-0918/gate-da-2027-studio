# CO — Calculus and Optimization
> **Historical GATE DA Weightage (2024–2026):** 7.5% standalone (8M → 9M → 2M; ~8M embedded in 2026!)

Even when standalone C&O marks dip, calculus powers SGD, Backprop, Lasso/Ridge, Logistic Regression, and Rayleigh quotients. Master parity shortcuts, Taylor expansions, boundary checks, and convexity counterexamples.

---

## 1. Limits, Continuity, Differentiability & Taylor Series
**Tags:** `Taylor Limits` · `Parity` · `Lipschitz`  |  **Linked Practice Subtopic:** `Limits`

### Core Theory & Formulas
- **Core Maclaurin Series:** $e^x = 1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\dots$; $\sin x = x-\frac{x^3}{6}+\dots$; $\cos x = 1-\frac{x^2}{2}+\frac{x^4}{24}-\dots$; $\ln(1+x) = x-\frac{x^2}{2}+\frac{x^3}{3}-\dots$; $\tan x = x+\frac{x^3}{3}+\dots$.
- **$1^\infty$ Limit Formula:** If $f\to 1$ and $g\to\infty$, $\lim f(x)^{g(x)} = \exp(\lim g(x)(f(x)-1))$.
- **Parity Rule:** Odd $f$ ⇒ all **even** derivatives at $0$ vanish; Even $f$ ⇒ all **odd** derivatives at $0$ vanish.
- **Hölder/Lipschitz Collapse:** If $|f(x)-f(y)| \le C|x-y|^\alpha$ with **$\alpha > 1$**, then $f'(x)\equiv 0 \implies f$ is **constant** (2025 Q.59)!

### Worked Examples
- **Example 1 (2024 Q.60):** $\lim_{x\to 0}\frac{\ln((x^2+1)\cos x)}{x^2} = \lim\frac{(x^2) + (-x^2/2)}{x^2} = 0.5$.
- **Example 2 (2025 Q.14):** $f(x)=\sinh(x)$ is odd $\implies f^{(10)}(0) = 0$ immediately!
- **Example 3 (2024 Q.33):** $\sigma'(x) = \sigma(x)(1-\sigma(x))$. At $\sigma(x)=0.4$, slope $= 0.4\times 0.6 = 0.24$.

### All Exam Angles (How IITs Twist This)
- **High-order $0/0$ limits:** Taylor expands in 10s where L'Hôpital takes 4 messy rounds.
- **Piecewise gluing (2024 Q.37):** Match BOTH $f$ and $f'$ from left & right at breakpoints.
- **Squeeze theorem trap:** $x^2\sin(1/x) \to 0$ even though L'Hôpital fails!

### Hidden Techniques & Speed Shortcuts
- **Coefficient Matching for $f^{(k)}(0)$:** Expand series directly and multiply coeff of $x^k$ by $k!$.

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Lipschitz ($\alpha=1$) | Hölder ($\alpha > 1$) | $\alpha=1$ bounds slope (e.g., $\sin x, |x|$); $\alpha>1$ forces constant function! |
| Differentiable at $c$ | Composition $f\circ g$ diff at $c$ | Requires $f$ differentiable at **$g(c)$**, NOT just at $c$! |
| Continuous everywhere | Differentiable everywhere | ReLU and $|x|$ are continuous everywhere yet non-differentiable at $0$ |

---

## 2. Extrema, Convexity, Gradient Descent & Multivariate Bridge
**Tags:** `Convexity` · `GD Stability` · `Overdue 2027`  |  **Linked Practice Subtopic:** `Optimization & Convexity`

### Core Theory & Formulas
- **2nd Derivative Test:** $f'(x^*)=0, f''(x^*)>0 \implies$ **local** min (NOT necessarily global!). If $f''(x^*)=0$: check first nonzero $f^{(k)}(x^*)$ — **even $k$** gives extremum, **odd $k$** gives inflection.
- **Closed-Interval Rule:** Always compare ALL critical points **plus both endpoints** (watch half-open intervals like $(-1, 3]$ in 2026 Q.27!).
- **Strict Convexity:** $f''(x) > 0 \implies$ at most one stationary point, at most one local/global min — **does NOT guarantee existence** (counterexample: $e^x$!).
- **GD Convergence on $L$-smooth quadratic:** $w_{t+1} = w_t - \eta f'(w_t)$ converges $\iff 0 < \eta < 2/L$ (1-step optimum at $\eta = 1/L$).
- **2D Hessian Test:** $H_{11}>0$ and $\det(H)>0 \implies$ PD (strict local min); $\det(H)<0 \implies$ saddle point.

### Worked Examples
- **Example 1 (2025 Q.51):** $f''(x)>0\;\forall x$ does NOT imply a minimum exists — $f(x)=e^x$ drops to $0$ only as $x\to-\infty$.
- **Example 2 (2026 Q.27):** $f(x)=x^3-3x^2+2$ on $(-1,3]$ hits value $2$ at BOTH $x=0$ AND endpoint $x=3$!
- **Example 3 (Lagrange Distance):** $\min x^2+y^2$ s.t. $2x+y=10$ equals $\frac{10^2}{2^2+1^2} = 20$ at $(4,2)$.

### All Exam Angles (How IITs Twist This)
- **'Local' vs 'Global' word trap:** $f'(x^*)=0, f''(x^*)>0$ guarantees *local* min only (2024 Q.15).
- **Minimum of derivative (2025 Q.49):** Minimize $f'(x)$ by setting $f''(x)=0$ with $f'''(x)>0$!
- **Constrained min vs unconstrained min:** Substitute constraint or apply $\nabla f = \lambda \nabla g$.

### Hidden Techniques & Speed Shortcuts
- **AM–GM Bypass:** Positive terms with fixed product (like $x + 16/x \ge 8$) solve instantaneously without derivatives!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Local minimum | Global minimum | Equal automatically ONLY when $f$ is **convex** |
| Saddle point | Inflection point | 1D inflection changes concavity (e.g., $x^3$); multi-D saddle is min along one axis & max along another |
| Entropy $-p\ln p$ | Cross-entropy $-\ln p$ | Entropy is **concave**; negative entropy $x\ln x$ & NLL $-\ln p$ are **convex** |

---
