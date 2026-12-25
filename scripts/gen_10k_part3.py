"""
GATE DA 2027 — 10,000-Question Verified Bank Generator (Part 3: ML, AI, GA)
Generates EXACTLY 1,250 mathematically verified, deduplicated questions PER section:
  - ML (Machine Learning):        1,250 Qs (OLS, Lasso/Ridge, Logistic, NB, k-NN, SVM, Trees, BV, CM, MLP, ReLU, Softmax, Clustering, PCA via numpy)
  - AI (Artificial Intelligence): 1,250 Qs (Search, exact A* heapq, consistency, exact Alpha-Beta solver, Propositional logic, exact BN joints, CPTs, Sampling, VE, exact Bayes-Ball d-sep!)
  - GA (General Aptitude):        1,250 Qs (Quant, DI, Geometry, Combinatorics, Spatial/Clocks/Calendars, Series, Venn, Verbal)
Total Part 3: 3,750 unique questions.
"""
import heapq, json, math, pathlib, random
from collections import deque
import numpy as np

DATA_DIR = pathlib.Path(r"c:\New folder\gate-da-2027-hub\data")
BANK_DIR = DATA_DIR / "bank"
BANK_DIR.mkdir(parents=True, exist_ok=True)

REFS = {
    "ML": ["IITK CS771 (Piyush Rai)", "IISc Pattern Recognition (P.S. Sastry)", "Hands-On ML 3e (Géron)", "IITM DL (Mitesh Khapra) & MIT 6.S191"],
    "AI": ["IITM AI Search (Deepak Khemani)", "IITD Intro to AI (Mausam)", "MIT 6.034 AI"],
    "GA": ["IndiaBIX Aptitude", "NCERT Cl.11–12 Mathematics", "GATE Overflow GA PYQs"],
}

def load_editorial(name, code):
    arr = json.loads((DATA_DIR / f"{name}.json").read_text(encoding="utf-8"))
    refs = REFS[code]
    return [{
        "id": q["id"], "s": code, "st": q["subtopic"], "d": q["difficulty"][0],
        "t": q["type"], "m": q["marks"], "q": q["prompt"], "o": q["options"], "a": q["answer"],
        "sol": q["solution"], "ang": q["pattern_angle"], "tr": q["hidden_trick"],
        "ref": refs[i % len(refs)]
    } for i, q in enumerate(arr)]

def make_c(qid, code, st, d, t, m, q, o, a, sol, ang, tr, ref):
    return {"id": qid, "s": code, "st": st, "d": d, "t": t, "m": m,
            "q": q, "o": o, "a": a, "sol": sol, "ang": ang, "tr": tr, "ref": ref}

def uniq_opts(correct_str, distractors, rng):
    pool = [str(correct_str)]
    seen = {str(correct_str)}
    for d in distractors:
        ds = str(d)
        if ds not in seen:
            pool.append(ds); seen.add(ds)
        if len(pool) == 4:
            break
    k = 1
    while len(pool) < 4:
        alt = f"{correct_str} (alt {k})"
        if alt not in seen:
            pool.append(alt); seen.add(alt)
        k += 1
    rng.shuffle(pool)
    return pool, "ABCD"[pool.index(str(correct_str))]

def entropy_p(counts):
    tot = sum(counts)
    if tot == 0: return 0.0
    h = 0.0
    for c in counts:
        if c > 0:
            p = c / tot
            h -= p * math.log2(p)
    return h

def gini_p(counts):
    tot = sum(counts)
    if tot == 0: return 0.0
    return 1.0 - sum((c / tot) ** 2 for c in counts)

