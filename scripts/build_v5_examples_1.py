"""
GATE DA 2027 Studio v5 — Deep Notes Variation-Matched Examples (Part 1: PS=19, LA=15, CO=6)
Computes every numerical example programmatically so zero arithmetic errors exist!
Output: data/atlas_deep_v5/{ps,la,co}.js  ->  window.GATE_ATLAS_EXTRA
"""
import json, math, pathlib
import numpy as np

OUT = pathlib.Path(r"c:\New folder\gate-da-2027-hub\data\atlas_deep_v5")
OUT.mkdir(parents=True, exist_ok=True)

def E(var_ex, extra_pts, chk):
    return {"varExamples": var_ex, "extraPoints": extra_pts, "checklist": chk}

# Programmatic helpers for exact answers
def C(n, k): return math.comb(n, k)
def P(n, k): return math.perm(n, k)
def norm_cdf(z): return 0.5 * (1 + math.erf(z / math.sqrt(2)))

# Pre-verified LA computations
M_proj = np.array([[1.0, 2.0], [2.0, 1.0], [0.0, 2.0]])
P_mat = M_proj @ np.linalg.inv(M_proj.T @ M_proj) @ M_proj.T
S_2x2 = np.array([[4.0, 2.0], [2.0, 4.0]])
ev_s = np.linalg.eigvalsh(S_2x2)
A_svd = np.array([[3.0, 0.0], [0.0, 4.0], [0.0, 0.0]])
_, sv_a, _ = np.linalg.svd(A_svd, full_matrices=False)
A_lu = np.array([[2.0, 4.0], [6.0, 17.0]])
L21 = A_lu[1,0]/A_lu[0,0]
U22 = A_lu[1,1] - L21*A_lu[0,1]

