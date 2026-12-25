"""
GATE 2027 DA Theory Notes & Pattern Playbook — Part 1 (Sections 1–4)
Each concept strictly follows the 5-block deep-study structure:
  1. Core Theory & Formulas
  2. Worked Examples (2–3 concrete examples)
  3. All Exam Angles (How IITs Twist This)
  4. Hidden Techniques & Shortcuts
  5. Look-Alike Terms Decoder (comparison table)
"""

NOTES_PART1 = [
  {
    "section": "Probability and Statistics",
    "code": "PS",
    "weightage": "21.6% (15M → 19M → 21M)",
    "file": "01_probability_statistics.md",
    "overview": "Highest-weight core section across GATE DA 2024–2026 and the #1 NAT powerhouse. Success depends on algebraic recognition (memoryless shift, Rademacher sign-flip, odd-symmetry zero correlation, Poisson CLT) rather than brute-force integration.",
    "concepts": [
      {
        "id": "ps-counting",
        "title": "Counting, Stars-and-Bars, Derangements & Involutions",
        "tags": ["Combinatorics", "Subsets", "Recurrences"],
        "subtopic_link": "Counting (P&C)",
        "theory": (
          "- **Permutations** (order matters): $P(n,r) = \\frac{n!}{(n-r)!}$; with repeats: $\\frac{n!}{n_1! n_2! \\cdots n_k!}$.\n"
          "- **Combinations** (order ignored): $\\binom{n}{r} = \\frac{n!}{r!(n-r)!}$.\n"
          "- **Stars and Bars** (identical balls into distinct bins, sum $= n$):\n"
          "  - Non-negative ($x_i \\ge 0$): $\\binom{n + k - 1}{k - 1}$.\n"
          "  - Strictly positive ($x_i \\ge 1$): $\\binom{n - 1}{k - 1}$.\n"
          "- **Derangements $D_n$** (no element in its own slot): $D_n = n!\\sum_{k=0}^n \\frac{(-1)^k}{k!} = (n-1)(D_{n-1}+D_{n-2})$. Values: $D_1=0, D_2=1, D_3=2, D_4=9, D_5=44, D_6=265$.\n"
          "- **Involutions $a_n$** (bijections with $f(f(x)) = x$): $a_n = a_{n-1} + (n-1)a_{n-2}$ with $a_1=1, a_2=2, a_3=4, a_4=10, a_5=26, a_6=76$."
        ),
        "examples": [
          "**Example 1 (2026 Q.20 pattern):** Non-negative integer solution to $n_1+n_2+n_3+n_4=20$ chosen uniformly at random. $P(\\text{all positive}) = \\frac{\\binom{19}{3}}{\\binom{23}{3}} = \\frac{969}{1771} \\approx 0.547$.",
          "**Example 2 (2026 Q.19 pattern):** Non-empty subset $M \\subseteq \\{1,\\dots,2026\\}$. Product is even $\\iff$ not all elements are odd. Total non-empty $= 2^{2026}-1$; all-odd non-empty $= 2^{1013}-1$. So $P(\\text{even}) = \\frac{2^{1013}(2^{1013}-1)}{2^{2026}-1}$.",
          "**Example 3 (2026 Q.33 pattern):** Bijections on $\\{1,2,3,4\\}$ with $f(f(n))=n$: either 0 swaps ($1$), 1 swap ($\\binom{4}{2}=6$), or 2 disjoint swaps ($\\frac{1}{2}\\binom{4}{2}=3$). Total $= 1 + 6 + 3 = 10$."
        ],
        "angles": [
          "**Direct count:** Compute $D_n$, $a_n$, or stars-and-bars integer count.",
          "**Ratio probability:** Place restricted count over unrestricted count (non-empty subsets: subtract $1$ from BOTH numerator and denominator!).",
          "**Recurrence recognition:** Hidden bijection/tiling/stack-permutation problems secretly evaluate Fibonacci, Catalan ($1,2,5,14,42$), or Involution sequences.",
          "**Parity / modular filter:** 'Product is even', 'divisible by 3' → flip to complement or partition digits mod $3$."
        ],
        "tricks": [
          "**Complement First:** Whenever you see 'at least one even', 'product is even', or 'at least one 6', compute $1 - P(\\text{none})$ immediately.",
          "**Empty-Set Trap:** 'Non-empty subset' subtracts $1$ from the total ($2^n - 1$) AND from the complement ($2^k - 1$). Check denominator carefully!",
          "**Fixed-point vs 2-cycle:** Any permutation satisfying $f^2 = \\text{id}$ consists strictly of $1$-cycles and $2$-cycles."
        ],
        "terms": [
          ["Non-negative solutions ($x_i \\ge 0$)", "Positive solutions ($x_i \\ge 1$)", "$\\binom{n+k-1}{k-1}$ vs $\\binom{n-1}{k-1}$ (subtract $1$ per bin first)"],
          ["Derangement ($f(i)\\ne i$)", "Involution ($f(f(i))=i$)", "Derangement forbids fixed points; involution allows fixed points and forbids cycles of length $\\ge 3$"],
          ["Uniform subset", "Non-empty subset", "$2^n$ vs $2^n - 1$ outcomes in sample space"]
        ]
      },
      {
        "id": "ps-bayes",
        "title": "Axioms, Independence, Bayes Theorem & Diagnostic Tests",
        "tags": ["Conditional Prob", "Bayes", "High-Yield"],
        "subtopic_link": "Bayes & Conditional Prob",
        "theory": (
          "- **Kolmogorov Axioms:** $P(E) \\ge 0$, $P(\\Omega)=1$, countable additivity for disjoint events.\n"
          "- **Inclusion–Exclusion:** $P(A\\cup B) = P(A)+P(B)-P(A\\cap B)$. **Bonferroni lower bound:** $P(A\\cap B) \\ge P(A)+P(B)-1$.\n"
          "- **Total Probability:** For partition $\\{B_i\\}$, $P(A) = \\sum_i P(B_i)P(A\\mid B_i)$.\n"
          "- **Bayes Theorem:** $P(B_k\\mid A) = \\frac{P(B_k)P(A\\mid B_k)}{\\sum_i P(B_i)P(A\\mid B_i)}$.\n"
          "- **Mutual Independence (3 events):** Needs ALL 3 pairwise equalities **plus** $P(A\\cap B\\cap C) = P(A)P(B)P(C)$."
        ),
        "examples": [
          "**Example 1 (Medical Base Rate, 2026 Q.57):** Prevalence $P(D)=0.30$, sensitivity $P(+|D)=0.80$, false-positive rate $P(+|D^c)=0.10$. $P(D|+) = \\frac{0.30\\times 0.80}{0.30\\times 0.80 + 0.70\\times 0.10} = \\frac{0.24}{0.31} \\approx 0.774$.",
          "**Example 2 (Three-Box Posterior, 2025 Q.31):** Box priors $(1/2, 1/6, 1/3)$, white fractions $(1/3, 2/3, 1/2)$. Unnormalized weights: $(1/6, 1/9, 1/6) = (3, 2, 3)/18$. Posterior for Box 2 $= 2/(3+2+3) = 0.25$.",
          "**Example 3 (Pairwise ≠ Mutual Independence):** Toss 2 fair coins. $A$=Coin 1 is H, $B$=Coin 2 is H, $C$=Coins match. Every pair has $P(\\cdot\\cap\\cdot)=1/4=(1/2)^2$ (pairwise independent!), yet $P(A\\cap B\\cap C)=1/4 \\ne 1/8$."
        ],
        "angles": [
          "**Direct posterior NAT:** Boxes, clinics, spam filters, factories — always normalize weighted priors.",
          "**Complement-given trap:** Given $P(T^c)$ instead of $P(T)$ (2024 Q.58) or specificity $P(-|D^c)$ instead of FPR $P(+|D^c)$!",
          "**MSQ independence traps:** Testing whether disjoint $\\implies$ independent (FALSE when probs $>0$), or pairwise $\\implies$ mutual (FALSE!).",
          "**Shared-element coupling (2026 Q.64):** Row-sum and col-sum in a Bernoulli matrix share one cell $A_{rc}$ — condition on $A_{rc}\\in\\{0,1\\}$ to make the rest independent!"
        ],
        "tricks": [
          "**Unnormalized Weight Ratio:** Multiply `prior × likelihood` for each hypothesis, clear common denominators, then divide each by the sum.",
          "**Natural-Frequency Mental Check:** Out of 1,000 people with 1% prevalence → 10 sick (9 test +), 990 healthy (50 test +) → PPV $= 9/59 \\approx 15.3\\%$."
        ],
        "terms": [
          ["Mutually exclusive ($A\\cap B=\\emptyset$)", "Independent ($P(A\\cap B)=P(A)P(B)$)", "Cannot BOTH hold if $P(A)>0$ and $P(B)>0$!"],
          ["Sensitivity / Recall $P(+|D)$", "Precision / PPV $P(D|+)$", "Reverse conditionals — differ massively when prevalence $P(D)$ is small"],
          ["Specificity $P(-|D^c)$", "False Positive Rate $P(+|D^c)$", "$\\text{FPR} = 1 - \\text{Specificity}$"]
        ]
      },
      {
        "id": "ps-cond-exp-var",
        "title": "Conditional Expectation, Total Variance, Covariance & Symmetry",
        "tags": ["EVE Law", "Correlation", "Overdue 2027"],
        "subtopic_link": "Conditional Exp & Var",
        "theory": (
          "- **Tower Property (Law of Iterated Expectation):** $\\mathbb{E}[\\mathbb{E}[X\\mid Y]] = \\mathbb{E}[X]$ (2025 Q.11).\n"
          "- **Law of Total Variance (EVE's Law):** $\\mathrm{Var}(X) = \\mathbb{E}[\\mathrm{Var}(X\\mid Y)] + \\mathrm{Var}(\\mathbb{E}[X\\mid Y])$.\n"
          "- **Covariance & Correlation:** $\\mathrm{Cov}(X,Y) = \\mathbb{E}[XY] - \\mathbb{E}[X]\\mathbb{E}[Y]$; $\\rho = \\frac{\\mathrm{Cov}(X,Y)}{\\sigma_X \\sigma_Y} \\in [-1, 1]$.\n"
          "- **Pairwise-Difference Variance Identity (2026 Q.62):**\n"
          "  $$\\sum_{i=1}^n\\sum_{j=1}^n (x_i - x_j)^2 = 2n \\sum_{i=1}^n (x_i - \\bar{x})^2$$\n"
          "- **Sign-Flip Variance:** For $X\\sim\\text{Bern}(p)$ and independent $Y$ with $\\mathbb{E}[Y]=0$: $(2X-1)^2 \\equiv 1 \\implies \\mathrm{Var}((2X-1)Y) = \\mathrm{Var}(Y)$!"
        ),
        "examples": [
          "**Example 1 (Hierarchical Total Variance):** $N\\sim\\text{Bin}(4, 0.5)$, $Y\\mid N=k \\sim U(0,k)$. $\\mathbb{E}[Y|N]=N/2$, $\\mathrm{Var}(Y|N)=N^2/12$. $\\mathbb{E}[N^2]=\\mathrm{Var}(N)+(\\mathbb{E}[N])^2=1+4=5$. So $\\mathrm{Var}(Y)=\\frac{5}{12}+\\frac{1}{4}(1)=\\frac{2}{3}$.",
          "**Example 2 (Odd-Symmetry Zero Correlation, 2026 Q.63):** $X\\sim U(-1,1)$, $Y\\mid X=x \\sim U(x^2-0.1, x^2+0.1)$. $\\mathbb{E}[XY] = \\mathbb{E}[X \\cdot X^2] = \\mathbb{E}[X^3] = 0$, $\\mathbb{E}[X]=0 \\implies \\rho(X,Y)=0$ despite exact quadratic dependence!",
          "**Example 3 (Indicator Subset Trick, 2024 Q.65):** $A\\subseteq B \\implies \\mathbf{1}_A\\mathbf{1}_B = \\mathbf{1}_A \\implies \\mathrm{Cov}(\\mathbf{1}_A, \\mathbf{1}_B) = P(A)(1 - P(B))$."
        ],
        "angles": [
          "**Two-stage random parameter:** $Y$ depends on random count $N$ → apply EVE's Law directly.",
          "**Zero-correlation paradox:** Given $Y = X^2 + \\varepsilon$ with symmetric $X$ → answer `0` without integrating!",
          "**Pairwise sum given:** $\\sum_{i,j}(x_i-x_j)^2$ hides sample variance $s^2$."
        ],
        "tricks": [
          "**Second-Moment Trap:** Always compute $\\mathbb{E}[N^2] = \\mathrm{Var}(N) + (\\mathbb{E}[N])^2$ (never square the mean alone).",
          "**Rademacher Cancel:** Any $\\{-1, +1\\}$ variable squared equals $1$ deterministically!"
        ],
        "terms": [
          ["Uncorrelated ($\\mathrm{Cov}(X,Y)=0$)", "Independent ($f_{XY}=f_X f_Y$)", "Independent $\\implies$ Uncorrelated; reverse FALSE except for **jointly Gaussian** RVs!"],
          ["Population Variance ($\\div n$)", "Sample Variance ($\\div (n-1)$)", "Bessel's correction ($n-1$) makes $S^2$ unbiased for $\\sigma^2$"],
          ["$\\mathrm{SD}(aX+b)$", "$\\mathrm{Corr}(aX+b, cY+d)$", "SD uses $|a|$; Corr flips sign via $\\mathrm{sign}(ac)$!"]
        ]
      },
      {
        "id": "ps-dists",
        "title": "Distributions, CDFs, Joint PDFs & Sampling Distributions",
        "tags": ["Poisson/Exp", "Chi-Sq/t/F", "CLT"],
        "subtopic_link": "Continuous RVs & CDFs",
        "theory": (
          "- **Discrete:** Bernoulli($p$): $p, p(1-p)$. Binomial($n,p$): $np, np(1-p)$. Poisson($\\lambda$): $\\lambda, \\lambda$. Discrete Uniform($m$ ints): $\\frac{m^2-1}{12}$.\n"
          "- **Continuous:** Uniform($a,b$): $\\frac{a+b}{2}, \\frac{(b-a)^2}{12}$. **Exponential (rate $\\lambda$):** PDF $\\lambda e^{-\\lambda x}$, mean $1/\\lambda$, var $1/\\lambda^2$, memoryless $P(X>s+t|X>s)=P(X>t)$. Floor $\\lfloor X\\rfloor \\sim \\text{Geom}$ with $q = e^{-\\lambda}$.\n"
          "- **Sampling Distributions** (for $X_i \\stackrel{\\text{i.i.d.}}{\\sim} N(\\mu,\\sigma^2)$):\n"
          "  - $Z^2 \\sim \\chi^2_1$ (mean $1$, **var $2$**); $\\sum_{i=1}^n (X_i-\\bar{X})^2/\\sigma^2 \\sim \\chi^2_{n-1}$.\n"
          "  - $\\frac{\\bar{X}-\\mu}{S/\\sqrt{n}} \\sim t_{n-1}$; $\\mathrm{Var}(t_\\nu)=\\frac{\\nu}{\\nu-2}$ for $\\nu>2$ ($t_1$=Cauchy, heavier tails than $N(0,1)$!).\n"
          "  - $\\frac{U/d_1}{V/d_2} \\sim F_{d_1, d_2}$ for independent $U\\sim\\chi^2_{d_1}, V\\sim\\chi^2_{d_2}$.\n"
          "- **CLT:** For large $n$, $\\sum_{i=1}^n X_i \\approx N(n\\mu, n\\sigma^2)$ (standardize using $\\sigma\\sqrt{n}$!)."
        ),
        "examples": [
          "**Example 1 (Poisson CLT Limit, 2026 Q.45):** $\\lim_{n\\to\\infty}\\sum_{k=0}^n \\frac{e^{-n}n^k}{k!} = \\lim_{n\\to\\infty} P(\\text{Poisson}(n) \\le n) = \\Phi(0) = 0.5$.",
          "**Example 2 (Normal vs Cauchy, 2026 Q.28):** $\\phi(0)=0.399 > h(0)=0.318$, and since $t_1$ has heavier upper tails past crossing $+c$, $1-H(c) > 1-\\Phi(c) \\implies \\Phi(c) > H(c)$.",
          "**Example 3 (Triangular Joint PDF, 2024 Q.59):** $f(x,y)=cxy$ on $0<y<x<2$. Drop $c$! $f_{Y|X}(y|x) = \\frac{y}{\\int_0^x t\\,dt} = \\frac{2y}{x^2} \\implies \\mathbb{E}[Y|X=x]=\\frac{2}{3}x$."
        ],
        "angles": [
          "**Rate vs mean swap:** GATE 2024 Q.57 wrote `λ` as rate ($E=1/λ$); GATE 2026 Q.34 wrote `λ` as mean ($E=λ$) — READ EVERY WORD!",
          "**Transformed CDF:** $P(X^2 \\le a^2) = F_X(a) - F_X(-a)$.",
          "**Non-rectangular support independence check:** If support is $0 < y < x < 1$, variables are **immediately dependent** even if formula factors!",
          "**càdlàg CDF axioms:** Non-decreasing, **right-continuous** (NOT left-continuous at discrete jumps!)."
        ],
        "tricks": [
          "**Geometric Probability:** For independent Uniforms, shade the polygon inside the rectangle — zero double integration needed.",
          "**Cancel constants in $f_{Y|X}$:** Any factor depending only on $x$ cancels out between numerator and marginal denominator!"
        ],
        "terms": [
          ["Right-continuous (càdlàg)", "Left-continuous", "$F(x) = P(X \\le x)$ jumps *at* $x$ and holds the upper value from the right"],
          ["$\\chi^2_2$ distribution", "$\\text{Exp}(\\text{mean}=2)$", "IDENTICAL! $X_1^2 + X_2^2$ (standard normals) $\\sim \\chi^2_2 \\equiv \\text{Exp}(\\lambda=1/2)$"],
          ["df of $t$-statistic", "df of $Z^2$", "Sample mean $t$-test has **df $= n-1$** (not $n$!)"]
        ]
      },
      {
        "id": "ps-inference",
        "title": "MLE, Confidence Intervals & Hypothesis Testing (z, t, χ²)",
        "tags": ["Overdue 2027", "Inference", "p-value"],
        "subtopic_link": "Hypothesis Testing",
        "theory": (
          "- **Maximum Likelihood Estimation (MLE):** Maximize $\\ell(\\theta) = \\sum_{i=1}^n \\ln f(x_i; \\theta)$ over $\\theta$ (check boundary if support depends on $\\theta$, e.g. $U(0,\\theta) \\implies \\hat{\\theta}_{\\text{MLE}} = \\max X_i$!).\n"
          "- **Confidence Interval (known $\\sigma$):** $\\bar{x} \\pm z_{\\alpha/2}\\frac{\\sigma}{\\sqrt{n}}$ (width $= 2\\cdot\\text{ME}$, scales as $1/\\sqrt{n}$). Unknown $\\sigma$: replace $z$ by $t_{n-1,\\alpha/2}$ and $\\sigma$ by $s$.\n"
          "- **Test Statistics:**\n"
          "  - $z$-test: $\\frac{\\bar{x}-\\mu_0}{\\sigma/\\sqrt{n}}$.  $t$-test: $\\frac{\\bar{x}-\\mu_0}{s/\\sqrt{n}}$ (df $= n-1$).\n"
          "  - $\\chi^2$ GOF: $\\sum \\frac{(O_i - E_i)^2}{E_i}$ (df $= k - 1 - m$).  $\\chi^2$ Independence ($r\\times c$): df $= (r-1)(c-1)$.\n"
          "- **Errors & Power:** $\\alpha = P(\\text{reject }H_0 \\mid H_0\\text{ true})$, $\\beta = P(\\text{fail to reject }H_0 \\mid H_1\\text{ true})$, $\\text{Power} = 1 - \\beta$."
        ),
        "examples": [
          "**Example 1 (MLE with log):** $f(x;\\theta) = (\\theta+1)x^\\theta$ on $(0,1)$. $\\hat{\\theta} = -\\frac{n}{\\sum\\ln x_i} - 1$.",
          "**Example 2 (Sample Size Scaling):** Halving CI margin of error requires **$4\\times$** the sample size $n$.",
          "**Example 3 (Power Calculation):** $H_0:\\mu=0$ vs $H_1:\\mu=1$, $X\\sim N(\\mu,1)$, reject if $X>1.645$. Power $= P(X>1.645|\\mu=1) = 1 - \\Phi(0.645)$."
        ],
        "angles": [
          "**CI vs Two-Sided Test duality:** A value $\\mu_0$ lies outside the 95% CI $\\iff$ $H_0:\\mu=\\mu_0$ is rejected at $\\alpha=0.05$.",
          "**Boundary MLE trap:** For $U(0, \\theta)$, $d\\ell/d\\theta = -n/\\theta \\ne 0$ — derivative fails; answer is $\\max_i X_i$!",
          "**Misconception MSQ:** Testing false definitions of $p$-value and 95% CI!"
        ],
        "tricks": [
          "**Width = 2 × ME:** Always double-check whether the prompt asks for *margin of error* or *total width*.",
          "**Conservative Proportion $n$:** Plug $p = 0.5$ to maximize $p(1-p) = 0.25$."
        ],
        "terms": [
          ["$p$-value", "$P(H_0\\text{ is true}\\mid\\text{data})$", "$p$-value is $P(\\text{data as extreme}\\mid H_0\\text{ true})$ — NEVER the posterior of $H_0$!"],
          ["Type I error ($\\alpha$)", "Type II error ($\\beta$)", "False alarm (reject true $H_0$) vs Missed detection (keep false $H_0$)"],
          ["CI width", "Margin of Error (ME)", "Width $= 2 \\times \\text{ME}$"]
        ]
      }
    ]
  },
  {
    "section": "Linear Algebra",
    "code": "LA",
    "weightage": "11.8% (10M → 12M → 8M)",
    "file": "02_linear_algebra.md",
    "overview": "MSQ-heavy conceptual section where algebraic identities (Matrix Determinant Lemma, trace=rank for idempotents, Rayleigh–Ritz, Jordan–Wielandt, Eckart–Young) crush brute-force arithmetic.",
    "concepts": [
      {
        "id": "la-subspaces",
        "title": "Vector Spaces, Subspaces, Independence & Four Fundamental Subspaces",
        "tags": ["Subspaces", "Rank-Nullity", "Basis"],
        "subtopic_link": "Vector Spaces & Subspaces",
        "theory": (
          "- **Subspace Test** ($W \\subseteq V$): (1) $0 \\in W$, (2) closed under $u+v$, (3) closed under $cu$ ($\\forall c\\in\\mathbb{R}$).\n"
          "- **Intersection / Sum:** $W_1\\cap W_2$ and $W_1+W_2$ are ALWAYS subspaces; $W_1\\cup W_2$ is NOT (unless one contains the other). **Grassmann:** $\\dim(W_1+W_2)=\\dim W_1+\\dim W_2-\\dim(W_1\\cap W_2)$.\n"
          "- **Four Fundamental Subspaces** for $A\\in\\mathbb{R}^{m\\times n}$ of rank $r$: $\\dim\\text{col}(A)=\\dim\\text{row}(A)=r$, $\\dim N(A)=n-r$, $\\dim N(A^T)=m-r$.\n"
          "- **Rank Inequalities:** $\\text{rank}(AB) \\le \\min(r_A, r_B)$; **Sylvester:** $\\text{rank}(AB) \\ge r_A + r_B - k$ (for $A_{m\\times k}B_{k\\times n}$); $\\text{rank}(A^T A)=\\text{rank}(AA^T)=\\text{rank}(A)$."
        ),
        "examples": [
          "**Example 1 (2024 Q.47 cone trap):** $\\{\\alpha^2 u + \\beta^2 v\\}$ contains $0$ and is closed under addition, yet fails scalar multiplication by $-1$ → NOT a subspace!",
          "**Example 2 (Subspace–Sphere, 2026 Q.22):** Any 2D subspace of $\\mathbb{R}^3$ passes through the origin, slicing $x^T x \\le 16$ into a disk of full radius $4$ → area $16\\pi$.",
          "**Example 3 (Singular matrix space):** $\\{A : \\det A = 0\\}$ fails addition: $\\text{diag}(1,0)+\\text{diag}(0,1)=I_2$ is invertible!"
        ],
        "angles": [
          "**MSQ closure elimination:** Test `0`, negation (`-v`), and sum of two basis-like elements.",
          "**Minimum intersection dim:** Plug $\\dim(W_1+W_2) \\le \\dim V$ into Grassmann's formula.",
          "**Nilpotent rank cap:** $A^2=0 \\implies \\text{col}(A)\\subseteq N(A) \\implies r \\le \\lfloor n/2 \\rfloor$."
        ],
        "tricks": [
          "**Subspace Dimension Cheatsheet:** Symmetric $n\\times n$: $n(n+1)/2$. Skew-symmetric: $n(n-1)/2$. Trace-0: $n^2-1$."
        ],
        "terms": [
          ["Linearly Independent", "Orthogonal / Orthonormal", "Orthonormal $\\implies$ Orthogonal $\\implies$ LI; reverses are ALL false"],
          ["Span", "Basis", "Basis = minimal spanning set = maximal LI set"],
          ["Column space $\\text{col}(A)$", "Row space $\\text{row}(A)$", "Equal *dimension* ($r$), live in DIFFERENT ambient spaces ($\\mathbb{R}^m$ vs $\\mathbb{R}^n$)!"]
        ]
      },
      {
        "id": "la-special-proj",
        "title": "Special Matrices, Projections, Block Matrices & Quadratic Forms",
        "tags": ["Projection", "Schur", "Determinant Lemma"],
        "subtopic_link": "Projection Matrices",
        "theory": (
          "- **Idempotent ($P^2=P$):** Eigenvalues $\\in\\{0,1\\}$, diagonalizable, **$\\text{rank}(P)=\\text{trace}(P)$**. Orthogonal projection ALSO satisfies $P^T = P$.\n"
          "- **Centering Matrix (2026 Q.52, Q.65):** $C = I_n - \\frac{1}{n}\\mathbf{1}\\mathbf{1}^T$ — symmetric, idempotent, rank $n-1$, null space $\\text{span}(\\mathbf{1})$, eigenvalues $1^{(n-1)}, 0^{(1)}$.\n"
          "- **Orthogonal ($Q^T Q = I$):** Preserves norms $\\|Qx\\|=\\|x\\|$, $\\det Q=\\pm 1$, eigenvalues have $|\\lambda|=1$ (may be **complex**, e.g. $e^{\\pm i\\theta}$!).\n"
          "- **Matrix Determinant Lemma:** $\\det(I + uv^T) = 1 + v^T u$; $\\text{trace}(I + uv^T) = n + v^T u$.\n"
          "- **Block / Schur Complement:** $\\det\\begin{bmatrix}A&B\\\\C&D\\end{bmatrix} = \\det(A)\\det(D - CA^{-1}B)$ (when $A$ invertible). Symmetric block is PD $\\iff A\\succ 0$ and $D - B^T A^{-1} B \\succ 0$.\n"
          "- **Quadratic Forms ($x^T A x$, symmetrized):** PD $\\iff$ all leading principal minors $>0$ (Sylvester's criterion) $\\iff$ all $\\lambda_i > 0$. **Rayleigh Quotient:** $\\lambda_{\\min} \\le \\frac{x^T Ax}{x^T x} \\le \\lambda_{\\max}$."
        ),
        "examples": [
          "**Example 1 (Matrix Determinant Lemma):** $M = I_4 - \\frac{2}{3}uv^T$ with $v^T u=3$. $\\det(M)=1-2=-1$, $\\text{tr}(M)=4-2=2$, and $M^2=I_4$ (oblique reflection!).",
          "**Example 2 (Tripotent, 2025 Q.37):** $A^3=A \\implies \\text{rank}(A)=\\text{rank}(A^2)$ because $A = A\\cdot A^2$ squeezes rank from both sides.",
          "**Example 3 (Gram Matrix, 2025 Q.38):** $G = X^T X \\succeq 0$ always; invertible $\\iff$ columns of $X$ are linearly independent."
        ],
        "angles": [
          "**Counterexample MSQ:** $90^\\circ$ rotation breaks 'orthogonal matrices have real $\\pm 1$ eigenvalues'; zero matrix breaks 'even skew-symmetric is invertible'.",
          "**Halving off-diagonals:** $2x_1^2 + 6x_1x_2 + 5x_2^2 \\to A = [[2,3],[3,5]]$, NOT $[[2,6],[6,5]]$!",
          "**Subspace projection distance:** $\\|b - Pb\\|_2^2$ computed cleanly using orthogonal basis."
        ],
        "tricks": [
          "**Equal Row Sums $= c$:** $A\\mathbf{1} = c\\mathbf{1} \\implies \\lambda = c$ immediately!",
          "**Factor Matrix Polynomials:** $\\det(M^2 + 12M) = \\det(M)\\det(M + 12I) = 0$ if $M$ is singular (2024 Q.35)!"
        ],
        "terms": [
          ["Idempotent ($P^2=P$)", "Orthogonal Projection ($P^2=P=P^T$)", "Idempotent can be oblique (asymmetric); orthogonal projection forces symmetry"],
          ["Involutory ($M^2=I$)", "Orthogonal ($M^T M = I$)", "Involutory need not preserve lengths; orthogonal need not satisfy $M^2=I$"],
          ["Defective matrix", "Singular matrix", "Defective = GM < AM (not diagonalizable); Singular = $\\lambda = 0$ exists"]
        ]
      },
      {
        "id": "la-lu-svd",
        "title": "Linear Systems, LU/Cholesky & SVD (Eckart–Young)",
        "tags": ["SVD", "LU/Cholesky", "Overdue 2027"],
        "subtopic_link": "SVD & Low-Rank Approx",
        "theory": (
          "- **Systems $Ax=b$:** Inconsistent if $\\text{rank}(A)<\\text{rank}([A|b])$; Unique if equal to $n$; $\\infty$ if equal and $<n$. Uniqueness ($\\text{nullity}=0$) depends on $A$ alone — NOT $b$!\n"
          "- **Costs:** GE / LU $= \\frac{2}{3}n^3 = \\Theta(n^3)$; Cholesky ($A=LL^T$, needs **SPD**) $= \\frac{1}{3}n^3$; Triangular forward/back-substitution $= n^2 = \\Theta(n^2)$ ($n$ divisions).\n"
          "- **LU Existence:** Without pivoting ($A=LU$) $\\iff$ all leading principal minors nonzero. With pivoting ($PA=LU$): every invertible matrix.\n"
          "- **SVD ($A = U\\Sigma V^T \\in \\mathbb{R}^{m\\times n}$):** $\\sigma_1 \\ge \\dots \\ge \\sigma_r > 0$. $\\|A\\|_2 = \\sigma_1$, $\\|A\\|_F = \\sqrt{\\sum \\sigma_i^2}$, $\\kappa_2(A) = \\sigma_1/\\sigma_r$ (for full-rank square $A$). **Eckart–Young:** Best rank-$k$ approx $A_k = \\sum_{i=1}^k \\sigma_i u_i v_i^T$ achieves $\\|A-A_k\\|_F = \\sqrt{\\sum_{i>k}\\sigma_i^2}$ and $\\|A-A_k\\|_2 = \\sigma_{k+1}$."
        ),
        "examples": [
          "**Example 1 (Rank-1 SVD, 2024 Q.61):** $M = uu^T$, $u=[1,2,3,4,5]^T \\implies \\sigma_1 = \\|u\\|^2 = 55$, others $0$.",
          "**Example 2 (Low-rank error):** $A\\in\\mathbb{R}^{4\\times 3}$ with $\\sigma=(5,3,0)$. Best rank-1 error: $\\|A-A_1\\|_F = 3$, $\\|A-A_1\\|_2 = 3$.",
          "**Example 3 (2024 Q.48):** Can $M\\in\\mathbb{R}^{2\\times 3}$ have a unique solution? NO — $\\text{nullity}(M) \\ge 3-2 = 1$."
        ],
        "angles": [
          "**Consistent/Unique MSQ across shapes:** Wide ($m<n$) → never unique; Tall ($m>n$) → can be unique OR inconsistent.",
          "**Condition number trap:** Forming $X^T X$ squares condition number: $\\kappa(X^T X) = \\kappa(X)^2$!",
          "**Cholesky vs LU precondition:** Symmetric alone (e.g., $-I$) fails Cholesky — must be SPD!"
        ],
        "tricks": [
          "**Symmetric PSD Shortcut:** For $A = A^T \\succeq 0$, singular values **equal** eigenvalues! (For indefinite symmetric, $\\sigma_i = |\\lambda_i|$.)"
        ],
        "terms": [
          ["Eigenvalues $\\lambda_i$", "Singular values $\\sigma_i$", "$\\sigma_i \\ge 0$ always (even for rectangular/complex-eigen matrices!)"],
          ["LU ($PA=LU$)", "Cholesky ($A=LL^T$)", "Cholesky needs symmetric **PD** and cuts flops in half"],
          ["Full SVD", "Thin (Economy) SVD", "Thin drops zero-singular-value extra columns of $U$ (or $V$) to save memory"]
        ]
      }
    ]
  },
  {
    "section": "Calculus and Optimization",
    "code": "CO",
    "weightage": "7.5% standalone (8M → 9M → 2M; ~8M embedded in 2026!)",
    "file": "03_calculus_optimization.md",
    "overview": "Even when standalone C&O marks dip, calculus powers SGD, Backprop, Lasso/Ridge, Logistic Regression, and Rayleigh quotients. Master parity shortcuts, Taylor expansions, boundary checks, and convexity counterexamples.",
    "concepts": [
      {
        "id": "co-limits-taylor",
        "title": "Limits, Continuity, Differentiability & Taylor Series",
        "tags": ["Taylor Limits", "Parity", "Lipschitz"],
        "subtopic_link": "Limits",
        "theory": (
          "- **Core Maclaurin Series:** $e^x = 1+x+\\frac{x^2}{2!}+\\frac{x^3}{3!}+\\dots$; $\\sin x = x-\\frac{x^3}{6}+\\dots$; $\\cos x = 1-\\frac{x^2}{2}+\\frac{x^4}{24}-\\dots$; $\\ln(1+x) = x-\\frac{x^2}{2}+\\frac{x^3}{3}-\\dots$; $\\tan x = x+\\frac{x^3}{3}+\\dots$.\n"
          "- **$1^\\infty$ Limit Formula:** If $f\\to 1$ and $g\\to\\infty$, $\\lim f(x)^{g(x)} = \\exp(\\lim g(x)(f(x)-1))$.\n"
          "- **Parity Rule:** Odd $f$ ⇒ all **even** derivatives at $0$ vanish; Even $f$ ⇒ all **odd** derivatives at $0$ vanish.\n"
          "- **Hölder/Lipschitz Collapse:** If $|f(x)-f(y)| \\le C|x-y|^\\alpha$ with **$\\alpha > 1$**, then $f'(x)\\equiv 0 \\implies f$ is **constant** (2025 Q.59)!"
        ),
        "examples": [
          "**Example 1 (2024 Q.60):** $\\lim_{x\\to 0}\\frac{\\ln((x^2+1)\\cos x)}{x^2} = \\lim\\frac{(x^2) + (-x^2/2)}{x^2} = 0.5$.",
          "**Example 2 (2025 Q.14):** $f(x)=\\sinh(x)$ is odd $\\implies f^{(10)}(0) = 0$ immediately!",
          "**Example 3 (2024 Q.33):** $\\sigma'(x) = \\sigma(x)(1-\\sigma(x))$. At $\\sigma(x)=0.4$, slope $= 0.4\\times 0.6 = 0.24$."
        ],
        "angles": [
          "**High-order $0/0$ limits:** Taylor expands in 10s where L'Hôpital takes 4 messy rounds.",
          "**Piecewise gluing (2024 Q.37):** Match BOTH $f$ and $f'$ from left & right at breakpoints.",
          "**Squeeze theorem trap:** $x^2\\sin(1/x) \\to 0$ even though L'Hôpital fails!"
        ],
        "tricks": [
          "**Coefficient Matching for $f^{(k)}(0)$:** Expand series directly and multiply coeff of $x^k$ by $k!$."
        ],
        "terms": [
          ["Lipschitz ($\\alpha=1$)", "Hölder ($\\alpha > 1$)", "$\\alpha=1$ bounds slope (e.g., $\\sin x, |x|$); $\\alpha>1$ forces constant function!"],
          ["Differentiable at $c$", "Composition $f\\circ g$ diff at $c$", "Requires $f$ differentiable at **$g(c)$**, NOT just at $c$!"],
          ["Continuous everywhere", "Differentiable everywhere", "ReLU and $|x|$ are continuous everywhere yet non-differentiable at $0$"]
        ]
      },
      {
        "id": "co-opt-convex",
        "title": "Extrema, Convexity, Gradient Descent & Multivariate Bridge",
        "tags": ["Convexity", "GD Stability", "Overdue 2027"],
        "subtopic_link": "Optimization & Convexity",
        "theory": (
          "- **2nd Derivative Test:** $f'(x^*)=0, f''(x^*)>0 \\implies$ **local** min (NOT necessarily global!). If $f''(x^*)=0$: check first nonzero $f^{(k)}(x^*)$ — **even $k$** gives extremum, **odd $k$** gives inflection.\n"
          "- **Closed-Interval Rule:** Always compare ALL critical points **plus both endpoints** (watch half-open intervals like $(-1, 3]$ in 2026 Q.27!).\n"
          "- **Strict Convexity:** $f''(x) > 0 \\implies$ at most one stationary point, at most one local/global min — **does NOT guarantee existence** (counterexample: $e^x$!).\n"
          "- **GD Convergence on $L$-smooth quadratic:** $w_{t+1} = w_t - \\eta f'(w_t)$ converges $\\iff 0 < \\eta < 2/L$ (1-step optimum at $\\eta = 1/L$).\n"
          "- **2D Hessian Test:** $H_{11}>0$ and $\\det(H)>0 \\implies$ PD (strict local min); $\\det(H)<0 \\implies$ saddle point."
        ),
        "examples": [
          "**Example 1 (2025 Q.51):** $f''(x)>0\\;\\forall x$ does NOT imply a minimum exists — $f(x)=e^x$ drops to $0$ only as $x\\to-\\infty$.",
          "**Example 2 (2026 Q.27):** $f(x)=x^3-3x^2+2$ on $(-1,3]$ hits value $2$ at BOTH $x=0$ AND endpoint $x=3$!",
          "**Example 3 (Lagrange Distance):** $\\min x^2+y^2$ s.t. $2x+y=10$ equals $\\frac{10^2}{2^2+1^2} = 20$ at $(4,2)$."
        ],
        "angles": [
          "**'Local' vs 'Global' word trap:** $f'(x^*)=0, f''(x^*)>0$ guarantees *local* min only (2024 Q.15).",
          "**Minimum of derivative (2025 Q.49):** Minimize $f'(x)$ by setting $f''(x)=0$ with $f'''(x)>0$!",
          "**Constrained min vs unconstrained min:** Substitute constraint or apply $\\nabla f = \\lambda \\nabla g$."
        ],
        "tricks": [
          "**AM–GM Bypass:** Positive terms with fixed product (like $x + 16/x \\ge 8$) solve instantaneously without derivatives!"
        ],
        "terms": [
          ["Local minimum", "Global minimum", "Equal automatically ONLY when $f$ is **convex**"],
          ["Saddle point", "Inflection point", "1D inflection changes concavity (e.g., $x^3$); multi-D saddle is min along one axis & max along another"],
          ["Entropy $-p\\ln p$", "Cross-entropy $-\\ln p$", "Entropy is **concave**; negative entropy $x\\ln x$ & NLL $-\\ln p$ are **convex**"]
        ]
      }
    ]
  },
  {
    "section": "Programming, Data Structures and Algorithms",
    "code": "PDSA",
    "weightage": "18.8% (20M → 14M → 14M)",
    "file": "04_pdsa.md",
    "overview": "Consistent #2 section combining Python semantics traps, step-by-step recursion/stack traces, sorting comparisons & swaps, binary heaps, and graph traversal/shortest-path theorems.",
    "concepts": [
      {
        "id": "pdsa-python",
        "title": "Python Traps: Mutability, Closures, Scoping & Recursion",
        "tags": ["Python", "Recursion", "High-Yield"],
        "subtopic_link": "Programming in Python",
        "theory": (
          "- **Mutable Default Arguments (2026 Q.16):** Evaluated **once** at `def` time, shared across all calls omitting that argument.\n"
          "- **Shallow Copy vs Aliasing:** `[[1,2]]*3` duplicates **references**; `a.copy()` copies only the outer container.\n"
          "- **Closures (2026 Q.50):** Each outer call creates an **independent** closure cell; loop lambdas bind `i` **late** (by reference) unless captured via `i=i`.\n"
          "- **Numeric/Bool Quirks:** `True == 1` (same dict hash!), `-7 // 3 == -3` (floor toward $-\\infty$), `a % b` takes sign of `b`, `and`/`or` return the deciding operand.\n"
          "- **In-Place Methods:** `list.sort()`, `append()`, `extend()` return `None`."
        ),
        "examples": [
          "**Example 1 (2026 Q.39):** `mystery(n)` calling `mystery(n-1)+mystery(n-2)` with base `n<=0` makes $C(4)=15$ total stack activations ($C(n)=1+C(n-1)+C(n-2)$).",
          "**Example 2 (2026 Q.58):** Recursive adjacent-swap pass called `n` times executes exact **inversion count** swaps (on `[5,3,4,1,2]` → `8` swaps).",
          "**Example 3 (2025 Q.47):** Simultaneous tuple assignment `A, B, C = A-B, B-C, C-A` evaluates ALL RHS expressions before rebinding any variable."
        ],
        "angles": [
          "**Exact stdout trace:** Trace mutable lists on paper as boxes + arrows (never copy-paste values mentally!).",
          "**Total calls vs return value:** Notice `mystery(4)` returns `8` but makes **`15`** calls — read what is asked!",
          "**`return` inside `finally`:** Overrides any pending `return` from `try`/`except`."
        ],
        "tricks": [
          "**Bottom-up Recursion Table:** For `f(15, 10)` (2025 Q.63), list only visited arguments ascending (`0,1,3,7,15`) and fill values upward — zero lost frames!"
        ],
        "terms": [
          ["`A.append(B)`", "`A.extend(B)`", "`append` adds `B` as 1 nested item; `extend` unpacks `B` element-by-element (both return `None`)"],
          ["`is` (identity)", "`==` (equality)", "`is` compares memory address; `==` compares value"],
          ["Shallow copy (`a.copy()`)", "Deep copy (`copy.deepcopy(a)`)", "Shallow shares nested mutable objects; deep clones recursively"]
        ]
      },
      {
        "id": "pdsa-ds",
        "title": "Stacks, Queues, Linked Lists, Trees, Binary Heaps & Hashing",
        "tags": ["Heaps Overdue", "Trees", "Hashing"],
        "subtopic_link": "Trees & Heaps",
        "theory": (
          "- **Catalan Number $C_n = \\frac{1}{n+1}\\binom{2n}{n}$** (`1, 2, 5, 14, 42`): counts stack-sortable permutations, distinct BSTs on $n$ keys, full binary trees with $n$ internal nodes.\n"
          "- **Binary Tree Extremes (height $H$, root at $0$):** $H+1 \\le N \\le 2^{H+1}-1$; $H \\le I \\le 2^H-1$; $L \\le I+1$ (equality ONLY for full binary trees!).\n"
          "- **Reconstruction:** General binary tree needs **Inorder + (Pre or Post)**. **Full** binary tree (0 or 2 children) ALSO works with **Pre + Post** (2024 Q.28). **BST** works with **Pre alone** (or Post alone).\n"
          "- **1-Indexed Binary Min-Heap ($n$ elements):** Leaves occupy $\\lfloor n/2\\rfloor+1\\dots n$; max sits at a leaf; 2nd smallest at idx $2$ or $3$ (3rd smallest can be at $2,3,4,5,6,$ or $7$!). `build_min_heap` = $\\Theta(n)$; $n$ inserts = $\\Theta(n\\log n)$; delete-max = $\\Theta(n)$.\n"
          "- **Hashing ($\\alpha = n/m$):** Chaining: unsucc $1+\\alpha$, succ $1+\\alpha/2$. Open addressing (uniform): unsucc/insert $\\le \\frac{1}{1-\\alpha}$, succ $\\le \\frac{1}{\\alpha}\\ln\\frac{1}{1-\\alpha}$."
        ),
        "examples": [
          "**Example 1 (2025 Q.18):** Table size 10, `h(x)=3x mod 10`, linear probing wraps around with `+1 mod 10` — maintain an explicit slot table `0..9`.",
          "**Example 2 (2024 Q.32):** Deque sequence — draw `front → [...] ← back` after every single operation!",
          "**Example 3 (2025 Q.27):** Binary search on a **sorted linked list** takes $\\Theta(n)$ (NO random access!), NOT $O(\\log n)$."
        ],
        "angles": [
          "**Position invariant MSQs:** '3rd smallest in min-heap MUST be in `[4..7]`' → FALSE (`[_,1,2,3,...]`).",
          "**Tombstone deletion:** Removing a key in open addressing requires `DELETED` sentinel, not `EMPTY`.",
          "**BST global invariant:** Going right at `20` forbids any value $\\le 20$ anywhere deeper in that branch."
        ],
        "tricks": [
          "**Two Extremes Test:** Verify every binary-tree inequality on (a) a skewed chain, and (b) a perfect binary tree!"
        ],
        "terms": [
          ["Primary clustering", "Secondary clustering", "Linear probing causes primary; Quadratic fixes primary but keeps secondary; Double hashing fixes both"],
          ["Full (strict) binary tree", "Complete binary tree", "Full: every node has 0 or 2 children; Complete: every level filled left-to-right (array-backed heap!)"],
          ["`build_heap` ($\\Theta(n)$)", "$n$ sequential inserts ($\\Theta(n\\log n)$)", "Bottom-up sift-down beats top-down sift-up because most nodes sit near leaves!"]
        ]
      },
      {
        "id": "pdsa-algo",
        "title": "Searching, Sorting, Graphs, Traversals & Shortest Paths",
        "tags": ["Sorting", "Dijkstra/BF", "DFS/DAG"],
        "subtopic_link": "Graph Theory & Algos",
        "theory": (
          "- **Binary Search:** $F(n) = 1 + F(\\lfloor n/2\\rfloor) = \\lfloor\\log_2 n\\rfloor + 1$ 3-way comparisons (e.g., $n=1000\\to 10$, $n=2047\\to 11$, $n=2048\\to 12$).\n"
          "- **Sorting Summary:**\n"
          "  - **Stable (I-M-B):** Insertion ($O(n)$ best, $O(n^2)$ worst, swaps = **inversions**!), Merge ($\\Theta(n\\log n)$, $O(n)$ aux), Bubble (early-exit $O(n)$ best).\n"
          "  - **Unstable (S-Q-H):** Selection ($\\Theta(n^2)$ comps always, **$O(n)$ swaps**!), Quick (expected $O(n\\log n)$, sorted/all-equal worst $\\Theta(n^2)$ for 2-way Lomuto!), Heap ($O(n\\log n)$ worst, in-place).\n"
          "- **DFS & DAGs:** Undirected DFS has **tree & back** edges only. Directed has tree, back, forward, cross. **Cycle $\\iff$ back edge.** Reverse of DFS finish times = topological sort.\n"
          "- **Shortest Paths & MST:** Non-neg edges: Dijkstra $O((V+E)\\log V)$. Negative edges (SSSP): Bellman–Ford $O(VE)$. APSP: Floyd–Warshall $\\Theta(V^3)$. MST: Kruskal/Prim (distinct weights ⇒ unique MST, NOT shortest-path tree!)."
        ),
        "examples": [
          "**Example 1 (2025 Q.65):** Directed graph `0 < j - i ≤ 2` with decreasing adjacency lists: DFS jumps `+2` to hit all even vertices `0,2,4,...,100` before backtracking to odds → **75** vertices after `50`!",
          "**Example 2 (2026 Q.49):** On `[1,2,3,5,4]`, unoptimized BS does `10` comps; Insertion Sort does **`5`** comps (comparing `4` with `5` AND `4` with `3` to stop!).",
          "**Example 3 (2026 Q.40):** Reachable from `v` in `G` $\\iff$ can reach `v` in `G^R` (Kosaraju SCC theorem!)."
        ],
        "angles": [
          "**Negative-edge Dijkstra trap:** Closed-set Dijkstra finalizes a node too early when a negative edge arrives later.",
          "**Weight-shift trap:** Scaling all weights by $c>0$ preserves shortest paths; *adding* $+c$ penalizes high-hop paths!",
          "**Insertion sort swap-count reverse:** Given exact swaps, count inversions involving unknown `x`."
        ],
        "tricks": [
          "**Adjacent-Swap Law:** Bubble Sort and Insertion Sort swaps **ALWAYS** equal the exact inversion count $\\#\\{(i,j): i<j,\\; A[i]>A[j]\\}$!"
        ],
        "terms": [
          ["MST (Prim/Kruskal)", "Shortest-Path Tree (Dijkstra)", "MST minimizes *sum of all edges*; SPT minimizes *root-to-each-node distance*"],
          ["Zero-weight edge", "Negative-weight edge", "Dijkstra handles **zero** weights cleanly; only **strictly negative** weights break it!"],
          ["`O(n log n)` Merge Sort", "`O(n log n)` expected Quicksort", "Merge guarantees worst-case & stability; Quick is in-place & cache-friendly"]
        ]
      }
    ]
  }
]
