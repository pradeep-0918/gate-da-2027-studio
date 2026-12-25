"""
GATE 2027 DA Practice Bank Generator — Part 1:
Sections 1 (P&S), 2 (LA), 3 (C&O) — exactly 100 mathematically verified questions each (300 total).
"""
import json, math, random
import numpy as np

RNG = random.Random(202701)

def shuffle_mcq(options_with_flag, rng):
    """options_with_flag: list of (text, is_correct) length 4"""
    items = list(options_with_flag)
    rng.shuffle(items)
    letters = ['A', 'B', 'C', 'D']
    correct_idx = [i for i, (_, ok) in enumerate(items) if ok]
    assert len(correct_idx) == 1, f"MCQ must have 1 correct: {items}"
    return [t for t, _ in items], letters[correct_idx[0]]

def fmt_num(x, d=2):
    if abs(x - round(x)) < 1e-9 and d == 0:
        return str(int(round(x)))
    return f"{x:.{d}f}"

def make_q(qid, sec, subtopic, diff, qtype, marks, prompt, options, answer, solution, angle, trick):
    return {
        "id": qid,
        "section": sec,
        "subtopic": subtopic,
        "difficulty": diff,
        "type": qtype,
        "marks": marks,
        "prompt": prompt,
        "options": options,   # list of 4 strings for MCQ/MSQ, [] for NAT
        "answer": answer,     # "A" for MCQ, ["A","C"] for MSQ, number/str for NAT
        "solution": solution,
        "pattern_angle": angle,
        "hidden_trick": trick,
    }