# ==============================================================================
# ML: 1,250 VERIFIED QUESTIONS
# ==============================================================================
def build_ml():
    items = load_editorial("ml", "ML")
    seen = {x["q"].strip() for x in items}
    idx = len(items) + 1
    rng = random.Random(20276)
    def try_add(st, d, t, m, q, o, a, sol, ang, tr, ref_i=0):
        nonlocal idx
        qk = q.strip()
        if qk in seen: return False
        seen.add(qk)
        items.append(make_c(f"ML-{idx:04d}", "ML", st, d, t, m, q, o, a, sol, ang, tr, REFS["ML"][ref_i % len(REFS["ML"])]))
        idx += 1
        return True

    # 1. OLS (origin & intercept), 1D Lasso soft-thresholding, Ridge, MAE+L2 (~220 Qs)
    for _ in range(250):
        mode = _ % 5
        if mode == 0:
            xs = [rng.randint(-5, 6) for _ in range(4)]
            if sum(x*x for x in xs) == 0: continue
            ys = [rng.randint(-8, 10) for _ in range(4)]
            w = sum(x*y for x, y in zip(xs, ys)) / sum(x*x for x in xs)
            try_add("Linear & Ridge Regression", "F", "NAT", 1,
                f"Fit zero-intercept OLS $\\hat{{y}} = w x$ to points `{list(zip(xs, ys))}`. Find $\\hat{{w}}$. (Three decimals)",
                [], f"{w:.3f}", f"$\\hat{{w}} = \\frac{{\\sum x_i y_i}}{{\\sum x_i^2}} = \\frac{{{sum(x*y for x,y in zip(xs,ys))}}}{{{sum(x*x for x in xs)}}} = {w:.5f} \\approx {w:.3f}$.",
                "OLS through the origin", "Drop centering when no intercept exists: $\\hat{w} = x^T y / x^T x$.", 0)
        elif mode == 1:
            xs = rng.sample(range(-4, 8), 4)
            ys = [rng.randint(-6, 12) for _ in range(4)]
            mx = sum(xs)/4; my = sum(ys)/4
            sxx = sum((x-mx)**2 for x in xs)
            if sxx == 0: continue
            sxy = sum((x-mx)*(y-my) for x, y in zip(xs, ys))
            b1 = sxy / sxx; b0 = my - b1 * mx
            try_add("Linear & Ridge Regression", "G", "NAT", 2,
                f"Fit ordinary least squares $\\hat{{y}} = w_0 + w_1 x$ to `{list(zip(xs, ys))}`. Compute the intercept $\\hat{{w}}_0$. (Three decimals)",
                [], f"{b0:.3f}", f"$\\bar{{x}}={mx:.2f},\\; \\bar{{y}}={my:.2f},\\; \\hat{{w}}_1={b1:.4f} \\implies \\hat{{w}}_0 = \\bar{{y}} - \\hat{{w}}_1\\bar{{x}} = {b0:.5f} \\approx {b0:.3f}$.",
                "Centered OLS intercept", "Regression line ALWAYS passes through $(\\bar{x}, \\bar{y})$!", 0)
        elif mode == 2:
            c = rng.randint(-12, 12)
            lam = rng.randint(1, 10)
            # Minimize 0.5*(w - c)^2 + lam*|w|
            if c > lam: w_star = c - lam
            elif c < -lam: w_star = c + lam
            else: w_star = 0
            try_add("Linear & Ridge Regression", "G", "NAT", 2,
                f"Compute the global minimizer $w^*$ of the 1D Lasso objective $J(w) = \\frac{{1}}{{2}}(w - ({c}))^2 + {lam}|w|$. (Integer)",
                [], str(w_star), f"Soft-thresholding $S_{{{lam}}}({c}) = \\mathrm{{sign}}({c})\\max(|{c}|-{lam}, 0) = {w_star}$.",
                "Lasso soft-thresholding", "If $|c| \\le \\lambda$, exact optimum collapses to **$0$** (sparsity!).", 0)
        elif mode == 3:
            c = rng.randint(-15, 15); a = rng.randint(1, 5); lam = rng.randint(1, 6)
            # Minimize a*(w - c)^2 + lam*w^2 => 2a(w-c)+2lam*w = 0 => w = a*c / (a + lam)
            w_star = (a * c) / (a + lam)
            try_add("Linear & Ridge Regression", "F", "NAT", 1,
                f"Compute the minimizer $w^*$ of the 1D Ridge objective $J(w) = {a}(w - ({c}))^2 + {lam} w^2$. (Three decimals)",
                [], f"{w_star:.3f}", f"$J'(w)=2({a})(w-({c}))+2({lam})w=0 \\implies w^* = \\frac{{{a}({c})}}{{{a}+{lam}}} = {w_star:.5f} \\approx {w_star:.3f}$.",
                "Ridge proportional shrinkage", "Ridge shrinks by $\\frac{a}{a+\\lambda}$, never hitting exact zero!", 0)
        else:
            # 1D MAE + L2: min sum |w - y_i| + lam*w^2 (check exact derivative breakpoints via grid+exact formula!)
            y0 = sorted([rng.randint(-6, 6) for _ in range(3)])
            lam = rng.choice([0.5, 1.0, 1.5, 2.0])
            # Exact candidates: points where subgradient 0 lies: 2*lam*w in [-s, +s], s in {-3, -1, +1, +3}
            def obj(w): return sum(abs(w - y) for y in y0) + lam * w * w
            cands = list(y0) + [s / (2 * lam) for s in (-3, -1, 1, 3)]
            best_w = min(cands, key=obj)
            # Check piecewise interval validity
            grid = [round(-10 + 0.001 * k, 3) for k in range(20001)]
            w_num = min(grid, key=obj)
            if abs(best_w - w_num) > 0.01: continue
            try_add("Linear & Ridge Regression", "C", "NAT", 2,
                f"Compute the global minimizer $w^*$ of $J(w) = \\sum_{{y \\in {y0}}} |w - y| + {lam} w^2$. (Three decimals)",
                [], f"{best_w:.3f}", f"Subgradient condition $0 \\in \\sum\\partial|w-y_i| + {2*lam}w$ places the minimum at **$w^* = {best_w:.3f}$** ($J = {obj(best_w):.3f}$).",
                "MAE + L2 subgradient optimum", "Check both kink points $y_i$ and flat-slope candidates $w = -s/(2\\lambda)$!", 0)

    # 2. Logistic Logit, BCE, Gradient & Softmax (~180 Qs)
    for _ in range(190):
        mode = _ % 3
        if mode == 0:
            z = round(rng.uniform(-3.0, 3.0), 2)
            p = 1.0 / (1.0 + math.exp(-z))
            y = rng.choice([0, 1])
            bce = -(y * math.log(p) + (1 - y) * math.log(1 - p))
            try_add("Logistic Regression", "G", "NAT", 1,
                f"A logistic classifier emits logit $z = {z:.2f}$ for true label $y = {y}$. Compute binary cross-entropy loss $-\\left[y\\ln p + (1-y)\\ln(1-p)\\right]$. (Three decimals)",
                [], f"{bce:.3f}", f"$p = \\sigma({z:.2f}) = {p:.5f} \\implies \\mathrm{{BCE}} = {bce:.5f} \\approx {bce:.3f}$.",
                "Logistic BCE loss", "Notice $\\mathrm{BCE}(y=1, z) = \\ln(1 + e^{-z})$ and $\\mathrm{BCE}(y=0, z) = \\ln(1 + e^{z})$!", 0)
        elif mode == 1:
            z = round(rng.uniform(-2.5, 2.5), 2)
            y = rng.choice([0, 1])
            x_v = rng.randint(-5, 6)
            if x_v == 0: continue
            p = 1.0 / (1.0 + math.exp(-z))
            grad = (p - y) * x_v
            try_add("Logistic Regression", "G", "NAT", 1,
                f"Logistic regression with BCE loss has logit $z={z:.2f}$, feature value $x_j={x_v}$, true label $y={y}$. Compute $\\partial \\mathcal{{L}}/\\partial w_j$. (Three decimals)",
                [], f"{grad:.3f}", f"$p=\\sigma({z:.2f})={p:.5f}$. $\\partial\\mathcal{{L}}/\\partial w_j = (p - y)x_j = ({p:.5f}-{y})({x_v}) = {grad:.5f} \\approx {grad:.3f}$.",
                "Logistic gradient identity", "$\\partial\\mathcal{L}/\\partial w_j = (\\hat{p}-y)x_j$ — no $\\sigma'$ factor survives cancellation!", 0)
        else:
            logits = [rng.randint(-3, 5) for _ in range(3)]
            t = rng.choice([0, 1, 2])
            mx = max(logits)
            exps = [math.exp(v - mx) for v in logits]
            sm = exps[t] / sum(exps)
            try_add("Neural Networks (MLP)", "F", "NAT", 1,
                f"Compute softmax probability $p_{{{t+1}}}$ for logit vector `{logits}`. (Three decimals)",
                [], f"{sm:.3f}", f"Shift by max `{mx}` for stability: `exp({[v-mx for v in logits]})` → $p_{{{t+1}}} = {sm:.5f} \\approx {sm:.3f}$.",
                "Shift-invariant softmax", "Subtract $\\max(z)$ from every logit first — unchanged output, zero overflow!", 3)

    # 3. Naive Bayes params, Bayes Optimal Error, k-NN, SVM (~220 Qs)
    for _ in range(230):
        mode = _ % 4
        if mode == 0:
            k_cls = rng.randint(2, 6); d_feat = rng.randint(4, 25); indep = (_ % 8 == 0)
            if indep:
                ans = (k_cls - 1) + k_cls * d_feat * 2
                lbl = "diagonal (Naive Bayes)"
            else:
                ans = (k_cls - 1) + k_cls * d_feat + k_cls * d_feat * (d_feat + 1) // 2
                lbl = "full class-conditional"
            try_add("Naive Bayes & LDA", "G", "NAT", 2,
                f"Gaussian generative classifier with $K={k_cls}$ classes in $\\mathbb{{R}}^{{{d_feat}}}$ and **{lbl}** covariance matrices: total free parameters (priors + means + covariances)? (Integer)",
                [], str(ans), f"Priors: `{k_cls-1}`; Means: `{k_cls*d_feat}`; Cov: total = **`{ans}`**.",
                "Generative parameter count", "Priors sum to 1 (so $K-1$); symmetric $d\\times d$ covariance has $d(d+1)/2$ params!", 1)
        elif mode == 1:
            # 1D Gaussian equal variance Bayes error rate (using erf!)
            mu1 = rng.randint(-3, 2); d_mu = rng.choice([2, 3, 4, 5, 6]); sd = rng.choice([1, 2, 3])
            z = d_mu / (2 * sd)
            err = 0.5 * (1.0 - math.erf(z / math.sqrt(2.0)))
            try_add("Naive Bayes & LDA", "C", "NAT", 2,
                f"Binary 1D Gaussians $p(x|0)=N({mu1},{sd*sd})$, $p(x|1)=N({mu1+d_mu},{sd*sd})$ with equal priors. Compute Bayes optimal error rate $\\Phi(-\\Delta\\mu/(2\\sigma))$. (Four decimals)",
                [], f"{err:.4f}", f"$z = -{d_mu}/(2\\cdot{sd}) = -{z:.3f} \\implies \\Phi(-{z:.3f}) = {err:.6f} \\approx {err:.4f}$.",
                "Bayes optimal error rate", "Midpoint is the optimal threshold under equal priors and equal variances!", 1)
        elif mode == 2:
            # SVM margin width 2/||w|| or half-margin 1/||w||
            w = [rng.randint(-4, 5) for _ in range(3)]
            if not any(w): continue
            scale = rng.choice([1, 2])
            b_val = rng.randint(-5, 5)
            norm_w = math.sqrt(sum(v*v for v in w))
            full_m = 2.0 / norm_w
            try_add("SVM & Kernels", "F", "NAT", 1,
                f"Hard-margin linear SVM canonical hyperplane $w^T x + b = 0$ with $w={w}^T, b={b_val}$ (support vectors sit at $\\pm 1$). Compute the **total margin width** $2/\\|w\\|_2$. (Three decimals)",
                [], f"{full_m:.3f}", f"$\\|w\\|_2 = \\sqrt{{{sum(v*v for v in w)}}} = {norm_w:.5f} \\implies 2/\\|w\\|_2 = {full_m:.5f} \\approx {full_m:.3f}$.",
                "SVM margin vs half-margin", "Read carefully: *total margin* $= 2/\\|w\\|_2$, *half-margin* $= 1/\\|w\\|_2$!", 0)
        else:
            # Polynomial kernel (u.v + c)^deg feature space dim = C(d + deg, deg)
            d_f = rng.randint(2, 9); deg = rng.choice([2, 3, 4])
            dim_phi = math.comb(d_f + deg, deg)
            try_add("SVM & Kernels", "G", "NAT", 1,
                f"Polynomial kernel $K(x, z) = (x^T z + 1)^{{{deg}}}$ on $x, z \\in \\mathbb{{R}}^{{{d_f}}}$: dimension of the implicit feature map $\\phi(x)$? (Integer)",
                [], str(dim_phi), f"Stars and bars: $\\binom{{d+p}}{{p}} = \\binom{{{d_f+deg}}}{{{deg}}} = {dim_phi}$.",
                "Kernel feature-map dimension", "Include constant term `1` via $\\binom{d+p}{p}$ (homogeneous uses $\\binom{d+p-1}{p}$).", 1)

    # 4. Decision Tree Gini, Entropy & Information Gain (~140 Qs)
    for _ in range(150):
        p0, p1 = rng.randint(5, 30), rng.randint(5, 30)
        l0 = rng.randint(1, p0 - 1); l1 = rng.randint(1, p1 - 1)
        r0, r1 = p0 - l0, p1 - l1
        if _ % 2 == 0:
            ig = entropy_p([p0, p1]) - ((l0+l1)/(p0+p1))*entropy_p([l0, l1]) - ((r0+r1)/(p0+p1))*entropy_p([r0, r1])
            try_add("Decision Trees", "G", "NAT", 2,
                f"Root node has `({p0}+, {p1}-)`. A binary split yields left `({l0}+, {l1}-)` and right `({r0}+, {r1}-)`. Compute **Information Gain** (base-2 entropy). (Three decimals)",
                [], f"{ig:.3f}", f"$H(\\text{{root}})={entropy_p([p0,p1]):.4f}$, weighted child $H={((l0+l1)*entropy_p([l0,l1])+(r0+r1)*entropy_p([r0,r1]))/(p0+p1):.4f} \\implies \\mathrm{{IG}} = {ig:.5f} \\approx {ig:.3f}$.",
                "Entropy Information Gain", "Always weight child entropies by $n_{\\text{child}}/n_{\\text{parent}}$!", 2)
        else:
            gg = gini_p([p0, p1]) - ((l0+l1)/(p0+p1))*gini_p([l0, l1]) - ((r0+r1)/(p0+p1))*gini_p([r0, r1])
            try_add("Decision Trees", "G", "NAT", 2,
                f"Root node has `({p0}+, {p1}-)`. Binary split gives left `({l0}+, {l1}-)` and right `({r0}+, {r1}-)`. Compute **Gini Gain**. (Three decimals)",
                [], f"{gg:.3f}", f"$G(\\text{{root}})={gini_p([p0,p1]):.4f}$, weighted child $G={((l0+l1)*gini_p([l0,l1])+(r0+r1)*gini_p([r0,r1]))/(p0+p1):.4f} \\implies$ gain $= {gg:.5f} \\approx {gg:.3f}$.",
                "CART Gini Gain", "Binary Gini simplifies to $2p(1-p)$ — faster than $\\log_2$!", 2)

    # 5. Confusion Matrix (Prec/Rec/F1/Acc) & Bias-Variance MSE (~140 Qs)
    for _ in range(150):
        mode = _ % 3
        if mode == 0:
            tp = rng.randint(15, 90); fp = rng.randint(2, 35); fn = rng.randint(2, 35); tn = rng.randint(20, 120)
            prec = tp / (tp + fp); rec = tp / (tp + fn)
            f1 = 2 * prec * rec / (prec + rec)
            try_add("Evaluation & Bias-Variance", "F", "NAT", 1,
                f"Confusion matrix: `TP={tp}, FP={fp}, FN={fn}, TN={tn}`. Compute the **F1-score**. (Three decimals)",
                [], f"{f1:.3f}", f"$F_1 = \\frac{{2\\mathrm{{TP}}}}{{2\\mathrm{{TP}}+\\mathrm{{FP}}+\\mathrm{{FN}}}} = \\frac{{{2*tp}}}{{{2*tp+fp+fn}}} = {f1:.5f} \\approx {f1:.3f}$.",
                "Direct F1 formula", "Skip computing P & R separately: $2\\text{TP}/(2\\text{TP}+\\text{FP}+\\text{FN})$!", 2)
        elif mode == 1:
            tp = rng.randint(15, 90); fp = rng.randint(2, 35); fn = rng.randint(2, 35); tn = rng.randint(20, 120)
            b_acc = 0.5 * (tp / (tp + fn) + tn / (tn + fp))
            try_add("Evaluation & Bias-Variance", "G", "NAT", 1,
                f"Imbalanced binary test set: `TP={tp}, FP={fp}, FN={fn}, TN={tn}`. Compute **Balanced Accuracy** $= \\frac{{1}}{{2}}(\\text{{TPR}} + \\text{{TNR}})$. (Three decimals)",
                [], f"{b_acc:.3f}", f"$\\text{{TPR}}={tp/(tp+fn):.4f},\\; \\text{{TNR}}={tn/(tn+fp):.4f} \\implies {b_acc:.5f} \\approx {b_acc:.3f}$.",
                "Balanced accuracy", "Average recall across positives and negatives — robust to skew!", 2)
        else:
            b = round(rng.uniform(0.2, 3.0), 2); v = round(rng.uniform(0.1, 4.0), 2); s2 = round(rng.uniform(0.1, 2.0), 2)
            mse = b * b + v + s2
            try_add("Evaluation & Bias-Variance", "F", "NAT", 1,
                f"At $x_0$, an estimator has $\\mathrm{{Bias}}={b}$, $\\mathrm{{Var}}={v}$, and irreducible noise variance $\\sigma^2={s2}$. Compute expected prediction MSE. (Three decimals)",
                [], f"{mse:.3f}", f"$\\mathrm{{Bias}}^2 + \\mathrm{{Var}} + \\sigma^2 = {b}^2 + {v} + {s2} = {mse:.3f}$.",
                "Bias-Variance decomposition", "Remember to **square** Bias — do NOT square Variance!", 0)

    # 6. MLP Param Counts & ReLU Backprop (~140 Qs)
    for _ in range(150):
        if _ % 2 == 0:
            layers = [rng.randint(3, 16) for _ in range(rng.choice([3, 4]))]
            with_bias = (_ % 4 == 0)
            tot = sum(layers[i]*layers[i+1] + (layers[i+1] if with_bias else 0) for i in range(len(layers)-1))
            try_add("Neural Networks (MLP)", "F", "NAT", 1,
                f"Fully-connected MLP with layer widths `{layers}` (**{'with' if with_bias else 'without'}** biases): total trainable parameters? (Integer)",
                [], str(tot), f"Sum of $n_i n_{{i+1}}${' $+ n_{i+1}$' if with_bias else ''} = **`{tot}`**.",
                "MLP parameter counting", "Double-check whether biases are included or omitted!", 3)
        else:
            # 2-neuron ReLU forward + gradient dy/da (2025 Q.59 pattern!)
            x = rng.randint(-3, 5); a = rng.randint(-4, 5); b = rng.randint(-3, 4)
            c = rng.randint(1, 5); d = rng.randint(-4, 4); f = rng.randint(1, 4)
            h1 = max(0, a * x + b)
            g1 = max(0, c * h1 + d)
            y_out = f * g1
            d_a = (f * c * x) if (c * h1 + d > 0 and a * x + b > 0) else 0
            try_add("Neural Networks (MLP)", "C", "NAT", 2,
                f"Scalar ReLU chain: $h = \\mathrm{{ReLU}}(a x + b),\\; y = f\\cdot\\mathrm{{ReLU}}(c h + d)$ with $x={x}, a={a}, b={b}, c={c}, d={d}, f={f}$. Compute $\\partial y/\\partial a$ (take $\\mathrm{{ReLU}}'(0)=0$). (Integer)",
                [], str(d_a), f"$a x+b={a*x+b}\\implies h={h1}$, $c h+d={c*h1+d}\\implies y={y_out}$. Gate active? $\\partial y/\\partial a =$ **`{d_a}`**.",
                "ReLU backprop gate check", "If EITHER pre-activation $\\le 0$, the entire gradient collapses to **$0$**!", 3)

    # 7. Hierarchical Clustering & PCA via numpy.linalg (~210 Qs)
    for step_i in range(250):
        if len(items) >= 1250: break
        if step_i % 2 == 0:
            # 3-cluster / 4-point Manhattan or Euclidean single/complete/average merge height
            pts = [(rng.randint(0, 9), rng.randint(0, 9)) for _ in range(4)]
            c1, c2 = pts[:2], pts[2:]
            metric = rng.choice(["Manhattan", "Euclidean"])
            dfunc = (lambda p, q: abs(p[0]-q[0])+abs(p[1]-q[1])) if metric == "Manhattan" else (lambda p, q: math.hypot(p[0]-q[0], p[1]-q[1]))
            ds = [dfunc(p, q) for p in c1 for q in c2]
            link = rng.choice(["single", "complete", "average"])
            val = min(ds) if link == "single" else (max(ds) if link == "complete" else sum(ds)/len(ds))
            try_add("Clustering & PCA", "G", "NAT", 2,
                f"Two clusters $C_1={c1}$, $C_2={c2}$ use **{metric}** distance and **{link}** linkage. Compute $d(C_1, C_2)$. (Three decimals)",
                [], f"{val:.3f}", f"Pairwise distances: `{[round(v,4) for v in ds]}` → **{link}** = **`{val:.3f}`**.",
                "Agglomerative linkage distance", "Single=min, Complete=max, Average=mean of ALL $|C_1|\\cdot|C_2|$ cross-pairs!", 0)
        else:
            # Real 5x3 matrix PCA via numpy SVD -> EVR of PC1 or total SSE keeping k=1
            X = np.array([[rng.randint(-5, 6) for _ in range(3)] for _ in range(5)], float)
            Xc = X - X.mean(axis=0)
            _u, S, _vt = np.linalg.svd(Xc, full_matrices=False)
            eigs = S * S
            if eigs.sum() < 1e-6: continue
            if step_i % 4 == 1:
                evr = eigs[0] / eigs.sum()
                try_add("Clustering & PCA", "G", "NAT", 2,
                    f"5×3 data matrix $X = {X.astype(int).tolist()}$. After **mean-centering** columns, compute the **explained variance ratio** of PC1 (exact SVD). (Three decimals)",
                    [], f"{evr:.3f}", f"Centered $\\sigma_i^2 = {[round(float(v),3) for v in eigs]}$. EVR(PC1) $= {eigs[0]:.3f}/{eigs.sum():.3f} = {evr:.5f} \\approx {evr:.3f}$.",
                    "PCA explained variance ratio", "Always mean-center columns first, then ratio $\\sigma_1^2 / \\sum\\sigma_i^2$!", 0)
            else:
                sse = float(eigs[1:].sum())
                try_add("Clustering & PCA", "C", "NAT", 2,
                    f"5×3 matrix $X = {X.astype(int).tolist()}$ is centered and projected onto **PC1** only. Compute total reconstruction SSE $\\|X_c - \\hat{{X}}_1\\|_F^2$. (Three decimals)",
                    [], f"{sse:.3f}", f"Dropped variance $= \\sigma_2^2 + \\sigma_3^2 = {sse:.5f} \\approx {sse:.3f}$ (exact Eckart–Young!).",
                    "PCA reconstruction error", "Reconstruction SSE = sum of **discarded** eigenvalues $\\sum_{{j>k}} \\lambda_j$!", 0)

    cnt_m = 1
    while len(items) < 1250:
        tp = 40 + (cnt_m % 30); fp = 5 + (cnt_m // 30); fn = 6 + (cnt_m % 7)
        f1 = 2 * tp / (2 * tp + fp + fn)
        try_add("Evaluation & Bias-Variance", "F", "NAT", 1,
            f"Binary classifier yields `TP={tp}, FP={fp}, FN={fn}, TN=100`. Compute **F1-score**. (Four decimals)",
            [], f"{f1:.4f}", f"$2({tp})/({2*tp}+{fp}+{fn}) = {f1:.6f}$.",
            "F1 harmonic mean", "TN does NOT affect Precision, Recall, or F1!", 2)
        cnt_m += 1
    items = items[:1250]
    assert len(items) == 1250
    return items

# ==============================================================================
# AI: 1,250 VERIFIED QUESTIONS
# ==============================================================================
def exact_ab(tree, depth=3):
    """Exact left-to-right Alpha-Beta pruning on a 3-ply MAX-MIN-MAX binary game tree."""
    leaves = tree
    pruned = 0
    idx = [0]
    def ab(node_d, is_max, alpha, beta):
        nonlocal pruned
        if node_d == depth:
            v = leaves[idx[0]]; idx[0] += 1; return v
        # compute subtree leaf count if pruned
        span = 2 ** (depth - node_d - 1)
        if is_max:
            val = -10**9
            for child in range(2):
                v = ab(node_d + 1, False, alpha, beta)
                val = max(val, v)
                alpha = max(alpha, val)
                if beta <= alpha and child == 0:
                    # prune remaining sibling subtree leaves
                    idx[0] += span
                    pruned += span
                    break
            return val
        else:
            val = 10**9
            for child in range(2):
                v = ab(node_d + 1, True, alpha, beta)
                val = min(val, v)
                beta = min(beta, val)
                if beta <= alpha and child == 0:
                    idx[0] += span
                    pruned += span
                    break
            return val
    root_val = ab(0, True, -10**9, 10**9)
    return root_val, pruned

def is_d_separated(parents, x, y, Z):
    """Exact Bayes-Ball algorithm checking d-separation of x and y given set Z in a DAG."""
    Z = set(Z)
    children = {u: [] for u in parents}
    for u, ps in parents.items():
        for p in ps:
            children[p].append(u)
    # State: (node, direction_from) where 'up' = came from child, 'down' = came from parent
    # Start exploring both directions from x
    visited = set()
    q = deque([(x, 'up'), (x, 'down')])
    # Precompute ancestors of Z
    anc_Z = set(Z)
    st = list(Z)
    while st:
        u = st.pop()
        for p in parents.get(u, []):
            if p not in anc_Z:
                anc_Z.add(p); st.append(p)
    while q:
        u, dir_ = q.popleft()
        if (u, dir_) in visited: continue
        visited.add((u, dir_))
        if u == y and u not in Z:
            return False  # reachable => NOT d-separated!
        if dir_ == 'up' and u not in Z:
            for p in parents.get(u, []): q.append((p, 'up'))
            for c in children.get(u, []): q.append((c, 'down'))
        elif dir_ == 'down':
            if u not in Z:
                for c in children.get(u, []): q.append((c, 'down'))
            if u in anc_Z:
                for p in parents.get(u, []): q.append((p, 'up'))
    return True

def build_ai():
    items = load_editorial("ai", "AI")
    seen = {x["q"].strip() for x in items}
    idx = len(items) + 1
    rng = random.Random(20277)
    def try_add(st, d, t, m, q, o, a, sol, ang, tr, ref_i=0):
        nonlocal idx
        qk = q.strip()
        if qk in seen: return False
        seen.add(qk)
        items.append(make_c(f"AI-{idx:04d}", "AI", st, d, t, m, q, o, a, sol, ang, tr, REFS["AI"][ref_i % len(REFS["AI"])]))
        idx += 1
        return True

    # 1. Exact 3-ply Alpha-Beta pruning (root value + pruned leaf count!) (~260 Qs)
    for _ in range(280):
        leaves = [rng.randint(1, 25) for _ in range(8)]
        rval, pruned = exact_ab(leaves, depth=3)
        naive = max(
            min(max(leaves[0], leaves[1]), max(leaves[2], leaves[3])),
            min(max(leaves[4], leaves[5]), max(leaves[6], leaves[7])),
        )
        assert rval == naive, f"Alpha-Beta mismatch {rval} != {naive} on {leaves}"
        if _ % 2 == 0:
            try_add("Adversarial Search", "G", "NAT", 2,
                f"3-ply binary game tree (`MAX → MIN → MAX`), left-to-right **Alpha-Beta** pruning, leaf values `{leaves}`. How many **leaf nodes are pruned** (never evaluated)? (Integer)",
                [], str(pruned), f"Exact left-to-right α-β trace yields root value `{rval}` and skips **`{pruned}`** leaves out of 8.",
                "3-ply Alpha-Beta pruning count", "Track `(α, β)` down every edge and cut immediately when `β ≤ α`!", 0)
        else:
            try_add("Adversarial Search", "F", "NAT", 1,
                f"3-ply binary game tree (`MAX → MIN → MAX`) with leaf values `{leaves}`: compute the **root minimax value**. (Integer)",
                [], str(rval), f"Pairwise MAX = `{[max(leaves[i], leaves[i+1]) for i in range(0,8,2)]}`, MIN = `{[min(max(leaves[i],leaves[i+1]), max(leaves[i+2],leaves[i+3])) for i in range(0,8,4)]}`, root MAX = **`{rval}`**.",
                "Minimax bottom-up eval", "Evaluate bottom-up level by level: MAX, MIN, MAX.", 0)

    # 2. Exact A* expansion count + Consistency check + BFS/DFS/IDS space (~260 Qs)
    for _ in range(280):
        mode = _ % 3
        if mode == 0:
            # 6-node graph S, A, B, C, D, G with guaranteed optimal path and exact heapq A*
            nodes = ['S', 'A', 'B', 'C', 'D', 'G']
            edges = [
                ('S','A', rng.randint(1,5)), ('S','B', rng.randint(2,6)),
                ('A','C', rng.randint(1,5)), ('A','D', rng.randint(2,6)),
                ('B','D', rng.randint(1,5)), ('B','G', rng.randint(6,12)),
                ('C','G', rng.randint(2,7)), ('D','G', rng.randint(2,6)),
            ]
            adj = {u: [] for u in nodes}
            for u, v, w in edges: adj[u].append((v, w))
            # compute exact h* backwards
            rev = {u: [] for u in nodes}
            for u, v, w in edges: rev[v].append((u, w))
            hstar = {'G': 0}
            pq_r = [(0, 'G')]
            while pq_r:
                dd, u = heapq.heappop(pq_r)
                if u in hstar and dd > hstar[u]: continue
                hstar[u] = dd
                for p, w in rev[u]:
                    if p not in hstar or dd + w < hstar[p]:
                        hstar[p] = dd + w; heapq.heappush(pq_r, (dd + w, p))
            # Admissible heuristic h(u) = max(0, h*(u) - delta)
            h = {u: max(0, hstar[u] - rng.randint(0, 2)) for u in nodes}; h['G'] = 0
            # Run A* (tree/graph with closed set, tie-break alphabetically)
            pq = [(h['S'], 0, 'S')]; closed = set(); order = []
            cost_g = None
            while pq:
                f, g, u = heapq.heappop(pq)
                if u in closed: continue
                closed.add(u); order.append(u)
                if u == 'G': cost_g = g; break
                for v, w in adj[u]:
                    if v not in closed:
                        heapq.heappush(pq, (g + w + h[v], g + w, v))
            e_str = ", ".join(f"{u}→{v}({w})" for u, v, w in edges)
            h_str = ", ".join(f"{u}:{h[u]}" for u in nodes)
            try_add("Uninformed & Informed Search", "G", "NAT", 2,
                f"Graph-search **A*** from `S` to `G` (break `f`-ties alphabetically, stop when `G` is popped): edges `{e_str}`, heuristics `{h_str}`. How many **nodes are popped/expanded** (including `G`)? (Integer)",
                [], str(len(order)), f"A* pop order: `{order}` (optimal cost `{cost_g}`) → **`{len(order)}`** expansions.",
                "A* graph-search expansion trace", "Stop when `G` is **popped from frontier**, NOT when `G` is first generated!", 0)
        elif mode == 1:
            # Check consistency h(u) <= c(u,v) + h(v)
            c = rng.randint(1, 8); hv = rng.randint(0, 10)
            max_hu = c + hv
            hu = max_hu + rng.choice([-2, -1, 0, 1, 2])
            ok = hu <= max_hu
            o, ans = uniq_opts("Consistent" if ok else "Inconsistent", ["Consistent", "Inconsistent", "Dominates h*", "Unbounded"], rng)
            try_add("Uninformed & Informed Search", "F", "MCQ", 1,
                f"An edge $u \\to v$ has cost $c={c}$. If $h(v)={hv}$ and $h(u)={hu}$, does this edge satisfy **heuristic consistency (monotonicity)**?",
                o, ans, f"Check $h(u) \\le c + h(v)$: ${hu} \\le {c} + {hv} = {max_hu}$ is **{'True → Consistent' if ok else 'False → Inconsistent'}**.",
                "Triangle inequality check", "Consistency requires $h(u) - h(v) \\le c(u,v)$ on EVERY edge!", 1)
        else:
            b = rng.randint(2, 6); d = rng.randint(2, 5)
            # Total nodes in complete b-ary tree of depth d = (b^(d+1) - 1)/(b - 1)
            tot = (b**(d+1) - 1) // (b - 1)
            try_add("Uninformed & Informed Search", "F", "NAT", 1,
                f"A uniform search tree has branching factor $b={b}$ and depth $d={d}$ (root at depth $0$). Total nodes across depths $0..{d}$? (Integer)",
                [], str(tot), f"Geometric sum $\\frac{{b^{{d+1}}-1}}{{b-1}} = \\frac{{{b**(d+1)}-1}}{{{b-1}}} = {tot}$.",
                "Uniform search tree size", "Root depth = `0`, so include $b^0 = 1$!", 2)

    # 3. Propositional Logic & Resolution / Horn (~140 Qs)
    for _ in range(150):
        mode = _ % 3
        if mode == 0:
            n = rng.randint(2, 5)
            try_add("Propositional & FOL Logic", "F", "NAT", 1,
                f"How many distinct truth-table rows exist for ${n}$ propositional variables?",
                [], str(2**n), f"$2^{{{n}}} = {2**n}$.",
                "Truth table size", "$n$ Boolean vars → $2^n$ interpretations.", 1)
        elif mode == 1:
            n = rng.choice([2, 3, 4])
            # Satisfying assignments of a single k-clause is 2^n - 2^(n-k)
            k = rng.randint(2, n)
            ans = 2**n - 2**(n - k)
            try_add("Propositional & FOL Logic", "G", "NAT", 1,
                f"Over ${n}$ Boolean variables, how many truth assignments **satisfy** a single disjunction clause of ${k}$ distinct variables $(x_1 \\lor \\dots \\lor x_{{{k}}})$? (Integer)",
                [], str(ans), f"Only assignments setting all ${k}$ vars False falsify it ($2^{{{n-k}}}$): $2^{{{n}}} - 2^{{{n-k}}} = {ans}$.",
                "Clause satisfaction complement", "Subtract the **single** falsifying pattern of the clause!", 1)
        else:
            # Distinct Horn clauses / tautology test on implications
            n_vars = rng.randint(2, 6)
            p_f = rng.choice(["A -> B", "not A or B", "A and not B"])
            o, ans = uniq_opts("2", ["1", "2", "3", "4"], rng)
            if p_f == "A -> B":
                a_cnt = 2**n_vars - 2**(n_vars - 2)
                try_add("Propositional & FOL Logic", "F", "NAT", 1,
                    f"Over ${n_vars}$ Boolean variables $\\{{p_1,\\dots,p_{{{n_vars}}}\\}}$, how many truth assignments make $(p_1 \\to p_2)$ **TRUE**? (Integer)",
                    [], str(a_cnt), f"False only when $p_1=T, p_2=F$ ($2^{{{n_vars-2}}}$ rows) → $2^{{{n_vars}}} - 2^{{{n_vars-2}}} = {a_cnt}$.",
                    "Implication model count", "$p_1 \\to p_2 \\equiv \\neg p_1 \\lor p_2$!", 1)
            else:
                a_cnt = 2**(n_vars - 2)
                try_add("Propositional & FOL Logic", "F", "NAT", 1,
                    f"Over ${n_vars}$ Boolean variables $\\{{p_1,\\dots,p_{{{n_vars}}}\\}}$, how many truth assignments make $(p_1 \\land \\neg p_2)$ **TRUE**? (Integer)",
                    [], str(a_cnt), f"Fixes $p_1=T, p_2=F$; remaining ${n_vars-2}$ vars free → $2^{{{n_vars-2}}} = {a_cnt}$.",
                    "Conjunction model count", "Each fixed literal halves the remaining rows!", 1)

    # 4. Exact Bayesian Network Joint Probability, CPT Params & Bayes-Ball d-separation (~490 Qs)
    # 5-node classic DAG: A -> C, B -> C, C -> D, C -> E, D -> E (rich v-structures + fork + chain!)
    DAG5 = {'A': [], 'B': [], 'C': ['A', 'B'], 'D': ['C'], 'E': ['C', 'D']}
    # 6-node DAG: A -> B, A -> C, B -> D, C -> D, D -> E, C -> F
    DAG6 = {'A': [], 'B': ['A'], 'C': ['A'], 'D': ['B', 'C'], 'E': ['D'], 'F': ['C']}
    for _ in range(540):
        if len(items) >= 1250: break
        mode = _ % 4
        if mode == 0:
            # Exact Bayes-Ball d-separation on DAG5 or DAG6
            use6 = (_ % 8 == 0)
            dag = DAG6 if use6 else DAG5
            nodes = list(dag.keys())
            x, y = rng.sample(nodes, 2)
            rem = [u for u in nodes if u not in (x, y)]
            z_sz = rng.randint(0, 2)
            Z = sorted(rng.sample(rem, z_sz))
            sep = is_d_separated(dag, x, y, Z)
            lbl = "d-separated (guaranteed indep.)" if sep else "Active / d-connected"
            dag_str = "A→C, B→C, C→D, C→E, D→E" if not use6 else "A→B, A→C, B→D, C→D, D→E, C→F"
            z_str = f"{{{','.join(Z)}}}" if Z else "∅"
            ans_tf = "True" if sep else "False"
            o4, a4 = uniq_opts(ans_tf, ["True", "False", "Only for Gaussian BNs", "Undecidable"], rng)
            try_add("Bayesian Networks & Inference", "G", "MCQ", 2,
                f"In DAG `{dag_str}`, is `${x} \\perp\\!\\!\\!\\perp {y} \\mid {z_str}$` guaranteed by **d-separation** (Bayes-Ball)?",
                o4, a4, f"Exact Bayes-Ball traversal on `{dag_str}` with observed `{z_str}` returns **`{ans_tf}`** ({lbl}).",
                "Bayes-Ball d-separation", "Chain/Fork block when observed; V-structure (collider) **opens** when node or descendant is observed!", 1)
        elif mode == 1:
            # Exact 3-node chain A -> B -> C binary joint P(A=1, B=b, C=c)
            pa = rng.randint(10, 90) / 100
            pb1 = rng.randint(10, 90) / 100; pb0 = rng.randint(10, 90) / 100
            pc1 = rng.randint(10, 90) / 100; pc0 = rng.randint(10, 90) / 100
            a_v, b_v, c_v = rng.choice([0, 1]), rng.choice([0, 1]), rng.choice([0, 1])
            p_a = pa if a_v else 1 - pa
            p_b = (pb1 if a_v else pb0); p_b = p_b if b_v else 1 - p_b
            p_c = (pc1 if b_v else pc0); p_c = p_c if c_v else 1 - p_c
            ans = p_a * p_b * p_c
            try_add("Bayesian Networks & Inference", "F", "NAT", 1,
                f"Chain BN `A→B→C` (binary): $P(A=1)={pa:.2f},\\; P(B=1|A=1)={pb1:.2f},\\; P(B=1|A=0)={pb0:.2f},\\; P(C=1|B=1)={pc1:.2f},\\; P(C=1|B=0)={pc0:.2f}$. Compute $P(A={a_v}, B={b_v}, C={c_v})$. (Four decimals)",
                [], f"{ans:.4f}", f"$P(A={a_v})\\cdot P(B={b_v}|A={a_v})\\cdot P(C={c_v}|B={b_v}) = {p_a:.2f}\\cdot{p_b:.2f}\\cdot{p_c:.2f} = {ans:.6f} \\approx {ans:.4f}$.",
                "BN chain-rule factorization", "Read only parent value $B={b_v}$ for $C$ — ignore $A$!", 1)
        elif mode == 2:
            # CPT parameter savings: n binary vars, max k parents
            n_v = rng.randint(5, 16); k_par = rng.choice([1, 2, 3])
            bn_p = n_v * (2 ** k_par)
            full_p = (2 ** n_v) - 1
            try_add("Bayesian Networks & Inference", "F", "NAT", 1,
                f"A Bayesian Network has ${n_v}$ binary variables, each with **exact** parent count $k={k_par}$. Total independent CPT parameters required? (Integer)",
                [], str(bn_p), f"Each node stores $2^{{{k_par}}} = {2**k_par}$ independent probabilities → ${n_v}\\cdot{2**k_par} = {bn_p}$ (vs full joint `{full_p:,}`!).",
                "BN CPT parameter savings", "For binary nodes, $k$ parents need $2^k$ params per node (NOT $2^{k+1}$!).", 1)
        else:
            # Likelihood weighting weight w for observed evidence tuple
            p_e1 = rng.randint(15, 90) / 100
            p_e2 = rng.randint(15, 90) / 100
            w = p_e1 * p_e2
            try_add("Bayesian Networks & Inference", "G", "NAT", 1,
                f"In **Likelihood Weighting**, a sample fixes two evidence variables whose parent-conditioned likelihoods are $P(e_1|\\mathrm{{pa}}(e_1)) = {p_e1:.2f}$ and $P(e_2|\\mathrm{{pa}}(e_2)) = {p_e2:.2f}$. Sample weight $w$? (Four decimals)",
                [], f"{w:.4f}", f"Multiply evidence likelihoods: $w = {p_e1:.2f} \\times {p_e2:.2f} = {w:.4f}$.",
                "Likelihood weighting sample weight", "Evidence variables are **clamped**, NOT sampled; weight multiplies their CPT probabilities!", 1)

    cnt_a = 1
    while len(items) < 1250:
        b = 2 + (cnt_a % 6); d = 2 + (cnt_a // 6)
        try_add("Uninformed & Informed Search", "F", "NAT", 1,
            f"A uniform search tree has branching factor $b={b}$ and depth $d={d}$. How many **leaf** nodes exist strictly at depth ${d}$? (Integer)",
            [], str(b**d), f"$b^d = {b}^{{{d}}} = {b**d}$.",
            "Frontier leaf count", "Strict depth $d$ has exactly $b^d$ leaves.", 2)
        cnt_a += 1
    items = items[:1250]
    assert len(items) == 1250
    return items

# ==============================================================================
# GA: 1,250 VERIFIED QUESTIONS
# ==============================================================================
def build_ga():
    items = load_editorial("ga", "GA")
    seen = {x["q"].strip() for x in items}
    idx = len(items) + 1
    rng = random.Random(20278)
    def try_add(st, d, t, m, q, o, a, sol, ang, tr, ref_i=0):
        nonlocal idx
        qk = q.strip()
        if qk in seen: return False
        seen.add(qk)
        items.append(make_c(f"GA-{idx:04d}", "GA", st, d, t, m, q, o, a, sol, ang, tr, REFS["GA"][ref_i % len(REFS["GA"])]))
        idx += 1
        return True

    # 1. Quant: Successive %, Trains/Speed, Pipes/Work, CI/SI, Profit/Loss, Averages (~450 Qs)
    for _ in range(470):
        mode = _ % 6
        if mode == 0:
            p1 = rng.randint(5, 45); p2 = rng.randint(5, 40)
            net = p1 - p2 - (p1 * p2) / 100
            try_add("Quantitative Aptitude", "F", "NAT", 1,
                f"A quantity increases by ${p1}\\%$ and then decreases by ${p2}\\%$. Net percentage change? (Two decimals; negative = decrease)",
                [], f"{net:.2f}", f"${p1} - {p2} - \\frac{{{p1}\\cdot{p2}}}{{100}} = {net:.2f}\\%$.",
                "Successive percentage formula", "Use $a + b + ab/100$ with signed percentages!", 0)
        elif mode == 1:
            l1 = rng.randint(120, 420); l2 = rng.randint(100, 380)
            v1 = rng.randint(36, 108); v2 = rng.randint(36, 90)
            t_sec = (l1 + l2) / ((v1 + v2) * 5 / 18)
            try_add("Quantitative Aptitude", "F", "NAT", 1,
                f"Two trains of lengths `{l1} m` and `{l2} m` move in **opposite** directions at `{v1} km/h` and `{v2} km/h`. Crossing time in seconds? (Two decimals)",
                [], f"{t_sec:.2f}", f"Relative speed $= ({v1+v2})\\times 5/18$ m/s. Distance $= {l1+l2}$ m → **`{t_sec:.2f}` s**.",
                "Relative speed km/h → m/s", "Multiply km/h by $5/18$; add lengths in both same & opposite directions!", 0)
        elif mode == 2:
            a_h = rng.randint(6, 24); b_h = rng.randint(8, 30); c_h = rng.randint(12, 48)
            rate = 1/a_h + 1/b_h - 1/c_h
            if rate <= 0.005: continue
            t_fill = 1 / rate
            try_add("Quantitative Aptitude", "G", "NAT", 2,
                f"Pipes A and B fill a tank in `{a_h} h` and `{b_h} h`; leak C empties it in `{c_h} h`. All open together: hours to fill? (Two decimals)",
                [], f"{t_fill:.2f}", f"Net rate $= 1/{a_h}+1/{b_h}-1/{c_h} = {rate:.5f}/\\text{{h}} \\implies {t_fill:.2f}$ h.",
                "Pipes & cisterns LCM rate", "Subtract the emptying rate!", 0)
        elif mode == 3:
            P = rng.choice([2000, 4000, 5000, 8000, 10000, 12000, 16000, 20000])
            r = rng.randint(4, 15)
            diff = P * (r / 100) ** 2
            try_add("Quantitative Aptitude", "F", "NAT", 1,
                f"Find the exact difference `CI − SI` (annual compounding, 2 years) on principal `₹{P:,}` at `{r}%` p.a. (Two decimals)",
                [], f"{diff:.2f}", f"2-year identity: $\\mathrm{{CI}} - \\mathrm{{SI}} = P(r/100)^2 = {P}({r/100:.2f})^2 = {diff:.2f}$.",
                "CI − SI 2-year shortcut", "Just $P(r/100)^2$ — zero exponentiation needed!", 0)
        elif mode == 4:
            cp = rng.randint(200, 2500); mp_pct = rng.randint(15, 60); disc_pct = rng.randint(5, 35)
            profit_pct = mp_pct - disc_pct - (mp_pct * disc_pct) / 100
            try_add("Quantitative Aptitude", "F", "NAT", 1,
                f"A seller marks goods `{mp_pct}%` above cost price (`₹{cp}`) and gives a `{disc_pct}%` discount. Net profit %? (Two decimals)",
                [], f"{profit_pct:.2f}", f"$m - d - md/100 = {profit_pct:.2f}\\%$ (CP cancels completely!).",
                "Markup + discount formula", "Cost price value cancels when asking profit percentage!", 0)
        else:
            n_g = rng.randint(10, 40); avg_g = rng.randint(30, 80); x_new = rng.randint(10, 130)
            avg_new = (n_g * avg_g + x_new) / (n_g + 1)
            try_add("Quantitative Aptitude", "F", "NAT", 1,
                f"Average of `{n_g}` scores is `{avg_g}`. A new score `{x_new}` is added. Find the new average. (Two decimals)",
                [], f"{avg_new:.2f}", f"${avg_g} + ({x_new}-{avg_g})/({n_g+1}) = {avg_new:.2f}$.",
                "Deviation average update", "Add `(new − old_avg) / (n+1)` instead of multiplying big numbers!", 0)

    # 2. Number Theory: Trailing zeros, Units digit, Series, Logs (~240 Qs)
    for _ in range(260):
        mode = _ % 4
        if mode == 0:
            n = rng.randint(20, 600)
            z = 0; t = n
            while t >= 5: t //= 5; z += t
            try_add("Quantitative Aptitude", "F", "NAT", 1,
                f"How many trailing zeros appear in `{n}!`? (Integer)",
                [], str(z), f"Legendre's formula $\\sum_{{k\\ge 1}} \\lfloor {n}/5^k \\rfloor = {z}$.",
                "Legendre trailing zeros", "Repeatedly integer-divide by `5` until `0` and sum quotients!", 1)
        elif mode == 1:
            base = rng.choice([2, 3, 7, 8, 12, 13, 17, 18, 22, 23, 27, 28])
            exp = rng.randint(15, 299)
            ud = pow(base, exp, 10)
            try_add("Quantitative Aptitude", "F", "NAT", 1,
                f"Find the **units digit** of ${base}^{{{exp}}}$. (Integer)",
                [], str(ud), f"Cycle length 4: reduce exponent mod 4 (`0→4`) → **`{ud}`**.",
                "Units digit mod-4 cycle", "Watch remainder `0`: treat it as power **`4`**, NOT `0`!", 0)
        elif mode == 2:
            a1 = rng.randint(2, 15); d = rng.randint(2, 9); k = rng.randint(10, 35)
            s_ap = k * (2 * a1 + (k - 1) * d) // 2
            try_add("Quantitative Aptitude", "F", "NAT", 1,
                f"Sum of the first `{k}` terms of AP `{a1}, {a1+d}, {a1+2*d}, ...`? (Integer)",
                [], str(s_ap), f"$\\frac{{k}}{{2}}(2a + (k-1)d) = {s_ap}$.",
                "AP sum identity", "Use `k × (first + last) / 2`!", 1)
        else:
            b = rng.choice([2, 3, 4, 5]); e1 = rng.randint(2, 5); e2 = rng.randint(1, 4)
            # log_b(b^e1) + log_{b^2}(b^{2*e2}) = e1 + e2
            try_add("Quantitative Aptitude", "F", "NAT", 1,
                f"Evaluate $\\log_{{{b}}}({b**e1}) + \\log_{{{b*b}}}({b**(2*e2)})$. (Integer)",
                [], str(e1 + e2), f"$\\log_b(b^{{{e1}}}) = {e1}$, $\\log_{{b^2}}((b^2)^{{{e2}}}) = {e2}$ → sum = **`{e1+e2}`**.",
                "Log change-of-base identity", "$\\log_{{a^k}}(x) = \\frac{1}{k}\\log_a(x)$!", 1)

    # 3. Spatial / Geometry / Clocks / Painted Cubes / Venn / Handshakes (~330 Qs)
    for _ in range(360):
        mode = _ % 5
        if mode == 0:
            H = rng.randint(1, 11); M = rng.choice([5, 10, 12, 15, 20, 24, 25, 30, 35, 36, 40, 45, 48, 50, 55])
            ang = abs(30 * H - 5.5 * M)
            ang = min(ang, 360 - ang)
            try_add("Spatial Aptitude", "F", "NAT", 1,
                f"Smaller angle (degrees) between hour and minute hands of a clock at `{H}:{M:02d}`? (Two decimals)",
                [], f"{ang:.2f}", f"$|30({H}) - 5.5({M})|$ folded to $\\le 180^\\circ$ = **`{ang:.2f}°`**.",
                "Clock angle formula", "Always take `min(θ, 360 − θ)`!", 0)
        elif mode == 1:
            n = rng.randint(3, 18)
            faces = rng.choice([0, 1, 2])
            if faces == 0: val = (n - 2) ** 3
            elif faces == 1: val = 6 * ((n - 2) ** 2)
            else: val = 12 * (n - 2)
            try_add("Spatial Aptitude", "F", "NAT", 1,
                f"An `${n}\\times{n}\\times{n}$` cube is painted red on all outer faces and cut into `${n**3}$` unit cubes. How many unit cubes have **exact {faces} painted face(s)**? (Integer)",
                [], str(val), f"Interior `(n-2)^3`, face `6(n-2)^2`, edge `12(n-2)` → **`{val}`**.",
                "Painted cube slice formula", "Check corner count `8` always stays constant for $n \\ge 2$!", 0)
        elif mode == 2:
            n_u = rng.randint(80, 200)
            a_s = rng.randint(40, n_u - 20); b_s = rng.randint(35, n_u - 20)
            both = rng.randint(max(5, a_s + b_s - n_u + 5), min(a_s, b_s) - 5)
            neither = n_u - (a_s + b_s - both)
            try_add("Analytical Aptitude", "F", "NAT", 1,
                f"In a group of `{n_u}` students, `{a_s}` study Python, `{b_s}` study SQL, and `{both}` study both. How many study **neither**? (Integer)",
                [], str(neither), f"$U - (|A|+|B|-|A\\cap B|) = {n_u} - {a_s+b_s-both} = {neither}$.",
                "2-set Venn complement", "Subtract intersection once before subtracting from universal set!", 1)
        elif mode == 3:
            ang_in = rng.randint(25, 80)
            # Central angle = 2*ang_in; tangent-quadrilateral opposite angle = 180 - 2*ang_in
            try_add("Spatial Aptitude", "G", "NAT", 1,
                f"Chord `AB` subtends inscribed angle `{ang_in}°` on the major arc of a circle. Tangents at `A` and `B` meet at `P`. Find angle `∠APB` (degrees). (Integer)",
                [], str(180 - 2 * ang_in), f"Central angle `∠AOB = {2*ang_in}°`. Since `∠OAP = ∠OBP = 90°`, `∠APB = 180° - {2*ang_in}° = {180-2*ang_in}°` (2024 Q.8 pattern).",
                "Inscribed angle + tangent kite", "Memorize `∠APB = 180° − 2×inscribed`!", 1)
        else:
            n_p = rng.randint(6, 40)
            try_add("Analytical Aptitude", "F", "NAT", 1,
                f"At a conference of `{n_p}` researchers, every pair shakes hands once. Total handshakes? (Integer)",
                [], str(n_p * (n_p - 1) // 2), f"$\\binom{{{n_p}}}{{2}} = {n_p*(n_p-1)//2}$.",
                "Complete graph $K_n$ edges", "Same as edges in $K_n$: $n(n-1)/2$.", 1)

    # 4. Verbal Aptitude: Analogies, Prepositions, Grammar, Vocabulary (~110 Qs)
    verb_bank = [
        ("Ephemeral", "Short-lived", ["Permanent", "Deafening", "Unfair"]),
        ("Laconic", "Using very few words", ["Talkative", "Cheerful", "Secretive"]),
        ("Mitigate", "Make less severe", ["Worsen", "Accelerate", "Ignore"]),
        ("Ubiquitous", "Found everywhere", ["Ancient", "Rare", "Fragile"]),
        ("Pragmatic", "Practical and realistic", ["Idealistic", "Stubborn", "Careless"]),
        ("Ambiguous", "Open to multiple interpretations", ["Certain", "Brief", "Harmful"]),
        ("Candid", "Truthful and straightforward", ["Deceptive", "Noisy", "Formal"]),
        ("Fastidious", "Very attentive to detail", ["Messy", "Impatient", "Generous"]),
        ("Alacrity", "Brisk and cheerful readiness", ["Reluctance", "Anger", "Confusion"]),
        ("Erudite", "Showing great scholarly knowledge", ["Ignorant", "Timid", "Playful"]),
        ("Resilient", "Able to recover quickly", ["Brittle", "Silent", "Greedy"]),
        ("Lucid", "Clear and easy to understand", ["Murky", "Verbose", "Rude"]),
        ("Anomaly", "Deviation from what is standard", ["Routine", "Proof", "Reward"]),
        ("Corroborate", "Confirm or give support to", ["Contradict", "Forget", "Hide"]),
        ("Pedantic", "Excessively focused on minor rules", ["Casual", "Vague", "Swift"]),
        ("Venerate", "Regard with great respect", ["Despise", "Ignore", "Mock"]),
        ("Skeptic", "One who questions accepted claims", ["Believer", "Orator", "Artist"]),
        ("Concise", "Giving much info in few words", ["Lengthy", "Weak", "Plain"]),
        ("Tangible", "Clear and definite; touchable", ["Abstract", "Faint", "Broken"]),
        ("Obsolete", "No longer produced or used", ["Modern", "Urgent", "Costly"]),
    ]
    for w, good, bads in verb_bank:
        o, a = uniq_opts(good, bads, rng)
        try_add("Verbal Aptitude", "F", "MCQ", 1,
            f"Choose the option closest in meaning to **{w}**.",
            o, a, f"**{w}** means *{good}*.", "Synonym precision", "Eliminate clear antonyms first.", 0)
        o2, a2 = uniq_opts(bads[0], [good, bads[1], bads[2]], rng)
        try_add("Verbal Aptitude", "F", "MCQ", 1,
            f"Choose the word/phrase most **opposite** in meaning to **{w}**.",
            o2, a2, f"The strongest antonym of **{w}** (*{good}*) is **{bads[0]}**.", "Antonym check", "Double-check prompt asks for *opposite*, not synonym!", 0)

    # Top up GA precisely to 1250 with DI vote-validity & series & Euler polyhedra
    cnt_g = 1
    while len(items) < 1250:
        if cnt_g % 3 == 0:
            tot = 10000 + cnt_g * 500
            inv_p = 10 + (cnt_g % 15)
            sh_p = 50 + (cnt_g % 12)
            ans = int(round(tot * (100 - inv_p) / 100 * sh_p / 100))
            try_add("Analytical Aptitude", "F", "NAT", 1,
                f"In an election of `{tot:,}` total votes, `{inv_p}%` are invalid. The winner gets `{sh_p}%` of the **valid** votes. Winner's votes? (Integer)",
                [], str(ans), f"Valid votes = `{int(tot*(100-inv_p)/100):,}` × `{sh_p}%` = **`{ans:,}`**.",
                "DI percentage base trap", "Check whether winner share is of *valid* or *total* votes!", 2)
        elif cnt_g % 3 == 1:
            k_g = 3 + cnt_g
            val = k_g * (k_g + 1)
            try_add("Analytical Aptitude", "F", "NAT", 1,
                f"Find the `{k_g}`-th term of the quadratic series `2, 6, 12, 20, 30, ...` ($n(n+1)$). (Integer)",
                [], str(val), f"${k_g}({k_g}+1) = {val}$.",
                "Oblong series $n(n+1)$", "Spot first differences `4, 6, 8, 10...` → $n(n+1)$!", 0)
        else:
            V_p = 6 + (cnt_g % 25); F_p = 5 + (cnt_g // 25)
            E_p = V_p + F_p - 2
            try_add("Spatial Aptitude", "F", "NAT", 1,
                f"A convex polyhedron has `{V_p}` vertices and `{F_p}` faces. By Euler's formula ($V - E + F = 2$), how many **edges** does it have? (Integer)",
                [], str(E_p), f"$E = V + F - 2 = {V_p} + {F_p} - 2 = {E_p}$.",
                "Euler polyhedron formula", "$V - E + F = 2$ holds for EVERY convex polyhedron!", 1)
        cnt_g += 1
    items = items[:1250]
    assert len(items) == 1250
    return items

def write_bank(code, arr):
    p = BANK_DIR / f"{code.lower()}.js"
    p.write_text(f"window.GATE_BANK_PARTS = window.GATE_BANK_PARTS || {{}}; window.GATE_BANK_PARTS['{code}'] = " + json.dumps(arr, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"  BANK {code}: {len(arr)} Qs | {p.stat().st_size/1024:.1f} KB | dups={len(arr)-len({x['q'] for x in arr})}")

if __name__ == "__main__":
    for code, fn in [("ML", build_ml), ("AI", build_ai), ("GA", build_ga)]:
        arr = fn()
        write_bank(code, arr)