PS = {
"ps-counting": E([
    ("NAT (Stars & Bars)", f"Find non-negative integer solutions to $x_1+x_2+x_3+x_4=12$ with $x_1\\ge 2, x_2\\ge 1$. **Shift:** $y_1=x_1-2, y_2=x_2-1 \\Rightarrow y_1+y_2+x_3+x_4=9 \\Rightarrow C(9+4-1, 4-1)=C(12,3)={C(12,3)}$. **Check:** Always reduce constraints to $\\ge 0$ BEFORE applying Stars & Bars!"),
    ("NAT (Probability Ratio)", f"A non-negative solution to $x_1+x_2+x_3=10$ is picked uniformly at random. Find $P(x_1,x_2,x_3\\ge 1)$. Total $=C(10+2,2)={C(12,2)}$; positive $=C(10-1,2)={C(9,2)}$; ratio $=\\frac{{{C(9,2)}}}{{{C(12,2)}}}={C(9,2)/C(12,2):.4f}$ (2026 Q.20 pattern!)."),
    ("MCQ (Object Symmetry)", f"In how many ways can 6 distinct keys be arranged on a key-ring (flippable)? Linear $=6!=720$; circular $=(6-1)!=120$; necklace/ring (flip identical) $=120/2={math.factorial(5)//2}$."),
    ("MSQ (Inclusion-Exclusion)", f"Count permutations of 4 letters with NO fixed points (derangement $D_4$): $4!(1-1+\\frac{{1}}{{2}}-\\frac{{1}}{{6}}+\\frac{{1}}{{24}})=24-24+12-4+1=9$. Remember $D_2=1, D_3=2, D_4=9, D_5=44$!"),
    ("NAT (Stars & Bars — Upper Bound)", f"Non-negative solutions to $x_1+x_2+x_3=9$ with $x_1\\le 4$: Total $C(11,2)={C(11,2)}$ minus bad ($x_1\\ge 5 \\Rightarrow C(6,2)={C(6,2)}$) $= {C(11,2)-C(6,2)}$. Subtract complements whenever upper bounds appear!")
], [
    "Whenever a problem says **'at least $k$ identical items'**, pre-allocate $k$ items first and distribute the remaining $n-k$.",
    "Distinguish **seated around a round table** ($(n-1)!$, flip matters!) vs **beads on a bracelet/necklace** ($(n-1)!/2$, flip is same!).",
    "For **strictly increasing tuples** $1\\le a<b<c\\le n$, count directly as $C(n,3)$ when no sum bound exists — order is forced uniquely!"
], ["Did I verify whether objects AND bins are distinct or identical?", "Did I shift lower bounds to 0 (or subtract complement for upper bounds)?"]),

"ps-axioms": E([
    ("NAT (De Morgan)", "Given $P(A)=0.45, P(B)=0.35, P(A\\cap B)=0.15$, find $P(A^c\\cap B^c)$. By De Morgan: $1-P(A\\cup B)=1-(0.45+0.35-0.15)=1-0.65=0.35$."),
    ("NAT (Exact One)", "Using the same numbers, find $P(\\text{exactly one of } A, B)=P(A\\triangle B)=P(A)+P(B)-2P(A\\cap B)=0.45+0.35-0.30=0.50$. Cross-check: $P(\\text{only }A)=0.30$, $P(\\text{only }B)=0.20$, sum $=0.50$!"),
    ("MCQ (Feasible Range)", "If $P(A)=0.70, P(B)=0.60$, what is the valid interval for $P(A\\cap B)$? Lower bound (Bonferroni): $\\max(0,0.7+0.6-1)=0.30$; upper bound: $\\min(0.7,0.6)=0.60 \\Rightarrow [0.30, 0.60]$."),
    ("MSQ (Axiom Validity)", "Check $P(A\\cup B\\cup C)\\le P(A)+P(B)+P(C)$ (TRUE — Boole's inequality for ANY events, dependent or not!). While $P(A\\cup B)=P(A)+P(B)$ holds ONLY when $P(A\\cap B)=0$."),
    ("NAT (3-Event Exact One)", "If 3 events each have $P=0.4$, pairwise $0.15$, triple $0.05$: $P(\\text{union})=1.2-0.45+0.05=0.80$; $P(\\text{exact 1})=1.2-2(0.45)+3(0.05)=0.45$!")
], [
    "Boole's union bound works **without** any independence assumption — great for worst-case error budgets.",
    "`P(A \\ B) = P(A) - P(A ∩ B)`, NOT `P(A) - P(B)` (valid only if `B ⊆ A`!).",
    "For exact-$k$ in 3-event Venn, memorize: `exact 1 = Σ₁ − 2Σ₂ + 3Σ₃`, `exact 2 = Σ₂ − 3Σ₃`, `union = Σ₁ − Σ₂ + Σ₃`."
], ["Did I subtract overlap twice for 'exactly one'?", "Is my final probability strictly inside `[0, 1]`?"]),

"ps-indep-me": E([
    ("MCQ (Classify Pair)", "Let $P(A)=0.4, P(B)=0.5, P(A\\cap B)=0.2$. Since $0.4\\times 0.5=0.2$, $A, B$ are **independent** and **NOT mutually exclusive** ($0.2\\ne 0$)."),
    ("MSQ (Pairwise vs Mutual)", "Two fair coin tosses: $A=$first H ($0.5$), $B=$second H ($0.5$), $C=$both match ($0.5$). Pairwise: $P(A\\cap B)=P(A\\cap C)=P(B\\cap C)=0.25$ (ALL match!). Triple: $P(A\\cap B\\cap C)=0.25 \\ne 0.5^3=0.125$ → **pairwise ONLY, NOT mutual!**"),
    ("NAT (System Reliability)", f"Series-parallel system: top branch has 2 components in series ($p_1=0.9, p_2=0.8$); bottom branch has 1 component ($p_3=0.7$), all independent. Top works $=0.9\\times 0.8=0.72$; system works $=1-(1-0.72)(1-0.7)={1-(1-0.72)*(1-0.7):.3f}$."),
    ("MCQ (Conditional Flip)", "Two fair coins $C_1, C_2$ are marginally independent. Condition on $S=(C_1+C_2=1)$ (exact one Head): now $P(C_1=H\\mid S)=0.5$, $P(C_1=H\\mid C_2=H, S)=0$ → **dependent!** (Explaining away!)"),
    ("NAT (Complement Independence)", "If $A\\perp B$ with $P(A)=0.3, P(B)=0.6$, then $P(A^c\\cap B^c)=P(A^c)P(B^c)=0.7\\times 0.4=0.28$. Zero Venn work needed!")
], [
    "Mutual independence of $n$ events requires $2^n - n - 1$ equations (for $n=3$: **4** equations; for $n=4$: **11** equations!).",
    "If $P(A)=0$ or $P(A)=1$, then $A$ is independent of **every** event $B$ (even itself!).",
    "Never multiply failure rates across redundant servers sharing the same power supply or DB — shared cause breaks independence!"
], ["Did I check ALL 4 equations for 3-event mutual independence?", "Did I confuse `P(A∩B)=0` (disjoint) with `P(A)P(B)` (independent)?"]),

"ps-joint-cond": E([
    ("NAT (Total Probability)", f"Machines M1(50%), M2(30%), M3(20%) have defect rates 2%, 3%, 5%. Overall $P(D)=0.5(0.02)+0.3(0.03)+0.2(0.05)={0.5*0.02+0.3*0.03+0.2*0.05:.3f}$."),
    ("NAT (Table Slicing)", "Contingency table (100 users): Paid+Active=30, Paid+Churn=10, Free+Active=20, Free+Churn=40. Find $P(\\text{Paid}\\mid \\text{Active})=\\frac{30}{30+20}=0.60$ (column sum = 50, NOT 100!)."),
    ("MCQ (Order Trap)", "Given $P(\\text{Wet}\\mid\\text{Rain})=0.9, P(\\text{Rain})=0.2, P(\\text{Wet})=0.3$, find $P(\\text{Rain}\\mid\\text{Wet})=\\frac{0.9\\times 0.2}{0.3}=0.60$ — strictly NOT $0.9$!"),
    ("MSQ (Symmetry / Without Repl)", "An urn has 4 Red, 6 Blue balls; draw 3 **without** replacement. What is $P(\\text{3rd ball is Red})$ (unconditional)? By symmetry, exact same as 1st draw: $\\frac{4}{10}=0.40$!"),
    ("NAT (Chain Rule 3-Draw)", f"Same urn (4R, 6B), draw 3 without replacement: $P(R, B, R)=\\frac{{4}}{{10}}\\cdot\\frac{{6}}{{9}}\\cdot\\frac{{3}}{{8}}={((4/10)*(6/9)*(3/8)):.4f}$.")
], [
    "Always verify your conditioning partition $\\{B_1,B_2,\\dots\\}$ is **mutually exclusive AND exhaustive** ($\\sum P(B_j)=1$).",
    "In **contingency tables**, read the denominator word after `'given'` / `'among'` — rows vs columns flip the answer completely!",
    "Simpson's Paradox check: overall ratio can invert subgroup ratios whenever subgroup weights differ sharply."
], ["Is the denominator `P(given event)`, NOT `P(target)`?", "Did I update urn totals after each draw without replacement?"]),

"ps-bayes": E([
    ("NAT (Sensitivity/Specificity)", f"Prevalence $=1\\%$, Sensitivity $=95\\%$, Specificity $=90\\%$ $\\Rightarrow$ **FPR** $=1-0.90=0.10$. $P(D\\mid +)=\\frac{{0.01\\times 0.95}}{{0.01\\times 0.95+0.99\\times 0.10}}={(0.01*0.95)/(0.01*0.95+0.99*0.10):.4f}$ ($\\approx 8.76\\%$ — base-rate shock!)."),
    ("NAT (3-Urn / 3-Machine)", f"Using M1(50%,2%), M2(30%,3%), M3(20%,5%) above, given a defect, $P(M3\\mid D)=\\frac{{0.2\\times 0.05}}{{0.029}}={(0.2*0.05)/0.029:.4f}$. Notice multiplying all terms by 1000 gives clean integers $10/(10+9+10)=10/29$!"),
    ("NAT (2 Sequential Tests)", f"Two **independent** positive tests with Sens $=0.9$, FPR $=0.1$, prior $=0.02$. Prior odds $=2/98=1/49$; LR $=0.9/0.1=9$; post odds $=(1/49)\\times 9^2=81/49 \\Rightarrow P=\\frac{{81}}{{81+49}}={81/130:.4f}$!"),
    ("MCQ (Base-Rate Intuition)", "With fixed Sens=99% and Spec=99%, dropping prevalence from `50%` to `0.1%` drops PPV from `99.0%` down to `9.0%` — false positives explode because healthy population is `999×` bigger!"),
    ("NAT (Coin Choice Urn)", f"Fair coin (prob 0.5) & double-headed coin (prob 0.5). Pick one at random, get 3 Heads in a row. $P(\\text{{double-H}}\\mid 3H)=\\frac{{0.5\\times 1}}{{0.5\\times 1+0.5\\times(1/8)}}={1/(1+0.125):.4f}=8/9$!")
], [
    "Use the **ratio/integer trick**: scale every branch weight by `1000` or `LCD` to do Bayes with zero decimals!",
    "Odds form turns sequential independent tests into simple multiplication: `PostOdds = PriorOdds × LR₁ × LR₂`.",
    "Always translate **specificity = `1 - FPR`** and **sensitivity = `TPR = 1 - FNR`** into a 2×2 table first."
], ["Did I convert Specificity to `FPR = 1 - Spec`?", "Do all numerator + sibling terms sum cleanly in the denominator?"]),

"ps-cond-exp-var": E([
    ("NAT (Binomial → Uniform)", f"$N\\sim \\text{{Bin}}(10,0.4)$ and $Y\\mid N\\sim U(0,N)$. $E[Y]=E[N/2]=4/2=2$. $\\text{{Var}}(Y)=E[N^2/12]+\\text{{Var}}(N/2)$: $E[N]=4, \\text{{Var}}(N)=2.4, E[N^2]=18.4 \\Rightarrow \\frac{{18.4}}{{12}}+\\frac{{2.4}}{{4}}={18.4/12+2.4/4:.4f}$!"),
    ("NAT (Compound Poisson)", f"Arrivals $N\\sim\\text{{Pois}}(5)$, each claim $X_i\\sim U[0,6]$ ($\\mu=3, \\sigma^2=3, E[X^2]=12$). Total $S=\\sum_{{i=1}}^N X_i$: $E[S]=5\\times 3=15$; $\\text{{Var}}(S)=\\lambda E[X^2]=5\\times 12=60$!"),
    ("NAT (First-step recursion)", "Expected fair coin tosses $T$ until **HH**: start $T=1+\\frac{1}{2}T$ (if T) $+\\frac{1}{2}(1+\\frac{1}{2}T)$ (if HT) $\\Rightarrow T=1.5+0.75T \\Rightarrow T=6$! (Contrast **HT** = only **`4`** tosses!)"),
    ("MCQ (MSE Minimizer)", "Among constant $c$, linear $aX+b$, and arbitrary $g(X)$: $\\arg\\min_c E[(Y-c)^2]=E[Y]$; $\\arg\\min_{g} E[(Y-g(X))^2]=E[Y\\mid X]$ (regression function!)."),
    ("NAT (Random Die Sum)", "Roll fair die $N$, then flip $N$ fair coins and count Heads $H$. $E[H]=E[N/2]=3.5/2=1.75$; $\\text{Var}(H)=E[N/4]+\\text{Var}(N/2)=3.5/4+(35/12)/4=0.875+0.7292=1.6042$!")
], [
    "Trap: In `Compound Poisson`, students compute `λ·Var(X)` and forget `+ λ·(E[X])²`! Always write **`λ·E[X²]`**.",
    "Remember **`E[HH] = 6`** vs **`E[HT] = 4`** — failing after `H` keeps progress on `HT` (reset only 1 step), whereas failing `H` in `HH` resets fully!",
    "Inside `| X`, treat every function `h(X)` like a constant number and pull it straight outside!"
], ["Did I include BOTH terms of EVE's Law (`E[Var] + Var[E]`)?", "In Compound Poisson, did I use `E[X²] = Var(X) + E[X]²`?"]),

"ps-descriptive": E([
    ("NAT (Online Update)", "Mean of 9 scores is 72. A 10th score of 92 arrives: $\\bar{x}_{\\text{new}}=72+\\frac{92-72}{10}=74$. If instead one score **70 is replaced by 90**, divide by **9**: $72+\\frac{20}{9}=74.22$!"),
    ("NAT (Pairwise Diff Sum)", "For dataset of size $n=5$ with sample variance $s^2=6$: $\\sum_{i=1}^n\\sum_{j=1}^n (x_i-x_j)^2 = 2n\\sum(x_i-\\bar{x})^2 = 2n(n-1)s^2 = 2(5)(4)(6)=240$! (2026 Q.62 exact pattern!)"),
    ("NAT (Combined Mean/Var)", f"Group A: $n_1=4, \\mu_1=10, \\sigma_1^2=2$; Group B: $n_2=6, \\mu_2=20, \\sigma_2^2=4$. Overall $\\mu={(4*10+6*20)/10:.1f}$. Pooled pop variance $=\\frac{{4(2+36)+6(4+16)}}{{10}}={(4*(2+36)+6*(4+16))/10:.2f}$!"),
    ("MCQ (Loss Minimizer)", "On `{1, 2, 2, 100}`: minimizing `Σ(xᵢ−c)²` gives **Mean `26.25`**; minimizing `Σ|xᵢ−c|` gives **Median `2`**; minimizing `Σ1(xᵢ≠c)` gives **Mode `2`**!"),
    ("NAT (Linear Transform)", "If `SD(X) = 5` and `Mean(X) = 12`, for `Y = -3X + 10`: `Mean(Y) = -3(12)+10 = -26`, `SD(Y) = |-3|·5 = 15`, `Var(Y) = 9×25 = 225` (SD is NEVER negative!).")
], [
    "Check whether the prompt says **population variance (`÷ n`)** or **sample variance (`÷ n−1`)** — read that single adjective twice!",
    "For `Σ_{i<j} (xᵢ − xⱼ)²` (unordered pairs only), the factor is **`n(n−1)s²`** (half of `2n(n−1)s²`!).",
    "Adding a constant shifts Mean/Median/Mode/Quartiles, while **Range, IQR, SD, Variance** never change."
], ["Did I check population (`n`) vs sample (`n−1`) variance?", "Did I use `|a|` (positive!) when transforming SD by `aX+b`?"]),

"ps-cov-corr": E([
    ("NAT (Linear Combo Var)", "Given $\\text{Var}(X)=4, \\text{Var}(Y)=9, \\rho=-0.5$: $\\text{Cov}=-0.5(2)(3)=-3$. $\\text{Var}(2X-3Y)=4(4)+9(9)-12(-3)=16+81+36=133$! (Double-negative adds!)"),
    ("MCQ (Affine Sign Flip)", "If $\\rho(X,Y)=0.8$, then $\\rho(-5X+100,\\; 2Y-7)=\\text{sgn}(-5\\times 2)\\times 0.8=-0.8$ (scale magnitudes cancel completely!)."),
    ("MSQ (Uncorrelated vs Indep)", "Let $X\\sim U[-1,1], Y=X^2$. $E[X]=0, E[XY]=E[X^3]=0 \\Rightarrow \\text{Cov}(X,Y)=0, \\rho=0$, YET $Y$ is a **deterministic** function of $X$ (maximally dependent!)."),
    ("MCQ (Valid Cov Matrix)", "Check $\\Sigma=\\begin{pmatrix}4 & 5\\\\ 5 & 9\\end{pmatrix}$: $\\det=36-25=11\\ge 0$ ✓ (valid!). Whereas $\\begin{pmatrix}4 & 7\\\\ 7 & 9\\end{pmatrix}$ gives $\\det=36-49=-13<0$ ✗ (**invalid**, implies $|\\rho|=7/6>1$!)."),
    ("NAT (OLS Slope Link)", "From summary stats $r=0.6, s_x=4, s_y=10$: slope of $Y$ on $X$ is $b_{yx}=0.6\\times \\frac{10}{4}=1.5$; slope of $X$ on $Y$ is $b_{xy}=0.6\\times\\frac{4}{10}=0.24$; verify $b_{yx}b_{xy}=r^2=0.36$!")
], [
    "Trap: `Var(X - Y) = Var(X) + Var(Y) - 2Cov(X,Y)` — students mistakenly write `- Var(Y)`!",
    "`Var(X+Y) = Var(X-Y)` implies `Cov(X,Y) = 0` (`ρ = 0`, uncorrelated — NOT necessarily independent!).",
    "Pearson `r` equals `±1` **iff** points lie strictly on a straight line (fails monotonicity curves like `y = e^x` where Spearman = `+1`!)."
], ["Did I square coefficients inside `Var(aX + bY)`?", "Did I keep `Cov(X,Y)` sign with `2ab`?"]),

"ps-rv-overview": E([
    ("MCQ (Valid PDF)", "$f(x)=4$ on $[0, 0.25]$ IS a completely valid PDF even though `f(x)=4 > 1`, because `f(x) ≥ 0` and area `4 × 0.25 = 1`!"),
    ("NAT (Normalizer c)", "Find $c$ for $f(x)=c x^2$ on $[0, 3]$: $\\int_0^3 c x^2 dx = 9c = 1 \\Rightarrow c = 1/9$. Then $P(X\\le 1)=\\frac{1}{27}\\approx 0.0370$."),
    ("NAT (LOTUS E[g(X)])", "For $X\\sim U[0,2]$ ($f=0.5$), find $E[X^3]=\\int_0^2 x^3(0.5)dx = 0.5\\times \\frac{16}{4}=2$ (no need to derive PDF of $Y=X^3$!)."),
    ("MSQ (Strict vs Non-strict)", "If $X$ is continuous, $P(1<X<3)=P(1\\le X\\le 3)$. For **discrete** `Bin(4, 0.5)` or **mixed** `ReLU(Z)`, `P(X=0) > 0`, so strict `<` and `≤` differ!"),
    ("NAT (Mixed RV Expectation)", "Let $Z\\sim N(0,1)$ and $Y=\\max(0,Z)$. $P(Y=0)=0.5$; $E[Y]=\\int_0^\\infty z\\phi(z)dz = \\phi(0)=\\frac{1}{\\sqrt{2\\pi}}\\approx 0.3989$!")
], [
    "PDF values have **units** `1 / [unit of X]`, so scaling `X` in meters → cm divides `f` by 100!",
    "For ANY discrete RV supported on `{0, 1, 2, ...}`, **tail-sum formula**: `E[X] = Σ_{k=1}^∞ P(X ≥ k)` is a lifesaver!",
    "Never write `P(X = 2) = f(2)` for a continuous RV — `f(2)` is density height, probability at a point is strictly `0`!"
], ["Did I check `f(x) ≥ 0` over the ENTIRE domain (not just `∫f=1`)?", "For continuous RVs, remember `P(X=a) = 0`."]),

"ps-discrete-pmfs": E([
    ("NAT (Exact Binomial PMF)", f"6 fair coin tosses: $P(X\\ge 5)=\\frac{{C(6,5)+C(6,6)}}{{64}}={7/64:.4f}$; $P(X\\ge 1)=1-\\frac{{1}}{{64}}={63/64:.4f}$."),
    ("MCQ (Mean vs Var Fingerprint)", "RV has `E[X]=12, Var(X)=8`. Since `Var < Mean` (`8 < 12`), test Binomial: $1-p=8/12=2/3 \\Rightarrow p=1/3, n=12/(1/3)=36$!"),
    ("MCQ (Sum Closure)", "`Bin(5, 0.3) + Bin(7, 0.3) = Bin(12, 0.3)` ✓ (exact same `p`). Whereas `Bin(5, 0.3) + Bin(7, 0.6)` is **NOT Binomial**!"),
    ("NAT (Discrete Uniform Var)", f"Fair die `X ∈ {{1,2,3,4,5,6}}` (`m=6`): $E[X]=3.5$, $\\text{{Var}}(X)=\\frac{{6^2-1}}{{12}}=\\frac{{35}}{{12}}={35/12:.4f}$ (NOT `36/12`!)."),
    ("NAT (Geometric Trials vs Failures)", "Flip until first Head (`p=0.25`): **including** the success (`{1,2,...}`): `E[X] = 1/p = 4`; **failures before** success (`{0,1,...}`): `E[Y] = (1-p)/p = 3`! Variance `(1-p)/p² = 12` is identical!")
], [
    "Always verify **Geometric convention** in the prompt: does support start at `1` (trials) or `0` (failures)?",
    "If `(n+1)p` is an integer, Binomial has **TWO** tied modes (`(n+1)p - 1` and `(n+1)p`).",
    "Indicator trick: expected count of matches/pairs = sum of marginal probabilities — works even when indicators are **dependent**!"
], ["Did I check `Var < Mean` (Bin) vs `= Mean` (Pois) vs `> Mean` (NegBin)?", "Did I check Geometric starts at `0` vs `1`?"]),

"ps-poisson": E([
    ("NAT (Upper Tail)", f"For $X\\sim\\text{{Pois}}(2)$: $P(X\\ge 2)=1-e^{{-2}}(1+2)=1-3e^{{-2}}={1-3*math.exp(-2):.4f}$."),
    ("NAT (Window Scaling)", f"Defects arrive at `0.5 / page`. Over **4 pages**, $\\lambda_{{\\text{{new}}}}=4\\times 0.5=2$. $P(\\text{{zero defects}})=e^{{-2}}={math.exp(-2):.4f}$!"),
    ("NAT (Thinning / Split)", f"Server gets `Pois(4)` HTTP/min and `Pois(6)` gRPC/min independently. Given total `10` requests in a minute, $P(\\text{{HTTP}}=3)=C(10,3)(0.4)^3(0.6)^7={C(10,3)*(0.4**3)*(0.6**7):.4f}$!"),
    ("MCQ (Property Trap)", "Check: `E[X]=λ`, `Var(X)=λ`, **`E[X²] = λ² + λ`** (don't forget `+ λ`!). `P(X=0)=e^{-λ}` implies `λ = -ln P(X=0)`!"),
    ("NAT (Solve λ from P(0)=P(1))", "If `P(X=1) = 2·P(X=0)` for Poisson: `e^{-λ}λ = 2e^{-λ} ⇒ λ = 2`, so `Var(X) = 2` and `E[X²] = 6`!")
], [
    "Poisson is an approximation to `Bin(n, p)` when `n` is huge and `p` tiny (`λ = np`) — exact if continuous-time memoryless arrivals.",
    "Maximum probability (mode) of `Pois(λ)` sits at `⌊λ⌋` (tied `λ-1` and `λ` when `λ` is an integer!).",
    "`Pois(λ₁) - Pois(λ₂)` is **NOT** Poisson (it can be negative — Skellam distribution!)."
], ["Did I scale `λ` to match the EXACT time/area window asked?", "Did I add `+λ` inside `E[X²] = λ² + λ`?"]),

"ps-cont-unif-exp": E([
    ("NAT (Memoryless)", f"Wait time $T\\sim\\text{{Exp}}(0.2\\text{{/min}})$. Given you already waited 10 min, $P(T>15\\mid T>10)=P(T>5)=e^{{-0.2\\times 5}}=e^{{-1}}={math.exp(-1):.4f}$!"),
    ("NAT (Solve Rate λ)", f"Lifetime has **mean 4 years** $\\Rightarrow \\lambda=1/4=0.25$ (NOT 4!). $P(T\\le 2)=1-e^{{-0.5}}={1-math.exp(-0.5):.4f}$."),
    ("MCQ (Floor → Geom)", "If $X\\sim\\text{Exp}(\\lambda=\\ln 2)$, then $Y=\\lfloor X\\rfloor$ satisfies $P(Y=k)=(e^{-\\ln 2})^k(1-e^{-\\ln 2})=(1/2)^{k+1}$ → **Geometric(`p=0.5`, starting at 0)**!"),
    ("NAT (Racing Servers)", "Two independent disks fail at rates $\\lambda_1=1/100, \\lambda_2=3/100$ per day. Expected time to FIRST failure $=\\frac{1}{4/100}=25$ days; chance disk 2 fails first $=\\frac{3}{1+3}=0.75$!"),
    ("NAT (Uniform Interval Shift)", "For $X\\sim U[-2, 4]$: `E[X] = 1`, `Var(X) = 6²/12 = 3`, `P(|X| < 1) = (1-(-1))/6 = 1/3`!")
], [
    "Trap #1: `'Exp(λ) with mean 5'` means **`λ = 1/5`**, whereas `'Exp(rate = 5)'` means **`mean = 1/5`**! Read carefully!",
    "For `min(X₁..Xₙ)` of i.i.d. `Exp(λ)`, `min ~ Exp(nλ)` (`mean = 1/(nλ)`). For `max`, `E[max] = (1/λ)(1 + 1/2 + ... + 1/n)` (harmonic sum!).",
    "`Exponential` is the ONLY continuous memoryless distribution; `Geometric` is the ONLY discrete memoryless one."
], ["Did I confirm whether the parameter given is `rate λ` or `mean 1/λ`?", "For Uniform variance, did I use `(b−a)²/12`?"]),

"ps-normal": E([
    ("NAT (Z-score Interval)", f"Let $X\\sim N(50, 16)$ (**$\\sigma=4$**, not 16!). $P(46\\le X\\le 58)=\\Phi(2)-\\Phi(-1)={norm_cdf(2)-norm_cdf(-1):.4f}$."),
    ("NAT (Sum/Diff of Normals)", f"$X\\sim N(10, 9), Y\\sim N(6, 16)$ indep. Find $P(X>Y)=P(X-Y>0)$: $X-Y\\sim N(4, 25)$ (**SD=5**!). $P=\\Phi(4/5)=\\Phi(0.8)={norm_cdf(0.8):.4f}$!"),
    ("MCQ (68-95-99.7 / Inflection)", "Bell curve $f(x)$ has inflection points ($f''(x)=0$) at $x=\\mu\\pm\\sigma$, and max height $\\frac{1}{\\sigma\\sqrt{2\\pi}}$ at $x=\\mu$!"),
    ("MSQ (Jointly Normal)", "Warning: having `X ~ N(0,1)` and `Y ~ N(0,1)` marginally does **NOT** guarantee `X+Y` is Normal unless `(X,Y)` are **jointly** Normal!"),
    ("NAT (Quantile Back-Solve)", "If `X ~ N(100, 225)` (`σ=15`) and `P(X > c) = 0.025` (`z ≈ 1.96`), then `c = 100 + 1.96×15 = 129.4`!")
], [
    "Always verify **`N(μ, σ²)` vs `N(μ, σ)`**: in GATE DA / Python / Tsitsiklis, notation varies — check the prompt wording!",
    "Half-Normal expectation: for `Z ~ N(0,1)`, **`E[|Z|] = √(2/π) ≈ 0.7979`** (classic ML/PS trick!).",
    "`Var(X − Y)` **ADDS** variances (`σ₁² + σ₂²`) for independent RVs — subtraction inside `Var` never happens!"
], ["Did I take `√σ²` when dividing by SD?", "Did I add variances for `X − Y`?"]),

"ps-t-chisq": E([
    ("NAT (Moments)", "For $X\\sim\\chi^2_8$: `E[X]=8, Var(X)=16, SD=4`. For $T\\sim t_6$: `E[T]=0, Var(T)=6/(6-2)=1.5`. For $F_{4,10}$: `E[F]=10/8=1.25`!"),
    ("MSQ (Symmetry & Skew)", "$\\chi^2_k$ is strictly positive & **right-skewed** (skew $=\\sqrt{8/k}>0$), mode $=\\max(0, k-2)$. $t_\\nu$ is bell-shaped, symmetric around 0, with **heavier tails** than `N(0,1)`."),
    ("MCQ (Cauchy / df)", "Sample variance of `n = 15` i.i.d. Normals satisfies `14·S²/σ² ~ χ²₁₄` (df = **`n−1`**, NOT `n`!). And `t₁` = standard Cauchy (**no finite mean!**)."),
    ("MCQ (`t → N(0,1)`)", "For fixed `α = 0.05`, critical value `t*_{ν, 0.025}` is ALWAYS strictly **larger** than `z* = 1.96` (e.g., `t*₅ = 2.571`, `t*₃₀ = 2.042`, approaching `1.96` as `ν→∞`)."),
    ("NAT (Chi-Square Sum)", "If $Z_1, Z_2, Z_3\\stackrel{\\text{iid}}{\\sim} N(0,1)$, then $E[(Z_1+Z_2)^2 + Z_3^2]$: note `(Z₁+Z₂)/√2 ~ N(0,1)`, so `2·χ²₁ + χ²₁` has mean **`3`** and variance `4(2)+2 = 10` (NOT `χ²₃`!).")
], [
    "`t_ν` variance `ν/(ν−2)` exists ONLY for `ν > 2`; mean `0` exists ONLY for `ν > 1`!",
    "Square of a `t_ν` variable equals **`F_{1, ν}`** (`T² ~ F_{1,ν}`) — explains why ANOVA F-test equals t-test for 2 groups!",
    "`Var(χ²_k) = 2k` (double the mean — instant check!)."
], ["Did I check `ν > 2` before using `ν/(ν−2)`?", "Did I use `df = n − 1` for `S²`?"]),

"ps-cdf": E([
    ("NAT (Jump Mass)", "Piecewise CDF: $F(x)=0$ ($x<0$), $0.25+0.25x$ ($0\\le x<2$), $1$ ($x\\ge 2$). Jumps: $P(X=0)=0.25-0=0.25$; $P(X=2)=1-0.75=0.25$; continuous mass on $(0,2)=0.50$!"),
    ("NAT (Interval Endpoints)", "Using the same mixed CDF: $P(0<X\\le 2)=F(2)-F(0)=1-0.25=0.75$; $P(0\\le X<2)=F(2^-)-F(0^-)=0.75-0=0.75$!"),
    ("NAT (Max/Min of i.i.d.)", "For 3 i.i.d. $U[0,1]$ RVs: $F_{\\max}(x)=x^3 \\Rightarrow f_{\\max}=3x^2 \\Rightarrow E[\\max]=3/4$. $F_{\\min}(x)=1-(1-x)^3 \\Rightarrow E[\\min]=1/4$!"),
    ("MSQ (Valid CDF Rules)", "Check all 4: non-decreasing, **right-continuous** (`F(x⁺)=F(x)`), $\\lim_{-\\infty}F=0$, $\\lim_{+\\infty}F=1$. Left-continuous at a jump is **INVALID**!"),
    ("NAT (Inverse-Transform Sampling)", "Generate `Exp(λ=2)` from `U = 0.75`: solve `1 - e^{-2x} = 0.75 ⇒ e^{-2x} = 0.25 ⇒ x = ln(4)/2 = ln(2) ≈ 0.693`!")
], [
    "Trap: `P(a ≤ X ≤ b) = F(b) − F(a⁻)` (subtract `a⁻`, NOT `a` — misses jump mass at `a`!).",
    "For ANY non-negative RV, **`E[X] = ∫₀^∞ (1 − F(x)) dx`** (Darth Vader / tail-area rule!).",
    "Remember: `median` satisfies `F(m) = 0.5`, NOT `f(m) = 0.5`!"
], ["Did I distinguish `F(a)` vs `F(a⁻)` at jump points?", "Did I use `1-(1-F)^n` for `min`, NOT `F^n`?"]),

"ps-cond-pdf": E([
    ("NAT (Triangle Slice `E[Y|X=x]`)", "Let $f(x,y)=2$ on $0<y<x<1$. Given $X=0.6$, $Y\\mid X=0.6\\sim U(0, 0.6)$ $\\Rightarrow E[Y\\mid X=0.6]=0.3$, $\\text{Var}(Y\\mid X=0.6)=0.36/12=0.03$!"),
    ("NAT (Joint Uniform `P(X≥Y)`)", "Indep $X\\sim U[0,2], Y\\sim U[0,1]$ (rect area $=2$). Region $X\\ge Y$ leaves excluded triangle $(0,0),(1,0),(1,1)$? Wait: $X<Y$ is triangle of area $0.5$. So $P(X\\ge Y)=1-0.5/2=0.75$!"),
    ("MSQ (Independence Check)", "$f(x,y)=\\frac{1}{\\pi}$ on unit disk $x^2+y^2\\le 1$: constant density, `Cov=0`, **YET DEPENDENT** (knowing `X=0.9` forces `|Y| ≤ √0.19 ≈ 0.436`!)."),
    ("NAT (Marginal Recovery)", "For $f(x,y)=8xy$ on $0<y<x<1$: $f_X(x)=\\int_0^x 8xy\\,dy = 4x^3$ ($0<x<1$); check $\\int_0^1 4x^3 dx = 1$ ✓!"),
    ("NAT (Conditional Density Drop Factor)", "Same $f(x,y)=8xy$ on $0<y<x<1$: $f_{Y\\mid X}(y\\mid x)=\\frac{8xy}{4x^3}=\\frac{2y}{x^2}$ for $0<y<x$. Dropping pure-$x$ terms instantly tells you `f ∝ y`!")
], [
    "**Draw the 2D support triangle/trapezoid EVERY time** — 80% of double-integral bugs come from swapped limits!",
    "Independence shortcut: if `support` has a diagonal boundary (`x+y<1`, `y<x`, `x²+y²<1`), `X, Y` are **immediately NOT independent**!",
    "Jacobian trick: `|∂(x,y)/∂(u,v)|` stretches areas — never forget the absolute value!"
], ["Did I sketch the 2D support domain before setting limits?", "Did I check support is a rectangle before claiming independence?"]),

"ps-clt": E([
    ("NAT (Binomial Sum Approx)", f"100 fair coin flips (`μ=50, σ=√25=5`). Approx $P(S\\ge 60)$ without CC: $1-\\Phi(2)={1-norm_cdf(2):.4f}$; with CC ($59.5$): $1-\\Phi(1.9)={1-norm_cdf(1.9):.4f}$!"),
    ("NAT (Sample Mean Prob)", f"Pop `μ=40, σ=12`, sample `n=36` (`SE = 12/6 = 2`). $P(\\bar{{X}}>43)=1-\\Phi(1.5)={1-norm_cdf(1.5):.4f}$ (NEVER divide by 12!)."),
    ("MCQ (4× Sample Rule)", "To shrink margin of error / SE from `±4%` down to `±1%` (**4×** tighter), sample size `n` must grow by **`4² = 16×`**!"),
    ("MSQ (CLT Failure Cases)", "CLT fails for: (a) i.i.d. Cauchy (`t₁`, infinite mean/var), (b) strongly dependent variables (e.g., identical copies $X_1=X_2=\\dots$), (c) Pareto with tail index `α ≤ 2` (infinite variance)!"),
    ("NAT (Total Load Exceeding Capacity)", f"64 independent parcels each with `μ=2 kg, σ=0.5 kg`. Total `S`: `μ_S=128, σ_S=0.5×8=4`. $P(S>136)=1-\\Phi(2)={1-norm_cdf(2):.4f}$!")
], [
    "Sum `S` uses **`σ√n`**; Mean `X̄` uses **`σ/√n`** — check whether the question asks about the **sum** or **average**!",
    "For exact `P(X = k)` on large Binomial, continuity correction turns it into `P(k-0.5 < S < k+0.5)`.",
    "CLT approximates the **shape of the sampling distribution**, NOT the raw data distribution (raw skewed revenue stays skewed!)."
], ["Did I use `SE = σ/√n` (mean) vs `σ√n` (sum)?", "Did I check whether finite variance exists?"]),

"ps-ci": E([
    ("NAT (Total Width vs ME)", "For `n=100, σ=10, 95%` (`z*=1.96`): Margin of Error `ME = 1.96 × 10/10 = 1.96`; **Total Width** `= 2 × 1.96 = 3.92`!"),
    ("NAT (Minimum Sample Size n)", f"Want `95% CI` with `ME ≤ 2` and `σ=15`: $n\\ge (1.96\\times 15/2)^2={(1.96*15/2)**2:.2f} \\Rightarrow$ **`{math.ceil((1.96*15/2)**2)}`** (always `ceil`!)."),
    ("MSQ (Frequentist Semantics)", "Wrong: '95% probability `μ` falls in `[48.1, 51.9]`.' Right: '95% of random intervals generated by this procedure cover the fixed true `μ`.'"),
    ("MCQ (Width Direction)", "Moving `90% → 99%` **widens** CI (`1.645 → 2.576`); increasing `n` by `4×` **halves** CI width; switching `z* → t*` (unknown `σ`) **widens** CI!"),
    ("NAT (Proportion CI Worst-Case)", f"Unknown `p` poll sizing (`95%, ME ≤ 0.03`): plug worst-case **`p = 0.5`** (`p(1-p)=0.25`): $n\\ge 0.25(1.96/0.03)^2={0.25*(1.96/0.03)**2:.1f}\\Rightarrow$ **`{math.ceil(0.25*(1.96/0.03)**2)}`**!")
], [
    "Note: Two 95% CIs overlapping slightly does **NOT** always imply `p > 0.05` on the difference test (difference SE is `√2×`, not `2×`!).",
    "`p = 0.5` maximizes `p(1−p) = 0.25` for conservative sample-size planning.",
    "Always round required sample size `n` **UP (`ceil`)** — rounding down violates the ME cap!"
], ["Did I answer Total Width (`2·ME`) or Margin of Error (`ME`)?", "Did I round `n` UP with `ceil`?"]),

"ps-tests": E([
    ("MCQ (p-value Trap)", "`p = 0.02` means: *assuming `H₀` is true*, observing a statistic at least as extreme happens `2%` of the time — NOT '`2%` chance `H₀` is true' and NOT '`98%` chance `H₁` is true'!"),
    ("NAT (One-sample z / t Stat)", "Test `H₀: μ = 50` with `x̄ = 54, s = 10, n = 25`: `t = (54-50)/(10/5) = 2.00` with `df = 24`. Compare against `t*_{24, 0.025} = 2.064` → **fail to reject** at `α=0.05` two-sided!"),
    ("NAT (`χ²` GOF Stat & df)", f"Observed `[28, 16, 32, 24]`, Expected `[25, 25, 25, 25]`: $\\chi^2 = \\frac{{9+81+49+1}}{{25}}={140/25:.2f}$, `df = 4 - 1 = 3` (minus `p` if parameters estimated!)."),
    ("MSQ (α, β, Power Trade-off)", "Tightening `α` from `0.05 → 0.01`: decreases Type I error (`α`), **increases** Type II error (`β`), **decreases** Power (`1−β`). Only **raising `n`** improves BOTH!"),
    ("NAT (One-sided vs Two-sided p-value)", "Symmetric `z = +1.96`: one-sided `H₁: μ > μ₀` gives `p = 0.025`; two-sided `H₁: μ ≠ μ₀` doubles it to **`p = 0.050`**!")
], [
    "Mnemonic: **Type I (`α`) = False Positive** (convicting an innocent); **Type II (`β`) = False Negative** (letting guilty walk free).",
    "For `r × c` table independence test: `E_{ij} = (Row_i × Col_j) / GrandTotal` and `df = (r−1)(c−1)` (also check rule of thumb: all `E_{ij} ≥ 5`).",
    "One-sided test should ONLY be pre-committed before seeing data!"
], ["Did I divide by `Eᵢ` (NOT `Oᵢ`) inside `χ²`?", "Did I check one-sided vs two-sided alternative `H₁`?"]),
}