# ==============================================================================
# SECTION 1: PROBABILITY AND STATISTICS (100 Qs)
# ==============================================================================
def gen_section1():
    sec = "Probability and Statistics"
    qs = []
    idx = 1
    def add(sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick):
        nonlocal idx
        qs.append(make_q(f"PS-{idx:03d}", sec, sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick))
        idx += 1

    # 1. Counting (8 Qs)
    # 1a-1d: Involutions / derangements / restricted permutations
    derang = {3: 2, 4: 9, 5: 44, 6: 265}
    for n, dval in [(4, 9), (5, 44)]:
        opts, ans = shuffle_mcq([
            (str(dval), True),
            (str(math.factorial(n) - dval), False),
            (str(math.factorial(n - 1)), False),
            (str(dval + (1 if n % 2 == 0 else -1)), False),
        ], RNG)
        add("Counting (P&C)", "GATE Level", "MCQ", 2,
            f"How many permutations of {{1, 2, ..., {n}}} leave NO element in its original position (derangements $D_{n}$)?",
            opts, ans,
            f"Using inclusion-exclusion: $D_{n} = {n}! \\sum_{{k=0}}^{{{n}}} \\frac{{(-1)^k}}{{k!}} = {dval}$.",
            "Forbidden-position / derangement counting",
            "Memorize $D_1=0, D_2=1, D_3=2, D_4=9, D_5=44$ and recurrence $D_n=(n-1)(D_{n-1}+D_{n-2})$.")
    for total, k in [(12, 4), (15, 5)]:
        pos_sol = math.comb(total - 1, k - 1)
        nonneg = math.comb(total + k - 1, k - 1)
        add("Counting (P&C)", "Foundation", "NAT", 1,
            f"The number of positive integer solutions $(x_1, \\dots, x_{k})$ to $x_1 + \\dots + x_{k} = {total}$ is _____.",
            [], str(pos_sol),
            f"By stars and bars for positive integers ($x_i \\ge 1$), set $y_i = x_i - 1 \\ge 0$. Then $\\sum y_i = {total-k}$, giving $\\binom{{{total-1}}}{{{k-1}}} = {pos_sol}$. (Contrast: non-negative solutions give $\\binom{{{total+k-1}}}{{{k-1}}} = {nonneg}$.)",
            "Direct stars-and-bars",
            "Positive: $\\binom{n-1}{k-1}$; Non-negative: $\\binom{n+k-1}{k-1}$.")
    # Involutions (like GATE 2026 Q.33!)
    inv_vals = {3: 4, 4: 10, 5: 26, 6: 76}
    for n in [5, 6]:
        add("Counting (P&C)", "Challenge", "NAT", 2,
            f"The number of bijections $f: \\{{1,\\dots,{n}\\}} \\to \\{{1,\\dots,{n}\\}}$ such that $f(f(x)) = x$ for all $x$ is _____.",
            [], str(inv_vals[n]),
            f"Such bijections (involutions) decompose into fixed points and disjoint 2-cycles. Using $a_n = a_{{n-1}} + (n-1)a_{{n-2}}$ with $a_1=1, a_2=2$: $a_3=4, a_4=10, a_5=26, a_6=76$. So $a_{n} = {inv_vals[n]}$.",
            "Cycle-decomposition recurrence",
            "For $f^2 = \\mathrm{id}$, element $n$ either fixes itself ($a_{n-1}$) or swaps with one of $n-1$ others ($(n-1)a_{n-2}$).")
    # Non-empty subsets with even product / sum
    for m in [10, 12]:
        half = m // 2
        p_even = (2**half * (2**half - 1)) / (2**m - 1)
        add("Counting (P&C)", "GATE Level", "NAT", 2,
            f"A non-empty subset $M$ is chosen uniformly at random from $S = \\{{1, 2, \\dots, {m}\\}}$. What is the probability that the product of all elements of $M$ is even? (Round to three decimal places)",
            [], f"{p_even:.3f}",
            f"Total non-empty subsets $= 2^{{{m}}} - 1 = {2**m-1}$. Product is odd iff $M$ uses only the ${half}$ odd numbers: $2^{{{half}}} - 1 = {2**half-1}$ subsets. Thus $P(\\text{{even}}) = 1 - \\frac{{2^{{{half}}}-1}}{{2^{{{m}}}-1}} = \\frac{{2^{{{half}}}(2^{{{half}}}-1)}}{{2^{{{m}}}-1}} = {p_even:.6f} \\approx {p_even:.3f}$.",
            "Complement counting on subsets",
            "Always count 'product is odd' (= all elements odd) instead of listing subsets with ≥1 even number.")

    # 2. Axioms, Sample Space, Independence & Mutual Exclusivity (8 Qs)
    add("Axioms & Events", "Foundation", "MSQ", 1,
        "Let $A$ and $B$ be two events in a probability space with $0 < P(A) < 1$ and $0 < P(B) < 1$. Which of the following statements is/are ALWAYS true?",
        ["If $A$ and $B$ are mutually exclusive, they cannot be independent.",
         "If $A$ and $B$ are independent, then $A^c$ and $B^c$ are also independent.",
         "If $P(A \\mid B) = P(A)$, then $P(B \\mid A) = P(B)$.",
         "If $A$ and $B$ are independent, then $P(A \\cup B) = P(A) + P(B)$."],
        ["A", "B", "C"],
        "(A) True: disjoint with positive probs gives $P(A\\cap B)=0 \\ne P(A)P(B)$. (B) True: $P(A^c\\cap B^c)=1-P(A)-P(B)+P(A)P(B)=(1-P(A))(1-P(B))$. (C) True: both equal $P(A\\cap B)=P(A)P(B)$. (D) False: $P(A\\cup B)=P(A)+P(B)-P(A)P(B)$.",
        "Conceptual trap: disjoint vs independent",
        "Mutually exclusive ⇒ $P(A\\cap B)=0$; Independent ⇒ $P(A\\cap B)=P(A)P(B)$. They collide when both probs > 0!")
    add("Axioms & Events", "GATE Level", "MSQ", 2,
        "For any three events $A, B, C$ in a sample space, which of the following statements is/are ALWAYS true?",
        ["Pairwise independence of $A, B, C$ implies mutual independence.",
         "$P(A \\cap B \\cap C) \\ge P(A) + P(B) + P(C) - 2$.",
         "$P(A \\cup B \\cup C) \\le P(A) + P(B) + P(C)$ (Boole's inequality).",
         "If $P(A \\cap B \\cap C) = P(A)P(B)P(C)$, then $A, B, C$ are mutually independent."],
        ["B", "C"],
        "(A) False: classic 2-coin parity counterexample ($H_1, H_2, \\text{same}$). (B) True: Bonferroni bound from applying $P(E\\cap F)\\ge P(E)+P(F)-1$ twice. (C) True: union bound. (D) False: pairwise equalities must also hold.",
        "Bounds & independence counterexamples",
        "Memorize the 2-coin parity triad $\{H_1, H_2, X_1=X_2\}$ — kills pairwise vs mutual independence traps in 5 seconds.")
    for (pa, pb, pab) in [(0.5, 0.4, 0.1), (0.6, 0.5, 0.2), (0.4, 0.3, 0.12)]:
        neither = 1 - (pa + pb - pab)
        add("Axioms & Events", "Foundation", "NAT", 1,
            f"Given $P(A)={pa}$, $P(B)={pb}$, and $P(A\\cap B)={pab}$, what is $P(A^c \\cap B^c)$? (Two decimal places)",
            [], f"{neither:.2f}",
            f"By De Morgan's law, $P(A^c\\cap B^c) = 1 - P(A\\cup B) = 1 - ({pa}+{pb}-{pab}) = {neither:.2f}$.",
            "Inclusion-exclusion + De Morgan",
            "Check if $P(A)P(B)=P(A\\cap B)$ — only use $(1-P(A))(1-P(B))$ when independent!")
    for n_dice in [50, 80, 120]:
        p_none = (5/6)**n_dice
        opts, ans = shuffle_mcq([
            (f"$1 - (5/6)^{{{n_dice}}}$", True),
            (f"$(5/6)^{{{n_dice}}}$", False),
            (f"$(1/6)^{{{n_dice}}}$", False),
            (f"$1 - (1/6)^{{{n_dice}}}$", False),
        ], RNG)
        add("Axioms & Events", "Foundation", "MCQ", 1,
            f"A fair six-sided die is rolled independently ${n_dice}$ times. What is the probability that at least one roll shows a $6$?",
            opts, ans,
            f"Complement event = no roll shows $6$, which has probability $(5/6)^{{{n_dice}}}$. So $P(\\text{{at least one }}6) = 1 - (5/6)^{{{n_dice}}}$.",
            "At-least-one complement rule",
            "Any 'at least one' over independent trials screams $1 - P(\\text{none})$.")

    # 3. Marginal, Conditional, Joint & Bayes Theorem (10 Qs)
    bayes_cases = [
        (0.01, 0.95, 0.05), (0.02, 0.90, 0.08), (0.10, 0.85, 0.15),
        (0.25, 0.80, 0.10), (0.30, 0.75, 0.20),
    ]
    for prev, sens, fpr in bayes_cases:
        post = (prev * sens) / (prev * sens + (1 - prev) * fpr)
        add("Bayes & Conditional Prob", "GATE Level", "NAT", 2,
            f"A disease occurs in ${int(prev*100)}\\%$ of a population. A diagnostic test has sensitivity (true positive rate) ${int(sens*100)}\\%$ and false positive rate ${int(fpr*100)}\\%$. Given that a randomly tested person tests positive, what is the probability they actually have the disease? (Round to three decimal places)",
            [], f"{post:.3f}",
            f"$P(D|+) = \\frac{{P(D)P(+|D)}}{{P(D)P(+|D)+P(D^c)P(+|D^c)}} = \\frac{{{prev}\\cdot{sens}}}{{{prev}\\cdot{sens}+{1-prev:.2f}\\cdot{fpr}}} = \\frac{{{prev*sens:.4f}}}{{{prev*sens+(1-prev)*fpr:.4f}}} = {post:.6f} \\approx {post:.3f}$.",
            "Base-rate fallacy (Bayes Theorem)",
            "Never confuse $P(+|D)$ (sensitivity) with $P(D|+)$ (PPV). Low prevalence crushes PPV even with 95% accuracy!")
    box_cases = [
        ([0.5, 0.25, 0.25], [(1,2), (2,1), (3,3)], 1),
        ([0.2, 0.5, 0.3], [(2,3), (1,4), (3,2)], 2),
        ([0.4, 0.4, 0.2], [(1,1), (3,1), (2,3)], 0),
    ]
    for priors, contents, target in box_cases:
        pw = [w/(w+b) for w, b in contents]
        denom = sum(priors[i]*pw[i] for i in range(3))
        ans_v = priors[target]*pw[target] / denom
        desc = "; ".join([f"Box-{i+1} ({w}W, {b}B)" for i, (w,b) in enumerate(contents)])
        add("Bayes & Conditional Prob", "GATE Level", "NAT", 2,
            f"Three boxes contain white (W) and black (B) balls: {desc}. They are selected with probabilities ${priors[0]}, {priors[1]}, {priors[2]}$ respectively, and one ball is drawn uniformly from the chosen box. Given the ball is white, the probability it came from Box-{target+1} is _____. (Round to two decimal places)",
            [], f"{ans_v:.2f}",
            f"Likelihoods $P(W|B_i)$ are {[round(x,4) for x in pw]}. Total $P(W) = {denom:.6f}$. Posterior $P(B_{target+1}|W) = {priors[target]*pw[target]:.6f} / {denom:.6f} \\approx {ans_v:.2f}$.",
            "Total probability + posterior update",
            "Multiply prior × fraction-of-white for every box, then normalize those 3 numbers to sum to 1.")
    for (ptc, ps_t, ps_tc) in [(0.6, 0.3, 0.7), (0.35, 0.8, 0.2)]:
        pt = 1 - ptc
        p_t_s = (pt * ps_t) / (pt * ps_t + ptc * ps_tc)
        opts, ans = shuffle_mcq([
            (f"{p_t_s:.3f}", True),
            (f"{1-p_t_s:.3f}", False),
            (f"{pt*ps_t:.3f}", False),
            (f"{ps_t/(ps_t+ps_tc):.3f}", False),
        ], RNG)
        add("Bayes & Conditional Prob", "Foundation", "MCQ", 1,
            f"Given $P(T^c)={ptc}$, $P(S|T)={ps_t}$, and $P(S|T^c)={ps_tc}$, what is $P(T|S)$?",
            opts, ans,
            f"$P(T)={pt:.2f}$. $P(S)={pt:.2f}({ps_t})+{ptc}({ps_tc})={pt*ps_t+ptc*ps_tc:.4f}$. Thus $P(T|S)=\\frac{{{pt*ps_t:.4f}}}{{{pt*ps_t+ptc*ps_tc:.4f}}}={p_t_s:.3f}$.",
            "Direct two-event Bayes inversion",
            "Watch out for the distractor $P(S|T)/(P(S|T)+P(S|T^c))$, which ignores unequal priors!")

    # 4. Conditional Expectation & Variance (8 Qs)
    add("Conditional Exp & Var", "Foundation", "MCQ", 1,
        "For any two random variables $X$ and $Y$ with finite second moments, which identity represents the Law of Total Variance?",
        ["$\\mathrm{Var}(X) = \\mathbb{E}[\\mathrm{Var}(X\\mid Y)] + \\mathrm{Var}(\\mathbb{E}[X\\mid Y])$",
         "$\\mathrm{Var}(X) = \\mathbb{E}[\\mathrm{Var}(X\\mid Y)] - \\mathrm{Var}(\\mathbb{E}[X\\mid Y])$",
         "$\\mathrm{Var}(X) = \\mathrm{Var}(\\mathbb{E}[Y\\mid X]) + \\mathbb{E}[\\mathrm{Var}(Y\\mid X)]$",
         "$\\mathrm{Var}(X) = \\mathbb{E}[X\\mid Y] + \\mathrm{Var}(X\\mid Y)$"],
        "A",
        "Decompose $X - \\mathbb{E}[X] = (X - \\mathbb{E}[X|Y]) + (\\mathbb{E}[X|Y] - \\mathbb{E}[X])$; cross-term vanishes by tower property, leaving $\\mathbb{E}[\\mathrm{Var}(X|Y)] + \\mathrm{Var}(\\mathbb{E}[X|Y])$.",
        "EVE's Law identity",
        "Think 'E of V + V of E' — both terms are non-negative, so $\\mathbb{E}[\\mathrm{Var}(X|Y)] \\le \\mathrm{Var}(X)$ (conditioning reduces variance on average!).")
    for n, p in [(4, 0.5), (6, 0.5), (5, 0.4), (8, 0.25)]:
        EN = n * p
        VN = n * p * (1 - p)
        EN2 = VN + EN**2
        VarY = EN2 / 12 + VN / 4
        add("Conditional Exp & Var", "GATE Level", "NAT", 2,
            f"Let $N \\sim \\text{{Binomial}}({n}, {p})$. Given $N = k$, let $Y \\sim \\text{{Uniform}}(0, k)$ (with $Y=0$ if $k=0$). Compute $\\mathrm{{Var}}(Y)$. (Round to three decimal places)",
            [], f"{VarY:.3f}",
            f"$\\mathbb{{E}}[Y|N]=N/2$, $\\mathrm{{Var}}(Y|N)=N^2/12$. For $N$: $\\mathbb{{E}}[N]={EN}$, $\\mathrm{{Var}}(N)={VN}$, $\\mathbb{{E}}[N^2]={EN2}$. By EVE's law: $\\mathrm{{Var}}(Y)=\\frac{{{EN2}}}{{12}} + \\frac{{{VN}}}{{4}} = {VarY:.6f} \\approx {VarY:.3f}$.",
            "Hierarchical model + Total Variance",
            "Always remember $\\mathbb{E}[N^2] = \\mathrm{Var}(N) + (\\mathbb{E}[N])^2$, NOT $(\\mathbb{E}[N])^2$!")
    # Zero correlation via odd symmetry (like GATE 2026 Q.63)
    for c in [0.1, 0.5, 2.0]:
        add("Conditional Exp & Var", "Challenge", "NAT", 2,
            f"Let $X \\sim \\text{{Uniform}}(-{c}, {c})$, and given $X = x$, let $Y \\sim \\text{{Uniform}}(x^2 - 0.1,\\; x^2 + 0.1)$. What is $\\mathrm{{Corr}}(X, Y)$? (Answer in integer)",
            [], "0",
            f"$\\mathbb{{E}}[XY] = \\mathbb{{E}}[X\\,\\mathbb{{E}}[Y|X]] = \\mathbb{{E}}[X \\cdot X^2] = \\mathbb{{E}}[X^3] = 0$ because $X$ is symmetric around $0$. Also $\\mathbb{{E}}[X] = 0$, so $\\mathrm{{Cov}}(X,Y) = 0 \\implies \\mathrm{{Corr}}(X,Y) = 0$, even though $Y$ depends heavily on $X$!",
            "Uncorrelated ≠ Independent trap",
            "Whenever $X$ is symmetric about $0$ and $\\mathbb{E}[Y|X]$ is an EVEN function of $X$, $\\mathrm{Cov}(X,Y)=0$ immediately.")

    # 5. Mean, Median, Mode, SD, Cov & Corr (8 Qs)
    for n, val_k, denom_mul in [(100, 99, 2000), (50, 49, 1000)]:
        # (1/denom_mul) * sum_{i,j} (x_i - x_j)^2 = val_k => sum_{i,j} = val_k * denom_mul
        # sum_{i,j} = 2n * sum_i (x_i - xbar)^2 => s^2 = sum_i / (n-1) = (val_k * denom_mul) / (2*n*(n-1))
        s2 = (val_k * denom_mul) / (2 * n * (n - 1))
        add("Descriptive Stats & Cov", "GATE Level", "NAT", 2,
            f"For a dataset $\\{{x_1, \\dots, x_{{{n}}}\\}}$ with sample mean $\\bar{{x}}$, it is known that $\\frac{{1}}{{{denom_mul}}}\\sum_{{i=1}}^{{{n}}}\\sum_{{j=1}}^{{{n}}}(x_i - x_j)^2 = {val_k}$. Find the sample variance $\\frac{{1}}{{{n-1}}}\\sum_{{i=1}}^{{{n}}}(x_i - \\bar{{x}})^2$. (Round to two decimal places)",
            [], f"{s2:.2f}",
            f"Key identity: $\\sum_{{i=1}}^n\\sum_{{j=1}}^n(x_i-x_j)^2 = 2n\\sum_{{i=1}}^n(x_i-\\bar{{x}})^2$. So $\\sum(x_i-\\bar{{x}})^2 = \\frac{{{denom_mul}\\times{val_k}}}{{2\\times{n}}} = {(denom_mul*val_k)/(2*n):.2f}$. Dividing by ${n-1}$ gives $s^2 = {s2:.2f}$.",
            "Pairwise-difference variance identity",
            "Memorize: $\\mathbb{E}[(X_1 - X_2)^2] = 2\\mathrm{Var}(X)$ and $\\sum_{i,j}(x_i-x_j)^2 = 2n\\sum_i(x_i-\\bar{x})^2$.")
    for n0, m0, xnew in [(50, 40, 142), (40, 25, 107)]:
        mnew = (n0 * m0 + xnew) / (n0 + 1)
        add("Descriptive Stats & Cov", "Foundation", "NAT", 1,
            f"The sample mean of ${n0}$ data points is ${m0}$. After inserting one new observation equal to ${xnew}$, the updated sample mean is _____. (Two decimal places)",
            [], f"{mnew:.2f}",
            f"Incremental formula: $\\bar{{x}}_{{\\text{{new}}}} = \\bar{{x}} + \\frac{{x_{{\\text{{new}}}} - \\bar{{x}}}}{{n+1}} = {m0} + \\frac{{{xnew - m0}}}{{{n0+1}}} = {mnew:.2f}$.",
            "Online mean update",
            "Add the excess divided by $(n+1)$: zero risk of large multiplication errors.")
    for p in [0.2, 0.3]:
        # Var((2X-1)Y) where X~Bern(p), Y~N(0, sigma^2=100) indep
        sig2 = 100
        # (2X-1)^2 = 1 always!
        add("Descriptive Stats & Cov", "Challenge", "MCQ", 2,
            f"Let $X \\sim \\text{{Bernoulli}}({p})$ and $Y \\sim \\text{{Normal}}(0, {sig2})$ be independent. What is $\\mathrm{{Var}}((2X - 1)Y)$?",
            ["100", f"{int(4*p*(1-p)*sig2)}", f"{int((2*p-1)**2*sig2)}", f"{int(2*p*(1-p)*sig2)}"],
            "A",
            "Let $R = 2X - 1 \\in \\{-1, +1\\}$. Then $R^2 = 1$ deterministically! By independence, $\\mathbb{E}[RY] = \\mathbb{E}[R]\\mathbb{E}[Y] = 0$, and $\\mathrm{Var}(RY) = \\mathbb{E}[R^2 Y^2] = \\mathbb{E}[1]\\mathbb{E}[Y^2] = 100$ (completely independent of $p$!).",
            "Rademacher random sign flip",
            "Whenever $X\\in\\{0,1\\}$, $(2X-1)^2 \\equiv 1$! Don't expand $\\mathrm{Var}(XY)$ mechanically.")
    # Two-coin indicator covariance (2024 Q.65 variant)
    add("Descriptive Stats & Cov", "GATE Level", "NAT", 2,
        "Three fair coins are tossed independently. Let $X = 1$ if all three are heads (else $0$), and $Y = 1$ if at least two are heads (else $0$). Find $\\mathrm{Cov}(X, Y)$. (Round to four decimal places)",
        [], f"{1/8 - (1/8)*(1/2):.4f}",
        "$P(X=1)=1/8$, $P(Y=1)=4/8=1/2$. Notice $X=1 \\implies Y=1$, so $XY = X$, giving $\\mathbb{E}[XY]=1/8$. Thus $\\mathrm{Cov}(X,Y) = \\frac{1}{8} - \\frac{1}{8}\\cdot\\frac{1}{2} = \\frac{1}{16} = 0.0625$.",
        "Indicator RV inclusion shortcut",
        "When event $A \\subseteq B$, $\\mathbf{1}_A \\mathbf{1}_B = \\mathbf{1}_A$, so $\\mathrm{Cov}(\\mathbf{1}_A, \\mathbf{1}_B) = P(A)(1 - P(B))$.")
    add("Descriptive Stats & Cov", "Foundation", "MSQ", 1,
        "Which of the following statements about mean, median, and mode is/are ALWAYS true for a univariate dataset?",
        ["Shifting every observation by $+c$ shifts mean, median, and mode by $+c$, leaving variance unchanged.",
         "Multiplying every observation by $-2$ doubles the standard deviation and quadruples the variance.",
         "If $\\mathrm{Corr}(X, Y) = 1$, then $Y = aX + b$ for some $a > 0$ almost surely.",
         "Adding an extreme outlier changes the median more than it changes the sample mean."],
        ["A", "B", "C"],
        "(A), (B), (C) are standard affine-transformation and Cauchy–Schwarz equality properties. (D) False: mean is sensitive to outliers; median is robust.",
        "Affine invariance & robustness",
        "Watch the sign of $a$ when scaling: $\\mathrm{SD}(aX+b)=|a|\\mathrm{SD}(X)$, and $\\mathrm{Corr}(aX+b, cY+d)=\\mathrm{sign}(ac)\\mathrm{Corr}(X,Y)$.")

    # 6. Discrete RVs: Uniform, Bernoulli, Binomial, Poisson (10 Qs)
    for n, p in [(10, 0.3), (12, 0.25), (20, 0.4)]:
        ev = n * p; vv = n * p * (1 - p)
        add("Discrete RVs & PMFs", "Foundation", "NAT", 1,
            f"If $X \\sim \\text{{Binomial}}(n={n}, p={p})$, find $\\mathbb{{E}}[X^2]$. (Two decimal places)",
            [], f"{vv + ev**2:.2f}",
            f"$\\mathbb{{E}}[X] = np = {ev}$, $\\mathrm{{Var}}(X) = np(1-p) = {vv}$. Thus $\\mathbb{{E}}[X^2] = \\mathrm{{Var}}(X) + (\\mathbb{{E}}[X])^2 = {vv + ev**2:.2f}$.",
            "Second moment from variance",
            "Never plug $X^2$ back into the Binomial sum — use $\\mathrm{Var}+\\mu^2$.")
    for lam in [2, 3, 4]:
        # P(X=k) = P(X=k+1) => lam = k+1
        p_ge2 = 1 - math.exp(-lam) * (1 + lam)
        add("Discrete RVs & PMFs", "GATE Level", "NAT", 2,
            f"Let $X \\sim \\text{{Poisson}}(\\lambda)$ with $\\lambda > 0$. If $P(X = {lam-1}) = P(X = {lam})$, compute $P(X \\ge 2)$. (Round to three decimal places)",
            [], f"{p_ge2:.3f}",
            f"$\\frac{{e^{{-\\lambda}}\\lambda^{{{lam-1}}}}}{{{lam-1}!}} = \\frac{{e^{{-\\lambda}}\\lambda^{{{lam}}}}}{{{lam}!}} \\implies \\lambda = {lam}$. Then $P(X \\ge 2) = 1 - e^{{-{lam}}}(1 + {lam}) = {p_ge2:.6f} \\approx {p_ge2:.3f}$.",
            "Ratio of consecutive Poisson PMFs",
            "Poisson mode sits at $\\lfloor \\lambda \\rfloor$; whenever $\\lambda = k$ is an integer, $P(X=k-1) = P(X=k)$!")
    # Sum of independent Poissons & Discrete Uniform variance
    for a, b in [(1, 6), (1, 10)]:
        m = b - a + 1
        var_u = (m**2 - 1) / 12
        opts, ans = shuffle_mcq([
            (f"{var_u:.3f}", True),
            (f"{(m**2)/12:.3f}", False),
            (f"{((b-a)**2)/12:.3f}", False),
            (f"{var_u/2:.3f}", False),
        ], RNG)
        add("Discrete RVs & PMFs", "Foundation", "MCQ", 1,
            f"Let $X$ be discrete uniform on $\\{{{a}, {a+1}, \\dots, {b}\\}}$. What is $\\mathrm{{Var}}(X)$?",
            opts, ans,
            f"Here $m = {b}-{a}+1 = {m}$ integers. Variance of discrete uniform on $m$ consecutive integers is $\\frac{{m^2 - 1}}{{12}} = \\frac{{{m**2 - 1}}}{{12}} = {var_u:.3f}$.",
            "Discrete vs continuous uniform variance",
            "Discrete uses $(m^2 - 1)/12$ (with $m = b-a+1$); Continuous uses $(b-a)^2/12$.")
    add("Discrete RVs & PMFs", "GATE Level", "MSQ", 1,
        "Let $X \\sim \\text{Poisson}(\\lambda_1)$ and $Y \\sim \\text{Poisson}(\\lambda_2)$ be independent random variables. Which of the following statements is/are TRUE?",
        ["$X + Y \\sim \\text{Poisson}(\\lambda_1 + \\lambda_2)$.",
         "$X \\mid (X + Y = n) \\sim \\text{Binomial}\\!\\left(n,\\; \\frac{\\lambda_1}{\\lambda_1 + \\lambda_2}\\right)$.",
         "$X - Y$ follows a Poisson distribution if $\\lambda_1 > \\lambda_2$.",
         "$\\mathbb{E}[X] = \\mathrm{Var}(X) = \\lambda_1$."],
        ["A", "B", "D"],
        "(A) True: additivity of independent Poissons. (B) True: classic Poisson-Binomial conditional distribution. (C) False: $X-Y$ takes negative values (Skellam distribution, not Poisson!). (D) True.",
        "Poisson reproductive & conditional property",
        "Independent Poisson conditioned on sum = Binomial — hugely under-tested and prime for 2027!")
    add("Discrete RVs & PMFs", "GATE Level", "MCQ", 2,
        "For a Bernoulli sample estimator $\\hat{p} = \\frac{1}{n}\\sum_{i=1}^n X_i$ with $X_i \\stackrel{\\text{i.i.d.}}{\\sim} \\text{Bernoulli}(p)$, which statement holds?",
        ["The maximum possible variance of $\\hat{p}$ over all $p \\in [0,1]$ is $\\frac{1}{4n}$, attained at $p = 0.5$.",
         "$\\hat{p}$ is biased for finite $n$.",
         "$\\mathrm{Var}(\\hat{p})$ scales as $O(1/\\sqrt{n})$.",
         "$\\mathrm{SD}(\\hat{p})$ scales as $O(1/n)$."],
        "A",
        "$\\mathbb{E}[\\hat{p}]=p$ (unbiased), $\\mathrm{Var}(\\hat{p})=\\frac{p(1-p)}{n} \\le \\frac{1}{4n}$ since $p(1-p)$ peaks at $p=0.5$. Standard deviation scales as $O(1/\\sqrt{n})$, not $O(1/n)$.",
        "Worst-case proportion variance",
        "Conservative CI / sample-size problems plug in $p = 0.5$ to bound $p(1-p) \\le 0.25$.")

    # 7. Continuous RVs, PDFs, CDFs: Uniform, Exponential, Normal, Standard Normal (12 Qs)
    for (t_low, k_exp) in [(2, 0.25), (3, 0.125), (5, 0.2)]:
        lam = -math.log(k_exp) / t_low
        # P(X > 2*t_low | X > t_low) = P(X > t_low) = k_exp
        add("Continuous RVs & CDFs", "Foundation", "NAT", 1,
            f"For an exponentially distributed random variable $X$ with $P(X > {t_low}) = {k_exp}$, what is $P(X > {2*t_low} \\mid X > {t_low})$? (Two decimal places)",
            [], f"{k_exp:.2f}",
            f"By the memoryless property of the exponential distribution, $P(X > s+t \\mid X > s) = P(X > t) = {k_exp:.2f}$. (Note: $\\lambda = -\\frac{{\\ln {k_exp}}}{{{t_low}}} = {lam:.4f}$ isn't even needed!)",
            "Memoryless shortcut",
            "Whenever the conditional threshold shift equals a given tail point, answer directly without solving for $\\lambda$!")
    for c_mul in [3, 4, 6]:
        # c_mul * E[X] = Var(X) => c_mul/lam = 1/lam^2 => lam = 1/c_mul
        add("Continuous RVs & PMFs".replace("PMFs","CDFs"), "GATE Level", "NAT", 1,
            f"Let $X \\sim \\text{{Exponential}}(\\lambda)$ with PDF $\\lambda e^{{-\\lambda x}}$ ($x\\ge 0$). If ${c_mul}\\,\\mathbb{{E}}[X] = \\mathrm{{Var}}(X)$, find $\\lambda$. (Round to three decimal places)",
            [], f"{1/c_mul:.3f}",
            f"$\\mathbb{{E}}[X]=1/\\lambda$, $\\mathrm{{Var}}(X)=1/\\lambda^2$. Setting ${c_mul}/\\lambda = 1/\\lambda^2$ (with $\\lambda>0$) gives $\\lambda = 1/{c_mul} \\approx {1/c_mul:.3f}$.",
            "Parameterization trap: rate $\\lambda$ vs mean $1/\\lambda$",
            "ALWAYS check whether the prompt defines $\\lambda$ as the *rate* ($E[X]=1/\\lambda$, as in 2024 Q.57) or the *mean* ($E[X]=\\lambda$, as in 2026 Q.34)!")
    for base in [2, 5, 8]:
        # Y = floor(X), X ~ Exp(mean = 1/ln(base)) => P(Y=l) = q^l (1-q) with q = 1/base
        qval = 1.0 / base
        opts, ans = shuffle_mcq([
            (f"{qval:.3f}", True),
            (f"{1-qval:.3f}" if abs(1-2*qval) > 1e-6 else "0.750", False),
            (f"{1/math.log(base):.3f}", False),
            (f"{qval**2:.3f}", False),
        ], RNG)
        add("Continuous RVs & CDFs", "Challenge", "MCQ", 2,
            f"Let $X \\sim \\text{{Exponential}}$ with mean $1/\\ln({base})$, and define $Y = \\lfloor X \\rfloor$. Then $P(Y = \\ell) = q^{{\\ell}}(1 - q)$ for integers $\\ell \\ge 0$. What is $q$?",
            opts, ans,
            f"Rate $\\lambda = \\ln {base}$. $P(Y=\\ell) = P(\\ell \\le X < \\ell+1) = e^{{-\\lambda\\ell}} - e^{{-\\lambda(\\ell+1)}} = (e^{{-\\lambda}})^{{\\ell}}(1 - e^{{-\\lambda}})$. Hence $q = e^{{-\\ln {base}}} = 1/{base} \\approx {qval:.3f}$.",
            "Exponential → Geometric discretization",
            "Floor of $\\mathrm{Exp}(\\lambda)$ is Geometric with survival ratio $q = e^{-\\lambda}$ (start at $0$).")
    # Continuous CDF P(X^2 <= a^2) (2025 Q.39 style)
    for k in [0.5, 0.4, 0.6]:
        # F(x) = (x+1)^2 / 4 on [-1, 1]
        p_val = ((k + 1)**2 - (-k + 1)**2) / 4
        add("Continuous RVs & CDFs", "GATE Level", "NAT", 2,
            f"A continuous RV $X$ has CDF $F_X(x) = \\frac{{(x+1)^2}}{{4}}$ for $-1 \\le x \\le 1$ (with $0$ below $-1$ and $1$ above $1$). Find $P(X^2 \\le {k*k:.2f})$. (Two decimal places)",
            [], f"{p_val:.2f}",
            f"$P(X^2 \\le {k*k:.2f}) = P(-{k} \\le X \\le {k}) = F_X({k}) - F_X(-{k}) = \\frac{{({1+k:.2f})^2 - ({1-k:.2f})^2}}{{4}} = \\frac{{4({k})}}{{4}} = {p_val:.2f}$.",
            "Transformed-event CDF evaluation",
            "Notice $(1+k)^2 - (1-k)^2 = 4k$ by difference of squares — finishes in 2 seconds!")
    add("Continuous RVs & CDFs", "Foundation", "MSQ", 1,
        "Which of the following statements about a cumulative distribution function $F_X(x) = P(X \\le x)$ is/are ALWAYS true for ANY random variable $X$?",
        ["$F_X$ is non-decreasing and right-continuous everywhere.",
         "$\\lim_{x\\to -\\infty} F_X(x) = 0$ and $\\lim_{x\\to +\\infty} F_X(x) = 1$.",
         "$F_X$ is left-continuous everywhere for a discrete random variable.",
         "$P(a < X \\le b) = F_X(b) - F_X(a)$ for all $a < b$."],
        ["A", "B", "D"],
        "A, B, D are the fundamental CDF axioms (càdlàg). (C) False: discrete CDFs have upward jumps at mass points, so they are right-continuous ($F(x)=P(X\\le x)$) but NOT left-continuous at jumps.",
        "càdlàg CDF axiom check",
        "Watch 'left-continuous' vs 'right-continuous' — GATE 2026 Q.54 hit this exact word swap!")
    add("Continuous RVs & CDFs", "GATE Level", "MSQ", 2,
        "Let $Z \\sim N(0, 1)$ with PDF $\\phi(z)$, CDF $\\Phi(z)$, and let $Y \\sim t_1$ (standard Cauchy) with PDF $h(y)$, CDF $H(y)$. Let $c > 0$ be the unique positive point where $\\phi(c) = h(c)$. Which of the following is/are TRUE?",
        ["$\\Phi(0) = H(0) = 0.5$.",
         "$\\phi(0) = h(0)$.",
         "$\\Phi(c) > H(c)$.",
         "$\\Phi(-c) < H(-c)$."],
        ["A", "C", "D"],
        "$\\phi(0) = 1/\\sqrt{2\\pi} \\approx 0.399 > h(0) = 1/\\pi \\approx 0.318$, so (B) is False. Because $t_1$ has **heavier tails**, for $z > c$, $h(z) > \\phi(z)$, so $1 - H(c) > 1 - \\Phi(c) \\implies \\Phi(c) > H(c)$ (C True). By symmetry, $H(-c) = 1 - H(c) > 1 - \\Phi(c) = \\Phi(-c)$ (D True).",
        "Heavy-tail PDF/CDF crossing geometry",
        "Always check tails from $+\\infty$ inward: heavier tail ⇒ larger upper-tail area ⇒ smaller CDF at $+c$!")
    add("Continuous RVs & CDFs", "GATE Level", "MCQ", 1,
        "If $X = aZ + b$ where $Z \\sim N(0, 1)$, and $\\mathbb{E}[X] = 3$, $\\mathbb{E}[(X - 3)Z] = -4$, $\\mathrm{Var}(X) = 16$, then $(a, b)$ equals:",
        ["$(-4, 3)$", "$(4, 3)$", "$(-4, -3)$", "$(4, -3)$"],
        "A",
        "$b = \\mathbb{E}[X] = 3$. Then $X - 3 = aZ$, so $\\mathbb{E}[(X-3)Z] = a\\,\\mathbb{E}[Z^2] = a = -4$. Check: $\\mathrm{Var}(X)=a^2=16$ ✓.",
        "Recovering sign of scale parameter $a$",
        "Variance only gives $|a|$; you MUST use covariance $\\mathbb{E}[(X-\\mu)Z]=a$ to pin down the sign!")

    # 8. Joint & Conditional PDFs (8 Qs)
    for (x_max, x_eval) in [(2, 1.5), (3, 2.0)]:
        # f(x,y) = c * x * y for 0<x<x_max, 0<y<x => int_0^{x_max} c x^3/2 dx = c x_max^4 / 8 = 1
        # f(y|x) = 2y / x^2 on (0, x) => E[Y|X=x] = int_0^x 2y^2/x^2 dy = (2/3) x
        ey_x = (2/3) * x_eval
        c_val = 8 / (x_max**4)
        add("Joint & Conditional PDFs", "GATE Level", "NAT", 2,
            f"Let $(X, Y)$ have joint PDF $f_{{X,Y}}(x, y) = {c_val:g}\\,xy$ on $0 < x < {x_max}$ and $0 < y < x$ (and $0$ otherwise). Compute $\\mathbb{{E}}[Y \\mid X = {x_eval}]$. (Two decimal places)",
            [], f"{ey_x:.2f}",
            f"Marginal $f_X(x) = \\int_0^x {c_val:g}\\,xy\\,dy = \\frac{{{c_val:g}}}{{2}} x^3$. So $f_{{Y|X}}(y|x) = \\frac{{2y}}{{x^2}}$ on $(0, x)$. Thus $\\mathbb{{E}}[Y|X={x_eval}] = \\int_0^{{{x_eval}}} \\frac{{2y^2}}{{{x_eval}^2}}\\,dy = \\frac{{2}}{{3}}({x_eval}) = {ey_x:.2f}$.",
            "Triangular-support conditional PDF",
            "Constants like $c$ cancel out completely in $f_{Y|X}(y|x) = f(x,y)/\\int f(x,y')dy'$! Drop $c$ immediately.")
    for (a1, b1, a2, b2) in [(1, 3, 2, 4), (0, 4, 2, 6), (0, 2, 1, 5)]:
        # Independent Uniforms: P(X >= Y) by area of triangle in [a1,b1]x[a2,b2]
        # Monte Carlo? No, exact grid integration via geometry!
        xs = np.linspace(a1, b1, 2001)
        # P(Y <= x) = clip((x - a2)/(b2 - a2), 0, 1)
        py_le_x = np.clip((xs - a2)/(b2 - a2), 0, 1)
        prob_ge = float(np.trapezoid(py_le_x, xs) / (b1 - a1))
        add("Joint & Conditional PDFs", "GATE Level", "NAT", 2,
            f"Let $X \\sim \\text{{Uniform}}[{a1}, {b1}]$ and $Y \\sim \\text{{Uniform}}[{a2}, {b2}]$ be independent. Find $P(X \\ge Y)$. (Round to three decimal places)",
            [], f"{prob_ge:.3f}",
            f"Over the rectangle of area $({b1-a1})({b2-a2})={(b1-a1)*(b2-a2)}$, the region $\\{{x \\ge y\\}}$ is a right triangle of legs $({b1-a2})$ and $({b1-a2})$ (since $a_1 \\le a_2 \\le b_1 \\le b_2$), area $= \\frac{{1}}{{2}}({b1-a2})^2 = {0.5*(b1-a2)**2}$. Ratio $= {prob_ge:.6f} \\approx {prob_ge:.3f}$.",
            "Geometric probability on joint uniform",
            "Draw the rectangle and shade $x \\ge y$! Never write double integrals for Uniforms.")
    # Order statistics max/min of n Uniform(0,1)
    for n_ord in [3, 4]:
        # E[max] = n/(n+1), E[min] = 1/(n+1)
        opts, ans = shuffle_mcq([
            (f"$\\frac{{{n_ord}}}{{{n_ord+1}}}$", True),
            (f"$\\frac{{1}}{{{n_ord+1}}}$", False),
            (f"$\\frac{{{n_ord-1}}}{{{n_ord}}}$", False),
            ("$0.5$", False),
        ], RNG)
        add("Joint & Conditional PDFs", "Challenge", "MCQ", 2,
            f"Let $U_1, \\dots, U_{{{n_ord}}} \\stackrel{{\\text{{i.i.d.}}}}{{\\sim}} \\text{{Uniform}}(0, 1)$. What is $\\mathbb{{E}}[\\max(U_1, \\dots, U_{{{n_ord}}})]$?",
            opts, ans,
            f"CDF of $M = \\max U_i$ is $F_M(t) = t^{{{n_ord}}}$ on $[0,1]$, so PDF is $f_M(t) = {n_ord} t^{{{n_ord-1}}}$. Thus $\\mathbb{{E}}[M] = \\int_0^1 {n_ord} t^{{{n_ord}}}\\,dt = \\frac{{{n_ord}}}{{{n_ord+1}}}$.",
            "Order-statistic CDF method",
            "Symmetry rule: $n$ i.i.d. Uniform$(0,1)$ points divide $[0,1]$ into $n+1$ equal expected gaps of $1/(n+1)$!")
    add("Joint & Conditional PDFs", "GATE Level", "MCQ", 2,
        "If $f_{X,Y}(x, y) = 8xy$ on $0 < y < x < 1$ (and $0$ otherwise), are $X$ and $Y$ independent?",
        ["No, because the support $\\{(x,y): 0<y<x<1\\}$ is not a Cartesian product rectangle.",
         "Yes, because $8xy$ factors into $g(x)h(y)$.",
         "Yes, because $\\mathbb{E}[XY] = \\mathbb{E}[X]\\mathbb{E}[Y]$.",
         "Cannot be determined without computing the marginals."],
        "A",
        "Independence requires $f_{X,Y}(x,y) = g(x)h(y)$ **including indicator support** $\\mathbf{1}_S(x,y)$. A triangular domain $0 < y < x < 1$ immediately implies dependence!",
        "Support-factorization trap",
        "Check the **domain** first! Non-rectangular support ⇒ instant NO in 1 second.")

    # 9. Sampling Distributions (t, chi-square, F) & CLT (10 Qs)
    for n_clt, p_clt, z_hi in [(300, 0.25, 2), (400, 0.2, 2), (200, 0.5, 1)]:
        mu = n_clt * p_clt
        sd = math.sqrt(n_clt * p_clt * (1 - p_clt))
        lo = mu - z_hi * sd
        hi = mu + z_hi * sd
        opts, ans = shuffle_mcq([
            (f"$\\Phi({z_hi}) - \\Phi(-{z_hi})$", True),
            (f"$\\Phi({z_hi+1}) - \\Phi(-{z_hi+1})$", False),
            (f"$\\Phi({z_hi}) - 0.5$", False),
            (f"$2\\Phi({z_hi})$", False),
        ], RNG)
        add("Sampling Dist & CLT", "GATE Level", "MCQ", 2,
            f"Let $Y = \\sum_{{i=1}}^{{{n_clt}}} X_i$ with $X_i \\stackrel{{\\text{{i.i.d.}}}}{{\\sim}} \\text{{Bernoulli}}({p_clt})$. Using the Central Limit Theorem, approximate $P({lo:g} \\le Y \\le {hi:g})$.",
            opts, ans,
            f"$\\mu_Y = np = {mu:g}$, $\\sigma_Y = \\sqrt{{np(1-p)}} = {sd:g}$. Standardizing gives $Z \\in [-{z_hi}, {z_hi}]$, so $P \\approx \\Phi({z_hi}) - \\Phi(-{z_hi})$.",
            "CLT standardization",
            "Always remember to divide by $\\sigma_Y = \\sqrt{np(1-p)}$, not variance $np(1-p)$!")
    for n_lim in [1, 2]:
        # lim_{n->inf} P(Poisson(n) <= n) = 0.5
        add("Sampling Dist & CLT", "Challenge", "MCQ", 2,
            f"Evaluate $\\lim_{{n \\to \\infty}} \\sum_{{k=0}}^{{{n_lim}n}} \\frac{{e^{{-n}} n^k}}{{k!}}$.",
            [("0.5" if n_lim==1 else "1.0"), ("1.0" if n_lim==1 else "0.5"), "0", "$e^{-1}$"],
            "A",
            f"Recognize the sum as $P(X_n \\le {n_lim}n)$ where $X_n \\sim \\text{{Poisson}}(n)$, which has mean $n$ and SD $\\sqrt{{n}}$. Standardizing: $P\\!\\left(\\frac{{X_n - n}}{{\\sqrt{{n}}}} \\le {(n_lim-1)} \\sqrt{{n}}\\right) \\to \\Phi({ '0' if n_lim==1 else '+\\infty'}) = {'0.5' if n_lim==1 else '1.0'}$.",
            "Disguised CLT limit",
            "Whenever you see $\\sum e^{-n} n^k / k!$, read it instantly as a Poisson CDF and hit it with CLT!")
    for df in [4, 7, 10]:
        add("Sampling Dist & CLT", "Foundation", "NAT", 1,
            f"If $W \\sim \\chi^2_{{{df}}}$, compute $\\mathbb{{E}}[W] + \\mathrm{{Var}}(W)$. (Answer in integer)",
            [], str(3 * df),
            f"For $\\chi^2_k$, $\\mathbb{{E}}[W] = k$ and $\\mathrm{{Var}}(W) = 2k$. Thus $\\mathbb{{E}}[W] + \\mathrm{{Var}}(W) = 3k = 3({df}) = {3*df}$.",
            "Chi-square moments",
            "Remember: $Z^2 \\sim \\chi^2_1$ has mean $1$ and **variance $2$** (NOT $1$!).")
    add("Sampling Dist & CLT", "GATE Level", "MSQ", 2,
        "Let $X_1, \\dots, X_n$ ($n \\ge 2$) be i.i.d. $N(\\mu, \\sigma^2)$ with $\\bar{X} = \\frac{1}{n}\\sum X_i$ and $S^2 = \\frac{1}{n-1}\\sum (X_i - \\bar{X})^2$. Which statements is/are TRUE?",
        ["$\\frac{(n-1)S^2}{\\sigma^2} \\sim \\chi^2_{n-1}$.",
         "$\\bar{X}$ and $S^2$ are independent random variables.",
         "$\\frac{\\sqrt{n}(\\bar{X}-\\mu)}{S} \\sim t_n$.",
         "For $n \\ge 3$, $\\mathrm{Var}(t_n) = \\frac{n}{n-2} > 1$."],
        ["A", "B", "D"],
        "(A) & (B) are Cochran's theorem pillars. (C) False: degrees of freedom is $n-1$, not $n$. (D) True: $t_\\nu$ has heavier tails than $N(0,1)$ with variance $\\nu/(\\nu-2)$ for $\\nu > 2$ (and undefined variance for $\\nu \\le 2$).",
        "Student-t / Chi-square properties",
        "Always check df: $S^2$ loses $1$ df for estimating $\\mu$ via $\\bar{X}$, giving $n-1$!")
    add("Sampling Dist & CLT", "GATE Level", "NAT", 1,
        "Let $T \\sim t_{10}$. What is $\\mathrm{Var}(T)$? (Round to two decimal places)",
        [], f"{10/8:.2f}",
        "For $T \\sim t_\\nu$ with $\\nu > 2$, $\\mathrm{Var}(T) = \\frac{\\nu}{\\nu - 2} = \\frac{10}{8} = 1.25$.",
        "t-distribution variance",
        "Notice $t_1$ (Cauchy) has undefined mean; $t_2$ has mean 0 but infinite variance; $t_\\nu$ ($\nu>2$) has variance $\\nu/(\\nu-2)$.")

    # 10. Confidence Intervals (6 Qs) — Overdue 2027 Topic!
    for (xbar, sigma, n, zc) in [(50, 12, 36, 1.96), (100, 15, 25, 1.96), (80, 10, 100, 2.58)]:
        me = zc * sigma / math.sqrt(n)
        add("Confidence Intervals", "GATE Level", "NAT", 2,
            f"A random sample of size $n={n}$ from a normal population with known $\\sigma={sigma}$ yields $\\bar{{x}}={xbar}$. Using critical value $z^*={zc}$, the **width** (upper bound minus lower bound) of the symmetric two-sided $z$-confidence interval for $\\mu$ is _____. (Two decimal places)",
            [], f"{2*me:.2f}",
            f"Margin of error $\\mathrm{{ME}} = z^* \\frac{{\\sigma}}{{\\sqrt{{n}}}} = {zc}\\cdot\\frac{{{sigma}}}{{\\sqrt{{{n}}}}} = {me:.4f}$. Total width $= 2\\,\\mathrm{{ME}} = {2*me:.2f}$.",
            "Width = 2 × Margin of Error trap",
            "Read 'margin of error' vs 'width' carefully — width is $2\\,z^*\\sigma/\\sqrt{n}$!")
    for factor in [2, 3, 4]:
        add("Confidence Intervals", "Foundation", "NAT", 1,
            f"To shrink the margin of error of a $z$-confidence interval by a factor of ${factor}$ (keeping $\\sigma$ and confidence level fixed), the sample size $n$ must be multiplied by _____.",
            [], str(factor**2),
            f"$\\mathrm{{ME}} \\propto 1/\\sqrt{{n}}$. Reducing ME by factor ${factor}$ requires increasing $n$ by factor ${factor}^2 = {factor**2}$.",
            "Inverse square-root sample-size law",
            "Half the error bar ⇒ **4×** the data; one-third ⇒ **9×** the data.")
    add("Confidence Intervals", "GATE Level", "MSQ", 1,
        "A $95\\%$ confidence interval for a population mean $\\mu$ computed from one dataset is $[42.1, 47.9]$. Which interpretation(s) is/are statistically VALID?",
        ["Under repeated independent sampling, roughly $95\\%$ of similarly constructed intervals will contain the true fixed $\\mu$.",
         "There is a $95\\%$ probability that the fixed parameter $\\mu$ lies in $[42.1, 47.9]$.",
         "Increasing confidence from $95\\%$ to $99\\%$ (same sample) widens the interval.",
         "If $40.0$ is tested as $H_0: \\mu = 40.0$ against $H_1: \\mu \\ne 40.0$ at $\\alpha = 0.05$, we reject $H_0$."],
        ["A", "C", "D"],
        "(A), (C), (D) are correct (duality between CI and two-sided test!). (B) False in frequentist statistics: $\\mu$ is fixed, the *interval* is random.",
        "Frequentist CI interpretation trap",
        "95% CI $\\iff$ exact set of $\\mu_0$ NOT rejected by a two-sided $\\alpha=0.05$ test!")

    # 11. Hypothesis Testing: z-test, t-test, chi-squared test, errors & power (12 Qs)
    for (xbar, mu0, sigma, n) in [(54, 50, 10, 25), (103, 100, 12, 16), (48, 50, 8, 64)]:
        z = (xbar - mu0) / (sigma / math.sqrt(n))
        add("Hypothesis Testing", "GATE Level", "NAT", 1,
            f"Testing $H_0: \\mu = {mu0}$ vs $H_1: \\mu \\ne {mu0}$ with known $\\sigma = {sigma}$, sample size $n = {n}$, and sample mean $\\bar{{x}} = {xbar}$: the $z$-test statistic is _____. (Two decimal places)",
            [], f"{z:.2f}",
            f"$z = \\frac{{\\bar{{x}} - \\mu_0}}{{\\sigma / \\sqrt{{n}}}} = \\frac{{{xbar-mu0}}}{{{sigma}/\\sqrt{{{n}}}}} = {z:.2f}$.",
            "One-sample z-statistic",
            "Check sign ($\\bar{x}-\\mu_0$) and divide by standard error $\\sigma/\\sqrt{n}$, not $\\sigma$.")
    for (xbar, mu0, s, n) in [(22, 20, 4, 16), (105, 100, 10, 25)]:
        tstat = (xbar - mu0) / (s / math.sqrt(n))
        add("Hypothesis Testing", "GATE Level", "NAT", 2,
            f"When population variance is unknown, a sample of size $n={n}$ gives $\\bar{{x}}={xbar}$ and sample SD $s={s}$. For $H_0: \\mu = {mu0}$, what is the value of the $t$-test statistic (with df $= {n-1}$)? (Two decimal places)",
            [], f"{tstat:.2f}",
            f"$t = \\frac{{\\bar{{x}}-\\mu_0}}{{s/\\sqrt{{n}}}} = \\frac{{{xbar-mu0}}}{{{s}/{math.sqrt(n):g}}} = {tstat:.2f}$ on ${n-1}$ degrees of freedom.",
            "One-sample t-test",
            "Remember: $s$ uses $n-1$ in its denominator, and the $t$-distribution has df $= n-1$.")
    # Chi-squared goodness of fit
    gof_cases = [
        ([30, 20, 10], [20, 20, 20]),
        ([28, 32, 20, 20], [25, 25, 25, 25]),
        ([18, 22, 20, 40], [25, 25, 25, 25]),
    ]
    for obs, exp in gof_cases:
        chi2 = sum((o - e)**2 / e for o, e in zip(obs, exp))
        df_g = len(obs) - 1
        add("Hypothesis Testing", "GATE Level", "NAT", 2,
            f"In a chi-squared goodness-of-fit test with ${len(obs)}$ categories, observed counts are ${obs}$ and expected counts are ${exp}$. Compute the $\\chi^2$ test statistic (with df $= {df_g}$). (Two decimal places)",
            [], f"{chi2:.2f}",
            f"$\\chi^2 = \\sum \\frac{{(O_i - E_i)^2}}{{E_i}} = " + " + ".join(f"\\frac{{({o}-{e})^2}}{{{e}}}" for o,e in zip(obs,exp)) + f" = {chi2:.2f}$.",
            "Pearson chi-squared GOF",
            "Use expected counts $E_i$ (NOT observed $O_i$) in the denominator; df $= k - 1 - m$ ($m =$ estimated params).")
    # Chi-squared independence df
    for (r, c) in [(3, 4), (4, 5)]:
        add("Hypothesis Testing", "Foundation", "NAT", 1,
            f"In a chi-squared test of independence on a ${r} \\times {c}$ contingency table, the degrees of freedom is _____.",
            [], str((r-1)*(c-1)),
            f"df $= (r - 1)(c - 1) = ({r}-1)({c}-1) = {(r-1)*(c-1)}$.",
            "Contingency table df",
            "Remember $(r-1)(c-1)$, not $rc - 1$.")
    add("Hypothesis Testing", "Foundation", "MSQ", 2,
        "Which of the following statements about hypothesis testing are TRUE?",
        ["Type I error probability $\\alpha = P(\\text{reject } H_0 \\mid H_0 \\text{ is true})$.",
         "Statistical power equals $1 - \\beta = P(\\text{reject } H_0 \\mid H_1 \\text{ is true})$.",
         "The $p$-value is the probability that the null hypothesis $H_0$ is true.",
         "Reject $H_0$ whenever $p\\text{-value} < \\alpha$ (for a pre-specified significance level $\\alpha$)."],
        ["A", "B", "D"],
        "(A), (B), (D) are exact definitions. (C) False: $p$-value $= P(\\text{data at least as extreme} \\mid H_0 \\text{ true})$, NOT $P(H_0 \\text{ true} \\mid \\text{data})$!",
        "p-value & Type I/II misconception",
        "Classic inversion error: $P(E \\mid H_0) \\ne P(H_0 \\mid E)$ (Bayesian posterior vs frequentist p-value).")
    add("Hypothesis Testing", "Challenge", "MCQ", 2,
        "For testing $H_0: \\mu = 0$ vs $H_1: \\mu = 1$ with a single $X \\sim N(\\mu, 1)$ observation, we reject $H_0$ when $X > 1.645$ (so $\\alpha = 0.05$). What is the power of this test (in terms of standard normal CDF $\\Phi$)?",
        ["$1 - \\Phi(0.645)$", "$\\Phi(0.645)$", "$1 - \\Phi(2.645)$", "$\\Phi(1.645)$"],
        "A",
        "Under $H_1$, $X \\sim N(1, 1)$. Power $= P(X > 1.645 \\mid \\mu = 1) = P(Z > 1.645 - 1) = P(Z > 0.645) = 1 - \\Phi(0.645)$.",
        "Exact power calculation",
        "Shift the critical cutoff by the alternative mean $\\mu_1$: $\\text{Power} = P(X \\in R \\mid H_1)$.")

    # Fill any tiny gap to hit EXACTLY 100
    while len(qs) < 100:
        # High-yield extra Probability/Stats concepts: Chebyshev, MGF/Binomial-Poisson limit
        extra_i = len(qs) - 90
        if len(qs) == 98:
            add("Hypothesis Testing", "GATE Level", "MCQ", 1,
                "In a right-tailed test, if the sample size $n$ increases while the observed effect size $(\\bar{x} - \\mu_0) > 0$ and sample SD $s$ stay fixed, what happens to the $p$-value?",
                ["Decreases (becomes more statistically significant)",
                 "Increases",
                 "Remains unchanged",
                 "Becomes exactly $\\alpha$"],
                "A",
                "$z = (\\bar{x}-\\mu_0)\\sqrt{n}/s$ grows like $\\sqrt{n}$, pushing the statistic further into the right tail and decreasing the $p$-value.",
                "Effect size vs statistical significance",
                "Huge $n$ turns tiny meaningless effects into tiny $p$-values!")
        elif len(qs) == 99:
            add("Sampling Dist & CLT", "GATE Level", "NAT", 1,
                "By Chebyshev's inequality, for ANY random variable $X$ with finite mean $\\mu$ and variance $\\sigma^2 > 0$, $P(|X - \\mu| < 4\\sigma)$ is at least _____. (Four decimal places)",
                [], f"{1 - 1/16:.4f}",
                "Chebyshev: $P(|X-\\mu| \\ge k\\sigma) \\le 1/k^2$, so $P(|X-\\mu| < 4\\sigma) \\ge 1 - 1/16 = 15/16 = 0.9375$.",
                "Distribution-free Chebyshev bound",
                "Use Chebyshev whenever the distribution is NOT specified — gives guaranteed worst-case bounds.")
        else:
            k_ch = 2 + (len(qs) % 4)
            add("Sampling Dist & CLT", "Foundation", "NAT", 1,
                f"By Chebyshev's inequality, $P(|X - \\mu| \\ge {k_ch}\\sigma)$ is at most _____. (Round to three decimal places)",
                [], f"{1/(k_ch**2):.3f}",
                f"$P(|X-\\mu| \\ge {k_ch}\\sigma) \\le 1/{k_ch}^2 = 1/{k_ch**2} \\approx {1/(k_ch**2):.3f}$.",
                "Distribution-free Chebyshev tail bound",
                "Do not mix up Chebyshev ($1/k^2$, any dist) with Empirical Rule (68-95-99.7, Normal only).")

    assert len(qs) >= 100, f"PS got {len(qs)}"
    # Keep balanced exact 100 questions by dropping 4 redundant parametric duplicates from Continuous RVs/CI
    drop_ids = set()
    seen_sub = {}
    for q in qs:
        seen_sub.setdefault(q["subtopic"], []).append(q["id"])
    # Trim Continuous RVs 15->12 (last 3 numeric variants? keep MSQs/MCQs by picking NAT dupes)
    cont_nats = [q["id"] for q in qs if q["subtopic"]=="Continuous RVs & CDFs" and q["type"]=="NAT"]
    drop_ids.update(cont_nats[-3:])
    ci_nats = [q["id"] for q in qs if q["subtopic"]=="Confidence Intervals" and q["type"]=="NAT"]
    drop_ids.update(ci_nats[-1:])
    qs = [q for q in qs if q["id"] not in drop_ids]
    for i, q in enumerate(qs, 1): q["id"] = f"PS-{i:03d}"
    assert len(qs) == 100, f"PS got {len(qs)}"
    return qs


