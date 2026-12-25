# PS — Probability and Statistics
> **Historical GATE DA Weightage (2024–2026):** 21.6% (15M → 19M → 21M)

Highest-weight core section across GATE DA 2024–2026 and the #1 NAT powerhouse. Success depends on algebraic recognition (memoryless shift, Rademacher sign-flip, odd-symmetry zero correlation, Poisson CLT) rather than brute-force integration.

---

## 1. Counting, Stars-and-Bars, Derangements & Involutions
**Tags:** `Combinatorics` · `Subsets` · `Recurrences`  |  **Linked Practice Subtopic:** `Counting (P&C)`

### Core Theory & Formulas
- **Permutations** (order matters): $P(n,r) = \frac{n!}{(n-r)!}$; with repeats: $\frac{n!}{n_1! n_2! \cdots n_k!}$.
- **Combinations** (order ignored): $\binom{n}{r} = \frac{n!}{r!(n-r)!}$.
- **Stars and Bars** (identical balls into distinct bins, sum $= n$):
  - Non-negative ($x_i \ge 0$): $\binom{n + k - 1}{k - 1}$.
  - Strictly positive ($x_i \ge 1$): $\binom{n - 1}{k - 1}$.
- **Derangements $D_n$** (no element in its own slot): $D_n = n!\sum_{k=0}^n \frac{(-1)^k}{k!} = (n-1)(D_{n-1}+D_{n-2})$. Values: $D_1=0, D_2=1, D_3=2, D_4=9, D_5=44, D_6=265$.
- **Involutions $a_n$** (bijections with $f(f(x)) = x$): $a_n = a_{n-1} + (n-1)a_{n-2}$ with $a_1=1, a_2=2, a_3=4, a_4=10, a_5=26, a_6=76$.

### Worked Examples
- **Example 1 (2026 Q.20 pattern):** Non-negative integer solution to $n_1+n_2+n_3+n_4=20$ chosen uniformly at random. $P(\text{all positive}) = \frac{\binom{19}{3}}{\binom{23}{3}} = \frac{969}{1771} \approx 0.547$.
- **Example 2 (2026 Q.19 pattern):** Non-empty subset $M \subseteq \{1,\dots,2026\}$. Product is even $\iff$ not all elements are odd. Total non-empty $= 2^{2026}-1$; all-odd non-empty $= 2^{1013}-1$. So $P(\text{even}) = \frac{2^{1013}(2^{1013}-1)}{2^{2026}-1}$.
- **Example 3 (2026 Q.33 pattern):** Bijections on $\{1,2,3,4\}$ with $f(f(n))=n$: either 0 swaps ($1$), 1 swap ($\binom{4}{2}=6$), or 2 disjoint swaps ($\frac{1}{2}\binom{4}{2}=3$). Total $= 1 + 6 + 3 = 10$.

### All Exam Angles (How IITs Twist This)
- **Direct count:** Compute $D_n$, $a_n$, or stars-and-bars integer count.
- **Ratio probability:** Place restricted count over unrestricted count (non-empty subsets: subtract $1$ from BOTH numerator and denominator!).
- **Recurrence recognition:** Hidden bijection/tiling/stack-permutation problems secretly evaluate Fibonacci, Catalan ($1,2,5,14,42$), or Involution sequences.
- **Parity / modular filter:** 'Product is even', 'divisible by 3' → flip to complement or partition digits mod $3$.

### Hidden Techniques & Speed Shortcuts
- **Complement First:** Whenever you see 'at least one even', 'product is even', or 'at least one 6', compute $1 - P(\text{none})$ immediately.
- **Empty-Set Trap:** 'Non-empty subset' subtracts $1$ from the total ($2^n - 1$) AND from the complement ($2^k - 1$). Check denominator carefully!
- **Fixed-point vs 2-cycle:** Any permutation satisfying $f^2 = \text{id}$ consists strictly of $1$-cycles and $2$-cycles.

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Non-negative solutions ($x_i \ge 0$) | Positive solutions ($x_i \ge 1$) | $\binom{n+k-1}{k-1}$ vs $\binom{n-1}{k-1}$ (subtract $1$ per bin first) |
| Derangement ($f(i)\ne i$) | Involution ($f(f(i))=i$) | Derangement forbids fixed points; involution allows fixed points and forbids cycles of length $\ge 3$ |
| Uniform subset | Non-empty subset | $2^n$ vs $2^n - 1$ outcomes in sample space |