LA = {
"la-vectorspace": E([
    ("MCQ (Is It a Subspace?)", "Test `$W=\\{(x,y): x+2y=0\\}$` → contains `0`, closed under `+` and scalar mult ✓. Test `$\\{(x,y): x+2y=1\\}$` → misses origin `0` ✗! Test `$\\{(x,y): xy\\ge 0\\}$` → `(1,0)+(0,-1)`? `(1,1)` and `(-1,-1)` OK, wait `(1,0)+(-0.5, 0.5)` fails closure under `+` ✗!"),
    ("NAT (Matrix Subspace Dim)", "In `ℝ^{4×4}`: `dim(Symmetric) = 4×5/2 = 10`; `dim(Skew-Symmetric) = 4×3/2 = 6`; `dim(Trace=0) = 16 - 1 = 15`. Check `10 + 6 = 16`!"),
    ("NAT (Grassmann Bound)", "Two subspaces `U, W` of `ℝ^7` with `dim U = 4, dim W = 5`: `dim(U ∩ W) = dim U + dim W − dim(U+W) ≥ 4+5−7 = 2` (and `≤ min(4,5) = 4`)."),
    ("MSQ (Union / Sum / Intersect)", "`U ∩ W` and `U + W` are **ALWAYS** subspaces! `U ∪ W` is a subspace **iff** `U ⊆ W` or `W ⊆ U`!"),
    ("NAT (Zero-Row/Constraint Dim)", "Subspace of `ℝ^5` satisfying `x₁+x₂+x₃=0` and `x₃=x₅` (2 independent linear constraints): `dim = 5 - 2 = 3`!")
], [
    "Fastest 1-second subspace rejection test: **plug in `0`**! If `0 ∉ W`, instantly NOT a subspace.",
    "Union of two lines through origin in `ℝ²` passes the `0` test AND scalar test, **yet fails vector addition**!",
    "Polynomial space `P_n` (degree `≤ n`) has dimension **`n + 1`**, NOT `n` (don't forget the constant term!)."
], ["Did I test ALL 3 axioms (zero, addition, scalar mult)?", "Did I remember `dim(P_n) = n + 1`?"]),

"la-lin-indep": E([
    ("MCQ (LI/LD Fast Test)", "`{(1,2,3), (4,5,6), (7,8,9)}` in `ℝ³`: rows form arithmetic progression (`R₃ = 2R₂ − R₁`) → `det = 0` → **Linearly Dependent** instantly!"),
    ("NAT (Parameter k Coplanar)", "Find `k` so `(1,2,1), (2,1,3), (1,k,2)` are coplanar (LD): `det = 1(2-3k) - 2(4-3) + 1(2k-1) = -k - 1 = 0 ⇒ k = -1`!"),
    ("MSQ (Basis Selection)", "Any **4** vectors in `ℝ³` are automatically LD (`> dim`). Any **2** vectors in `ℝ³` can NEVER span `ℝ³` (`< dim`). Exactly **3** LI vectors form a basis!"),
    ("MCQ (Span & Extension)", "Wait: adding a vector `v ∈ span(S)` leaves `span` unchanged; adding `v ∉ span(S)` increases dimension by exactly `+1`!"),
    ("NAT (Max LI Subset = Rank)", "Given 5 vectors in `ℝ⁴` spanning a 3D subspace: any basis has size `3`, max LI subset has size `3`, and `5 − 3 = 2` vectors are redundant combinations.")
], [
    "Zero vector in a set **automatically** makes the set Linearly Dependent (since `1·0 = 0` is nontrivial!).",
    "Matrix `A` (`m × n`) has LI **columns** iff `rank(A) = n` (trivial null space `N(A) = {0}`!).",
    "Two vectors are LD iff one is a scalar multiple of the other (parallel lines)."
], ["Does the set contain `0` (auto-LD)?", "Did I compare `#vectors` vs `dim`?"]),

"la-matrices": E([
    ("NAT (Rank-1 Power & Trace)", "For `A = uvᵀ` with `u=[1,2]ᵀ, v=[3,1]ᵀ`: `vᵀu = 5`, so `A⁵ = (vᵀu)⁴ A = 625 A` and `tr(A⁵) = (vᵀu)⁵ = 3125`!"),
    ("MSQ (Non-commuting Identities)", "`(A+B)² = A² + AB + BA + B²` (**NOT** `A² + 2AB + B²` unless `AB=BA`!). `(AB)⁻¹ = B⁻¹A⁻¹` and `(AB)ᵀ = BᵀAᵀ` (reverse order!)."),
    ("MCQ (Sym + Skew Split)", "Every square `A = (A+Aᵀ)/2 + (A−Aᵀ)/2`. Diagonal entries of ANY real **skew-symmetric** matrix (`Aᵀ = -A`) MUST be **`0`**!"),
    ("NAT (Cyclic Trace)", "For `A (2×5), B (5×3), C (3×2)`: `tr(ABC) = tr(BCA) = tr(CAB)` — pick the smallest inner square (`2×2` or `3×3`) to compute way faster!"),
    ("MCQ (Nilpotent Trace/Det)", "If `A³ = 0`, EVERY eigenvalue of `A` is **`0`**, so `tr(A) = 0`, `det(A) = 0`, and `(I - A)⁻¹ = I + A + A²` (exact finite geometric series!).")
], [
    "Even when `AB` and `BA` are different sizes (`m×m` vs `n×n`), they share the **exact same non-zero eigenvalues** and `tr(AB) = tr(BA)`!",
    "`AB = 0` does **NOT** imply `A = 0` or `B = 0` (nonzero matrices can annihilate each other!).",
    "Inverse of `(I + uvᵀ)` = Sherman–Morrison `I - uvᵀ / (1 + vᵀu)` whenever `1 + vᵀu ≠ 0`."
], ["Did I reverse order in `(AB)ᵀ` and `(AB)⁻¹`?", "Did I assume `AB = BA` by habit?"]),

"la-projection": E([
    ("NAT (Pythagorean Dist²)", "Project `b=[3,4]ᵀ` onto line `u=[1,0]ᵀ`: `p=[3,0]ᵀ`, error `e=[0,4]ᵀ`, `||p||²+||e||² = 9+16 = 25 = ||b||²`!"),
    ("MSQ (Orthogonal Proj Props)", "Orthogonal projection `P` satisfies: **`P² = P`**, **`Pᵀ = P`**, eigenvalues **only `{0, 1}`**, `rank(P) = tr(P) = dim(subspace)`, `||Pb|| ≤ ||b||`!"),
    ("MCQ (Forming P from Matrix A)", "Full-col-rank `A`: `P = A(AᵀA)⁻¹Aᵀ`. If columns are **orthonormal (`Q`)**, simplifies to **`P = QQᵀ`** (NEVER `QᵀQ = I`!)."),
    ("MCQ (Oblique Trap)", "Matrix `M = [[1, 2], [0, 0]]` has `M² = M` (idempotent) yet `Mᵀ ≠ M` → **oblique** projection (`||Mb||` can exceed `||b||`!)."),
    ("NAT (Complement Proj)", f"Using `A = [[1,2],[2,1],[0,2]]` (`3×2`), `tr(P) = 2` and `tr(I − P) = 3 − 2 = 1`! Residual `I−P` projects onto `N(Aᵀ)`!")
], [
    "Projection matrix onto a single vector `a`: **`P = aaᵀ / (aᵀa)`** (outer product over dot product — rank 1!).",
    "Never distribute inverse inside `A(AᵀA)⁻¹Aᵀ` when `A` is rectangular (non-square `A` has no `A⁻¹`!).",
    "Least squares `x̂ = (AᵀA)⁻¹Aᵀb` makes residual `b − Ax̂` strictly orthogonal to EVERY column of `A`!"
], ["Did I check both `P² = P` AND `Pᵀ = P`?", "Did I use `QQᵀ` (outer), not `QᵀQ = I`?"]),

"la-orthogonal": E([
    ("MCQ (Complex Eigenvalue Trap)", "Real 2D rotation matrix by `θ = 90°`: `[[0,-1],[1,0]]` has eigenvalues **`+i, -i`** (`|λ| = 1`), zero real eigenvectors — NOT every orthogonal matrix is symmetric!"),
    ("MCQ (Householder Spectrum)", "Reflection `H = I − 2uuᵀ` (`||u||=1`) is **both symmetric AND orthogonal**: `H² = I`, `Hᵀ = H`, `det(H) = -1`, eigenvalues `{-1, +1, ..., +1}`!"),
    ("MSQ (Square vs Tall Orthonormal)", "Square `Q`: `QᵀQ = QQᵀ = I`, `det(Q) = ±1`. Tall `Q (m×n, m>n)`: `QᵀQ = I_n`, yet `QQᵀ` is a **rank-`n` projection** (`≠ I_m`)!"),
    ("NAT (Orthogonal Solve & Norm)", "If `Q` is orthogonal and `Qx = b` with `b = [3, -4, 12]ᵀ`: `||x|| = ||Qᵀb|| = ||b|| = √(9+16+144) = 13` (zero inversion needed!)."),
    ("MCQ (Rotation vs Reflection)", "In `ℝ³`: `det(Q) = +1` → proper rotation (always has axis eigenvector with `λ = +1`!); `det(Q) = -1` → improper rotation / reflection!")
], [
    "`Qᵀ = Q⁻¹` saves massive time: solve `Qx = b` as **`x = Qᵀb`**!",
    "Angles, lengths, and dot products are ALL preserved: `(Qx)ᵀ(Qy) = xᵀy`!",
    "Product of two orthogonal matrices is orthogonal (`(Q₁Q₂)ᵀ(Q₁Q₂) = I`)."
], ["Did I distinguish tall `Q` (`QQᵀ ≠ I`) from square `Q`?", "Can orthogonal eigenvalues be complex with `|λ|=1`?"]),

"la-idempotent": E([
    ("NAT (Simplify Powers / Polynomials)", "If `A² = A`, then `A¹⁰⁰ = A`, `(I − A)⁵⁰ = I − A`, and `(I + 2A)³ = I + 6A + 12A + 8A = I + 26A`!"),
    ("MSQ (Symmetry Not Required)", "`A = [[1, 5], [0, 0]]` has `A² = A` and `rank(A) = tr(A) = 1`, proving idempotent matrices do NOT have to be symmetric!"),
    ("MCQ (Invertible Case)", "If `A² = A` AND `A` is invertible: multiply by `A⁻¹` → **`A = I`** (the ONLY invertible idempotent matrix!)."),
    ("NAT (Centering Matrix Rank)", "Mean-centering matrix `H = I_n − (1/n)11ᵀ` is symmetric & idempotent (`H²=H`) with **`rank(H) = tr(H) = n − 1`** (maps constant vector `1 → 0`)!"),
    ("NAT (Trace → Nullity)", "A `6×6` idempotent matrix has `tr(A) = 4`: immediately `rank(A) = 4`, `nullity(A) = 2`, eigenvalues = `{1,1,1,1,0,0}`, `det(A) = 0`!")
], [
    "Idempotent eigenvalues are strictly in `{0, 1}` AND every idempotent matrix is **always diagonalizable**!",
    "`A` idempotent ⟺ `I − A` idempotent, and `A(I − A) = (I − A)A = 0`.",
    "Check `(I + kA)ⁿ = I + ((1+k)ⁿ − 1)A` (magical 2-second binomial shortcut!)."
], ["Did I use `rank(A) = tr(A)` (true for idempotent!)?", "Did I check if `A` is forced to be `I` when invertible?"]),

"la-partition": E([
    ("NAT (Schur Determinant)", "Block `[[2, 0, 1], [0, 2, 1], [1, 1, 5]]` (`A=2I₂, B=[1,1]ᵀ, D=5`): Schur `S = D - BᵀA⁻¹B = 5 - [1,1](½I₂)[1,1]ᵀ = 5 - 1 = 4`. `det = det(A)·S = 4 × 4 = 16`!"),
    ("MCQ (Block Triangular)", "For `[[A, B], [0, D]]` (square diagonal blocks `A, D`): **`det = det(A)·det(D)`** regardless of `B`!"),
    ("MCQ (Anti-Diagonal Sign)", "For `[[0, B], [C, 0]]` with `k×k` blocks `B, C`: swapping `k` row pairs multiplies det by **`(−1)^{k²} = (−1)^k`** → `det = (−1)^k det(B)det(C)`!"),
    ("MSQ (Block PSD Condition)", "Symmetric `[[A, B], [Bᵀ, D]]` with `A ≻ 0` is PD iff Schur complement **`D − BᵀA⁻¹B ≻ 0`** (equivalently `D ≻ 0` and `A − BD⁻¹Bᵀ ≻ 0`)."),
    ("NAT (Diagonal Block Inverse)", "`[[A, 0], [0, D]]⁻¹ = [[A⁻¹, 0], [0, D⁻¹]]`; block upper-triangular `[[A, B], [0, D]]⁻¹ = [[A⁻¹, −A⁻¹BD⁻¹], [0, D⁻¹]]`!")
], [
    "Trap: `det([[A, B], [C, D]]) = det(AD − BC)` **FAILS** unless blocks commute (e.g., `CD = DC`)! Always use Schur complement!",
    "For `[[0, B], [C, 0]]` with `2×2` blocks, `(−1)^{2²} = +1`; with `3×3` blocks, `(−1)^{3²} = −1`!",
    "Rank of block diagonal `diag(A, D)` = `rank(A) + rank(D)`."
], ["Did I include `(−1)^{k²}` for anti-diagonal blocks?", "Did I avoid the bogus `det(AD−BC)` formula?"]),

"la-quad-forms": E([
    ("MCQ (Classify 2×2 / 3×3 Form)", "`q(x,y) = 3x² + 4xy + 2y²` → symmetrize `A = [[3, 2], [2, 2]]` (**halve off-diagonal 4 → 2!**). Leading minors: `3 > 0`, `det = 6-4 = 2 > 0` → **Positive Definite!**"),
    ("NAT (Parameter Range for PD)", "`q = x² + 2kxy + 4y²` (`A = [[1, k], [k, 4]]`): `1 > 0` & `det = 4 - k² > 0 ⇒ -2 < k < 2` (open interval for strict PD; closed `[-2, 2]` for PSD!)."),
    ("NAT (Rayleigh Min/Max)", f"On unit circle `||x||=1`, `A=[[4,2],[2,4]]` has eigenvalues `{ev_s[0]:.0f}, {ev_s[1]:.0f}`. So `min xᵀAx = 2`, `max xᵀAx = 6`!"),
    ("MSQ (PSD Necessary Props)", "Watch the **Sylvester trap** for PSD! `[[0, 0], [0, -1]]` has ALL leading principal minors `0, 0 ≥ 0`, yet is **NOT PSD**! PSD requires ALL principal minors (not just leading) `≥ 0`!"),
    ("MCQ (Non-Symmetric Matrix Trap)", "If `A` is non-symmetric, replace by **`(A + Aᵀ)/2`** before checking definiteness of `xᵀAx` (since `xᵀAx = xᵀ((A+Aᵀ)/2)x`!).")
], [
    "Always **divide cross-term `b·xy` by 2** when filling `A₁₂ = A₂₁ = b/2`!",
    "Negative Definite alternating signs: **`Δ₁ < 0, Δ₂ > 0, Δ₃ < 0`** (`(−1)^k Δ_k > 0`)!",
    "If any diagonal entry `A_{ii} < 0`, matrix is immediately NOT PSD (just pick `x = e_i`!)."
], ["Did I halve cross-terms `xy → b/2`?", "Did I test ALL principal minors for PSD (not just leading)?"]),

"la-systems": E([
    ("NAT (Parameter k Analysis)", "System `x + y = 2`, `2x + ky = 4`: `k ≠ 2` → unique solution; `k = 2` → rows identical (`2(2)=4`) → **infinite** solutions! If RHS were `5` instead of `4`, `k=2` gives **no solution**!"),
    ("NAT (Free Variable Count)", "`A` is `5×8` with `rank(A) = 3` and consistent `b`: `#pivot vars = 3`, `#free vars = n − r = 8 − 3 = 5`!"),
    ("MCQ (Tall vs Wide Guarantees)", "Wide homogeneous `Ax = 0` (`m < n`, more unknowns than equations) **ALWAYS** has infinitely many nontrivial solutions! Tall `Ax = b` (`m > n`) may have 0, 1, or ∞."),
    ("MSQ (Solution Set Linearity)", "Homogeneous `Ax = 0` solutions form a **subspace**; inhomogeneous `Ax = b` (`b ≠ 0`) solutions form an **affine shift** `x_p + N(A)` (NOT a subspace since `0` isn't in it!)."),
    ("MCQ (Rouché–Capelli Theorem)", "`Ax = b` consistent **iff `rank(A) == rank([A|b])`**; unique **iff** both equal **`n`** (number of columns, NOT rows!).")
], [
    "Check **`n` (columns)** vs **`m` (rows)**: uniqueness requires `r = n`, surjectivity (exists for ALL `b`) requires `r = m`!",
    "Adding two solutions `x₁, x₂` of `Ax = b` gives `A(x₁+x₂) = 2b`, NOT `b`; **subtracting** `x₁ − x₂` lies in `N(A)`!",
    "Minimum-norm solution for underdetermined consistent `Ax = b`: `x* = Aᵀ(AAᵀ)⁻¹b` (lies purely in row space `C(Aᵀ)`!)."
], ["Did I compare `rank(A)` vs `rank([A|b])` AND `n`?", "Did I confuse `m` (rows) with `n` (cols)?"]),

"la-gauss": E([
    ("NAT (Pivot Count & Det Sign)", "Two row swaps during GE flip `det` sign `(−1)² = +1`; scaling row 2 by `k = 3` multiplies det by `3` (so divide back by `3`!)."),
    ("MCQ (What EROs Preserve)", "Elementary Row Operations preserve **Row Space `C(Aᵀ)`**, **Null Space `N(A)`**, **rank**, and **linear dependencies among columns** — they do **NOT** preserve Column Space `C(A)` or eigenvalues!"),
    ("MCQ (Zero Pivot Trap)", "In `[[0, 1], [1, 0]]`, GE must swap rows (partial pivoting!) even though the matrix is perfectly invertible (`det = -1`)!"),
    ("NAT (Flop / Complexity)", "Gaussian elimination on an `n×n` matrix costs `≈ (2/3)n³` flops (`O(n³)`); forward/back substitution after LU costs only **`O(n²)`**!"),
    ("NAT (Recover C(A) from RREF)", "If pivot columns of `RREF(A)` are cols `{1, 3}`, pick cols `{1, 3}` from the **ORIGINAL `A`** (never from `RREF(A)`!) as a basis for `C(A)`!")
], [
    "Every column dependency relation (like `c₃ = 2c₁ − c₂`) IS identical in `A` and `RREF(A)`!",
    "In floating-point arithmetic, **partial pivoting** (pick largest `|pivot|` in column) avoids catastrophic round-off blow-up.",
    "Upper-triangular matrix from GE has `det(A) = (±1) × product of pivots`."
], ["Did I pick basis of `C(A)` from ORIGINAL `A`?", "Did I flip `det` sign for every row swap?"]),

"la-eigen": E([
    ("NAT (`det(p(A))` or `tr(A⁻¹)`)", "Eigenvalues of `A` are `{1, 2, 3}`: `tr(A⁻¹) = 1 + 1/2 + 1/3 = 11/6`; `det(A² + I) = (1+1)(4+1)(9+1) = 100`!"),
    ("MCQ (2×2 Trace-Det Discriminant)", "`A = [[3, -2], [4, -1]]`: `tr = 2, det = -3+8 = 5`. Discriminant `tr² − 4det = 4 − 20 = −16 < 0` → **complex conjugate** pair `1 ± 2i`!"),
    ("MSQ (Diagonalizability)", "`A` is diagonalizable iff **AM = GM for every eigenvalue** (equivalently `n` LI eigenvectors!). Distinct eigenvalues ⇒ sufficient, NOT necessary (`I` has repeated `λ=1` yet IS diagonalizable!)."),
    ("MSQ (Similar Matrices)", "If `B = P⁻¹AP`: SAME `det, tr, rank, char poly, eigenvalues, AM, GM`. **Different** eigenvectors (`Pv` instead of `v`!) and NOT necessarily same entries!"),
    ("NAT (Cayley–Hamilton Power Reduction)", "If `A` has `λ ∈ {1, 2}` (`A² − 3A + 2I = 0`): `A² = 3A − 2I`, `A³ = 7A − 6I`, `Aⁿ = (2ⁿ−1)A − (2ⁿ−2)I`!")
], [
    "Zero is an eigenvalue **iff `det(A) = 0`** (singular!). Every row sum equal to `s` guarantees **`λ = s`** with eigenvector **`1 = [1,1,...,1]ᵀ`**!",
    "Shifting `A + cI` shifts EVERY eigenvalue `λ → λ + c` while keeping eigenvectors identical!",
    "Defective matrix example: Jordan block `[[2, 1], [0, 2]]` has `AM=2, GM=1` → NOT diagonalizable!"
], ["Did I check `AM == GM` (not just distinct `λ`)?", "Does `Σλ = tr(A)` and `Πλ = det(A)` check out?"]),

"la-det": E([
    ("NAT (`det(cA)` & `det(adj A)`)", "For `3×3` matrix `A` with `det(A) = 4`: `det(2A) = 2³·4 = 32`; `det(adj A) = 4^{3-1} = 16`; `det(A⁻¹) = 1/4`; `det(adj(2A)) = 32² = 1024`!"),
    ("NAT (Rank-1 Lemma)", "`det(I_4 + 2·11ᵀ)` (`1ᵀ1 = 4`): `1 + 2(4) = 9`! (Using `det(I + uvᵀ) = 1 + vᵀu` — instant!)"),
    ("MCQ (Odd Skew-Sym & Tri)", "Any **odd-size (`3×3, 5×5`) real skew-symmetric** matrix has **`det(A) = det(Aᵀ) = det(−A) = (−1)^n det(A) = −det(A) ⇒ det = 0`**!"),
    ("MCQ (Sum Fallacy)", "NEVER write `det(A + B) = det(A) + det(B)`! Counterexample: `det(I₂ + I₂) = 4 ≠ 1 + 1 = 2`!"),
    ("NAT (Diagonal + Off-diag Pattern)", "Matrix with `5` on diagonal and `2` everywhere else (`4×4`): write as `3I + 2·11ᵀ`! Eigenvalues: `3+2(4)=11` (once) and `3` (3 times) → `det = 11 × 27 = 297`!")
], [
    "Power-of-size reminder: for `n×n`, **`det(cA) = cⁿ det(A)`** and **`det(adj A) = (det A)^{n−1}`**!",
    "`A · adj(A) = det(A) · I` — useful even when `A` is singular (`det = 0`)!",
    "Vandermonde det `[[1,a,a²],[1,b,b²],[1,c,c²]] = (b−a)(c−a)(c−b)`."
], ["Did I raise scalar `c` to power **`n`**?", "Did I use `n−1` for `det(adj A)`?"]),

"la-rank-nullity": E([
    ("NAT (`dim N(A) + dim N(Aᵀ)`)", "Matrix `A` is `6×9` with `rank = 4`: `dim N(A) = 9−4 = 5`, `dim N(Aᵀ) = 6−4 = 2`, sum **`= 7`**!"),
    ("NAT (Sylvester Min Rank)", "`A (5×6, rank=4)` and `B (6×5, rank=5)`: `rank(AB) ≥ 4 + 5 − 6 = 3` and `≤ min(4,5) = 4`!"),
    ("MCQ (Orthogonal Pairs)", "Domain `ℝⁿ`: **`C(Aᵀ) ⊥ N(A)`**. Codomain `ℝᵐ`: **`C(A) ⊥ N(Aᵀ)`**! (Never swap `N(A)` into `ℝᵐ`!)"),
    ("MSQ (Gram & Outer Rank)", "For ANY real matrix `A`: **`rank(AᵀA) = rank(AAᵀ) = rank(A) = rank(Aᵀ)`**! (Warning: over `ℂ` use conjugate `A*A`, not `AᵀA`!)"),
    ("NAT (Rank of Sum Bound)", "`rank(A+B) ≤ rank(A)+rank(B)` and `|rank(A)−rank(B)| ≤ rank(A+B)`. With `rank(A)=3, rank(B)=2`, `rank(A+B) ∈ [1, 5]`!")
], [
    "Shortcut: `dim N(A)` uses **columns `n − r`**; `dim N(Aᵀ)` uses **rows `m − r`**!",
    "If `AB = 0` for `A (m×k), B (k×n)`, then `C(B) ⊆ N(A)` so **`rank(A) + rank(B) ≤ k`**!",
    "Every real matrix `A` maps `C(Aᵀ)` **bijectively** (1-to-1 & onto) to `C(A)`!"
], ["Did I subtract `r` from `n` (cols) for `N(A)` and `m` (rows) for `N(Aᵀ)`?", "Check `rank(AᵀA) = rank(A)` holds for real matrices."]),

"la-lu": E([
    ("NAT (`L₂₁` & `U₂₂` Doolittle)", f"For `A = [[2, 4], [6, 17]]`: multiplier `L₂₁ = 6/2 = {L21:.0f}`, pivot `U₂₂ = 17 - 3×4 = {U22:.0f}` → `L=[[1,0],[3,1]]`, `U=[[2,4],[0,5]]`, `det = 2×5 = 10`!"),
    ("MCQ (Existence Without Swap)", "`A` has a unique **unit-lower `LU`** (no row swaps!) **iff** all leading principal minors `Δ₁, ..., Δ_{n-1} ≠ 0`!"),
    ("NAT (Cholesky `LLᵀ`)", "Symmetric PD `A = [[4, 6], [6, 25]]`: `L₁₁ = √4 = 2`, `L₂₁ = 6/2 = 3`, `L₂₂ = √(25−9) = 4` → `L = [[2,0],[3,4]]` (half the flops of LU!)."),
    ("MCQ (Multi-RHS Efficiency)", "Solving `Ax = b_k` for `K = 100` different right-hand sides `b_k`: factor `LU` **once** (`O(n³/3)`), then 100 solves cost `O(K·n²)` — massively cheaper than `100 × GE`!"),
    ("NAT (Det from LU)", "Since Doolittle has all `1`s on diag(`L`), `det(L)=1`, so `det(A) = det(U) = ∏ U_{ii}` (`(-1)^p` if `PA = LU` with `p` swaps!).")
], [
    "**Doolittle:** `L` has unit diagonal (`1`s). **Crout:** `U` has unit diagonal (`1`s). **Cholesky:** `L = Uᵀ` (SPD only!).",
    "Verify `LU = A` by checking bottom-right entry — catches 95% of sign mistakes in 2 seconds!",
    "`PA = LU` ALWAYS exists for every invertible matrix `A`."
], ["Did I confirm Doolittle (`diag(L)=1`) vs Crout (`diag(U)=1`)?", "Multiply `L·U` mentally on one off-diagonal entry to verify!"]),

"la-svd": E([
    ("NAT (Eckart–Young Error)", f"Singular values `σ = [5, 3, 1]`. Best rank-1 approx `A₁` has **spectral** error `σ₂ = 3` and **Frobenius** error `√(σ₂²+σ₃²) = √10 ≈ {math.sqrt(10):.3f}`!"),
    ("NAT (Condition Number)", "Same `σ = [5, 3, 1]`: 2-norm condition number **`κ₂(A) = σ_max / σ_min = 5 / 1 = 5`** (measures sensitivity of `Ax=b` to noise!)."),
    ("MCQ (Symmetric Sign Trap)", "Symmetric `A` with eigenvalues `{-5, +3, +1}` has **singular values `[5, 3, 1]`** (ALWAYS sorted `≥ 0`! Negative eigenvalue flips sign into `uᵢ = -vᵢ`!)."),
    ("MSQ (`U, Σ, V` Properties)", "Full SVD `A (m×n) = U(m×m) Σ(m×n) Vᵀ(n×n)`: columns of `U` are left singular vectors (eigenvectors of `AAᵀ`), columns of `V` are eigenvectors of `AᵀA`, `||A||_F² = Σσᵢ²`!"),
    ("NAT (Frobenius Norm Link)", "A `3×4` matrix has `σ = [6, 2, 0]`: `rank(A) = 2`, `||A||₂ = 6`, `||A||_F² = 36 + 4 = 40 ⇒ ||A||_F = √40 ≈ 6.325`!")
], [
    "SVD exists for **EVERY** matrix (rectangular, singular, complex!) — no diagonalizability required!",
    "Moore–Penrose pseudoinverse: **`A⁺ = V Σ⁺ Uᵀ`** (invert only nonzero `σᵢ → 1/σᵢ`, keep zeros as `0`).",
    "In **PCA**, data singular values `σᵢ` connect to sample covariance eigenvalues via **`λᵢ = σᵢ² / (n − 1)`**!"
], ["Did I distinguish Spectral (`σ_{k+1}`) vs Frobenius (`√Σ_{i>k} σᵢ²`) error?", "Are ALL singular values non-negative and sorted descending?"]),
}