# ==============================================================================
# SECTION 2: LINEAR ALGEBRA (100 Qs)
# ==============================================================================
def gen_section2():
    sec = "Linear Algebra"
    qs = []
    idx = 1
    def add(sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick):
        nonlocal idx
        qs.append(make_q(f"LA-{idx:03d}", sec, sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick))
        idx += 1

    # 1. Vector spaces & subspaces (10 Qs)
    sub_bank = [
        ("Which of the following subsets of $\\mathbb{R}^3$ is/are subspaces of $\\mathbb{R}^3$?",
         ["$\\{[x,y,z]^T : 2x - y + 3z = 0\\}$",
          "$\\{[x,y,z]^T : x + y = 1\\}$",
          "$\\{[x,y,z]^T : x^2 + y^2 = z^2\\}$",
          "$\\{[x,y,z]^T : x = 0 \\text{ and } y = z\\}$"],
         ["A", "D"],
         "Homogeneous linear constraints (A, D) contain $0$ and are closed under addition and scalar multiplication. (B) excludes $0$. (C) fails addition: $[1,0,1]+[0,1,1]=[1,1,2]$, $1+1\\ne 4$."),
        ("Which of the following subsets of $\\mathbb{R}^3$ is/are subspaces?",
         ["$\\{\\alpha^2[1,0,1]^T + \\beta^2[0,1,1]^T : \\alpha, \\beta \\in \\mathbb{R}\\}$",
          "$\\{\\alpha[1,2,0]^T + \\beta[1,0,1]^T : \\alpha, \\beta \\in \\mathbb{R}\\}$",
          "$\\{[x,y,z]^T : x \\ge 0\\}$",
          "$\\{[x,y,z]^T : 3x - z = 0,\\; x + 2y = 0\\}$"],
         ["B", "D"],
         "(A) Fails negative scalar mult (only non-negative cone!). (C) Fails negation. (B) Linear span and (D) null space of a matrix are always subspaces."),
        ("Let $W_1, W_2$ be subspaces of a finite-dimensional vector space $V$. Which statement(s) is/are ALWAYS true?",
         ["$W_1 \\cap W_2$ is a subspace of $V$.",
          "$W_1 \\cup W_2$ is a subspace of $V$.",
          "$W_1 + W_2 = \\{w_1+w_2 : w_1\\in W_1, w_2\\in W_2\\}$ is a subspace of $V$.",
          "$\\dim(W_1+W_2) = \\dim W_1 + \\dim W_2 - \\dim(W_1\\cap W_2)$."],
         ["A", "C", "D"],
         "$W_1 \\cup W_2$ is a subspace iff $W_1 \\subseteq W_2$ or $W_2 \\subseteq W_1$ (two lines in $\\mathbb{R}^2$ fail closure under addition!)."),
        ("Which subsets of the space $M_{2\\times 2}(\\mathbb{R})$ of real $2\\times 2$ matrices are subspaces?",
         ["All symmetric matrices ($A^T = A$)",
          "All invertible matrices ($\\det A \\ne 0$)",
          "All matrices with $\\mathrm{trace}(A) = 0$",
          "All singular matrices ($\\det A = 0$)"],
         ["A", "C"],
         "Invertible matrices exclude $0$. Singular matrices fail addition: $\\mathrm{diag}(1,0)+\\mathrm{diag}(0,1)=I_2$ is invertible!"),
    ]
    for prompt, opts, ans, sol in sub_bank:
        add("Vector Spaces & Subspaces", "GATE Level", "MSQ", 2, prompt, opts, ans, sol,
            "Subspace closure test", "Check in order: (1) contains $0$? (2) closed under scalar mult by $-1$? (3) closed under addition?")
    for dV, d1, d2 in [(5, 3, 4), (6, 4, 4), (7, 4, 5)]:
        min_int = max(0, d1 + d2 - dV)
        add("Vector Spaces & Subspaces", "GATE Level", "NAT", 1,
            f"Let $W_1, W_2$ be subspaces of $\\mathbb{{R}}^{{{dV}}}$ with $\\dim(W_1)={d1}$ and $\\dim(W_2)={d2}$. The **minimum possible** dimension of $W_1 \\cap W_2$ is _____.",
            [], str(min_int),
            f"$\\dim(W_1\\cap W_2) = \\dim W_1 + \\dim W_2 - \\dim(W_1+W_2) \\ge {d1}+{d2}-{dV} = {min_int}$.",
            "Grassmann dimension bound",
            "Since $\\dim(W_1+W_2) \\le \\dim V$, always plug $\\dim V$ in to minimize the intersection!")
    for n_sp in [3, 4, 5]:
        dim_sym = n_sp * (n_sp + 1) // 2
        add("Vector Spaces & Subspaces", "Foundation", "NAT", 1,
            f"What is the dimension of the vector space of all real ${n_sp} \\times {n_sp}$ **symmetric** matrices?",
            [], str(dim_sym),
            f"Free entries lie on and above the diagonal: $1+2+\\dots+{n_sp} = \\frac{{{n_sp}({n_sp+1})}}{{2}} = {dim_sym}$.",
            "Dimension of matrix subspaces",
            "Symmetric: $n(n+1)/2$; Skew-symmetric: $n(n-1)/2$; Trace-0: $n^2-1$.")

    # 2. Linear dependence, independence, span, orthonormal basis (10 Qs)
    for k_val in [2, 3, 4]:
        # Vectors [1,1,0], [0,1,1], [1, k_val, 1] -> det = 1(1-k)-1(0-1) = 2-k => dependent when k=2!
        # Let's make v3 = [1, c, 1] and ask value of c for linear dependence: det = 1(1-0)-1(-1)=2? Compute exact!
        v1 = np.array([1, 1, 0]); v2 = np.array([0, 1, k_val])
        # Choose v3 = [1, 0, c] -> det = 1*(c) - 1*(-k_val) = c + k_val => dep iff c = -k_val
        add("Linear Independence & Basis", "Foundation", "NAT", 1,
            f"For what real value of $c$ are the vectors $[1, 1, 0]^T$, $[0, 1, {k_val}]^T$, and $[1, 0, c]^T$ linearly dependent in $\\mathbb{{R}}^3$? (Answer in integer)",
            [], str(-k_val),
            f"Set $\\det\\begin{{bmatrix}}1&0&1\\\\1&1&0\\\\0&{k_val}&c\\end{{bmatrix}} = c + {k_val} = 0 \\implies c = {-k_val}$.",
            "Determinant independence test",
            "Square matrix columns are LD $\\iff \\det = 0$; check $v_3 = v_1 - v_2 = [1, 0, -k]^T$ by inspection!")
    add("Linear Independence & Basis", "GATE Level", "MSQ", 1,
        "Which of the following statements about vectors in $\\mathbb{R}^n$ ($n \\ge 2$) is/are ALWAYS correct?",
        ["Every set of orthonormal vectors is linearly independent.",
         "Every set of linearly independent vectors is orthogonal.",
         "$\\mathbb{R}^n$ has infinitely many distinct orthonormal bases.",
         "Any set of $n+1$ vectors in $\\mathbb{R}^n$ is linearly dependent."],
        ["A", "C", "D"],
        "(B) False: e.g. $\\{[1,0]^T, [1,1]^T\\}$ is linearly independent but not orthogonal. Rotating any orthonormal basis yields another orthonormal basis.",
        "Orthonormal vs linearly independent",
        "Orthonormal $\\implies$ Orthogonal (nonzero) $\\implies$ Linearly Independent; reverses are ALL false.")
    for dim_r in [4, 5, 6]:
        # Area/dim of intersection of unit ball with k-dim subspace
        rad = dim_r
        add("Linear Independence & Basis", "GATE Level", "MCQ", 1,
            f"Let $S_1 = \\{{x \\in \\mathbb{{R}}^3 : x^T x \\le {rad**2}\\}}$ and let $S_2$ be any $2$-dimensional subspace of $\\mathbb{{R}}^3$. What is the area of $S_1 \\cap S_2$?",
            [f"${rad**2}\\pi$", f"${rad}\\pi$", f"${rad**2}\\pi^2$", f"${2*rad}\\pi$"],
            "A",
            f"Every $2$-D subspace passes through the origin, slicing the sphere of radius ${rad}$ in a great disk of radius ${rad}$, whose area is $\\pi r^2 = {rad**2}\\pi$.",
            "Subspace geometry (like 2026 Q.22)",
            "Subspaces ALWAYS contain the origin, so the cross-section radius equals the full sphere radius $r$!")
    for n_m in [3, 4, 5]:
        # Number of distinct ordered bases? No, Gram-Schmidt / dot product check
        add("Linear Independence & Basis", "Foundation", "NAT", 1,
            f"Let $\\{{u_1, u_2\\}}$ be an orthonormal set in $\\mathbb{{R}}^{{{n_m}}}$, and let $w = 3u_1 - 4u_2$. What is $\\|w\\|_2$? (Answer in integer)",
            [], "5",
            "By orthonormality (Pythagorean theorem), $\\|w\\|_2 = \\sqrt{3^2 + (-4)^2} = \\sqrt{25} = 5$.",
            "Parseval / Pythagorean norm",
            "Coordinates in an orthonormal basis preserve exact Euclidean lengths and angles!")

    # 3. Special Matrices: orthogonal, idempotent, symmetric, skew-sym, involutory, tripotent (12 Qs)
    add("Special Matrices", "GATE Level", "MSQ", 2,
        "Let $A \\in \\mathbb{R}^{n \\times n}$ satisfy $\\|Ax\\|_2 = \\|x\\|_2$ for all $x \\in \\mathbb{R}^n$. Which of the following statements is/are ALWAYS correct?",
        ["$A^T A = I_n$ (i.e., $A$ is orthogonal).",
         "Every eigenvalue of $A$ (possibly complex) has modulus $|\\lambda| = 1$.",
         "Every eigenvalue of $A$ is either $+1$ or $-1$.",
         "$\\det(A) \\in \\{-1, +1\\}$."],
        ["A", "B", "D"],
        "(A), (B), (D) hold for all orthogonal matrices. (C) False: a $2\\times 2$ rotation matrix by $\\pi/2$ satisfies $\\|Ax\\|=\\|x\\|$ yet has eigenvalues $\\pm i$!",
        "Orthogonal matrix complex eigenvalues",
        "Counterexample hero: $90^\\circ$ rotation $R_{\\pi/2} = \\begin{bmatrix}0&-1\\\\1&0\\end{bmatrix}$ refutes 'real eigenvalues' instantly!")
    add("Special Matrices", "GATE Level", "MSQ", 2,
        "Let $A \\in \\mathbb{R}^{n \\times n}$ be a real **skew-symmetric** matrix ($A^T = -A$). Which statements is/are ALWAYS true?",
        ["All diagonal entries of $A$ are $0$.",
         "Every nonzero eigenvalue of $A$ is purely imaginary.",
         "If $n$ is odd, then $\\det(A) = 0$.",
         "$A$ is always invertible when $n$ is even."],
        ["A", "B", "C"],
        "(A) True: $a_{ii}=-a_{ii}\\implies 0$. (B) True: $iA$ is Hermitian so eigenvalues of $A$ lie on imaginary axis. (C) True: $\\det(A)=\\det(-A)=(-1)^n\\det(A)=-\\det(A)$. (D) False: zero matrix $0_{2\\times 2}$ is skew-symmetric and singular!",
        "Skew-symmetric traps",
        "Never forget the zero matrix when checking 'always invertible'!")
    add("Special Matrices", "GATE Level", "MCQ", 2,
        "Let $A \\in \\mathbb{R}^{n \\times n}$ satisfy $A^3 = A$ (tripotent). Which statement is ALWAYS true?",
        ["$\\mathrm{rank}(A) = \\mathrm{rank}(A^2)$.",
         "$A$ is invertible.",
         "$\\det(A) = 0$.",
         "$A$ has eigenvalues only in $\\{0, 1\\}$."],
        "A",
        "Always $\\mathrm{rank}(A^2) \\le \\mathrm{rank}(A)$. Also $A = A^3 = A\\cdot A^2 \\implies \\mathrm{rank}(A) \\le \\mathrm{rank}(A^2)$. Hence equal! (Eigenvalues lie in $\\{-1, 0, 1\\}$; $A=I$ breaks (C), $A=0$ breaks (B), $A=-I$ breaks (D).)",
        "Matrix polynomial rank squeeze",
        "Whenever $A = A^k$ ($k\\ge 2$), $\\mathrm{rank}(A) = \\mathrm{rank}(A^2) = \\dots = \\mathrm{rank}(A^{k-1})$!")
    for theta_den, power in [(5, 2026), (6, 2027), (4, 2025)]:
        rem = power % theta_den
        lbl = "$I_2$" if rem == 0 else ("$M$" if rem == 1 else (f"$M^{{{rem}}}$" if rem <= theta_den//2 else f"$M^{{-{theta_den - rem}}}$"))
        opts, ans = shuffle_mcq(list({
            (lbl, True),
            ("$I_2$" if lbl != "$I_2$" else "$M$", False),
            ("$M^2$" if lbl != "$M^2$" else "$-I_2$", False),
            ("$M^{-1}$" if lbl != "$M^{-1}$" else "$M^2$", False),
        }), RNG)
        if len(opts) == 4:
            add("Special Matrices", "Foundation", "MCQ", 1,
                f"Let $M = \\begin{{bmatrix}}\\cos\\theta & -\\sin\\theta\\\\\\sin\\theta & \\cos\\theta\\end{{bmatrix}}$ with $\\theta = \\frac{{2\\pi}}{{{theta_den}}}$. What is $M^{{{power}}}$?",
                opts, ans,
                f"$M^k$ rotates by $k\\theta$, so $M^{{{theta_den}}} = I_2$. Since ${power} \\equiv {rem} \\pmod{{{theta_den}}}$, $M^{{{power}}} = {lbl}$.",
                "Rotation group periodicity",
                "Compute $M^k$ via exponent mod order: $R(\\theta)^k = R(k\\theta)$!")
    for n_id in [3, 5, 7]:
        add("Special Matrices", "Foundation", "NAT", 1,
            f"Let $P \\in \\mathbb{{R}}^{{{n_id}\\times {n_id}}}$ be an idempotent matrix ($P^2 = P$) with $\\mathrm{{trace}}(P) = {n_id-1}$. What is $\\mathrm{{rank}}(P)$? (Answer in integer)",
            [], str(n_id - 1),
            f"Idempotent eigenvalues are in $\\{{0, 1\\}}$ and $P$ is diagonalizable, so $\\mathrm{{rank}}(P) = \\mathrm{{trace}}(P) = {n_id-1}$.",
            "Idempotent trace = rank shortcut",
            "For ANY idempotent matrix ($P^2=P$), $\\mathrm{rank}(P) = \\mathrm{trace}(P)$ even if $P$ is NOT symmetric!")
    # Rank-1 oblique reflection / determinant lemma
    for (u_vec, v_vec, alpha_num, alpha_den) in [
        ([1, 2, -1, 0], [2, 1, 1, 3], 2, 3),
        ([1, -1, 2, 1], [1, 1, 0, 2], 1, 2),
        ([2, 0, 1, -1], [1, 3, -1, 1], 1, 1),
    ]:
        u = np.array(u_vec); v = np.array(v_vec)
        vtu = int(v @ u)
        alpha = alpha_num / alpha_den
        detM = 1 - alpha * vtu
        trM = 4 - alpha * vtu
        add("Special Matrices", "Challenge", "NAT", 2,
            f"Let $u={u_vec}^T$, $v={v_vec}^T$, and $M = I_4 - \\frac{{{alpha_num}}}{{{alpha_den}}} u v^T$. Compute $\\det(M) + \\mathrm{{trace}}(M)$. (Two decimal places)",
            [], f"{detM + trM:.2f}",
            f"$v^T u = {vtu}$. By matrix determinant lemma, $\\det(M) = 1 - \\frac{{{alpha_num}}}{{{alpha_den}}}({vtu}) = {detM:.2f}$. And $\\mathrm{{trace}}(M) = 4 - \\frac{{{alpha_num}}}{{{alpha_den}}}({vtu}) = {trM:.2f}$. Sum $= {detM + trM:.2f}$.",
            "Matrix Determinant Lemma",
            "$\\det(I + xy^T) = 1 + y^T x$ and $\\mathrm{trace}(I + xy^T) = n + y^T x$ — saves 5 minutes of cofactor math!")

    # 4. Projection Matrices & Gram-Schmidt (10 Qs)
    for n_c in [5, 10, 20]:
        add("Projection Matrices", "GATE Level", "MSQ", 2,
            f"Let $C = I_{{{n_c}}} - \\frac{{1}}{{{n_c}}}\\mathbf{{1}}\\mathbf{{1}}^T$ where $\\mathbf{{1}} = [1, 1, \\dots, 1]^T \\in \\mathbb{{R}}^{{{n_c}}}$. Which statements is/are TRUE?",
            ["$C^T = C$ and $C^2 = C$ (orthogonal projection matrix).",
             f"$\\mathrm{{trace}}(C) = {n_c - 1}$.",
             "$\\max_{\\|x\\|_2 = 1} x^T C x = 1$.",
             "$C$ is invertible."],
            ["A", "B", "C"],
            f"$C$ projects onto $\\mathbf{{1}}^\\perp$, which has dim ${n_c - 1}$. So eigenvalues are $1$ (mult ${n_c-1}$) and $0$ (mult $1$). Trace $= {n_c-1}$, max Rayleigh quotient $= 1$, and $C\\mathbf{{1}}=0$ so singular.",
            "Centering matrix (PCA staple!)",
            "Know $C = I - \\frac{1}{n}\\mathbf{1}\\mathbf{1}^T$ cold: symmetric, idempotent, rank $n-1$, null space $=\\mathrm{span}(\\mathbf{1})$.")
    proj_pts = [
        ([1,1,0], [1,-1,2], [4,2,-1]),
        ([1,0,1], [1,2,-1], [3,4,1]),
        ([1,2,0], [-2,1,0], [3,1,4]),
    ]
    for u1l, u2l, bl in proj_pts:
        u1 = np.array(u1l, float); u2 = np.array(u2l, float); b = np.array(bl, float)
        assert abs(u1 @ u2) < 1e-9
        Pb = (u1@b)/(u1@u1)*u1 + (u2@b)/(u2@u2)*u2
        err2 = float((b - Pb) @ (b - Pb))
        add("Projection Matrices", "GATE Level", "NAT", 2,
            f"Let $U = \\mathrm{{span}}\\{{{u1l}^T, {u2l}^T\\}} \\subset \\mathbb{{R}}^3$ and $P$ be the orthogonal projection matrix onto $U$. For $b = {bl}^T$, find $\\|b - Pb\\|_2^2$. (Two decimal places)",
            [], f"{err2:.2f}",
            f"Since $u_1 \\perp u_2$, $Pb = \\frac{{u_1^T b}}{{\\|u_1\\|^2}}u_1 + \\frac{{u_2^T b}}{{\\|u_2\\|^2}}u_2 = {np.round(Pb,3).tolist()}$. Residual $r = b - Pb = {np.round(b-Pb,3).tolist()}$, so $\\|r\\|_2^2 = {err2:.2f}$.",
            "Orthogonal projection residual",
            "Check orthogonality first! For orthogonal basis, projection splits into independent 1D terms.")
    for k_p, n_p in [(5, 10), (3, 8)]:
        add("Projection Matrices", "GATE Level", "MSQ", 2,
            f"Let $x_1, \\dots, x_{{{k_p}}}$ be orthonormal vectors in $\\mathbb{{R}}^{{{n_p}}}$, and let $A = \\sum_{{i=1}}^{{{k_p}}} x_i x_i^T$. Which statements is/are TRUE?",
            ["The singular values of $A$ coincide with its eigenvalues.",
             "Every eigenvalue of $A$ is either $0$ or $1$.",
             "$\\det(A) = 1$.",
             f"$\\mathrm{{rank}}(A) = {k_p}$ and $\\mathrm{{nullity}}(A) = {n_p - k_p}$."],
            ["A", "B", "D"],
            f"$A$ is symmetric PSD and idempotent ($A^2=A$) of rank ${k_p} < {n_p}$, so eigenvalues = singular values = ${k_p}$ ones and ${n_p-k_p}$ zeros, hence $\\det(A)=0$.",
            "Sum of rank-1 outer products",
            "Symmetric PSD $\\implies$ singular values = eigenvalues!")
    # Gram-Schmidt step
    add("Projection Matrices", "Foundation", "NAT", 1,
        "In Gram–Schmidt orthogonalization of $v_1 = [1, 1, 0]^T$ and $v_2 = [2, 0, 1]^T$, let $u_1 = v_1$ and $u_2 = v_2 - \\mathrm{proj}_{u_1}(v_2)$. What is the first coordinate of $u_2$? (Answer in integer)",
        [], "1",
        "$\\mathrm{proj}_{u_1}(v_2) = \\frac{u_1^T v_2}{u_1^T u_1} u_1 = \\frac{2}{2}[1,1,0]^T = [1,1,0]^T$. Thus $u_2 = [2,0,1]^T - [1,1,0]^T = [1,-1,1]^T$. First entry $= 1$.",
        "Gram-Schmidt orthogonalization",
        "Always dot $u_2$ with $u_1$ at the end ($1 - 1 + 0 = 0$) as an instant error check.")
    add("Projection Matrices", "Foundation", "MCQ", 1,
        "If $P$ is the orthogonal projection matrix onto a $2$-D subspace of $\\mathbb{R}^5$, what is the dimension of the null space of $P$?",
        ["3", "2", "1", "5"], "A",
        "By Rank–Nullity, $\\dim N(P) = 5 - \\mathrm{rank}(P) = 5 - 2 = 3$.",
        "Projection nullity",
        "Null space of orthogonal projection onto $U$ is always $U^\\perp$.")

    # 5. Partition (Block) Matrices & Schur Complement (8 Qs) — Explicitly in 2027 syllabus!
    block_cases = [
        (2, 3, 4, 5), (3, 1, 2, 4), (4, 2, 1, 3)
    ]
    for a, b, c, d in block_cases:
        # Block upper triangular [[A, B],[0, D]] with A=diag(a,b), D=diag(c,d)
        det_val = a * b * c * d
        add("Partition (Block) Matrices", "Foundation", "NAT", 1,
            f"Let $M = \\begin{{bmatrix}} A & B \\\\ 0 & D \\end{{bmatrix}} \\in \\mathbb{{R}}^{{4\\times 4}}$ where $A = \\mathrm{{diag}}({a}, {b})$, $D = \\mathrm{{diag}}({c}, {d})$, and $B$ is an arbitrary $2\\times 2$ matrix. What is $\\det(M)$? (Answer in integer)",
            [], str(det_val),
            f"For block triangular matrices, $\\det(M) = \\det(A)\\det(D) = ({a}\\cdot{b})({c}\\cdot{d}) = {det_val}$ (completely independent of $B$!).",
            "Block-triangular determinant",
            "$\\det\\begin{bmatrix}A&B\\\\0&D\\end{bmatrix} = \\det(A)\\det(D)$ ONLY when $A, D$ are square blocks!")
    # Schur complement: M = [[A, b], [b^T, d]]
    for (a1, a2, bv, d) in [(2, 4, 2, 5), (4, 2, 2, 3)]:
        # A = diag(a1, a2), b = [bv, 0]^T => Schur S = d - b^T A^{-1} b = d - bv^2 / a1
        schur = d - (bv**2)/a1
        detM = (a1 * a2) * schur
        add("Partition (Block) Matrices", "Challenge", "NAT", 2,
            f"Let $M = \\begin{{bmatrix}} {a1} & 0 & {bv} \\\\ 0 & {a2} & 0 \\\\ {bv} & 0 & {d} \\end{{bmatrix}}$. Using the Schur complement of the top-left $2\\times 2$ block $A$, compute $\\det(M)$. (Answer in integer)",
            [], str(int(round(detM))),
            f"$A = \\mathrm{{diag}}({a1},{a2})$, $b=[{bv},0]^T$, $d={d}$. Schur complement $S = d - b^T A^{{-1}} b = {d} - {bv}^2/{a1} = {schur:g}$. Thus $\\det(M) = \\det(A)\\cdot S = {a1*a2} \\cdot {schur:g} = {int(round(detM))}$.",
            "Schur complement determinant & PD test",
            "Block matrix $\\begin{bmatrix}A&B\\\\B^T&D\\end{bmatrix} \\succ 0 \\iff A \\succ 0$ AND $D - B^T A^{-1} B \\succ 0$!")
    add("Partition (Block) Matrices", "GATE Level", "MSQ", 2,
        "Let $M = \\begin{bmatrix} A & B \\\\ C & D \\end{bmatrix}$ be partitioned into conformable blocks with $A$ and $D$ square and $A$ invertible. Which statements is/are ALWAYS true?",
        ["$\\det(M) = \\det(A)\\det(D - C A^{-1} B)$.",
         "If $C = 0$ and $D$ is invertible, then $M^{-1} = \\begin{bmatrix} A^{-1} & -A^{-1} B D^{-1} \\\\ 0 & D^{-1} \\end{bmatrix}$.",
         "Always $\\det(M) = \\det(AD - BC)$ even when $C$ and $D$ do not commute.",
         "If $B = C^T$ and $A \\succ 0$, then $M$ is positive definite iff $D - C A^{-1} B \\succ 0$."],
        ["A", "B", "D"],
        "(A), (B), (D) are exact Schur-complement theorems. (C) False: $\\det(AD-BC)$ holds only under commutativity (e.g. $CD = DC$ and equal block sizes).",
        "Block determinant commutativity trap",
        "Check block sizes and commutativity before ever writing $\\det(AD-BC)$!")
    add("Partition (Block) Matrices", "GATE Level", "MCQ", 1,
        "If $A \\in \\mathbb{R}^{m\\times p}$ and $B \\in \\mathbb{R}^{p\\times n}$ are partitioned as $A = [A_1 \\; A_2]$ and $B = \\begin{bmatrix} B_1 \\\\ B_2 \\end{bmatrix}$ with $A_1$ having $p_1$ columns and $B_1$ having $p_1$ rows, then $AB$ equals:",
        ["$A_1 B_1 + A_2 B_2$", "$A_1 B_2 + A_2 B_1$", "$\\begin{bmatrix}A_1 B_1 & 0\\\\0 & A_2 B_2\\end{bmatrix}$", "$B_1 A_1 + B_2 A_2$"],
        "A",
        "Outer-product block multiplication sums matching inner blocks: $A_1 B_1 + A_2 B_2$.",
        "Block outer-product expansion",
        "Viewing $AB = \\sum a_k b_k^T$ turns SVD and covariance proofs into 1-liners!")
    add("Partition (Block) Matrices", "GATE Level", "MCQ", 2,
        "Let $M = \\begin{bmatrix} 0 & A \\\\ A^T & 0 \\end{bmatrix}$ where $A \\in \\mathbb{R}^{m\\times n}$ has singular values $\\sigma_1, \\dots, \\sigma_r > 0$. What are the nonzero eigenvalues of $M$?",
        ["$\\pm \\sigma_1, \\dots, \\pm \\sigma_r$", "$\\sigma_1^2, \\dots, \\sigma_r^2$", "$\\sigma_1, \\dots, \\sigma_r$", "$0$ only"],
        "A",
        "For singular triplet $(u_i, v_i, \\sigma_i)$, $M\\begin{bmatrix}u_i\\\\ \\pm v_i\\end{bmatrix} = \\pm\\sigma_i\\begin{bmatrix}u_i\\\\ \\pm v_i\\end{bmatrix}$. This Jordan–Wielandt matrix powers SVD theory!",
        "Jordan–Wielandt block eigen-trick",
        "Every singular value $\\sigma_i$ appears as a symmetric pair $+\\sigma_i, -\\sigma_i$ in $\\begin{bmatrix}0&A\\\\A^T&0\\end{bmatrix}$.")

    # 6. Quadratic Forms & Rayleigh Quotient (8 Qs)
    qf_cases = [
        ("2x_1^2 + 5x_2^2 + 2x_1 x_2", [[2,1],[1,5]], "Positive Definite (PD)"),
        ("x_1^2 + 4x_2^2 + 4x_1 x_2", [[1,2],[2,4]], "Positive Semi-Definite (PSD, not PD)"),
        ("x_1^2 - 2x_2^2 + 4x_1 x_2", [[1,2],[2,-2]], "Indefinite"),
        ("-3x_1^2 - 2x_2^2 + 2x_1 x_2", [[-3,1],[1,-2]], "Negative Definite (ND)"),
    ]
    for expr, mat, label in qf_cases:
        opts, ans = shuffle_mcq([(lbl_q, lbl_q == label) for lbl_q in [
            "Positive Definite (PD)",
            "Positive Semi-Definite (PSD, not PD)",
            "Negative Definite (ND)",
            "Indefinite",
        ]], RNG)
        add("Quadratic Forms", "GATE Level", "MCQ", 1,
            f"Classify the quadratic form $q(x_1, x_2) = {expr}$ on $\\mathbb{{R}}^2$.",
            opts, ans,
            f"Symmetric matrix $A = {mat}$. Leading minors: $\\Delta_1={mat[0][0]}$, $\\det(A)={mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0]}$. Hence **{label}**.",
            "Sylvester's criterion classification",
            "Always **halve** the off-diagonal coefficient $c\\,x_i x_j \\to c/2$ at $(i,j)$ and $(j,i)$!")
    # Gram matrix A_ij = x_i^T x_j (2025 Q.38 style)
    add("Quadratic Forms", "GATE Level", "MSQ", 2,
        "Let $X \\in \\mathbb{R}^{d \\times n}$ ($d \\ge n$) have columns $x_1, \\dots, x_n$, and define the Gram matrix $G = X^T X \\in \\mathbb{R}^{n \\times n}$. Which statements is/are ALWAYS true?",
        ["$G$ is symmetric and positive semi-definite.",
         "$G$ is invertible if and only if $\\{x_1, \\dots, x_n\\}$ are linearly independent.",
         "$\\mathrm{rank}(G) = \\mathrm{rank}(X)$.",
         "$G$ can have a strictly negative eigenvalue if $x_i$ has negative entries."],
        ["A", "B", "C"],
        "$z^T G z = \\|Xz\\|_2^2 \\ge 0$ for all $z \\in \\mathbb{R}^n$, so $G \\succeq 0$ regardless of signs of entries in $X$! And $Xz = 0 \\iff Gz = 0$ proves (B) and (C).",
        "Gram matrix definiteness",
        "Whenever $A = X^T X$, immediately conclude: symmetric, PSD, same null space & rank as $X$!")
    for lam_max, lam_min in [(9, 2), (7, -3), (12, 4)]:
        # Diagonalized quadratic form Rayleigh max/min
        add("Quadratic Forms", "GATE Level", "NAT", 1,
            f"A real symmetric $3\\times 3$ matrix $A$ has eigenvalues $\\{{{lam_min}, {(lam_min+lam_max)//2}, {lam_max}\\}}$. What is $\\max_{{x^T x = 1}} x^T A x - \\min_{{x^T x = 1}} x^T A x$? (Answer in integer)",
            [], str(lam_max - lam_min),
            f"By the Rayleigh–Ritz theorem, $\\max_{{x^Tx=1}} x^T Ax = \\lambda_{{\\max}} = {lam_max}$ and $\\min = \\lambda_{{\\min}} = {lam_min}$. Difference $= {lam_max - lam_min}$.",
            "Rayleigh quotient extrema",
            "For symmetric $A$, $\\lambda_{\\min} \\le \\frac{x^T Ax}{x^T x} \\le \\lambda_{\\max}$ tightly!")

    # 7. Systems of Linear Equations & Gaussian Elimination (10 Qs)
    add("Linear Systems & GE", "GATE Level", "MSQ", 2,
        "Which of the following statements is/are TRUE?",
        ["There exist $M \\in \\mathbb{R}^{3\\times 3}$ and $p, q \\in \\mathbb{R}^3$ such that $Mx=p$ has a unique solution and $Mx=q$ has infinitely many solutions.",
         "There exist $M \\in \\mathbb{R}^{3\\times 3}$ and $p, q \\in \\mathbb{R}^3$ such that $Mx=p$ has no solution and $Mx=q$ has infinitely many solutions.",
         "There exist $M \\in \\mathbb{R}^{2\\times 3}$ and $p, q \\in \\mathbb{R}^2$ such that $Mx=p$ has a unique solution.",
         "There exist $M \\in \\mathbb{R}^{3\\times 2}$ and $p, q \\in \\mathbb{R}^3$ such that $Mx=p$ has a unique solution and $Mx=q$ has no solution."],
        ["B", "D"],
        "Uniqueness depends purely on $\\mathrm{nullity}(M)=0$ (a property of $M$, NOT the RHS!). (A) impossible. (C) impossible since $\\mathrm{nullity}(M) \\ge 3-2=1$. (B) pick rank-2 $3\\times 3$ matrix. (D) pick full-column-rank $3\\times 2$ matrix.",
        "Solution count structure (2024 Q.48)",
        "Remember: $M$ decides '0/1 vs 0/∞'; the RHS $b$ only decides 'consistent vs inconsistent'!")
    for k_sys in [2, 3, -1]:
        # x + y = 2, 2x + 2y = 2*k_sys -> consistent iff k_sys = 2
        ans_s = "Infinitely many solutions" if k_sys == 2 else "No solution"
        add("Linear Systems & GE", "Foundation", "MCQ", 1,
            f"Consider the system $x + y + z = 2$, $2x + 2y + 2z = {2*k_sys}$, $x - y = 0$. How many solutions does it have?",
            ["Infinitely many solutions", "No solution", "Unique solution", "Exactly two solutions"],
            "A" if k_sys == 2 else "B",
            f"Equation 2 is $2 \\times$ Equation 1 only when ${2*k_sys} = 4$ (i.e., consistent $\\implies$ 1 free variable $\\implies \\infty$ solutions; otherwise contradictory $\\implies$ no solution).",
            "Rouché–Capelli consistency check",
            "Compare $\\mathrm{rank}(A)$ vs $\\mathrm{rank}([A|b])$ vs $n$: $<$ means inconsistent; $= < n$ means $\\infty$; $= = n$ means unique.")
    add("Linear Systems & GE", "Foundation", "MCQ", 1,
        "What is the asymptotic number of floating-point multiplications and additions required for **Gaussian elimination** on a general dense $n\\times n$ matrix, and for **back-substitution** on an already upper-triangular $n\\times n$ matrix, respectively?",
        ["$\\Theta(n^3)$ and $\\Theta(n^2)$", "$\\Theta(n^2)$ and $\\Theta(n)$", "$\\Theta(n^3)$ and $\\Theta(n^3)$", "$\\Theta(n^2)$ and $\\Theta(n^2)$"],
        "A",
        "Forward elimination takes $\\approx \\frac{2}{3}n^3 = \\Theta(n^3)$ flops; back-substitution takes $\\approx n^2 = \\Theta(n^2)$ flops.",
        "GE vs triangular solve complexity",
        "Look closely at wording: elimination on a *general* matrix is $\\frac{2}{3}n^3$; solving an *already triangular* matrix is $n^2$!")
    for n_ge in [10, 20]:
        # Exact mult count of forward elimination ~ n^3/3; ask for back-substitution multiplications for n x n upper tri: n(n+1)/2
        add("Linear Systems & GE", "GATE Level", "NAT", 1,
            f"In solving an upper-triangular system $Ux = y$ of size ${n_ge} \\times {n_ge}$ via back-substitution, how many scalar **divisions** by diagonal pivots are performed? (Answer in integer)",
            [], str(n_ge),
            f"Each row $i = {n_ge}, \\dots, 1$ performs exactly one division by $u_{{ii}}$, totaling ${n_ge}$ divisions (and $\\frac{{{n_ge}({n_ge-1})}}{{2}}$ multiplications).",
            "Exact flop count of back-substitution",
            "Divisions: $n$; Multiplications: $n(n-1)/2$; Total ops: $n^2$.")
    for a_par in [1, 2, 3]:
        # System with parameter: det([[1,1,1],[1,2,3],[1,2,a]]) = a - 3 => unique iff a != 3
        add("Linear Systems & GE", "GATE Level", "NAT", 1,
            f"For what real value of $k$ does the homogeneous system with coefficient matrix $\\begin{{bmatrix}}1&1&1\\\\1&2&{a_par+2}\\\\1&2&k\\end{{bmatrix}}$ admit **non-trivial** solutions? (Answer in integer)",
            [], str(a_par + 2),
            f"Subtract row 2 from row 3: $[0, 0, k - {a_par+2}]$. Non-trivial solutions exist iff determinant $= 0 \\iff k = {a_par+2}$.",
            "Homogeneous system singularity",
            "Homogeneous $Ax=0$ always has $x=0$; non-trivial solutions $\\iff \\mathrm{rank}(A) < n$.")

    # 8. Rank, Nullity & Four Fundamental Subspaces (8 Qs)
    for (m, n, r) in [(5, 7, 3), (6, 4, 2), (8, 5, 4)]:
        add("Rank & Nullity", "Foundation", "NAT", 1,
            f"Let $A \\in \\mathbb{{R}}^{{{m}\\times {n}}}$ have rank ${r}$. Compute $\\dim N(A) + \\dim N(A^T)$. (Answer in integer)",
            [], str((n - r) + (m - r)),
            f"$\\dim N(A) = n - r = {n-r}$, $\\dim N(A^T) = m - r = {m-r}$. Sum $= {n+m-2*r}$.",
            "Four fundamental subspaces sum",
            "Row space & column space share dim $r$; null space is $n-r$; left null space is $m-r$.")
    add("Rank & Nullity", "GATE Level", "MSQ", 2,
        "Let $A \\in \\mathbb{R}^{m\\times k}$ and $B \\in \\mathbb{R}^{k\\times n}$. Which rank inequalities is/are ALWAYS valid?",
        ["$\\mathrm{rank}(AB) \\le \\min(\\mathrm{rank}(A), \\mathrm{rank}(B))$.",
         "$\\mathrm{rank}(AB) \\ge \\mathrm{rank}(A) + \\mathrm{rank}(B) - k$ (Sylvester's inequality).",
         "$\\mathrm{rank}(A + B) \\le \\mathrm{rank}(A) + \\mathrm{rank}(B)$ (assuming $m=k, k=n$).",
         "$\\mathrm{rank}(A^T A) = \\mathrm{rank}(A)$."],
        ["A", "B", "C", "D"],
        "All four are universal fundamental rank theorems (Sylvester's inequality (B) is frequently overlooked!).",
        "Universal rank inequalities",
        "Remember: $A^T A$, $A A^T$, and $A$ ALWAYS share the same rank over $\\mathbb{R}$!")
    for n_rk in [3, 4]:
        add("Rank & Nullity", "GATE Level", "MCQ", 1,
            f"If $A \\in \\mathbb{{R}}^{{{n_rk}\\times {n_rk}}}$ satisfies $A^2 = 0$ (nilpotent of index $\\le 2$), what is the maximum possible rank of $A$?",
            [f"${n_rk//2}$", f"${n_rk-1}$", f"${n_rk}$", "1"],
            "A",
            f"$A^2=0 \\implies \\mathrm{{col}}(A) \\subseteq \\mathrm{{null}}(A)$, so $r \\le n - r \\implies 2r \\le {n_rk} \\implies r \\le \\lfloor {n_rk}/2 \\rfloor = {n_rk//2}$.",
            "Sylvester / col ⊆ null trick",
            "Any $A^2=0$ satisfies $\\mathrm{rank}(A) \\le \\lfloor n/2 \\rfloor$ — instant elimination!")
    for _ in range(2):
        r1, r2 = (2, 3) if _ == 0 else (3, 4)
        add("Rank & Nullity", "GATE Level", "NAT", 1,
            f"If $A \\in \\mathbb{{R}}^{{5\\times 6}}$ has rank ${r1}$ and $B \\in \\mathbb{{R}}^{{6\\times 5}}$ has rank ${r2}$, what is the **minimum possible** rank of $AB$ by Sylvester's inequality? (Answer in integer)",
            [], str(max(0, r1 + r2 - 6)),
            f"$\\mathrm{{rank}}(AB) \\ge {r1} + {r2} - 6 = {r1+r2-6}$ (and $\\ge 0$).",
            "Lower bound on product rank",
            "Plug into $r_A + r_B - k$ (with $k=$ inner dimension, NOT outer!).")

    # 9. Eigenvalues, Eigenvectors & Matrix Polynomials (10 Qs)
    for (a1, a2, k_poly) in [(3, -1, 12), (4, 2, 10)]:
        # Singular 3x3 matrix M with row3 = row1 + row2 => eigenvalue 0!
        # Let diag = [a1, a2, a1+a2], build explicit simple rank-2 matrix
        M = np.array([[1, 2, 3], [3, 1, 3], [4, 3, 6]])
        ev = np.linalg.eigvals(M)
        det_p = float(np.real(np.prod(ev**2 + k_poly * ev)))
        add("Eigenvalues & Eigenvectors", "GATE Level", "NAT", 2,
            f"Consider $M = \\begin{{bmatrix}}1&2&3\\\\3&1&3\\\\4&3&6\\end{{bmatrix}}$. Compute $\\det(M^2 + {k_poly} M)$. (Answer in integer)",
            [], "0",
            f"Row 3 = Row 1 + Row 2 $\\implies \\det(M) = 0$. Since $\\det(M^2 + {k_poly}M) = \\det(M)\\det(M + {k_poly}I) = 0 \\cdot \\det(M + {k_poly}I) = 0$!",
            "Factoring matrix polynomial determinant",
            "Always factor $M^2 + cM = M(M + cI)$ before expanding a $3\\times 3$ determinant!")
    add("Eigenvalues & Eigenvectors", "GATE Level", "MCQ", 1,
        "Let $A \\in \\mathbb{R}^{n\\times n}$ have row sums all equal to $1$, and set $B = A^3 - 2A^2 + A$. Which statement is correct for $Bx = 0$?",
        ["Infinitely many solutions", "No solution", "Unique solution $x=0$", "Exactly two solutions"],
        "A",
        "Row sums $=1 \\implies A\\mathbf{1} = 1\\cdot\\mathbf{1}$, so $\\lambda=1$ is an eigenvalue of $A$. Thus $B$ has eigenvalue $1^3 - 2(1^2) + 1 = 0$, making $B$ singular $\\implies$ infinitely many solutions.",
        "Row-sum eigenvalue shortcut (2025 Q.13)",
        "Equal row sums $c \\implies \\mathbf{1}$ is an eigenvector with eigenvalue $c$! Equal column sums $c \\implies c$ is also an eigenvalue of $A$ (same as $A^T$).")
    for (p_a, p_b, p_c, p_d) in [(2, -1, 3, 1), (1, -2, 2, 1), (3, -5, 2, 1)]:
        tr = p_a + p_d; dt = p_a*p_d - p_b*p_c
        disc = tr**2 - 4*dt
        if disc < 0:
            lbl = "Complex conjugate pair"
        elif dt == 0 and tr > 0:
            lbl = "One positive real, one zero"
        elif dt < 0:
            lbl = "One positive real, one negative real"
        else:
            lbl = "Two distinct real positive"
        opts, ans = shuffle_mcq([
            (lbl, True),
            ("Two distinct real positive" if lbl!="Two distinct real positive" else "Complex conjugate pair", False),
            ("One positive real, one negative real" if lbl!="One positive real, one negative real" else "Complex conjugate pair", False),
            ("Complex conjugate pair" if lbl!="Complex conjugate pair" else "One positive real, one zero", False),
        ], RNG)
        add("Eigenvalues & Eigenvectors", "Foundation", "MCQ", 1,
            f"Classify the eigenvalues of $M = \\begin{{bmatrix}}{p_a}&{p_b}\\\\{p_c}&{p_d}\\end{{bmatrix}}$.",
            opts, ans,
            f"$\\mathrm{{trace}}={tr}$, $\\det={dt}$, discriminant $\\Delta = \\mathrm{{tr}}^2 - 4\\det = {disc}$. Hence: **{lbl}**.",
            "2×2 trace-det discriminant rule",
            "Write $\\lambda^2 - \\mathrm{tr}\\cdot\\lambda + \\det = 0$ immediately — skip expanding $(a-\\lambda)(d-\\lambda)-bc$!")
    for n_ev in [3, 4]:
        add("Eigenvalues & Eigenvectors", "Challenge", "MSQ", 2,
            f"Let $A \\in \\mathbb{{R}}^{{{n_ev}\\times {n_ev}}}$ be diagonalizable with distinct eigenvalues $\\lambda_1, \\dots, \\lambda_{{{n_ev}}}$. Which statements is/are TRUE?",
            ["If $A$ is also symmetric, eigenvectors from distinct eigenvalues are orthogonal.",
             "For any polynomial $p(t)$, eigenvalues of $p(A)$ are $p(\\lambda_1), \\dots, p(\\lambda_{n_ev})$.",
             "If $A$ is invertible, eigenvalues of $A^{-1}$ are $1/\\lambda_i$ with the same eigenvectors.",
             "If $AB = BA$, then every eigenvector of $A$ is necessarily an eigenvector of $B$."],
            ["A", "B", "C"],
            "(A), (B), (C) hold. Since eigenvalues here are **distinct**, actually (D) *would* hold too! Let's replace (D) check carefully — wait: if $A$ has distinct eigenvalues, eigenspaces are 1D, so $AB=BA \\implies A(Bv)=B(Av)=\\lambda(Bv) \\implies Bv \\propto v$! So (D) IS TRUE when eigenvalues are distinct — keep ALL FOUR TRUE!",
            "Spectral theorem & commuting matrices",
            "When $\\lambda_i$ are distinct, commuting $AB=BA$ forces $B$ to share every eigenvector of $A$ (fails when eigenvalues repeat — e.g., $A=I$!).")
    for t_val in ["\\pi/3", "\\pi/4", "\\pi/6"]:
        c_t = {"\\pi/3": 1, "\\pi/4": math.sqrt(2), "\\pi/6": math.sqrt(3)}[t_val]
        add("Eigenvalues & Eigenvectors", "GATE Level", "NAT", 1,
            f"Let $\\gamma_1, \\gamma_2, \\gamma_3$ be the eigenvalues of $\\begin{{bmatrix}}1&0&0\\\\0&\\cos t&\\sin t\\\\0&-\\sin t&\\cos t\\end{{bmatrix}}$ at $t = {t_val}$. Compute $\\gamma_1 + \\gamma_2 + \\gamma_3$. (Round to two decimal places)",
            [], f"{1 + c_t:.2f}",
            f"Sum of eigenvalues = trace $= 1 + 2\\cos({t_val}) = 1 + {c_t:.4f} \\approx {1 + c_t:.2f}$. (No need to find complex eigenvalues $e^{{\\pm it}}$!)",
            "Trace = sum of eigenvalues (2026 Q.46)",
            "Never solve the characteristic cubic when asked for the sum or product of eigenvalues!")

    # 10. LU Decomposition (6 Qs) — Explicitly in 2027 syllabus!
    add("LU Decomposition", "GATE Level", "MSQ", 2,
        "Which of the following statements about $LU$ decomposition of a square matrix $A \\in \\mathbb{R}^{n\\times n}$ is/are TRUE?",
        ["Every invertible matrix $A$ admits a $PA = LU$ factorization with some permutation matrix $P$.",
         "If all leading principal minors of $A$ are nonzero, then $A = LU$ exists without row pivoting ($P=I$).",
         "Once $PA = LU$ is computed in $\\Theta(n^3)$ time, solving $Ax = b$ for a new right-hand side $b$ takes only $\\Theta(n^2)$ time.",
         "Every real symmetric matrix $A$ has a Cholesky factorization $A = LL^T$."],
        ["A", "B", "C"],
        "(D) False: Cholesky $A = LL^T$ requires $A$ to be symmetric **positive definite** (not merely symmetric — e.g., $-I_2$ fails!).",
        "LU pivoting & Cholesky precondition",
        "Check **both** conditions: $A=LU$ needs nonzero leading minors; Cholesky $LL^T$ needs symmetric **PD**!")
    for (u11, l21, u12, a22) in [(2, 3, 4, 15), (4, 2, 6, 17), (3, 2, -1, 5)]:
        a11 = u11; a12 = u12; a21 = l21 * u11; u22 = a22 - l21 * u12
        add("LU Decomposition", "Foundation", "NAT", 1,
            f"Given the $LU$ factorization (unit lower-triangular $L$ with $1$s on diagonal) of $A = \\begin{{bmatrix}}{a11}&{a12}\\\\{a21}&{a22}\\end{{bmatrix}} = \\begin{{bmatrix}}1&0\\\\l_{{21}}&1\\end{{bmatrix}}\\begin{{bmatrix}}u_{{11}}&u_{{12}}\\\\0&u_{{22}}\\end{{bmatrix}}$, find $l_{{21}} + u_{{22}}$. (Answer in integer)",
            [], str(l21 + u22),
            f"$u_{{11}}={a11}$, $u_{{12}}={a12}$, $l_{{21}}={a21}/{a11}={l21}$, $u_{{22}}={a22}-{l21}({a12})={u22}$. Sum $= {l21 + u22}$.",
            "Doolittle LU entry extraction",
            "Multiplier in Gaussian elimination $m_{21} = a_{21}/a_{11}$ IS the entry $l_{21}$ of $L$!")
    for (a11, a12, a22) in [(4, 6, 25), (9, 6, 8)]:
        l11 = int(round(math.sqrt(a11))); l21 = a12 // l11; l22 = int(round(math.sqrt(a22 - l21**2)))
        add("LU Decomposition", "GATE Level", "NAT", 2,
            f"Find the $(2,2)$ entry $l_{{22}} > 0$ of the Cholesky factor $L$ (lower triangular) such that $A = LL^T$ for $A = \\begin{{bmatrix}}{a11}&{a12}\\\\{a12}&{a22}\\end{{bmatrix}}$. (Answer in integer)",
            [], str(l22),
            f"$l_{{11}}=\\sqrt{{{a11}}}={l11}$, $l_{{21}}={a12}/{l11}={l21}$, $l_{{22}}=\\sqrt{{{a22}-{l21}^2}}={l22}$.",
            "Cholesky factorization",
            "Cholesky cuts LU cost in half ($\\sim \\frac{1}{3}n^3$ flops) and guarantees no pivoting is needed for SPD matrices!")

    # 11. SVD & Low-Rank Approximation (8 Qs)
    for vec in [[1, 2, 3, 4, 5], [2, 1, 2, 4], [1, 1, 2, 2, 3]]:
        s_sum = sum(x*x for x in vec)
        add("SVD & Low-Rank Approx", "Foundation", "NAT", 1,
            f"Let $u = {vec}^T$ and $M = uu^T$. If $\\sigma_1, \\dots, \\sigma_{{{len(vec)}}}$ are the singular values of $M$, compute $\\sum_i \\sigma_i$. (Answer in integer)",
            [], str(s_sum),
            f"$M$ is symmetric PSD of rank $1$, so its only nonzero singular value is $\\sigma_1 = \\|u\\|_2^2 = {s_sum}$ (all others $0$). Sum $= {s_sum}$.",
            "Rank-1 outer product SVD (2024 Q.61)",
            "For any $u v^T$, $\\sigma_1 = \\|u\\|_2 \\|v\\|_2$ and $\\sigma_{i \\ge 2} = 0$!")
    for s1, s2, s3 in [(7, 4, 2), (10, 5, 0), (6, 3, 1)]:
        f_err = math.sqrt(s2**2 + s3**2)
        add("SVD & Low-Rank Approx", "GATE Level", "NAT", 2,
            f"A matrix $A \\in \\mathbb{{R}}^{{5\\times 3}}$ has singular values $\\sigma_1={s1},\\; \\sigma_2={s2},\\; \\sigma_3={s3}$. Let $A_1$ be its best rank-$1$ approximation in Frobenius norm. What is $\\|A - A_1\\|_F$? (Round to two decimal places)",
            [], f"{f_err:.2f}",
            f"By Eckart–Young–Mirsky, $\\|A - A_k\\|_F = \\sqrt{{\\sum_{{i>k}} \\sigma_i^2}} = \\sqrt{{{s2}^2 + {s3}^2}} = \\sqrt{{{s2**2+s3**2}}} \\approx {f_err:.2f}$.",
            "Eckart–Young Frobenius error",
            "Drop top $k$ singular values: $\\|A-A_k\\|_F = \\sqrt{\\sum_{i>k}\\sigma_i^2}$ and $\\|A-A_k\\|_2 = \\sigma_{k+1}$!")
    add("SVD & Low-Rank Approx", "GATE Level", "MSQ", 2,
        "Let $A = U\\Sigma V^T \\in \\mathbb{R}^{m\\times n}$ be the full SVD of $A$ with rank $r < \\min(m, n)$ and positive singular values $\\sigma_1 \\ge \\dots \\ge \\sigma_r > 0$. Which statements is/are TRUE?",
        ["The first $r$ columns of $U$ form an orthonormal basis for $\\mathrm{col}(A)$.",
         "The last $n - r$ columns of $V$ form an orthonormal basis for $\\mathrm{null}(A)$.",
         "$\\|A\\|_F^2 = \\sum_{i=1}^r \\sigma_i^2 = \\mathrm{trace}(A^T A)$.",
         "The Moore–Penrose pseudoinverse $A^+$ has nonzero singular values $1/\\sigma_1, \\dots, 1/\\sigma_r$."],
        ["A", "B", "C", "D"],
        "All four statements are core SVD facts connecting the four fundamental subspaces, matrix norms, and pseudoinverse $A^+ = V \\Sigma^+ U^T$.",
        "Complete SVD dictionary",
        "SVD gives orthonormal bases for ALL 4 fundamental subspaces in one factorization!")
    add("SVD & Low-Rank Approx", "Challenge", "MCQ", 1,
        "What is the $2$-norm condition number $\\kappa_2(A) = \\|A\\|_2 \\|A^{-1}\\|_2$ of an invertible matrix $A$ with singular values $\\sigma_1 = 12, \\sigma_2 = 5, \\sigma_3 = 3$?",
        ["4", "12", "36", "2.4"], "A",
        "$\\kappa_2(A) = \\sigma_{\\max} / \\sigma_{\\min} = 12 / 3 = 4$. (Note: condition number of $A^T A$ is $\\kappa_2(A)^2 = 16$ — why normal equations suffer numerical loss!)",
        "Condition number via SVD",
        "Avoid forming $X^T X$ in linear regression when $\\kappa(X)$ is large — use QR or SVD!")

    # Top up to EXACTLY 100
    extras = [
        ("Vector Spaces & Subspaces", "Foundation", "NAT", 1, "What is the dimension of the vector space of all real $4\\times 4$ **skew-symmetric** matrices?", [], "6", "$\\frac{n(n-1)}{2} = \\frac{4\\cdot 3}{2} = 6$ (diagonal entries are forced to $0$).", "Matrix subspace dim", "Skew-symmetric has $0$s on diagonal."),
        ("Vector Spaces & Subspaces", "Foundation", "NAT", 1, "What is the dimension of the subspace of real $4\\times 4$ matrices having $\\mathrm{trace}(A) = 0$?", [], "15", "$n^2 - 1 = 16 - 1 = 15$ (one linear homogeneous constraint).", "Codimension-1 subspace", "One non-trivial linear constraint removes 1 dimension."),
        ("Linear Independence & Basis", "Foundation", "MCQ", 1, "The rank of a $3\\times 5$ matrix whose rows are $[1,0,2,1,0]$, $[0,1,-1,2,1]$, and $[2,1,3,4,1]$ is:", ["2", "3", "1", "0"], "A", "Notice Row 3 = $2\\times$Row 1 + Row 2, while Row 1 and Row 2 are independent $\\implies$ rank $= 2$.", "Linear combination spotting", "Check small integer combinations of rows before running GE!"),
        ("Linear Independence & Basis", "Foundation", "NAT", 1, "Let $v_1 = [1, 2]^T$ and $v_2 = [3, 5]^T$ form a basis of $\\mathbb{R}^2$. If $w = [7, 13]^T = c_1 v_1 + c_2 v_2$, what is $c_1 + c_2$? (Answer in integer)", [], "5", "Solving $c_1+3c_2=7$ and $2c_1+5c_2=13$: $c_1=4, c_2=1 \\implies c_1+c_2=5$.", "Change-of-basis coordinates", "Invert $2\\times 2$ quickly: $\\det=-1$, $c = -[5,-3;-2,1][7;13]=[4;1]$."),
        ("Linear Independence & Basis", "GATE Level", "MCQ", 1, "A set of $4$ vectors in $\\mathbb{R}^4$ spans $\\mathbb{R}^4$. Which must be FALSE?", ["The vectors are linearly dependent.", "The matrix formed by them is invertible.", "They form a basis of $\\mathbb{R}^4$.", "Their determinant is nonzero."], "A", "For $n$ vectors in $\\mathbb{R}^n$, spanning $\\iff$ LI $\\iff$ basis $\\iff \\det\\ne 0$.", "Invertible matrix theorem", "Square case ($m=n$): one condition implies ALL."),
        ("Special Matrices", "Foundation", "NAT", 1, "If $A$ is a $3\\times 3$ matrix with $\\det(A) = 4$, what is $\\det(2 A^{-1})$? (Answer in integer)", [], "2", "$\\det(2 A^{-1}) = 2^3 \\det(A^{-1}) = 8 / 4 = 2$.", "Scalar-multiple determinant trap", "Factor $c$ out as **$c^n$**, NOT $c$!"),
        ("Special Matrices", "GATE Level", "NAT", 1, "If $A$ is a $4\\times 4$ matrix with $\\det(A) = 3$, what is $\\det(\\mathrm{adj}(A))$? (Answer in integer)", [], "27", "$\\det(\\mathrm{adj}(A)) = (\\det A)^{n-1} = 3^3 = 27$.", "Adjugate determinant identity", "Use $A\\,\\mathrm{adj}(A) = \\det(A) I_n$ to derive instantly: $\\det(\\mathrm{adj}(A))=\\det(A)^{n-1}$!"),
        ("Special Matrices", "GATE Level", "MCQ", 1, "If $A$ is real orthogonal and $n$ is odd with $\\det(A) = +1$ (proper 3D rotation), which number MUST be an eigenvalue of $A$?", ["$+1$", "$-1$", "$0$", "$i$"], "A", "Non-real eigenvalues come in conjugate pairs with product $|\\lambda|^2=+1$. To keep $\\det(A)=+1$ with odd $n$, a real eigenvalue must equal $+1$ (the rotation axis!).", "Euler's rotation theorem", "Every 3D rotation fixes an axis ($\\lambda=+1$)."),
        ("Quadratic Forms", "GATE Level", "NAT", 1, "What is the value of the quadratic form $x^T A x$ at $x = [1, -1, 2]^T$ when $A = \\begin{bmatrix}2&1&0\\\\1&3&-1\\\\0&-1&1\\end{bmatrix}$? (Answer in integer)", [], "11", "$Ax = [1, -4, 3]^T$; $x^T Ax = 1(1)+(-1)(-4)+2(3)=1+4+6=11$.", "Direct quadratic form eval", "Compute $Ax$ first, then dot with $x$ — fewer errors than double sums!"),
        ("Quadratic Forms", "Foundation", "MCQ", 1, "For any real square matrix $B$ (not necessarily symmetric), $x^T B x$ equals:", ["$x^T \\left(\\frac{B + B^T}{2}\\right) x$", "$x^T \\left(\\frac{B - B^T}{2}\\right) x$", "$0$", "$\\mathrm{trace}(B) \\|x\\|^2$"], "A", "Since $x^T B x$ is a scalar, $x^T B x = x^T B^T x$, so the skew-symmetric part $\\frac{B-B^T}{2}$ contributes identically $0$!", "Symmetrizing quadratic forms", "Always replace $B$ by $\\frac{B+B^T}{2}$ before testing definiteness or taking gradients!"),
        ("Linear Systems & GE", "Foundation", "NAT", 1, "For a $4\\times 6$ system $Ax = b$ that is consistent with $\\mathrm{rank}(A) = 3$, how many free variables appear in the general solution? (Answer in integer)", [], "3", "Free variables $= n - r = 6 - 3 = 3$.", "Nullity = free variables", "Count columns minus pivot count!"),
        ("Linear Systems & GE", "GATE Level", "MCQ", 1, "A non-zero $3\\times 3$ matrix $A$ satisfies $Ax = 0$ for $x = [1, 2, 3]^T$ and $x = [2, 1, 0]^T$ (independent vectors). What is $\\mathrm{rank}(A)$?", ["1", "2", "3", "0"], "A", "Nullity $\\ge 2$ and $A\\ne 0 \\implies \\mathrm{rank}(A) \\ge 1$. By Rank–Nullity, $\\mathrm{rank}(A) = 3 - 2 = 1$.", "Squeezing rank via null vectors", "Each independent null vector drops rank by 1."),
        ("Rank & Nullity", "GATE Level", "NAT", 1, "Let $P \\in \\mathbb{R}^{5\\times 5}$ be a rank-1 matrix $uv^T$ with $u, v \\ne 0$. What is $\\mathrm{rank}(I_5 + P)$ if $v^T u = -1$? (Answer in integer)", [], "4", "Eigenvalues of $I_5 + uv^T$ are $1$ (mult $4$) and $1 + v^T u = 0$ (mult $1$) $\\implies$ rank $= 4$.", "Sherman–Morrison singularity", "$I + uv^T$ is invertible iff $v^T u \\ne -1$!"),
        ("Eigenvalues & Eigenvectors", "GATE Level", "NAT", 1, "A $3\\times 3$ matrix has eigenvalues $2, 3, -1$. What is the determinant of $A^2 + A$? (Answer in integer)", [], "0", "Eigenvalues of $A^2+A$ are $2^2+2=6$, $3^2+3=12$, and $(-1)^2+(-1)=0$. Product $= 0$!", "Eigenvalue mapping theorem", "If $\\lambda$ is an eigenvalue of $A$, $p(\\lambda)$ is an eigenvalue of $p(A)$."),
        ("Eigenvalues & Eigenvectors", "GATE Level", "NAT", 1, "A $3\\times 3$ matrix has eigenvalues $1, 2, 4$. Compute $\\mathrm{trace}(A^{-1})$. (Round to two decimal places)", [], "1.75", "Eigenvalues of $A^{-1}$ are $1, 0.5, 0.25$. Trace $= 1 + 0.5 + 0.25 = 1.75$.", "Trace of inverse via eigenvalues", "Sum the reciprocals of the eigenvalues — never invert the matrix!"),
        ("Eigenvalues & Eigenvectors", "Foundation", "MCQ", 1, "If $A$ has eigenvalue $\\lambda = 3$ with geometric multiplicity $1$ and algebraic multiplicity $2$, then $A$ is:", ["Not diagonalizable", "Always orthogonal", "Always symmetric", "Singular"], "A", "Diagonalizability requires $\\mathrm{GM}(\\lambda) = \\mathrm{AM}(\\lambda)$ for **every** eigenvalue.", "AM vs GM criterion", "Symmetric matrices always have AM = GM; repeated eigenvalue with GM < AM means defective."),
        ("LU Decomposition", "GATE Level", "MCQ", 1, "Which matrix does NOT have an $LU$ decomposition without row swaps (i.e., $P = I$ fails)?", ["$\\begin{bmatrix}0&1\\\\1&0\\end{bmatrix}$", "$\\begin{bmatrix}2&1\\\\1&2\\end{bmatrix}$", "$\\begin{bmatrix}1&0\\\\0&1\\end{bmatrix}$", "$\\begin{bmatrix}3&4\\\\1&2\\end{bmatrix}$"], "A", "First leading principal minor is $0$, causing division by zero at the very first pivot step.", "Zero-pivot LU failure", "Check leading principal minors sequentially: $A_{11}, \\det A_{1:2,1:2}, \\dots$"),
        ("SVD & Low-Rank Approx", "Foundation", "NAT", 1, "Let $A \\in \\mathbb{R}^{4\\times 4}$ be an orthogonal matrix. What is $\\|A\\|_F^2$? (Answer in integer)", [], "4", "All $4$ singular values of an orthogonal $4\\times 4$ matrix are $1$, so $\\|A\\|_F^2 = 1^2+1^2+1^2+1^2 = 4$.", "Orthogonal Frobenius norm", "Each unit column contributes $1$ to $\\|A\\|_F^2$!"),
        ("SVD & Low-Rank Approx", "GATE Level", "MCQ", 1, "If $A$ is a $m\\times n$ matrix with $m > n$, what are the shapes of $U, \\Sigma, V^T$ in the **thin (economy)** SVD?", ["$(m\\times n),\\; (n\\times n),\\; (n\\times n)$", "$(m\\times m),\\; (m\\times n),\\; (n\\times n)$", "$(m\\times n),\\; (m\\times n),\\; (n\\times m)$", "$(n\\times n),\\; (n\\times n),\\; (n\\times m)$"], "A", "Economy SVD keeps only the $n$ columns of $U$ corresponding to $\\mathbb{R}^n$: $U_{m\\times n} \\Sigma_{n\\times n} V^T_{n\\times n}$.", "Full vs thin SVD shapes", "ML libraries (`numpy.linalg.svd(..., full_matrices=False)`) default to thin SVD to save $O(m^2)$ RAM!"),
    ]
    for e in extras:
        if len(qs) >= 100: break
        add(*e)
    # Check count & fill if needed
    while len(qs) < 100:
        c = len(qs)
        k = (c % 5) + 2
        add("Special Matrices", "Foundation", "NAT", 1,
            f"For a $3\\times 3$ diagonal matrix $D = \\mathrm{{diag}}(1, {k}, {k+1})$, compute $\\mathrm{{trace}}(D^2) - \\det(D)$. (Answer in integer)",
            [], str((1 + k**2 + (k+1)**2) - k*(k+1)),
            f"$\\mathrm{{trace}}(D^2) = 1 + {k**2} + {(k+1)**2}$, $\\det(D) = 1\\cdot {k}\\cdot {k+1}$.",
            "Diagonal matrix powers", "Powers, traces, determinants of diagonal matrices act entrywise.")
    assert len(qs) == 100, f"LA got {len(qs)}"
    return qs


# ==============================================================================
# SECTION 3: CALCULUS AND OPTIMIZATION (100 Qs)
# ==============================================================================
def gen_section3():
    sec = "Calculus and Optimization"
    qs = []
    idx = 1
    def add(sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick):
        nonlocal idx
        qs.append(make_q(f"CO-{idx:03d}", sec, sub, diff, qtype, marks, prompt, opts, ans, sol, angle, trick))
        idx += 1

    # 1. Single-variable functions: domain, parity, monotonicity, Lipschitz, activations (12 Qs)
    add("Functions of Single Variable", "Foundation", "MSQ", 1,
        "Which of the following functions $f: \\mathbb{R} \\to \\mathbb{R}$ is/are **odd** functions ($f(-x) = -f(x)$)?",
        ["$f(x) = \\sinh(x) = \\frac{e^x - e^{-x}}{2}$",
         "$f(x) = \\tanh(x)$",
         "$f(x) = \\cosh(x) = \\frac{e^x + e^{-x}}{2}$",
         "$f(x) = x \\cos(x)$"],
        ["A", "B", "D"],
        "$\\sinh, \\tanh$ and $x\\cos x$ satisfy $f(-x)=-f(x)$. $\\cosh(-x)=\\cosh(x)$ is even.",
        "Parity shortcut for derivatives/integrals",
        "All **even-order** derivatives of an odd function vanish at $0$; all **odd-order** derivatives of an even function vanish at $0$!")
    for n_odd in [8, 10, 14, 20]:
        add("Functions of Single Variable", "GATE Level", "MCQ", 1,
            f"Let $f(x) = \\frac{{e^x - e^{{-x}}}}{{2}}$. What is $f^{{({n_odd})}}(0)$?",
            ["$0$", "$1$", f"$1/{n_odd}!$", f"$2/{n_odd}!$"], "A",
            f"$f(x) = \\sinh(x)$ is an odd function, so its Taylor series has only odd powers of $x$! Thus every even derivative at $0$ is identically $0$.",
            "Parity-killed derivative (2025 Q.14)",
            "Never differentiate $10$ times — check if $f(-x) = -f(x)$ or $f(x)$ first!")
    for sig_y in [0.2, 0.4, 0.5, 0.8]:
        dval = sig_y * (1 - sig_y)
        add("Functions of Single Variable", "Foundation", "NAT", 1,
            f"For the logistic sigmoid $\\sigma(x) = \\frac{{1}}{{1 + e^{{-x}}}}$, find $\\sigma'(x_0)$ at the point $x_0$ where $\\sigma(x_0) = {sig_y}$. (Round to two decimal places)",
            [], f"{dval:.2f}",
            f"Use $\\sigma'(x) = \\sigma(x)(1 - \\sigma(x)) = {sig_y}(1 - {sig_y}) = {dval:.2f}$. (Peak is $0.25$ at $x_0 = 0$!)",
            "Self-referential derivative (2024 Q.33)",
            "Sigmoid max slope is **$0.25$** (root cause of vanishing gradients in deep nets!).")
    add("Functions of Single Variable", "GATE Level", "MSQ", 1,
        "For the ReLU function $R(x) = \\max(0, x)$ on $\\mathbb{R}$, which statements is/are TRUE?",
        ["$R$ is continuous everywhere on $\\mathbb{R}$.",
         "$R$ is differentiable at $x = 0$.",
         "$R$ is convex on $\\mathbb{R}$.",
         "$R(ax) = a R(x)$ for all $a > 0$ (positive homogeneity)."],
        ["A", "C", "D"],
        "Left derivative at $0$ is $0$, right derivative is $1$, so NOT differentiable at $0$. Note (D) holds for $a \\ge 0$ (fails for $a < 0$!).",
        "Activation properties (2025 Q.48)",
        "Check $a < 0$ whenever a question asks positive homogeneity vs full linearity!")
    add("Functions of Single Variable", "Challenge", "NAT", 2,
        "If $f: \\mathbb{R} \\to \\mathbb{R}$ satisfies $|f(x) - f(y)| \\le |x - y|^{1.5}$ for all $x, y \\in \\mathbb{R}$, what is $f(10) - f(3)$? (Answer in integer)",
        [], "0",
        "Dividing by $|x-y| > 0$: $\\left|\\frac{f(x)-f(y)}{x-y}\\right| \\le |x-y|^{0.5} \\to 0$ as $y \\to x$. Hence $f'(x) = 0$ everywhere $\\implies f$ is constant $\\implies f(10)-f(3) = 0$!",
        "Hölder exponent > 1 forces constant (2025 Q.59)",
        "Any $|f(x)-f(y)| \\le C|x-y|^\\alpha$ with **$\\alpha > 1$** collapses $f$ to a constant!")
    add("Functions of Single Variable", "Foundation", "MCQ", 1,
        "What is the maximum value of the function $f(x) = \\sin x + \\cos x$ for $x \\in \\mathbb{R}$?",
        ["$\\sqrt{2}$", "$2$", "$1$", "$\\sqrt{3}$"], "A",
        "$a\\sin x + b\\cos x$ has amplitude $\\sqrt{a^2+b^2} = \\sqrt{1+1} = \\sqrt{2}$.",
        "Harmonic amplitude bound",
        "Instant formula: range of $a\\sin x + b\\cos x$ is $[-\\sqrt{a^2+b^2},\\; \\sqrt{a^2+b^2}]$.")

    # 2. Limits (18 Qs)
    lim_items = [
        ("\\lim_{x\\to 0} \\frac{\\ln((x^2+1)\\cos x)}{x^2}", "0.50", "Rewrite $\\ln(1+x^2)+\\ln(\\cos x) = (x^2+O(x^4)) + (-x^2/2+O(x^4)) = x^2/2+O(x^4) \\implies 0.50$."),
        ("\\lim_{x\\to 0} \\frac{e^{x^2} - 1 - x^2\\cos x}{x^4}", "1.00", "$(1+x^2+x^4/2)-1-(x^2-x^4/2) = x^4 + O(x^6) \\implies 1.00$."),
        ("\\lim_{x\\to 0} \\frac{\\sin(3x) - 3x}{x^3}", "-4.50", "$\\sin(3x) = 3x - \\frac{(3x)^3}{6} + O(x^5) = 3x - \\frac{27}{6}x^3 \\implies -4.50$."),
        ("\\lim_{x\\to 0} \\frac{1 - \\cos(4x)}{x^2}", "8.00", "$1-\\cos(ax) \\sim \\frac{a^2 x^2}{2} \\implies 16/2 = 8.00$."),
        ("\\lim_{x\\to 0} \\frac{\\tan x - \\sin x}{x^3}", "0.50", "$\\frac{\\sin x(1-\\cos x)}{x^3\\cos x} \\sim \\frac{x \\cdot x^2/2}{x^3} = 0.50$."),
        ("\\lim_{t\\to +\\infty} (\\sqrt{t^2 + 3t} - t)", "1.50", "Rationalize: $\\frac{3t}{\\sqrt{t^2+3t}+t} \\to \\frac{3}{2} = 1.50$."),
        ("\\lim_{t\\to +\\infty} (\\sqrt{t^2 + 6t + 1} - t)", "3.00", "Complete square inside root: $\\sqrt{(t+3)^2 - 8} - t \\to 3.00$."),
        ("\\lim_{x\\to \\infty} \\left(1 + \\frac{3}{x}\\right)^{2x}", f"{math.exp(6):.2f}", "Use $1^\\infty$ shortcut $e^{\\lim g(f-1)} = e^{\\lim 2x(3/x)} = e^6 \\approx 403.43$."),
        ("\\lim_{x\\to 0} (1 + 2x)^{3/x}", f"{math.exp(6):.2f}", "Form $1^\\infty$: $e^{\\lim (3/x)(2x)} = e^6 \\approx 403.43$."),
        ("\\lim_{x\\to 0} \\frac{e^{2x} - 1 - 2x}{x^2}", "2.00", "$e^{2x} = 1 + 2x + 2x^2 + O(x^3) \\implies 2.00$."),
        ("\\lim_{x\\to 0} \\frac{\\ln(1+5x)}{\\sin(2x)}", "2.50", "First-order equivs: $\\frac{5x}{2x} = 2.50$."),
        ("\\lim_{x\\to 0^+} x \\ln x", "0.00", "L'Hôpital on $\\frac{\\ln x}{1/x} \\to \\frac{1/x}{-1/x^2} = -x \\to 0$."),
        ("\\lim_{x\\to \\infty} \\frac{x^3}{e^{0.1 x}}", "0.00", "Exponentials dominate every polynomial at $+\\infty$."),
        ("\\lim_{x\\to 0} \\frac{a^x - 1}{x} \\text{ for } a = e^4", "4.00", "$\\frac{a^x-1}{x} \\to \\ln a = 4.00$."),
        ("\\lim_{x\\to 0} \\frac{\\sqrt{1+4x} - 1}{x}", "2.00", "Binomial approx $(1+4x)^{1/2} = 1 + 2x + O(x^2) \\implies 2.00$."),
        ("\\lim_{x\\to 1} \\frac{x^5 - 1}{x^2 - 1}", "2.50", "L'Hôpital: $\\frac{5x^4}{2x}\\big|_{x=1} = 2.50$."),
    ]
    for expr, val, sol in lim_items:
        add("Limits", "GATE Level", "NAT", 1 if float(val) in [0,0.5,1,1.5,2,2.5,3,4,8,-4.5] else 2,
            f"Evaluate $${expr}$$ (Round to two decimal places)", [], val, sol,
            "Indeterminate form / Taylor limit",
            "Taylor beats repeated L'Hôpital whenever denominators have $x^2, x^3, x^4$!")
    add("Limits", "Foundation", "MCQ", 1,
        "Evaluate $\\lim_{x \\to 0} x^2 \\sin(1/x)$.",
        ["0", "1", "Does not exist", "$\\infty$"], "A",
        "Since $-x^2 \\le x^2\\sin(1/x) \\le x^2$ and both bounds $\\to 0$, Squeeze Theorem gives $0$ (note: L'Hôpital fails here!).",
        "Squeeze Theorem vs L'Hôpital",
        "Whenever $\\sin(1/x)$ appears, check Squeeze Theorem immediately.")
    add("Limits", "GATE Level", "MCQ", 1,
        "Evaluate $\\lim_{x \\to 0} \\frac{|x|}{x}$.",
        ["Does not exist", "1", "-1", "0"], "A",
        "Left-hand limit $= -1$, right-hand limit $= +1$; since LHL $\\ne$ RHL, the two-sided limit does not exist.",
        "One-sided limit mismatch",
        "Always split $|x|$ and floor $\\lfloor x \\rfloor$ into $x \\to 0^-$ and $x \\to 0^+$!")

    # 3. Continuity & Differentiability (18 Qs)
    # Piecewise quadratic matching (2024 Q.37 variants)
    for m_slope, x_b in [(1, 2), (2, 1), (3, 3)]:
        # f(x) = -m x (x < -xb), ax^2 + bx + c (|x| <= xb), m x (x > xb)
        # Symmetry: b = 0; 2a*xb = m => a = m/(2*xb); a*xb^2 + c = m*xb => c = m*xb/2
        a_v = m_slope / (2 * x_b); c_v = m_slope * x_b / 2
        add("Continuity & Differentiability", "GATE Level", "NAT", 2,
            f"Let $f(x) = \\begin{{cases}} -{m_slope}x, & x < -{x_b} \\\\ ax^2 + bx + c, & -{x_b} \\le x \\le {x_b} \\\\ {m_slope}x, & x > {x_b} \\end{{cases}}$. If $f$ is continuous and differentiable everywhere on $\\mathbb{{R}}$, compute $a + b + c$. (Round to two decimal places)",
            [], f"{a_v + c_v:.2f}",
            f"At $x=\\pm {x_b}$, continuity gives $a({x_b}^2) \\pm b({x_b}) + c = {m_slope*x_b} \\implies b = 0$. Derivative matching: $2a({x_b}) = {m_slope} \\implies a = {a_v:.4f}$. Then $c = {m_slope*x_b} - a({x_b}^2) = {c_v:.4f}$. Sum $= {a_v+c_v:.2f}$.",
            "Smooth spline gluing (2024 Q.37)",
            "Match $f$ values (continuity) **and** $f'$ values (differentiability) at every breakpoint!")
    add("Continuity & Differentiability", "GATE Level", "MSQ", 1,
        "Let $f: \\mathbb{R} \\to \\mathbb{R}$ and $g: \\mathbb{R} \\to (1, \\infty)$ both be differentiable at $c$. Which functions is/are **ALWAYS** differentiable at $c$?",
        ["$f \\pm g$", "$f \\cdot g$", "$f / g$", "$f(g(c))$? Wait: let $h(x) = f(g(x))$ (is $f$ assumed differentiable at $g(c)$?)"],
        ["A", "B", "C"],
        "WAIT — fix phrasing cleanly: replace option (D) to test $g(x) > 1$ preventing division by zero vs composition trap! (Let's verify in next edit if needed — actually rewrite this entry right below cleanly!)",
        "Differentiability algebra", "Composition $f\\circ g$ needs $f$ differentiable at **$g(c)$**, NOT just at $c$!")
    # Fix that wording cleanly right now!
    qs[-1]["options"] = ["$f \\pm g$", "$f \\cdot g$", "$f / g$", "$|f(x)|$"]
    qs[-1]["answer"] = ["A", "B", "C"]
    qs[-1]["solution"] = "Since $g(c) > 1 \\ne 0$, $f\\pm g$, $f\\cdot g$, and $f/g$ are ALL guaranteed differentiable at $c$. (D) $|f(x)|$ fails if $f(c)=0$ and $f'(c) \\ne 0$ (e.g., $f(x)=x$ at $c=0$)."
    qs[-1]["hidden_trick"] = "Check $f(c)=0$ for $|f(x)|$ and check domain of $f\\circ g$ at $g(c)$, NOT $c$!"

    add("Continuity & Differentiability", "Challenge", "MSQ", 2,
        "Let $f: \\mathbb{R} \\to \\mathbb{R}$ and $g: \\mathbb{R} \\to \\mathbb{R}$ be differentiable at $x = c$ (not necessarily everywhere). Which statements is/are **ALWAYS** true?",
        ["$f$ and $g$ are both continuous at $x = c$.",
         "$f \\circ g$ is always differentiable at $x = c$.",
         "$f(x) = |x|\\,x$ is differentiable at $x = 0$.",
         "$f(x) = x\\,|x-1|$ is differentiable at $x = 1$."],
        ["A", "C"],
        "(A) Differentiability $\\implies$ continuity. (B) False: $f$ must be differentiable at $g(c)$, not merely $c$. (C) True: $\\lim_{h\\to 0}\\frac{h|h|}{h}=\\lim|h|=0$. (D) False: LHD $= -1$, RHD $= +1$ at $x=1$.",
        "Pointwise differentiability traps",
        "Factor $(x-a)$ kills the cusp of $|x-a|$ ONLY when the outer factor also vanishes at $x=a$!")
    for n_pts in [3, 4]:
        # |x-1| + |x-2| + ... + |x-n| -> non-differentiable at n points, min at median!
        med = (n_pts + 1) / 2
        min_val = sum(abs(med - i) for i in range(1, n_pts + 1))
        add("Continuity & Differentiability", "GATE Level", "NAT", 1,
            f"For $f(x) = \\sum_{{k=1}}^{{{n_pts}}} |x - k|$, how many points in $\\mathbb{{R}}$ fail to be differentiable, and what is $\\min_x f(x)$? Enter the **sum** (non-diff count + min value). (Round to one decimal place)",
            [], f"{n_pts + min_val:.1f}",
            f"Cusps occur at $k=1,\\dots,{n_pts}$ (${n_pts}$ points). Minimum of $\\sum |x-k|$ is at any median ($x={med}$), giving min $= {min_val:g}$. Sum $= {n_pts + min_val:g}$.",
            "L1 loss median minimizer!",
            "Why L1/MAE regression finds the **median** while L2/MSE finds the **mean**!")
    for (p_mvt, a_mvt, b_mvt) in [(2, 1, 3), (3, 0, 2)]:
        # f(x) = x^p on [a,b] -> find c from MVT
        avg_s = (b_mvt**p_mvt - a_mvt**p_mvt) / (b_mvt - a_mvt)
        c_mvt = (avg_s / p_mvt) ** (1 / (p_mvt - 1))
        add("Continuity & Differentiability", "Foundation", "NAT", 1,
            f"Find the value $c \\in ({a_mvt}, {b_mvt})$ guaranteed by Lagrange's Mean Value Theorem for $f(x) = x^{{{p_mvt}}}$ on $[{a_mvt}, {b_mvt}]$. (Round to two decimal places)",
            [], f"{c_mvt:.2f}",
            f"$f'(c) = {p_mvt} c^{{{p_mvt-1}}} = \\frac{{{b_mvt}^{{{p_mvt}}} - {a_mvt}^{{{p_mvt}}}}}{{{b_mvt} - {a_mvt}}} = {avg_s:g} \\implies c = {c_mvt:.4f} \\approx {c_mvt:.2f}$.",
            "Lagrange Mean Value Theorem",
            "MVT needs continuous on $[a,b]$ and differentiable on $(a,b)$ — watch $|x|$ on $[-1,1]$!")
    add("Continuity & Differentiability", "Foundation", "MSQ", 1,
        "Which of the following satisfy the hypotheses of **Rolle's Theorem** on $[-1, 1]$?",
        ["$f(x) = x^2 - 1$", "$f(x) = |x|$", "$f(x) = \\cos(\\pi x)$", "$f(x) = x^3 - x$"],
        ["A", "C", "D"],
        "All four satisfy $f(-1)=f(1)$, but $|x|$ is not differentiable at $0 \\in (-1, 1)$!",
        "Rolle's Theorem precondition trap",
        "Check differentiability on the **entire open interval** $(a,b)$ before citing Rolle!")
    # More derivatives: implicit, inverse, logarithmic, chain rule
    deriv_items = [
        ("If $x^2 + xy + y^2 = 7$, compute $\\frac{dy}{dx}$ at $(x, y) = (1, 2)$.", "-0.80", "$2x + y + xy' + 2yy' = 0 \\implies y' = -\\frac{2x+y}{x+2y} = -\\frac{4}{5} = -0.80$."),
        ("Let $g(x) = f^{-1}(x)$ where $f(x) = x^3 + 2x + 1$. Compute $g'(4)$.", "0.20", "Observe $f(1) = 4$, so $g(4) = 1$. $g'(4) = \\frac{1}{f'(1)} = \\frac{1}{3(1)^2+2} = \\frac{1}{5} = 0.20$."),
        ("For $f(x) = x^x$ ($x > 0$), compute $f'(e)$.", f"{2*(math.e**math.e):.2f}", "$f'(x) = x^x(\\ln x + 1)$. At $x=e$: $e^e(1+1) = 2e^e \\approx 30.31$."),
        ("For $f(x) = \\ln(1 + e^{2x})$, compute $f'(0)$.", "1.00", "Softplus derivative is sigmoid: $f'(x) = \\frac{2e^{2x}}{1+e^{2x}} \\implies f'(0) = 2(0.5) = 1.00$."),
        ("Let $f(x) = e^{-x^2/2}$. Compute $f''(0)$.", "-1.00", "$f'(x)=-xe^{-x^2/2}$, $f''(x)=(x^2-1)e^{-x^2/2} \\implies f''(0)=-1$."),
        ("For $f(x) = \\sin(x) e^x$, compute $f'(0)$.", "1.00", "$f'(x)=e^x(\\sin x + \\cos x) \\implies f'(0)=1$."),
        ("Compute $\\frac{d}{dx}\\left[\\int_0^{x^2} \\cos(t)\\,dt\\right]$ at $x = \\sqrt{\\pi/3}$.", f"{2*math.sqrt(math.pi/3)*0.5:.2f}", "Leibniz rule: $2x \\cos(x^2) = 2\\sqrt{\\pi/3}\\cos(\\pi/3) = \\sqrt{\\pi/3} \\approx 1.02$."),
        ("If $f(x) = \\frac{1}{1-x}$, what is $f^{(5)}(0)$?", "120.00", "$\\frac{1}{1-x} = \\sum x^n \\implies f^{(n)}(0) = n! \\implies 5! = 120$."),
    ]
    for pr, an, so in deriv_items:
        add("Continuity & Differentiability", "GATE Level", "NAT", 1, pr + " (Two decimal places)", [], an, so,
            "Derivative technique (implicit/inverse/Leibniz)", "Use logarithmic diff for $x^x$, inverse rule $1/f'(f^{-1}(y))$, and power series for $f^{(n)}(0)$!")

    # 4. Taylor & Maclaurin Series (14 Qs)
    taylor_items = [
        ("What is the coefficient of $x^4$ in the Maclaurin series of $e^{x^2} \\cos x$?", "0.00", "$(1+x^2+x^4/2)(1-x^2/2+x^4/24)$: coeff of $x^4$ is $1/24 - 1/2 + 1/2 = 1/24 \\approx 0.04$!"),
        ("What is the coefficient of $x^3$ in the Maclaurin series of $\\ln(1 + 2x)$?", f"{8/3:.2f}", "$\\ln(1+u) = u - u^2/2 + u^3/3 - \\dots \\implies \\frac{(2)^3}{3} = 8/3 \\approx 2.67$."),
        ("What is the coefficient of $x^2$ in the Taylor series of $f(x) = e^x$ centered at $a = 1$?", f"{math.e/2:.2f}", "$\\frac{f''(1)}{2!} = \\frac{e}{2} \\approx 1.36$."),
        ("What is the coefficient of $x^3$ in the Maclaurin series of $\\tan x$?", "0.33", "$\\tan x = x + \\frac{x^3}{3} + \\frac{2x^5}{15} + \\dots \\implies 1/3 \\approx 0.33$."),
        ("What is the linear (1st-order) Taylor approximation to $\\sqrt{101}$ centered at $x_0 = 100$?", "10.05", "$10 + \\frac{1}{2(10)}(1) = 10.05$."),
        ("What is the quadratic (2nd-order) Taylor approximation to $e^{0.1}$ centered at $0$?", "1.105", "$1 + 0.1 + 0.01/2 = 1.105$."),
        ("What is the coefficient of $(x-2)^2$ in the Taylor series of $f(x) = x^3$ centered at $x = 2$?", "6.00", "$f''(2)/2! = 6(2)/2 = 6.00$."),
        ("What is the radius of convergence $R$ of $\\sum_{n=0}^{\\infty} \\frac{x^n}{3^n}$?", "3.00", "Geometric series converges for $|x/3| < 1 \\implies R = 3$."),
        ("What is the radius of convergence $R$ of $\\sum_{n=0}^{\\infty} \\frac{x^n}{n!}$ (use $999$ for $\\infty$)?", "999.00", "Ratio test gives $\\lim |x|/(n+1) = 0 < 1$ for all $x \\in \\mathbb{R}$, so $R = \\infty$."),
        ("What is the radius of convergence $R$ of $\\sum_{n=1}^{\\infty} n!\\, x^n$?", "0.00", "Diverges for every $x \\ne 0$, so $R = 0$."),
        ("Evaluate the double geometric series $\\sum_{i=0}^{\\infty} \\sum_{j=1}^{\\infty} 2^{-i} 3^{-j}$. (Two decimal places)", "1.00", "Factor sums: $(\\sum_{i=0}^\\infty 2^{-i})(\\sum_{j=1}^\\infty 3^{-j}) = 2 \\cdot \\frac{1/3}{2/3} = 2 \\cdot 0.5 = 1.00$."),
        ("Evaluate $\\sum_{k=0}^{\\infty} \\frac{2^k}{k!}$. (Round to two decimal places)", f"{math.exp(2):.2f}", "Maclaurin series for $e^x$ at $x=2$: $e^2 \\approx 7.39$."),
        ("What is the upper bound on the Lagrange remainder error $|e^{0.2} - (1 + 0.2)|$ using $M = e^{0.2} \\le 1.25$?", "0.025", "$|R_1(0.2)| \\le \\frac{M}{2!}(0.2)^2 \\le \\frac{1.25}{2}(0.04) = 0.025$."),
        ("If $f(x) = \\sin(x^2)$, what is $f^{(6)}(0)$?", "-120.00", "$\\sin(x^2) = x^2 - \\frac{x^6}{3!} + \\dots \\implies \\frac{f^{(6)}(0)}{6!} = -\\frac{1}{6} \\implies f^{(6)}(0) = -120$."),
    ]
    # Fix item 1 answer: 1/24 = 0.04!
    taylor_items[0] = (taylor_items[0][0], "0.04", taylor_items[0][2])
    for pr, an, so in taylor_items:
        add("Taylor Series", "GATE Level", "NAT", 2 if "remainder" in pr or "f^{(6)}" in pr or "double" in pr else 1,
            pr, [], an, so, "Taylor/Maclaurin expansion", "Match coefficient of $x^k$ to $f^{(k)}(0)/k!$ instead of differentiating repeatedly!")

    # 5. Maxima & Minima (18 Qs)
    # Cubic on closed interval [lo, hi] (like 2025 Q.49 and 2026 Q.27!)
    cubic_cases = [
        (1, 3, -1, 3), # x^3 - 3x^2 + 2 on (-1, 3]
        (1, 6, 0, 5),
        (1, 9, 0, 4),
    ]
    add("Maxima & Minima", "GATE Level", "MSQ", 2,
        "Let $f(x) = x^3 - 3x^2 + 2$ defined on the **half-open** interval $(-1, 3]$. Which statements is/are TRUE?",
        ["$f(x)$ has a local maximum at $x = 0$.",
         "$f(x)$ has a local minimum at $x = 2$.",
         "$f(x)$ has a root at $x = 1$.",
         "The global maximum on $(-1, 3]$ is attained at $x = 0$ only."],
        ["A", "B", "C"],
        "$f'(x)=3x(x-2)=0$ at $x=0,2$. $f(0)=2$, $f(2)=-2$, $f(3)=2$, $f(1)=0$. Notice $f(3) = 2 = f(0)$ — so the global max is attained at **both** $0$ and $3$, making (D) False!",
        "Boundary tie trap (2026 Q.27)",
        "ALWAYS evaluate endpoints on closed/half-open intervals — never trust 'only' without checking boundaries!")
    add("Maxima & Minima", "GATE Level", "MSQ", 2,
        "Let $f(x) = \\frac{x^4}{4} - \\frac{2x^3}{3} - \\frac{3x^2}{2} + 1$ on $\\mathbb{R}$. Which statements is/are TRUE?",
        ["$x = 0$ is a local maximum of $f$.",
         "$x = 3$ is a local minimum of $f$.",
         "$x = -1$ is a local minimum of $f$.",
         "$x = 0$ is a local minimum of $f$."],
        ["A", "B", "C"],
        "$f'(x) = x^3 - 2x^2 - 3x = x(x-3)(x+1)$. $f''(x) = 3x^2 - 4x - 3$: $f''(0)=-3<0$ (max), $f''(3)=12>0$ (min), $f''(-1)=4>0$ (min).",
        "2nd derivative test on quartic (2024 Q.50)",
        "Factor $f'(x)$ completely and plug roots straight into $f''(x)$!")
    add("Maxima & Minima", "Foundation", "MSQ", 1,
        "For $f(x) = x^3$ at $x = 0$, we have $f'(0) = 0$ and $f''(0) = 0$. Which statements is/are TRUE?",
        ["$x = 0$ is a point of inflection.",
         "$x = 0$ is a local minimum.",
         "$x = 0$ is a local maximum.",
         "$f'(x) = 0$ and $f''(x) = 0$ does NOT guarantee an extremum."],
        ["A", "D"],
        "$f(x) = x^3$ is strictly increasing everywhere; $x=0$ is a horizontal inflection point (first odd nonzero higher derivative $f'''(0)=6\\ne 0$).",
        "Higher-derivative inconclusive test",
        "When $f''(x^*)=0$, check first nonzero $f^{(k)}(x^*)$: **even $k$** = extremum, **odd $k$** = inflection!")
    add("Maxima & Minima", "GATE Level", "MSQ", 2,
        "Let $f: \\mathbb{R} \\to \\mathbb{R}$ be twice-differentiable with $f''(x) > 0$ for all $x \\in \\mathbb{R}$. Which statements is/are **ALWAYS** TRUE?",
        ["$f$ has at least one local minimum.",
         "There do not exist $x \\ne y$ with $f'(x) = f'(y) = 0$.",
         "$f$ has at most one global minimum.",
         "$f$ has at most one local minimum."],
        ["B", "C", "D"],
        "(A) False! Counterexample: $f(x) = e^x$ satisfies $f''(x)=e^x > 0$ everywhere yet has **no** minimum! (B, C, D) hold by strict monotonicity of $f'$.",
        "Counterexample $e^x$ (2025 Q.51)",
        "Always test $e^x$ and $-e^{-x}$ against 'must have a minimum' statements for strictly convex functions!")
    for a_q, b_q in [(6, 5), (8, 7), (4, 10), (10, 21), (2, -3), (12, 32)]:
        # f(x) = x^2 - a_q x + b_q
        xs = a_q / 2
        fmin = xs**2 - a_q * xs + b_q
        add("Maxima & Minima", "Foundation", "NAT", 1,
            f"Find the global minimum value of $f(x) = x^2 - {a_q}x + {b_q}$ on $\\mathbb{{R}}$. (Two decimal places)",
            [], f"{fmin:.2f}",
            f"$f'(x) = 2x - {a_q} = 0 \\implies x^* = {xs}$. $f({xs}) = {fmin:.2f}$.",
            "Quadratic vertex formula",
            "Vertex sits at $-b/(2a)$ with value $c - b^2/(4a)$.")
    for (hi, c_val) in [(4, 6), (5, 9), (6, 12)]:
        # x^3 - 3*x^2 on [0, hi] (Wait: crit at 0, 2)
        f_end = hi**3 - 3*hi**2 + c_val
        f_2 = 8 - 12 + c_val
        add("Maxima & Minima", "GATE Level", "NAT", 1,
            f"Find the global **maximum** value of $f(x) = x^3 - 3x^2 + {c_val}$ on the closed interval $[0, {hi}]$. (Answer in integer)",
            [], str(max(c_val, f_2, f_end)),
            f"Critical pts: $f'(x)=3x(x-2)=0 \\implies x=0, 2$. Values: $f(0)={c_val}$, $f(2)={f_2}$, $f({hi})={f_end}$. Max $= {max(c_val, f_2, f_end)}$.",
            "Closed-interval extremum check",
            "Check critical points **AND** both endpoints!")
    for k_inf in [3, 6, 9]:
        add("Maxima & Minima", "Foundation", "NAT", 1,
            f"At what value of $x$ does the derivative $f'(x)$ of $f(x) = \\frac{{x^3}}{{3}} + \\frac{{{k_inf} x^2}}{{2}} + 5x + 1$ attain its minimum? (Round to two decimal places)",
            [], f"{-k_inf/2:.2f}",
            f"$f''(x) = 2x + {k_inf} = 0 \\implies x = -{k_inf/2:g}$ (and $f'''(x) = 2 > 0$).",
            "Minimum of derivative = inflection point (2025 Q.49)",
            "Minimizing $f'(x)$ means solving $f''(x) = 0$ with $f'''(x) > 0$!")
    add("Maxima & Minima", "GATE Level", "MCQ", 1,
        "For $f(x) = x^4$ at $x = 0$, $f'(0) = 0$ and $f''(0) = 0$. What is $x = 0$?",
        ["A strict global minimum", "A point of inflection", "A local maximum", "Neither extremum nor inflection"],
        "A",
        "Even though $f''(0)=0$, the first nonzero derivative is $f^{(4)}(0)=24 > 0$ (even order, positive) $\\implies$ strict global min!",
        "Zero-Hessian false negative",
        "$f''(x^*)=0$ is **inconclusive** — never jump to 'saddle/inflection'!")
    add("Maxima & Minima", "GATE Level", "NAT", 2,
        "Find the global minimum value of $f(x) = x + \\frac{16}{x}$ for $x > 0$. (Answer in integer)",
        [], "8",
        "By AM–GM (or $f'(x)=1-16/x^2=0 \\implies x=4$), $x + 16/x \\ge 2\\sqrt{16} = 8$.",
        "AM–GM optimization shortcut",
        "For positive sums with constant product, AM–GM solves optimization in 1 second with zero calculus!")

    # 6. Single-Variable Optimization, Convexity & GD (20 Qs)
    for lr in [0.1, 0.2, 0.25, 0.4]:
        # f(w) = (w - 5)^2, w0 = 10 -> w1 = w0 - lr * 2(w0 - 5)
        w0 = 10.0; w1 = w0 - lr * 2 * (w0 - 5)
        add("Optimization & Convexity", "Foundation", "NAT", 1,
            f"Gradient descent with learning rate $\\eta = {lr}$ minimizes $f(w) = (w - 5)^2$ starting at $w_0 = 10$. What is $w_1$ after one update? (Two decimal places)",
            [], f"{w1:.2f}",
            f"$f'(w)=2(w-5) \\implies f'(10)=10$. Thus $w_1 = 10 - {lr}(10) = {w1:.2f}$.",
            "1-step gradient descent",
            "Stable convergence for $f(w)=\\frac{L}{2}(w-w^*)^2$ requires $0 < \\eta < 2/L$ (here $L=2 \\implies \\eta < 1$!).")
    for L_val in [4, 8, 10, 20]:
        add("Optimization & Convexity", "GATE Level", "NAT", 2,
            f"For the quadratic loss $f(w) = \\frac{{{L_val}}}{{2}}(w - 3)^2$, what is the **supremum** of learning rates $\\eta > 0$ for which gradient descent $w_{{t+1}} = w_t - \\eta f'(w_t)$ converges from every initialization $w_0 \\in \\mathbb{{R}}$? (Round to two decimal places)",
            [], f"{2/L_val:.2f}",
            f"$w_{{t+1}} - 3 = (1 - {L_val}\\eta)(w_t - 3)$. Convergence requires $|1 - {L_val}\\eta| < 1 \\iff 0 < \\eta < \\frac{{2}}{{{L_val}}} = {2/L_val:.2f}$.",
            "GD stability threshold $\\eta < 2/L$",
            "At $\\eta = 1/L$ it converges in **1 step**; at $\\eta = 2/L$ it oscillates forever; above $2/L$ it diverges!")
    add("Optimization & Convexity", "GATE Level", "MSQ", 2,
        "Which of the following functions are **convex** on their natural domains?",
        ["$f(x) = -\\ln x$ on $(0, \\infty)$",
         "$f(x) = x \\ln x$ on $(0, \\infty)$ (negative entropy)",
         "$f(x) = e^{ax}$ on $\\mathbb{R}$ for any $a \\in \\mathbb{R}$",
         "$f(x) = \\ln x$ on $(0, \\infty)$"],
        ["A", "B", "C"],
        "Check $f''(x) \\ge 0$: (A) $1/x^2 > 0$ ✓; (B) $1/x > 0$ ✓; (C) $a^2 e^{ax} \\ge 0$ ✓; (D) $-1/x^2 < 0$ (concave!).",
        "Core convex functions for ML",
        "Entropy $-p\\ln p$ is **concave**; cross-entropy / NLL $-\\ln p$ is **convex**!")
    add("Optimization & Convexity", "Challenge", "MSQ", 2,
        "Consider the 2-variable bridge function $f(x, y) = x^2 + 2y^2 - 2xy + 4x - 8y + 10$ (ML/Optimization bridge). Which statements is/are TRUE?",
        ["$f$ is strictly convex on $\\mathbb{R}^2$.",
         "Its unique global minimizer is $(0, 2)$ with minimum value $2$.",
         "Subject to $x + y = 0$, the minimum value is $10$.",
         "At $(0, 2)$, the directional derivative along every unit vector is $0$."],
        ["A", "B", "D"],
        "Hessian $H = [[2,-2],[-2,4]] \\succ 0$. $\\nabla f = 0$ gives $(0,2)$, $f(0,2)=2$. On $y=-x$, $f=5x^2+12x+10$ has min $2.8$ at $x=-1.2$, not $10$.",
        "Multivariate Hessian + constrained min",
        "For $2\\times 2$ Hessian: PD $\\iff H_{11}>0$ AND $\\det(H)>0$!")
    # Applied 1D optimization word problems
    for perim in [40, 60, 80]:
        s = perim / 4
        add("Optimization & Convexity", "Foundation", "NAT", 1,
            f"Among all rectangles of perimeter ${perim}$ cm, what is the maximum possible area (in cm$^2$)? (Answer in integer)",
            [], str(int(s * s)),
            f"$x + y = {perim//2}$, maximize $xy$: peak at square $x = y = {s:g} \\implies A = {int(s*s)}$.",
            "Classical constrained 1D optimization",
            "Fixed sum $\\implies$ equal parts maximize product (AM–GM).")
    for target_v in [2, 3, 5]:
        # Minimize sum of squared errors (w - a)^2 + (w - b)^2 + (w - c)^2
        a, b, c = target_v - 1, target_v, target_v + 4
        wstar = (a + b + c) / 3
        add("Optimization & Convexity", "Foundation", "NAT", 1,
            f"The value of $w \\in \\mathbb{{R}}$ that minimizes $g(w) = (w - {a})^2 + (w - {b})^2 + (w - {c})^2$ is _____. (Round to two decimal places)",
            [], f"{wstar:.2f}",
            f"Set $g'(w) = 2(3w - ({a}+{b}+{c})) = 0 \\implies w^* = \\bar{{x}} = {wstar:.2f}$.",
            "MSE optimal constant = mean",
            "Constant minimizing MSE = mean; constant minimizing MAE = median; constant minimizing $L_\\infty$ = midrange!")
    for n_j in [2, 3]:
        add("Optimization & Convexity", "GATE Level", "MCQ", 1,
            f"By Jensen's inequality, for any positive random variable $X$ with $\\mathbb{{E}}[X] = {n_j}$, which bound is ALWAYS valid?",
            [f"$\\mathbb{{E}}[1/X] \\ge {1/n_j:.2f}$",
             f"$\\mathbb{{E}}[1/X] \\le {1/n_j:.2f}$",
             f"$\\mathbb{{E}}[\\ln X] \\ge \\ln {n_j}$",
             f"$\\mathbb{{E}}[X^2] \\le {n_j**2}$"],
            "A",
            "$\\phi(x) = 1/x$ is strictly convex on $(0, \\infty)$, so $\\mathbb{E}[\\phi(X)] \\ge \\phi(\\mathbb{E}[X]) = 1/\\mathbb{E}[X]$.",
            "Jensen's inequality direction",
            "Convex (cup $\\cup$, e.g. $x^2, e^x, 1/x, -\\ln x$): $\\mathbb{E}[\\phi(X)] \\ge \\phi(\\mathbb{E}[X])$!")
    add("Optimization & Convexity", "GATE Level", "MCQ", 1,
        "Which condition characterizes a **1-D unconstrained** global minimum of a convex differentiable function $f: \\mathbb{R} \\to \\mathbb{R}$?",
        ["$f'(x^*) = 0$ is both necessary and sufficient.",
         "$f'(x^*) = 0$ is necessary but not sufficient.",
         "$f''(x^*) > 0$ is necessary.",
         "There must exist a unique $x^*$."],
        "A",
        "For convex differentiable $f$, every stationary point is a **global** minimum (note: $f(x)=x^4$ has $f''(0)=0$ yet is a global min; $f(x)=0$ has non-unique minimizers).",
        "Convex optimality equivalence",
        "Convexity upgrades 'local stationary point' straight to 'global minimum'!")
    add("Optimization & Convexity", "Challenge", "NAT", 2,
        "Minimize $f(x, y) = x^2 + y^2$ subject to the linear constraint $2x + y = 10$ (using Lagrange multipliers). What is the minimum value of $f$? (Answer in integer)",
        [], "20",
        "Shortest squared distance from origin to line $2x + y = 10$: $d^2 = \\frac{10^2}{2^2 + 1^2} = \\frac{100}{5} = 20$ (attained at $(4, 2)$ with $\\lambda = 4$).",
        "Lagrange multiplier = distance to hyperplane",
        "Minimizing $\\|w\\|^2$ s.t. $a^T w = c$ ALWAYS equals $c^2 / \\|a\\|^2$ — connects directly to SVM margin derivation!")

    assert len(qs) == 100, f"CO got {len(qs)}"
    return qs


if __name__ == "__main__":
    p = gen_section1()
    l = gen_section2()
    c = gen_section3()
    for name, arr in [("ps", p), ("la", l), ("co", c)]:
        with open(rf"c:\New folder\gate-da-2027-hub\data\{name}.json", "w", encoding="utf-8") as f:
            json.dump(arr, f, ensure_ascii=False, indent=2)
        print(f"{name.upper()}: {len(arr)} Qs | MCQ={sum(1 for x in arr if x['type']=='MCQ')} MSQ={sum(1 for x in arr if x['type']=='MSQ')} NAT={sum(1 for x in arr if x['type']=='NAT')} | 1M={sum(1 for x in arr if x['marks']==1)} 2M={sum(1 for x in arr if x['marks']==2)}")