---

## 2. Axioms, Independence, Bayes Theorem & Diagnostic Tests
**Tags:** `Conditional Prob` · `Bayes` · `High-Yield`  |  **Linked Practice Subtopic:** `Bayes & Conditional Prob`

### Core Theory & Formulas
- **Kolmogorov Axioms:** $P(E) \ge 0$, $P(\Omega)=1$, countable additivity for disjoint events.
- **Inclusion–Exclusion:** $P(A\cup B) = P(A)+P(B)-P(A\cap B)$. **Bonferroni lower bound:** $P(A\cap B) \ge P(A)+P(B)-1$.
- **Total Probability:** For partition $\{B_i\}$, $P(A) = \sum_i P(B_i)P(A\mid B_i)$.
- **Bayes Theorem:** $P(B_k\mid A) = \frac{P(B_k)P(A\mid B_k)}{\sum_i P(B_i)P(A\mid B_i)}$.
- **Mutual Independence (3 events):** Needs ALL 3 pairwise equalities **plus** $P(A\cap B\cap C) = P(A)P(B)P(C)$.

### Worked Examples
- **Example 1 (Medical Base Rate, 2026 Q.57):** Prevalence $P(D)=0.30$, sensitivity $P(+|D)=0.80$, false-positive rate $P(+|D^c)=0.10$. $P(D|+) = \frac{0.30\times 0.80}{0.30\times 0.80 + 0.70\times 0.10} = \frac{0.24}{0.31} \approx 0.774$.
- **Example 2 (Three-Box Posterior, 2025 Q.31):** Box priors $(1/2, 1/6, 1/3)$, white fractions $(1/3, 2/3, 1/2)$. Unnormalized weights: $(1/6, 1/9, 1/6) = (3, 2, 3)/18$. Posterior for Box 2 $= 2/(3+2+3) = 0.25$.
- **Example 3 (Pairwise ≠ Mutual Independence):** Toss 2 fair coins. $A$=Coin 1 is H, $B$=Coin 2 is H, $C$=Coins match. Every pair has $P(\cdot\cap\cdot)=1/4=(1/2)^2$ (pairwise independent!), yet $P(A\cap B\cap C)=1/4 \ne 1/8$.

### All Exam Angles (How IITs Twist This)
- **Direct posterior NAT:** Boxes, clinics, spam filters, factories — always normalize weighted priors.
- **Complement-given trap:** Given $P(T^c)$ instead of $P(T)$ (2024 Q.58) or specificity $P(-|D^c)$ instead of FPR $P(+|D^c)$!
- **MSQ independence traps:** Testing whether disjoint $\implies$ independent (FALSE when probs $>0$), or pairwise $\implies$ mutual (FALSE!).
- **Shared-element coupling (2026 Q.64):** Row-sum and col-sum in a Bernoulli matrix share one cell $A_{rc}$ — condition on $A_{rc}\in\{0,1\}$ to make the rest independent!

### Hidden Techniques & Speed Shortcuts
- **Unnormalized Weight Ratio:** Multiply `prior × likelihood` for each hypothesis, clear common denominators, then divide each by the sum.
- **Natural-Frequency Mental Check:** Out of 1,000 people with 1% prevalence → 10 sick (9 test +), 990 healthy (50 test +) → PPV $= 9/59 \approx 15.3\%$.

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Mutually exclusive ($A\cap B=\emptyset$) | Independent ($P(A\cap B)=P(A)P(B)$) | Cannot BOTH hold if $P(A)>0$ and $P(B)>0$! |
| Sensitivity / Recall $P(+|D)$ | Precision / PPV $P(D|+)$ | Reverse conditionals — differ massively when prevalence $P(D)$ is small |
| Specificity $P(-|D^c)$ | False Positive Rate $P(+|D^c)$ | $\text{FPR} = 1 - \text{Specificity}$ |