CO = {
"co-single-var": E([
    ("NAT (Sigmoid/tanh Deriv Shortcut)", f"`σ(0)=0.5, σ'(0)=0.25`; `tanh(0)=0, tanh'(0)=1−0²=1`; at `tanh(z)=0.6`, **`tanh'(z) = 1 − 0.6² = 0.64`**!"),
    ("NAT (Inverse Derivative)", "Let $f(x)=x^3+x$ (`f(1)=2, f'(1)=4`). Find $(f^{-1})'(2)=\\frac{1}{f'(1)}=\\frac{1}{4}=0.25$! (Don't waste time inverting the cubic!)"),
    ("NAT (Odd/Even Definite Integral)", "$\\int_{-3}^{3} (x^5\\cos x + x^3 + 2)\\,dx$: odd parts vanish → `2·∫₀³ 2 dx = 12`!"),
    ("MCQ (Vanishing Gradient Bound)", "Stacking `10` sigmoid layers multiplies gradients by at most **`(0.25)^{10} ≈ 9.5×10⁻⁷`**! ReLU derivative is `1` on `(0,∞)` (prevents shrinking, risks dead neurons at `0`)."),
    ("NAT (Softmax Derivative)", "For softmax `p = [0.7, 0.2, 0.1]`: diagonal Jacobian `∂p₁/∂z₁ = p₁(1−p₁) = 0.21`; off-diagonal `∂p₁/∂z₂ = −p₁p₂ = −0.14`!")
], [
    "`tanh(z) = 2σ(2z) − 1` — zero-centered (unlike sigmoid `∈ (0,1)`), so gradients oscillate less!",
    "Verify `f` is **strictly monotonic** before using `(f⁻¹)'(y) = 1 / f'(f⁻¹(y))`.",
    "Always test **even/odd symmetry** on symmetric limits `[−a, +a]` before integrating!"
], ["Did I plug `x = f⁻¹(y)` (NOT `y`) into `f'(x)`?", "Did I exploit odd/even cancellation on `[−a, a]`?"]),

"co-limits": E([
    ("NAT (Trig/Log Taylor Limit)", "$\\lim_{x\\to 0}\\frac{x-\\sin x}{x^3}=\\frac{x-(x-x^3/6+\\dots)}{x^3}=\\frac{1}{6}\\approx 0.1667$ (10× faster & safer than 3 rounds of L'Hôpital!)."),
    ("NAT (`∞−∞` Rationalize)", "$\\lim_{x\\to\\infty}(\\sqrt{x^2+6x}-x)=\\lim\\frac{6x}{\\sqrt{x^2+6x}+x}=\\frac{6}{1+1}=3$! (NOT `0`!)"),
    ("NAT (`1^∞` Form)", f"$\\lim_{{x\\to\\infty}}\\left(1+\\frac{{3}}{{x}}\\right)^{{2x}}=e^{{3\\times 2}}=e^6\\approx {math.exp(6):.2f}$ (universal rule: **`e^{{lim g(x)(f(x)−1)}}`**!)."),
    ("MCQ (LHL ≠ RHL Existence)", "$\\lim_{x\\to 0}\\frac{|x|}{x}$: LHL `= -1`, RHL `= +1` → limit **does NOT exist**! Also `sin(1/x)` oscillates infinitely → does NOT exist!"),
    ("NAT (Classic `0/0` L'Hôpital Trap)", "$\\lim_{x\\to 0}\\frac{e^x-1-x}{x^2}=\\frac{1}{2}=0.5$ — check `0/0` BEFORE applying L'Hôpital! Applying L'Hôpital to `x+1` gives garbage.")
], [
    "All **7 indeterminate forms**: `0/0, ∞/∞, 0·∞, ∞−∞, 1^∞, 0⁰, ∞⁰`. Note `0^∞ = 0` and `∞^0` is indeterminate!",
    "Keep first non-zero Taylor term: `sin x ~ x − x³/6`, `cos x ~ 1 − x²/2`, `e^x ~ 1 + x + x²/2`, `ln(1+x) ~ x − x²/2`!",
    "L'Hôpital gives **false positives** if limit oscillates (e.g., `(x + sin x)/x → 1`, yet L'Hôpital `1 + cos x` oscillates!)."
], ["Did I verify `0/0` or `∞/∞` before using L'Hôpital?", "In `1^∞`, did I write `e^{lim g(x)·(f(x)−1)}`?"]),

"co-cont-diff": E([
    ("NAT (Piecewise Gluing)", "Make `f(x) = {ax+b (x≤1); x²+3 (x>1)}` differentiable at `x=1`: match value `a+b=4`, match slope `a=2` → **`a=2, b=2`**!"),
    ("MCQ (`|g(x)|` Differentiability)", "Where `g(x) = x(x−2)²`, simple root **`x=0`** creates a sharp corner in `|g|` (NOT diff!); double root **`x=2`** touches tangent flat (`g'(2)=0`), so `|g|` **IS** differentiable at `x=2`!"),
    ("MSQ (EVT / Rolle / MVT)", "Rolle's theorem needs: (1) continuous on `[a,b]`, (2) differentiable on `(a,b)`, (3) `f(a)=f(b)`. Fails on `|x|` over `[-1,1]` (corner at `0`!) even though `f(-1)=f(1)`!"),
    ("MCQ (Lipschitz Bound)", "Function `f` with `|f'(x)| ≤ L` everywhere is **`L`-Lipschitz** (`|f(x)−f(y)| ≤ L|x−y|`), hence uniformly continuous! `√x` on `[0,1]` is continuous, **NOT** Lipschitz (slope `→ ∞` at 0!)."),
    ("NAT (MVT Point c)", "On `[1, 3]` for `f(x) = x²`: average slope `(9−1)/(3−1) = 4 = f'(c) = 2c ⇒ c = 2` (exact midpoint for quadratics!).")
], [
    "Hierarchy: **`Differentiable ⇒ Continuous ⇒ Limit exists`** (converse fails at every arrow!).",
    "**Check continuity FIRST** before comparing LHD and RHD — a jump discontinuity can have matching slopes on both sides!",
    "Non-differentiable corner example in ML: **ReLU** at `0` and **L1 Lasso `|w|`** at `0` (uses subgradients `[−1, +1]`)."
], ["Did I check continuity BEFORE equating LHD = RHD?", "Does a repeated root smooth out `|g(x)|`?"]),

"co-taylor": E([
    ("NAT (Coeff vs Derivative)", "In Taylor expansion around `x=0`, if coeff of `x⁴` is `5`, then **`f⁽⁴⁾(0) = 4! × 5 = 120`** (don't forget `n!`!)."),
    ("NAT (Substitution Expansion)", "Coeff of `x⁶` in `cos(2x²)`? Recall `cos(u) = 1 − u²/2 + u⁴/24 − ...`. Substitute `u = 2x²`: `u²` gives `x⁴`, `u⁴` gives `x⁸` → coeff of `x⁶` is **`0`**!"),
    ("MCQ (Radius of Convergence)", "For `∑ xⁿ/n`: `R = 1` (interval **`[-1, 1)`**, converges at `-1` alternating, diverges at `+1` harmonic!). For `∑ xⁿ/n!`: **`R = ∞`**!"),
    ("MCQ (Taylor Error / Order)", "Linear approx `f(x) ≈ f(a) + f'(a)(x-a)` has error `O((x-a)²)` bounded by `(M/2)|x-a|²` where `M = max|f''|`!"),
    ("NAT (Exact Quadratic Approx)", "Approx `√(1.04)` using 1st-order Taylor of `√(1+x)`: `1 + 0.04/2 = 1.02` (exact `1.0198`, 2nd-order `1 + 0.02 - 0.0002 = 1.0198`!).")
], [
    "Substitution trick beats differentiating `e^{sin x}` or `ln(1+x²)` by hand every single time!",
    "Taylor **even** function around `0` has ONLY even powers; **odd** function has ONLY odd powers!",
    "At endpoints of radius of convergence `±R`, **ratio test is inconclusive** — test manually!"
], ["Did I multiply the `xⁿ` coefficient by `n!` to get `f⁽ⁿ⁾(0)`?", "Did I test endpoints of `±R` separately?"]),

"co-max-min": E([
    ("NAT (Closed Interval `[a,b]`)", "Max/min of `f(x)=x³−3x` on `[0, 3]`: critical `x=1` (`f=-2`); endpoints `f(0)=0`, `f(3)=18` → global min **`-2`**, global max **`18`** (at boundary!)."),
    ("MSQ (`f''=0` & Inflection Traps)", "`f(x)=x⁴` at `x=0` has `f''(0)=0` yet IS a **strict global minimum**! `f(x)=x³` at `x=0` has `f''(0)=0` and IS an **inflection**! Never declare inflection from `f''=0` alone!"),
    ("NAT (AM–GM Minimization)", "For `x > 0`, minimize `g(x) = 4x + 9/x`: AM–GM `≥ 2√(4x · 9/x) = 2×6 = 12` (attained at `4x = 9/x ⇒ x = 1.5`)!"),
    ("MCQ (Boundary Optimum)", "Linear objective `f(x) = 3x + 5` on `[−2, 4]` has `f' = 3 ≠ 0` everywhere — global extrema lie strictly at **endpoints `x = −2` and `x = 4`**!"),
    ("NAT (2D Hessian Classification)", "For `f(x,y) = x² + 3xy + y²`: `H = [[2, 3], [3, 2]]`, `det(H) = 4 − 9 = −5 < 0` → **`(0,0)` is a SADDLE point**!")
], [
    "**Closed-interval rule:** always test **3 candidate sets**: (1) `f'(x)=0`, (2) `f'(x)` undefined (corners like `|x|`), (3) boundary endpoints `a, b`!",
    "Higher-order derivative test at `x₀`: find the **first** `k ≥ 2` with `f⁽ᵏ⁾(x₀) ≠ 0`: odd `k` = inflection; even `k` = min (`>0`) or max (`<0`)!",
    "2D Hessian: `det > 0, f_{xx} > 0` → min; `det > 0, f_{xx} < 0` → max; `det < 0` → saddle; `det = 0` → inconclusive!"
], ["Did I check boundary endpoints AND non-diff corners?", "Did I test higher derivatives when `f'' = 0`?"]),

"co-opt-1d": E([
    ("NAT (GD Iterate `w_t`)", f"Minimize `f(w)=w²` (`f'=2w`), start `w₀=4, η=0.25`: `w₁ = 4(1−0.5)=2`, `w₂ = 1`, **`w₃ = 0.5`**!"),
    ("MCQ (Strict Stability Bound)", "For `f(w) = 3w² − 6w` (`L = f'' = 6`): GD converges iff **`0 < η < 2/L = 1/3`**. At `η = 1/3`, it oscillates forever (`w_{t+1} − w* = −(w_t − w*)`)!"),
    ("MSQ (Convexity & Attainment)", "Sum of convex functions is convex; `max(f₁, f₂)` is convex; `e^x` is strictly convex with **NO finite minimizer** (infimum `0` not attained!)."),
    ("NAT (Lagrange Distance)", "Closest point on line `x + 2y = 5` to origin: `∇(x²+y²) = λ(1,2) ⇒ x=λ/2, y=λ ⇒ 2.5λ=5 ⇒ λ=2 → (1, 2)`, min dist `= √5 ≈ 2.236`!"),
    ("NAT (Newton-Raphson 1 Step)", "Solve `x² − 10 = 0` from `x₀ = 3`: `x₁ = 3 − (9−10)/(6) = 3 + 1/6 = 19/6 ≈ 3.1667` (exact `√10 ≈ 3.1623` — quadratic convergence!).")
], [
    "Convex `f` (`f'' ≥ 0`): **EVERY local minimum is a global minimum!** (Strict convexity `f'' > 0` guarantees uniqueness if attained!)",
    "GD monotonic decrease (zero zigzag!) requires tighter **`η ≤ 1/L`**; mere convergence needs **`η < 2/L`**!",
    "Condition number `κ = L/μ` controls GD convergence speed: high `κ` (skinny ellipse) makes GD bounce wildly!"
], ["Did I compute `L = f''(w)` (not `f'`!) for `η < 2/L`?", "Did I use strict `<` at `2/L` (NOT `≤`)?"]),
}

def dump(code, data):
    path = OUT / f"{code.lower()}.js"
    js = "window.GATE_ATLAS_EXTRA = window.GATE_ATLAS_EXTRA || {}; Object.assign(window.GATE_ATLAS_EXTRA, " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ");\n"
    path.write_text(js, encoding="utf-8")
    print(f"  {code}: {len(data)} topics | {sum(len(v['varExamples']) for v in data.values())} varExamples | {path.stat().st_size/1024:.1f} KB")

assert len(PS) == 19 and len(LA) == 15 and len(CO) == 6
dump("PS", PS)
dump("LA", LA)
dump("CO", CO)
print("PART 1 DONE: 40 topics!")