---

## 3. Conditional Expectation, Total Variance, Covariance & Symmetry
**Tags:** `EVE Law` · `Correlation` · `Overdue 2027`  |  **Linked Practice Subtopic:** `Conditional Exp & Var`

### Core Theory & Formulas
- **Tower Property (Law of Iterated Expectation):** $\mathbb{E}[\mathbb{E}[X\mid Y]] = \mathbb{E}[X]$ (2025 Q.11).
- **Law of Total Variance (EVE's Law):** $\mathrm{Var}(X) = \mathbb{E}[\mathrm{Var}(X\mid Y)] + \mathrm{Var}(\mathbb{E}[X\mid Y])$.
- **Covariance & Correlation:** $\mathrm{Cov}(X,Y) = \mathbb{E}[XY] - \mathbb{E}[X]\mathbb{E}[Y]$; $\rho = \frac{\mathrm{Cov}(X,Y)}{\sigma_X \sigma_Y} \in [-1, 1]$.
- **Pairwise-Difference Variance Identity (2026 Q.62):**
  $$\sum_{i=1}^n\sum_{j=1}^n (x_i - x_j)^2 = 2n \sum_{i=1}^n (x_i - \bar{x})^2$$
- **Sign-Flip Variance:** For $X\sim\text{Bern}(p)$ and independent $Y$ with $\mathbb{E}[Y]=0$: $(2X-1)^2 \equiv 1 \implies \mathrm{Var}((2X-1)Y) = \mathrm{Var}(Y)$!

### Worked Examples
- **Example 1 (Hierarchical Total Variance):** $N\sim\text{Bin}(4, 0.5)$, $Y\mid N=k \sim U(0,k)$. $\mathbb{E}[Y|N]=N/2$, $\mathrm{Var}(Y|N)=N^2/12$. $\mathbb{E}[N^2]=\mathrm{Var}(N)+(\mathbb{E}[N])^2=1+4=5$. So $\mathrm{Var}(Y)=\frac{5}{12}+\frac{1}{4}(1)=\frac{2}{3}$.
- **Example 2 (Odd-Symmetry Zero Correlation, 2026 Q.63):** $X\sim U(-1,1)$, $Y\mid X=x \sim U(x^2-0.1, x^2+0.1)$. $\mathbb{E}[XY] = \mathbb{E}[X \cdot X^2] = \mathbb{E}[X^3] = 0$, $\mathbb{E}[X]=0 \implies \rho(X,Y)=0$ despite exact quadratic dependence!
- **Example 3 (Indicator Subset Trick, 2024 Q.65):** $A\subseteq B \implies \mathbf{1}_A\mathbf{1}_B = \mathbf{1}_A \implies \mathrm{Cov}(\mathbf{1}_A, \mathbf{1}_B) = P(A)(1 - P(B))$.

### All Exam Angles (How IITs Twist This)
- **Two-stage random parameter:** $Y$ depends on random count $N$ → apply EVE's Law directly.
- **Zero-correlation paradox:** Given $Y = X^2 + \varepsilon$ with symmetric $X$ → answer `0` without integrating!
- **Pairwise sum given:** $\sum_{i,j}(x_i-x_j)^2$ hides sample variance $s^2$.

### Hidden Techniques & Speed Shortcuts
- **Second-Moment Trap:** Always compute $\mathbb{E}[N^2] = \mathrm{Var}(N) + (\mathbb{E}[N])^2$ (never square the mean alone).
- **Rademacher Cancel:** Any $\{-1, +1\}$ variable squared equals $1$ deterministically!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Uncorrelated ($\mathrm{Cov}(X,Y)=0$) | Independent ($f_{XY}=f_X f_Y$) | Independent $\implies$ Uncorrelated; reverse FALSE except for **jointly Gaussian** RVs! |
| Population Variance ($\div n$) | Sample Variance ($\div (n-1)$) | Bessel's correction ($n-1$) makes $S^2$ unbiased for $\sigma^2$ |
| $\mathrm{SD}(aX+b)$ | $\mathrm{Corr}(aX+b, cY+d)$ | SD uses $|a|$; Corr flips sign via $\mathrm{sign}(ac)$! |

---

## 4. Distributions, CDFs, Joint PDFs & Sampling Distributions
**Tags:** `Poisson/Exp` · `Chi-Sq/t/F` · `CLT`  |  **Linked Practice Subtopic:** `Continuous RVs & CDFs`

### Core Theory & Formulas
- **Discrete:** Bernoulli($p$): $p, p(1-p)$. Binomial($n,p$): $np, np(1-p)$. Poisson($\lambda$): $\lambda, \lambda$. Discrete Uniform($m$ ints): $\frac{m^2-1}{12}$.
- **Continuous:** Uniform($a,b$): $\frac{a+b}{2}, \frac{(b-a)^2}{12}$. **Exponential (rate $\lambda$):** PDF $\lambda e^{-\lambda x}$, mean $1/\lambda$, var $1/\lambda^2$, memoryless $P(X>s+t|X>s)=P(X>t)$. Floor $\lfloor X\rfloor \sim \text{Geom}$ with $q = e^{-\lambda}$.
- **Sampling Distributions** (for $X_i \stackrel{\text{i.i.d.}}{\sim} N(\mu,\sigma^2)$):
  - $Z^2 \sim \chi^2_1$ (mean $1$, **var $2$**); $\sum_{i=1}^n (X_i-\bar{X})^2/\sigma^2 \sim \chi^2_{n-1}$.
  - $\frac{\bar{X}-\mu}{S/\sqrt{n}} \sim t_{n-1}$; $\mathrm{Var}(t_\nu)=\frac{\nu}{\nu-2}$ for $\nu>2$ ($t_1$=Cauchy, heavier tails than $N(0,1)$!).
  - $\frac{U/d_1}{V/d_2} \sim F_{d_1, d_2}$ for independent $U\sim\chi^2_{d_1}, V\sim\chi^2_{d_2}$.
- **CLT:** For large $n$, $\sum_{i=1}^n X_i \approx N(n\mu, n\sigma^2)$ (standardize using $\sigma\sqrt{n}$!).

### Worked Examples
- **Example 1 (Poisson CLT Limit, 2026 Q.45):** $\lim_{n\to\infty}\sum_{k=0}^n \frac{e^{-n}n^k}{k!} = \lim_{n\to\infty} P(\text{Poisson}(n) \le n) = \Phi(0) = 0.5$.
- **Example 2 (Normal vs Cauchy, 2026 Q.28):** $\phi(0)=0.399 > h(0)=0.318$, and since $t_1$ has heavier upper tails past crossing $+c$, $1-H(c) > 1-\Phi(c) \implies \Phi(c) > H(c)$.
- **Example 3 (Triangular Joint PDF, 2024 Q.59):** $f(x,y)=cxy$ on $0<y<x<2$. Drop $c$! $f_{Y|X}(y|x) = \frac{y}{\int_0^x t\,dt} = \frac{2y}{x^2} \implies \mathbb{E}[Y|X=x]=\frac{2}{3}x$.

### All Exam Angles (How IITs Twist This)
- **Rate vs mean swap:** GATE 2024 Q.57 wrote `λ` as rate ($E=1/λ$); GATE 2026 Q.34 wrote `λ` as mean ($E=λ$) — READ EVERY WORD!
- **Transformed CDF:** $P(X^2 \le a^2) = F_X(a) - F_X(-a)$.
- **Non-rectangular support independence check:** If support is $0 < y < x < 1$, variables are **immediately dependent** even if formula factors!
- **càdlàg CDF axioms:** Non-decreasing, **right-continuous** (NOT left-continuous at discrete jumps!).

### Hidden Techniques & Speed Shortcuts
- **Geometric Probability:** For independent Uniforms, shade the polygon inside the rectangle — zero double integration needed.
- **Cancel constants in $f_{Y|X}$:** Any factor depending only on $x$ cancels out between numerator and marginal denominator!

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| Right-continuous (càdlàg) | Left-continuous | $F(x) = P(X \le x)$ jumps *at* $x$ and holds the upper value from the right |
| $\chi^2_2$ distribution | $\text{Exp}(\text{mean}=2)$ | IDENTICAL! $X_1^2 + X_2^2$ (standard normals) $\sim \chi^2_2 \equiv \text{Exp}(\lambda=1/2)$ |
| df of $t$-statistic | df of $Z^2$ | Sample mean $t$-test has **df $= n-1$** (not $n$!) |

---

## 5. MLE, Confidence Intervals & Hypothesis Testing (z, t, χ²)
**Tags:** `Overdue 2027` · `Inference` · `p-value`  |  **Linked Practice Subtopic:** `Hypothesis Testing`

### Core Theory & Formulas
- **Maximum Likelihood Estimation (MLE):** Maximize $\ell(\theta) = \sum_{i=1}^n \ln f(x_i; \theta)$ over $\theta$ (check boundary if support depends on $\theta$, e.g. $U(0,\theta) \implies \hat{\theta}_{\text{MLE}} = \max X_i$!).
- **Confidence Interval (known $\sigma$):** $\bar{x} \pm z_{\alpha/2}\frac{\sigma}{\sqrt{n}}$ (width $= 2\cdot\text{ME}$, scales as $1/\sqrt{n}$). Unknown $\sigma$: replace $z$ by $t_{n-1,\alpha/2}$ and $\sigma$ by $s$.
- **Test Statistics:**
  - $z$-test: $\frac{\bar{x}-\mu_0}{\sigma/\sqrt{n}}$.  $t$-test: $\frac{\bar{x}-\mu_0}{s/\sqrt{n}}$ (df $= n-1$).
  - $\chi^2$ GOF: $\sum \frac{(O_i - E_i)^2}{E_i}$ (df $= k - 1 - m$).  $\chi^2$ Independence ($r\times c$): df $= (r-1)(c-1)$.
- **Errors & Power:** $\alpha = P(\text{reject }H_0 \mid H_0\text{ true})$, $\beta = P(\text{fail to reject }H_0 \mid H_1\text{ true})$, $\text{Power} = 1 - \beta$.

### Worked Examples
- **Example 1 (MLE with log):** $f(x;\theta) = (\theta+1)x^\theta$ on $(0,1)$. $\hat{\theta} = -\frac{n}{\sum\ln x_i} - 1$.
- **Example 2 (Sample Size Scaling):** Halving CI margin of error requires **$4\times$** the sample size $n$.
- **Example 3 (Power Calculation):** $H_0:\mu=0$ vs $H_1:\mu=1$, $X\sim N(\mu,1)$, reject if $X>1.645$. Power $= P(X>1.645|\mu=1) = 1 - \Phi(0.645)$.

### All Exam Angles (How IITs Twist This)
- **CI vs Two-Sided Test duality:** A value $\mu_0$ lies outside the 95% CI $\iff$ $H_0:\mu=\mu_0$ is rejected at $\alpha=0.05$.
- **Boundary MLE trap:** For $U(0, \theta)$, $d\ell/d\theta = -n/\theta \ne 0$ — derivative fails; answer is $\max_i X_i$!
- **Misconception MSQ:** Testing false definitions of $p$-value and 95% CI!

### Hidden Techniques & Speed Shortcuts
- **Width = 2 × ME:** Always double-check whether the prompt asks for *margin of error* or *total width*.
- **Conservative Proportion $n$:** Plug $p = 0.5$ to maximize $p(1-p) = 0.25$.

### Look-Alike Terms Decoder
| Term A | Term B | Exact Difference / Trap |
| :--- | :--- | :--- |
| $p$-value | $P(H_0\text{ is true}\mid\text{data})$ | $p$-value is $P(\text{data as extreme}\mid H_0\text{ true})$ — NEVER the posterior of $H_0$! |
| Type I error ($\alpha$) | Type II error ($\beta$) | False alarm (reject true $H_0$) vs Missed detection (keep false $H_0$) |
| CI width | Margin of Error (ME) | Width $= 2 \times \text{ME}$ |

---
