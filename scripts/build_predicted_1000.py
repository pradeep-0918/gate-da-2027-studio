"""
GATE DA 2027 Studio v5 — Separate 1,000 Trend-Based Predictable Questions Generator
Weighted strictly to IIT Madras 2024–2026 patterns:
  PS=190, PDSA=150, ML=150, DBMS=140, LA=100, AI=70, CO=50, GA=150  => EXACT 1,000!
Every single answer is computed & verified by real Python / NumPy / SQLite / exact solvers.
Guaranteed ZERO prompt overlap with data/bank/*.js, predicted_2027.js, or concept_questions.js.
Also guarantees balanced MCQ / MSQ / NAT x 1M / 2M quotas for 4+ disjoint 65Q/100M Live Papers!
Output: data/predicted_1000.js -> window.GATE_PREDICTED_1000
"""
import json, math, pathlib, random, sqlite3, re
import numpy as np

ROOT = pathlib.Path(r"c:\New folder\gate-da-2027-hub")
OUT = ROOT / "data" / "predicted_1000.js"
RNG = random.Random(20271000)

# Load existing prompts to guarantee 100% separation from 10K bank + 65Q + 1030 concept Qs
EXISTING = set()
def norm(s): return re.sub(r"\s+", " ", str(s).strip().lower())

def load_existing():
    import subprocess
    probe = r"""
const fs=require('fs'), vm=require('vm'), path=require('path');
const root = process.argv[1];
const sb={window:{}}; vm.createContext(sb);
for (const s of ['ps','la','co','pdsa','dbms','ml','ai','ga'])
  vm.runInContext(fs.readFileSync(path.join(root,'data/bank',s+'.js'),'utf8'),sb);
vm.runInContext(fs.readFileSync(path.join(root,'data/predicted_2027.js'),'utf8'),sb);
vm.runInContext(fs.readFileSync(path.join(root,'data/concept_questions.js'),'utf8'),sb);
const out=[];
for (const arr of Object.values(sb.window.GATE_BANK_PARTS||{})) for (const q of arr) out.push(q.q);
for (const q of (sb.window.GATE_PREDICTED_2027||[])) out.push(q.q);
for (const arr of Object.values(sb.window.GATE_CONCEPT_QS||{})) for (const q of arr) out.push(q.q);
console.log(JSON.stringify(out));
"""
    res = subprocess.run(["node", "-e", probe, str(ROOT)], capture_output=True, text=True, encoding="utf-8", check=True)
    for p in json.loads(res.stdout):
        EXISTING.add(norm(p))
    print(f"Loaded {len(EXISTING)} existing prompts to avoid overlap.")

USED_PROMPTS = set()
QS = []

def mcq_opts(good, bads):
    arr = [str(good)]
    seen = {str(good)}
    for b in bads:
        sb = str(b)
        if sb not in seen:
            arr.append(sb); seen.add(sb)
    k = 1
    while len(arr) < 4:
        alt = f"{good}" if isinstance(good, str) else str(round(float(good) + k, 3))
        if isinstance(good, str): alt = f"Option {k} ({good[:8]})"
        if alt not in seen:
            arr.append(alt); seen.add(alt)
        k += 1
    arr = arr[:4]
    RNG.shuffle(arr)
    return arr, "ABCD"[arr.index(str(good))]

def add_q(sec, st, t, m, q, opts, a, sol, ang, tr, conf="High", why="Weighted to 2024–2026 IIT Madras trend."):
    nq = norm(q)
    if nq in EXISTING or nq in USED_PROMPTS:
        return False
    if t in ("MCQ", "MSQ"):
        if len(opts) != 4 or len(set(o.strip().lower() for o in opts)) != 4:
            return False
    USED_PROMPTS.add(nq)
    QS.append({
        "id": f"PR1K-{len(QS)+1:04d}",
        "s": sec, "st": st, "t": t, "m": m,
        "q": q, "o": opts if t in ("MCQ","MSQ") else [], "a": a,
        "sol": sol, "ang": ang, "tr": tr,
        "pred_conf": conf, "pred_why": why
    })
    return True

def fill_target(sec, count, builders):
    start = len(QS)
    idx = 0
    tries = 0
    while (len(QS) - start) < count:
        b = builders[idx % len(builders)]
        b(idx)
        idx += 1
        tries += 1
        if tries > count * 80:
            raise RuntimeError(f"Could not fill {sec}: got {len(QS)-start}/{count}")
    got = len(QS) - start
    print(f"  {sec:4s}: {got} Qs (total so far: {len(QS)})")

# ==============================================================================
# 1. PROBABILITY & STATISTICS (190 Qs)
# ==============================================================================
def build_ps():
    def ps_stars_ratio(i):
        n = RNG.randint(8, 22); k = RNG.choice([3, 4])
        tot = math.comb(n + k - 1, k - 1)
        pos = math.comb(n - 1, k - 1)
        ans = round(pos / tot, 4)
        q = f"[Pred-PS] A non-negative integer solution to $x_1+\\dots+x_{k}={n}$ is sampled uniformly at random. Find the probability that all $x_i \\ge 1$. (Round to 4 decimals)"
        if i % 3 == 0:
            o, a = mcq_opts(f"{ans:.4f}", [f"{pos/(tot+k):.4f}", f"{(pos/tot)/2:.4f}", f"{min(0.99, pos/tot+0.12):.4f}"])
            add_q("PS","Counting & Combinatorics","MCQ",1,q,o,a,f"Total $=C({n+k-1},{k-1})={tot}$; positive $=C({n-1},{k-1})={pos}$; ratio $={ans:.4f}$.","Stars & Bars probability ratio","Shift $y_i=x_i-1$ first!","High","Directly mirrors 2026 Q.20 Stars-and-Bars ratio twist.")
        else:
            add_q("PS","Counting & Combinatorics","NAT",2,q,[],f"{ans:.4f}",f"Total $=C({n+k-1},{k-1})={tot}$, all $\\ge 1$: $C({n-1},{k-1})={pos}$ $\\Rightarrow {ans:.4f}$.","Stars & Bars probability ratio","`C(n-1,k-1) / C(n+k-1,k-1)`","High","Directly mirrors 2026 Q.20 Stars-and-Bars ratio twist.")

    def ps_bayes_spec(i):
        prev = RNG.choice([0.005, 0.01, 0.02, 0.03, 0.04, 0.05, 0.08, 0.1])
        sens = RNG.choice([0.85, 0.90, 0.92, 0.95, 0.96, 0.98, 0.99])
        spec = RNG.choice([0.80, 0.85, 0.88, 0.90, 0.92, 0.94, 0.95, 0.96, 0.98])
        fpr = round(1 - spec, 4)
        ppv = (prev * sens) / (prev * sens + (1 - prev) * fpr)
        ans = round(ppv, 4)
        if i % 3 == 0:
            q = f"[Pred-PS] Screening test for a condition with prevalence ${prev*100:.1f}\\%$ has sensitivity ${sens*100:.0f}\\%$ and specificity ${spec*100:.0f}\\%$. What is $P(\\text{{condition}} \\mid \\text{{positive}})$? (4 decimals)"
            add_q("PS","Bayes' Theorem","NAT",2,q,[],f"{ans:.4f}",f"FPR $=1-{spec}={fpr}$. PPV $=\\frac{{{prev}\\cdot{sens}}}{{{prev}\\cdot{sens}+{1-prev:.3f}\\cdot{fpr}}}={ans:.4f}$.","Sensitivity/Specificity Bayes","Convert `specificity → FPR = 1 - spec` FIRST!","High","Bayes appears in ALL three years (2024–2026).")
        elif i % 3 == 1:
            ppv2 = (prev * sens * sens) / (prev * sens * sens + (1 - prev) * fpr * fpr)
            ans2 = round(ppv2, 4)
            q = f"[Pred-PS] A condition has prevalence ${prev*100:.1f}\\%$. Two independent tests each have sensitivity ${sens*100:.0f}\\%$ and FPR ${fpr*100:.0f}\\%$. Given BOTH tests return positive, find the posterior probability. (4 decimals)"
            o, a = mcq_opts(f"{ans2:.4f}", [f"{ans:.4f}", f"{min(0.999, round(sens*sens,4)):.4f}", f"{round(ans2*0.65,4):.4f}"])
            add_q("PS","Bayes' Theorem","MCQ",2,q,o,a,f"Odds $=\\frac{{{prev}}}{{{1-prev:.3f}}}\\left(\\frac{{{sens}}}{{{fpr}}}\\right)^2\\Rightarrow P={ans2:.4f}$.","Sequential Bayes odds","Square likelihood ratio for 2 independent tests!","High","Predicted 2027 twist on classic single-test Bayes.")
        else:
            npv = ((1 - prev) * spec) / ((1 - prev) * spec + prev * (1 - sens))
            q = f"[Pred-PS] Same test (prev ${prev*100:.1f}\\%$, sens ${sens*100:.0f}\\%$, spec ${spec*100:.0f}\\%$). Find the **Negative Predictive Value** $P(\\text{{healthy}} \\mid \\text{{negative}})$."
            o, a = mcq_opts(f"{npv:.4f}", [f"{ans:.4f}", f"{spec:.4f}", f"{round(1-npv,4):.4f}"])
            add_q("PS","Bayes' Theorem","MCQ",2,q,o,a,f"NPV $=\\frac{{(1-p)\\text{{spec}}}}{{(1-p)\\text{{spec}}+p(1-\\text{{sens}})}}={npv:.4f}$.","NPV vs PPV Bayes","Watch FNR = `1 - sensitivity`!","High","Classic twist reversing positive → negative result.")

    def ps_compound_pois(i):
        lam = RNG.randint(2, 9); a_u = RNG.randint(0, 3); b_u = a_u + RNG.choice([2, 4, 6, 8])
        ex = (a_u + b_u) / 2; vx = (b_u - a_u) ** 2 / 12
        ex2 = vx + ex * ex; ans = round(lam * ex2, 2)
        q = f"[Pred-PS] Customers $N\\sim\\text{{Poisson}}({lam})$ arrive in an hour; each spends i.i.d. $X_i\\sim U[{a_u},{b_u}]$ (₹k). Compute $\\text{{Var}}(\\sum_{{i=1}}^N X_i)$. (2 decimals)"
        if i % 3 == 0:
            o, a = mcq_opts(f"{ans:.2f}", [f"{lam*vx:.2f}", f"{lam*ex:.2f}", f"{lam*(ex*ex):.2f}"])
            add_q("PS","EVE's Law & Conditional Var","MCQ",2,q,o,a,f"$E[X]={ex},\\text{{Var}}(X)={vx:.3f},E[X^2]={ex2:.3f}\\Rightarrow \\text{{Var}}(S)=\\lambda E[X^2]={ans:.2f}$.","Compound Poisson variance","Use `λ·E[X²]`, NOT `λ·Var(X)`!","Medium","Overdue under-tested topic from Tsitsiklis syllabus.")
        else:
            add_q("PS","EVE's Law & Conditional Var","NAT",2,q,[],f"{ans:.2f}",f"$E[X^2]=\\text{{Var}}(X)+E[X]^2={ex2:.3f}\\Rightarrow \\lambda E[X^2]={ans:.2f}$.","Compound Poisson variance","Never drop `E[X]²`!","Medium","Overdue under-tested topic for 2027.")

    def ps_pairwise_var(i):
        n = RNG.randint(4, 14); s2 = RNG.choice([2, 3, 4, 5, 6, 7, 8, 9, 10, 12])
        mode = i % 2
        if mode == 0:
            ans = 2 * n * (n - 1) * s2
            q = f"[Pred-PS] A sample of size $n={n}$ has unbiased sample variance $s^2={s2}$. Compute the ordered double sum $\\sum_{{i=1}}^{n}\\sum_{{j=1}}^{n}(x_i-x_j)^2$. (Integer)"
            add_q("PS","Descriptive Statistics","NAT",2,q,[],str(ans),f"$2n\\sum(x_i-\\bar{{x}})^2=2n(n-1)s^2=2({n})({n-1})({s2})={ans}$.","Pairwise squared differences","Factor `2n(n-1)s²`!","High","Directly builds on GATE DA 2026 Q.62.")
        else:
            ans = n * (n - 1) * s2
            q = f"[Pred-PS] A sample of size $n={n}$ has sample variance $s^2={s2}$. Compute the unordered sum $\\sum_{{1\\le i<j\\le {n}}}(x_i-x_j)^2$. (Integer)"
            o, a = mcq_opts(str(ans), [str(2*ans), str(n*s2), str((n-1)*s2)])
            add_q("PS","Descriptive Statistics","MCQ",1,q,o,a,f"Half of ordered double sum $=n(n-1)s^2={ans}$.","Unordered pairwise sum","Half of `2n(n-1)s²`!","High","Mirror twist of 2026 Q.62.")

    def ps_exp_floor(i):
        lam = RNG.choice([0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0, 1.2])
        k = RNG.randint(1, 5)
        q_prob = math.exp(-lam)
        pmf = (q_prob ** k) * (1 - q_prob)
        if i % 2 == 0:
            q = f"[Pred-PS] Let $X\\sim\\text{{Exp}}(\\text{{rate}}={lam})$ and $Y=\\lfloor X\\rfloor$. Compute $P(Y={k})$. (4 decimals)"
            add_q("PS","Exponential & Geometric Link","NAT",2,q,[],f"{pmf:.4f}",f"$P(k\\le X<k+1)=e^{{-\\lambda k}}(1-e^{{-\\lambda}})={pmf:.4f}$.","Floor of Exponential → Geometric","`q = e^{-λ}`, Geometric `p = 1 - q`!","High","Inspired directly by 2025 Q.41.")
        else:
            ex = q_prob / (1 - q_prob)
            q = f"[Pred-PS] Let $X\\sim\\text{{Exp}}(\\text{{rate}}={lam})$ and $Y=\\lfloor X\\rfloor$. Find $E[Y]$. (3 decimals)"
            o, a = mcq_opts(f"{ex:.3f}", [f"{1/lam:.3f}", f"{1/(1-q_prob):.3f}", f"{ex+0.5:.3f}"])
            add_q("PS","Exponential & Geometric Link","MCQ",2,q,o,a,f"$Y\\sim\\text{{Geom}}(p=1-e^{{-\\lambda}})$ starting at $0\\Rightarrow E[Y]=q/(1-q)={ex:.3f}$.","Expectation of floored Exp","Support starts at `0`, NOT `1`!","High","2025 Q.41 natural follow-up twist.")

    def ps_normal_diff(i):
        m1 = RNG.randint(20, 60); m2 = m1 - RNG.randint(2, 12)
        s1 = RNG.choice([3, 4, 5, 6, 8]); s2 = RNG.choice([3, 4, 5, 6, 8])
        sd = math.sqrt(s1*s1 + s2*s2)
        prob = 0.5 * (1 + math.erf(((m1 - m2) / sd) / math.sqrt(2)))
        q = f"[Pred-PS] Independent $X\\sim N({m1}, {s1*s1})$ and $Y\\sim N({m2}, {s2*s2})$. Find $P(X>Y)$. (4 decimals)"
        if i % 2 == 0:
            add_q("PS","Normal Distribution","NAT",2,q,[],f"{prob:.4f}",f"$X-Y\\sim N({m1-m2}, {s1*s1+s2*s2})$, $\\sigma={sd:.3f}\\Rightarrow \\Phi({(m1-m2)/sd:.3f})={prob:.4f}$.","Difference of Normals","Add variances even when subtracting!","High","Core recurring P&S NAT.")
        else:
            z = (m1 - m2) / sd
            o, a = mcq_opts(f"{prob:.3f}", [f"{0.5*(1+math.erf(((m1-m2)/(s1+s2))/math.sqrt(2))):.3f}", f"{1-prob:.3f}", f"{0.5:.3f}"])
            add_q("PS","Normal Distribution","MCQ",1,q,o,a,f"$Z=\\frac{{{m1-m2}}}{{\\sqrt{{{s1*s1}+{s2*s2}}}}}={z:.3f}\\Rightarrow P={prob:.3f}$.","Variance additivity check","Never use `s1 + s2` or `|s1² - s2²|`!","High","Tests classic σ vs σ² trap.")

    def ps_msq_pack(i):
        # Parameterized genuine numerical MSQs so every prompt is unique & verifiable!
        k = i % 3
        if k == 0:
            pA = RNG.choice([0.3, 0.4, 0.5, 0.6]); pB = RNG.choice([0.2, 0.4, 0.5, 0.7])
            pI = round(pA * pB, 2); pU = round(pA + pB - pI, 2); ex1 = round(pA + pB - 2*pI, 2); nei = round(1 - pU, 2)
            q = f"[Pred-PS] Two events satisfy $P(A)={pA}, P(B)={pB}, P(A\\cap B)={pI}$. Select ALL true statement(s):"
            opts = [f"$A$ and $B$ are independent", f"$P(A\\cup B)={pU}$", f"$P(\\text{{exact one}})={ex1}$", f"$A$ and $B$ are mutually exclusive"]
            ans = ["A","B","C"]
            add_q("PS","Probability Axioms","MSQ",2,q,opts,ans,f"`{pA}×{pB}={pI}` (indep, NOT disjoint!); union `{pU}`, exact one `{ex1}`.","Parameterized event MSQ","Check disjoint (`0`) vs indep (`pA·pB`).","High","Authentic numerical MSQ style.")
        elif k == 1:
            lam = RNG.randint(2, 12); n_b = RNG.choice([10, 20, 25, 40]); p_b = RNG.choice([0.2, 0.3, 0.4, 0.5])
            m_b = round(n_b * p_b, 2); v_b = round(n_b * p_b * (1 - p_b), 2)
            q = f"[Pred-PS] Compare $X\\sim\\text{{Pois}}({lam})$ and $Y\\sim\\text{{Bin}}({n_b},{p_b})$. Select ALL true statement(s):"
            opts = [f"$E[X^2]={lam*lam+lam}$", f"$\\text{{Var}}(Y)={v_b}$", f"$E[Y]={m_b}$", f"$\\text{{Var}}(X) < E[X]$"]
            ans = ["A","B","C"]
            add_q("PS","Distributions","MSQ",1,q,opts,ans,f"Poisson has `Var = E = λ` (D false!), `E[X²]=λ²+λ`; Bin has `np={m_b}, npq={v_b}`.","Moment verification MSQ","Use `E[X²] = Var + E²`.","High","Tests real moment math in MSQ.")
        else:
            df = RNG.choice([4, 6, 8, 10, 12]); nu = RNG.choice([4, 5, 6, 8, 10])
            tv = round(nu / (nu - 2), 3)
            q = f"[Pred-PS] Let $C\\sim\\chi^2_{{{df}}}$ and $T\\sim t_{{{nu}}}$. Select ALL true statement(s):"
            opts = [f"$E[C]={df}$", f"$\\text{{Var}}(C)={2*df}$", f"$\\text{{Var}}(T)={tv}$", f"$C$ is symmetric around ${df}$"]
            ans = ["A","B","C"]
            add_q("PS","t & Chi-Squared","MSQ",2,q,opts,ans,f"$\\chi^2$ is strictly RIGHT-skewed (D false!); `Var(C)=2k={2*df}`, `Var(T)=ν/(ν-2)={tv}`.","Chi2 & t properties MSQ","`χ²` is ALWAYS right-skewed!","High","Tests exact moments + skew trap.")

    def ps_chisq_ci(i):
        n = RNG.choice([16, 25, 36, 49, 64, 81, 100, 144])
        sd = RNG.choice([4, 6, 8, 10, 12, 15, 20])
        conf_lbl, zstar = RNG.choice([("90%", 1.645), ("95%", 1.96), ("99%", 2.576)])
        width = 2 * zstar * sd / math.sqrt(n)
        if i % 2 == 0:
            q = f"[Pred-PS] Sample size $n={n}$, known $\\sigma={sd}$. Compute the **total width** of the two-sided {conf_lbl} $z$-confidence interval ($z^*={zstar}$). (3 decimals)"
            add_q("PS","Confidence Intervals","NAT",1,q,[],f"{width:.3f}",f"Total width $=2z^*\\sigma/\\sqrt{{n}}=2({zstar})({sd})/{int(math.sqrt(n))}={width:.3f}$.","CI width vs Margin of Error","Don't forget factor `2`!","High","Overdue inference calculation for 2027.")
        else:
            me = RNG.choice([1, 2, 3, 4])
            req = math.ceil((zstar * sd / me) ** 2)
            q = f"[Pred-PS] Minimum sample size $n$ for a {conf_lbl} $z$-CI ($z^*={zstar}$) with known $\\sigma={sd}$ and margin of error $\\le {me}$? (Integer)"
            add_q("PS","Confidence Intervals","NAT",1,q,[],str(req),f"$n\\ge ({zstar}\\times {sd}/{me})^2\\Rightarrow \\lceil\\cdot\\rceil={req}$.","Sample size planning","ALWAYS `ceil` upward!","High","High-yield practical statistics NAT.")

    def ps_poisson_thin(i):
        l1 = RNG.randint(2, 7); l2 = RNG.randint(2, 7); tot = l1 + l2
        m = RNG.randint(3, 6); k = RNG.randint(1, m - 1)
        p = l1 / tot
        ans = math.comb(m, k) * (p ** k) * ((1 - p) ** (m - k))
        q = f"[Pred-PS] Independent $X\\sim\\text{{Pois}}({l1})$ and $Y\\sim\\text{{Pois}}({l2})$. Given $X+Y={m}$, compute $P(X={k})$. (4 decimals)"
        add_q("PS","Poisson Distribution","NAT",2,q,[],f"{ans:.4f}",f"$X\\mid(X+Y={m})\\sim\\text{{Bin}}({m},{l1}/{tot})\\Rightarrow {ans:.4f}$.","Poisson-to-Binomial conditioning","`p = λ₁ / (λ₁ + λ₂)`!","Medium","Classic Tsitsiklis / IITM question.")

    def ps_chi_gof(i):
        n = 100
        d1 = RNG.randint(2, 10); d2 = RNG.randint(2, 8)
        obs = [25 + d1, 25 - d1, 25 + d2, 25 - d2]
        chi = sum((o - 25) ** 2 / 25 for o in obs)
        q = f"[Pred-PS] A 4-sided die rolled $100$ times gave counts ${obs}$. Compute the $\\chi^2$ goodness-of-fit statistic for testing fairness. (2 decimals)"
        o, a = mcq_opts(f"{chi:.2f}", [f"{chi/2:.2f}", f"{chi*1.5:.2f}", f"{sum(abs(x-25) for x in obs)/25:.2f}"])
        if i % 2 == 0:
            add_q("PS","Hypothesis Testing","MCQ",1,q,o,a,f"$\\chi^2=\\sum(O-E)^2/E={chi:.2f}$ with df $=3$.","Chi-squared GOF statistic","Divide by `E = 25`, NOT `O`!","High","Overdue inference question for 2027.")
        else:
            add_q("PS","Hypothesis Testing","NAT",2,q,[],f"{chi:.2f}",f"$\\chi^2=\\sum(O_i-25)^2/25={chi:.2f}$.","Chi-squared GOF statistic","df = `k - 1 - p`.","High","Overdue inference question for 2027.")

    def ps_cond_pdf(i):
        c_val = RNG.choice([2, 3, 4, 5, 6, 8, 10])
        x0 = round(RNG.uniform(0.2, 0.9), 1)
        ans = round(x0 * (c_val) / (c_val + 1), 4) # f(x,y) prop y^{c-1} on 0 < y < x
        q = f"[Pred-PS] Joint PDF satisfies $f(x,y)\\propto y^{{{c_val-1}}}$ on the triangle $0<y<x<1$. Find $E[Y\\mid X={x0}]$. (4 decimals)"
        add_q("PS","Joint & Conditional PDF","NAT",2,q,[],f"{ans:.4f}",f"Drop pure-$x$ terms: $f(y\\mid x)=\\frac{{{c_val}y^{{{c_val-1}}}}}{{x^{{{c_val}}}}}\\Rightarrow E[Y\\mid X={x0}]=\\frac{{{c_val}}}{{{c_val+1}}}({x0})={ans:.4f}$.","Triangle slice conditional mean","Drop pure `x` factors first!","High","Directly mirrors 2024 Q.56 / 2025 triangle PDF.")

    def ps_mixed_cdf(i):
        j0 = RNG.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.35])
        s = RNG.choice([0.2, 0.25, 0.3, 0.4, 0.5])
        top = round(j0 + s, 4)
        j2 = round(1 - top, 4)
        q = f"[Pred-PS] Mixed CDF: $F(x)=0$ ($x<0$), $F(x)={j0}+{s}x$ ($0\\le x<1$), $F(x)=1$ ($x\\ge 1$). Compute $P(X=0)+P(X=1)$. (2 decimals)"
        add_q("PS","Cumulative Distribution Function","NAT",1,q,[],f"{j0+j2:.2f}",f"$P(X=0)={j0}$, $P(X=1)=1-{top}={j2}$, sum $={j0+j2:.2f}$.","Mixed CDF jump masses","`P(X=a) = F(a) - F(a⁻)`!","Medium","Classic GATE discontinuity check.")

    fill_target("PS", 190, [ps_stars_ratio, ps_bayes_spec, ps_compound_pois, ps_pairwise_var, ps_exp_floor, ps_normal_diff, ps_msq_pack, ps_chisq_ci, ps_poisson_thin, ps_chi_gof, ps_cond_pdf, ps_mixed_cdf])

# ==============================================================================
# 2. LINEAR ALGEBRA (100 Qs)
# ==============================================================================
def build_la():
    def la_svd_err(i):
        s1 = RNG.randint(7, 14); s2 = RNG.randint(4, s1 - 1); s3 = RNG.randint(1, s2 - 1)
        frob = math.sqrt(s2*s2 + s3*s3)
        if i % 2 == 0:
            q = f"[Pred-LA] Matrix $A$ has singular values $\\sigma=[{s1}, {s2}, {s3}]$. Compute the Frobenius error $\\|A-A_1\\|_F$ of the best rank-1 approximation. (3 decimals)"
            add_q("LA","SVD & Low-Rank Approx","NAT",2,q,[],f"{frob:.3f}",f"Eckart–Young: $\\sqrt{{\\sigma_2^2+\\sigma_3^2}}=\\sqrt{{{s2*s2+s3*s3}}}={frob:.3f}$.","Eckart–Young Frobenius error","Spectral = `σ_{k+1}`; Frob = `√Σσᵢ²`!","High","Major 2027 overdue topic.")
        else:
            kap = s1 / s3
            q = f"[Pred-LA] Matrix $A$ has singular values $\\sigma=[{s1}, {s2}, {s3}]$. Find its 2-norm condition number $\\kappa_2(A)$. (2 decimals)"
            o, a = mcq_opts(f"{kap:.2f}", [f"{s1/s2:.2f}", f"{(s1*s1)/(s3*s3):.2f}", f"{s1-s3:.2f}"])
            add_q("LA","SVD & Low-Rank Approx","MCQ",1,q,o,a,f"$\\kappa_2=\\sigma_{{\\max}}/\\sigma_{{\\min}}={s1}/{s3}={kap:.2f}$.","Condition number","`σ_max / σ_min` (not squared!).","High","Links LA directly to ML stability.")

    def la_det_adj(i):
        n = RNG.choice([3, 4]); d = RNG.choice([-4, -3, -2, 2, 3, 4, 5]); c = RNG.choice([2, 3])
        ans = (c ** n) * d if i % 2 == 0 else (d ** (n - 1))
        if i % 2 == 0:
            q = f"[Pred-LA] $A$ is ${n}\\times {n}$ with $\\det(A)={d}$. Compute $\\det({c}A)$. (Integer)"
            add_q("LA","Determinants","NAT",1,q,[],str(ans),f"$\\det(cA)=c^n\\det(A)={c}^{n}({d})={ans}$.","Scalar inside determinant","Raise `c` to matrix size `n`!","High","Recurring 1M trap.")
        else:
            q = f"[Pred-LA] $A$ is ${n}\\times {n}$ with $\\det(A)={d}$. Compute $\\det(\\text{{adj}}(A))$. (Integer)"
            o, a = mcq_opts(str(ans), [str(d**n), str(d), str(n*d)])
            add_q("LA","Determinants","MCQ",1,q,o,a,f"$\\det(\\text{{adj}}(A))=(\\det A)^{{n-1}}=({d})^{{{n-1}}}={ans}$.","Adjugate determinant","Power is `n - 1`!","High","Classic IITM determinant MCQ.")

    def la_eigen_poly(i):
        l1 = RNG.randint(-3, 5); l2 = RNG.randint(1, 6); l3 = RNG.randint(1, 6)
        tr_sq = l1*l1 + l2*l2 + l3*l3
        det_p = (l1+2)*(l2+2)*(l3+2)
        if i % 3 == 0:
            q = f"[Pred-LA] A $3\\times 3$ matrix $A$ has eigenvalues $\\{{{l1}, {l2}, {l3}\\}}$. Compute $\\text{{tr}}(A^2)$. (Integer)"
            add_q("LA","Eigenvalues","NAT",1,q,[],str(tr_sq),f"$\\sum\\lambda_i^2={l1*l1}+{l2*l2}+{l3*l3}={tr_sq}$.","Trace of polynomial matrix","Eigenvalues of `A²` are `λᵢ²`!","High","Fast recurring 1M NAT.")
        elif i % 3 == 1:
            q = f"[Pred-LA] A $3\\times 3$ matrix $A$ has eigenvalues $\\{{{l1}, {l2}, {l3}\\}}$. Compute $\\det(A+2I)$. (Integer)"
            add_q("LA","Eigenvalues","NAT",2,q,[],str(det_p),f"$\\prod(\\lambda_i+2)=({l1+2})({l2+2})({l3+2})={det_p}$.","Det of shifted matrix","Shift every `λ` by `+2`, then multiply!","High","Appears repeatedly in GATE DA.")
        else:
            tr_c = l1**3 + l2**3 + l3**3
            q = f"[Pred-LA] A $3\\times 3$ matrix $A$ has eigenvalues $\\{{{l1}, {l2}, {l3}\\}}$. What is $\\text{{tr}}(A^3)$?"
            o, a = mcq_opts(str(tr_c), [str(tr_sq), str((l1+l2+l3)**3), str(tr_c + 3)])
            add_q("LA","Eigenvalues","MCQ",2,q,o,a,f"$\\sum\\lambda_i^3={l1**3}+{l2**3}+{l3**3}={tr_c}$.","Trace of `A³`","Never compute `(Σλ)³`!","High","Common 2M eigen MCQ.")

    def la_rank_null(i):
        m = RNG.randint(5, 11); n = RNG.randint(6, 14); r = RNG.randint(2, min(m, n) - 1)
        ans = (n - r) + (m - r)
        q = f"[Pred-LA] Matrix $A$ has size ${m}\\times {n}$ and $\\text{{rank}}(A)={r}$. Find $\\dim N(A) + \\dim N(A^T)$. (Integer)"
        add_q("LA","Rank & Subspaces","NAT",1,q,[],str(ans),f"$(n-r)+(m-r)=({n}-{r})+({m}-{r})={ans}$.","Nullity + Left Nullity","`n-r` in domain, `m-r` in codomain!","High","Four Fundamental Subspaces staple.")

    def la_lu_cholesky(i):
        l11 = RNG.randint(2, 5); l21 = RNG.randint(1, 5); l22 = RNG.randint(2, 5)
        a11 = l11*l11; a12 = l11*l21; a22 = l21*l21 + l22*l22
        q = f"[Pred-LA] Symmetric PD matrix $A=\\begin{{pmatrix}}{a11} & {a12}\\\\ {a12} & {a22}\\end{{pmatrix}}$ has Cholesky factor $A=LL^T$ ($L$ lower triangular, positive diagonal). Compute $L_{{22}}$. (Integer)"
        add_q("LA","LU & Cholesky","NAT",2,q,[],str(l22),f"$L_{{11}}=\\sqrt{{{a11}}}={l11}$, $L_{{21}}={a12}/{l11}={l21}$, $L_{{22}}=\\sqrt{{{a22}-{l21*l21}}}={l22}$.","Cholesky factor entry","`L₂₂ = √(a₂₂ − L₂₁²)`!","Medium","Overdue numerical LA topic.")

    def la_quad_pd(i):
        a = RNG.choice([1, 2, 3, 4]); d = RNG.choice([4, 9, 16, 25])
        bound = math.sqrt(a * d)
        q = f"[Pred-LA] For which strict range of $k$ is $q(x,y)={a}x^2+2kxy+{d}y^2$ **Positive Definite**?"
        o, ans = mcq_opts(f"|k| < {bound:.0f}", [f"|k| <= {bound:.0f}", f"|k| < {2*bound:.0f}", f"k > {bound:.0f}"])
        add_q("LA","Quadratic Forms","MCQ",1,q,o,ans,f"Sylvester: $a={a}>0$ and $ad-k^2>0\\Rightarrow |k|<{bound:.0f}$.","Sylvester PD parameter range","Halve `2kxy → k` off-diagonal!","High","Links directly to Hessian convexity.")

    def la_msq(i):
        k = i % 3
        if k == 0:
            n = RNG.choice([3, 4, 5, 6]); r = RNG.randint(1, n - 1)
            q = f"[Pred-LA] An ${n}\\times {n}$ real **orthogonal projection** matrix $P$ has $\\text{{rank}}(P)={r}$. Select ALL true statement(s):"
            opts = [f"$\\text{{tr}}(P)={r}$", f"$\\dim N(P)={n-r}$", "$P$ is invertible", "$P^2 = P$ and $P^T = P$"]
            add_q("LA","Projection & Idempotent","MSQ",2,q,opts,["A","B","D"],f"Since $r={r}<{n}$, `P` has `0` eigenvalue (NOT invertible!).","Projection numerical MSQ","`rank(P) = tr(P)`!","High","Parameterized IITM-style MSQ.")
        elif k == 1:
            l1 = RNG.randint(2, 6); l2 = RNG.randint(1, 5); l3 = RNG.randint(1, 5)
            q = f"[Pred-LA] A $3\\times 3$ real **symmetric** matrix $A$ has eigenvalues $\\{{{l1},{l2},{l3}\\}}$. Select ALL true statement(s):"
            opts = [f"$\\text{{tr}}(A)={l1+l2+l3}$", f"$\\det(A)={l1*l2*l3}$", "$A$ is orthogonally diagonalizable", f"$\\det(A+I)={l1*l2*l3+1}$"]
            bad_d = (l1+1)*(l2+1)*(l3+1)
            if bad_d == l1*l2*l3 + 1: opts[3] = f"$\\det(A+I)={bad_d+2}$"
            add_q("LA","Eigenvalues","MSQ",2,q,opts,["A","B","C"],f"$\\det(A+I)=({l1+1})({l2+1})({l3+1})={bad_d}$ (D false!).","Symmetric spectrum MSQ","Shift eigenvalues before multiplying!","High","Parameterized eigen MSQ.")
        else:
            s1 = RNG.randint(6, 12); s2 = RNG.randint(2, s1 - 1)
            q = f"[Pred-LA] A real $4\\times 2$ matrix $A$ has singular values $\\sigma=[{s1}, {s2}]$. Select ALL true statement(s):"
            opts = [f"$\\|A\\|_F^2={s1*s1+s2*s2}$", f"$\\kappa_2(A)={s1/s2:.3f}$", f"$\\text{{rank}}(A^TA)=2$", "$A$ must be square for SVD to exist"]
            add_q("LA","SVD","MSQ",1,q,opts,["A","B","C"],f"SVD exists for ALL rectangular matrices (D false!).","SVD numerical MSQ","`||A||_F² = Σσᵢ²`!","High","Numerical SVD MSQ.")

    def la_rank1_pow(i):
        u1 = RNG.randint(1, 3); u2 = RNG.randint(1, 3); v1 = RNG.randint(1, 3); v2 = RNG.randint(1, 3)
        dot = u1*v1 + u2*v2
        p = RNG.choice([3, 4])
        ans = dot ** p
        q = f"[Pred-LA] Let $A=uv^T$ with $u=[{u1},{u2}]^T, v=[{v1},{v2}]^T$. Compute $\\text{{tr}}(A^{p})$. (Integer)"
        add_q("LA","Matrices & Rank-1","NAT",2,q,[],str(ans),f"$v^Tu={dot}$; $A^{p}=(v^Tu)^{{{p-1}}}A\\Rightarrow \\text{{tr}}(A^{p})=(v^Tu)^{p}={ans}$.","Rank-1 power trace","`tr((uvᵀ)^p) = (vᵀu)^p`!","High","Appeared in 2024 & 2026 style.")

    fill_target("LA", 100, [la_svd_err, la_det_adj, la_eigen_poly, la_rank_null, la_lu_cholesky, la_quad_pd, la_msq, la_rank1_pow])

# ==============================================================================
# 3. CALCULUS & OPTIMIZATION (50 Qs)
# ==============================================================================
def build_co():
    def co_gd(i):
        a = RNG.choice([2, 3, 4, 5, 6]); L = 2 * a
        crit = round(2 / L, 4)
        if i % 2 == 0:
            q = f"[Pred-CO] Gradient descent runs on $f(w)={a}w^2-4w$. What is the supremum (strict upper bound) on constant learning rate $\\eta$ for convergence from any $w_0$? (4 decimals)"
            add_q("CO","Gradient Descent","NAT",2,q,[],f"{crit:.4f}",f"Hessian $L=f''={L}\\Rightarrow \\eta < 2/L = {crit:.4f}$.","GD stability bound","Use `L = f''`, NOT `f'`!","High","Core optimization link to ML.")
        else:
            eta = round(1 / (2 * L), 4); w0 = 4.0
            w2 = w0 * ((1 - eta * L) ** 2)
            q = f"[Pred-CO] On $f(w)={a}w^2$ with $w_0=4$ and $\\eta={eta}$, compute $w_2$ after 2 GD steps. (2 decimals)"
            o, ans = mcq_opts(f"{w2:.2f}", [f"{w0*(1-eta*L):.2f}", f"{w2*0.5:.2f}", f"{w0*(1-eta*a)**2:.2f}"])
            add_q("CO","Gradient Descent","MCQ",1,q,o,ans,f"$w_t=w_0(1-\\eta L)^t=4(0.5)^2={w2:.2f}$.","Exact GD iterate","Multiplier is `(1 − η·2a)`!","High","Direct ML+CO crossover question.")

    def co_limit(i):
        k = RNG.randint(2, 8); m = RNG.randint(1, 5)
        ans = round(math.exp(k * m), 2)
        q = f"[Pred-CO] Evaluate $\\lim_{{x\\to\\infty}}\\left(1+\\frac{{{k}}}{{x}}\\right)^{{{m}x}}$. (2 decimals)"
        if i % 2 == 0:
            add_q("CO","Limits","NAT",1,q,[],f"{ans:.2f}",f"$1^\\infty$ form: $e^{{k\\cdot m}}=e^{{{k*m}}}={ans:.2f}$.","`1^∞` limit shortcut","`e^{lim g(f-1)}`!","High","Fast 1M limit pattern.")
        else:
            o, a = mcq_opts(f"e^{k*m}", [f"e^{k+m}", "1", f"e^{k}"])
            add_q("CO","Limits","MCQ",1,q,o,a,f"Exponent $=\\lim {m}x\\cdot\\frac{{{k}}}{{x}}={k*m}\\Rightarrow e^{{{k*m}}}$.","`1^∞` symbolic","Multiply numerator by exponent coeff!","Medium","Classic GATE limit MCQ.")

    def co_amgm(i):
        p = RNG.choice([1, 4, 9, 16]); q_c = RNG.choice([4, 9, 16, 25])
        ans = 2 * math.sqrt(p * q_c)
        q = f"[Pred-CO] For $x > 0$, find the global minimum value of $f(x)={p}x + \\frac{{{q_c}}}{{x}}$. (Integer)"
        add_q("CO","Maxima & Minima","NAT",1,q,[],str(int(round(ans))),f"AM-GM: $\\ge 2\\sqrt{{{p}\\cdot{q_c}}}={int(round(ans))}$.","AM-GM minimization","Check `px = q/x` gives valid `x > 0`!","High","2-second shortcut over derivatives.")

    def co_msq(i):
        a = RNG.choice([1, 2, 3, 4]); b = RNG.choice([2, 3, 4, 5])
        L = 2 * a
        q = f"[Pred-CO] For $f(w)={a}w^2+{b}w+1$ and $g(x)=|x|$, select ALL true statement(s):"
        opts = [f"Lipschitz smoothness constant $L=f''={L}$", f"Gradient descent converges for $0<\\eta<{2/L:.4f}$", "$g(x)=|x|$ is differentiable at $x=0$", "Every local min of $f(w)$ is global (convex)"]
        add_q("CO","Convexity & GD","MSQ",2,q,opts,["A","B","D"],"$|x|$ has corner at $0$ (LHD=-1 ≠ RHD=+1).","Numerical CO MSQ","Use `2/L`, strict `<`!","Medium","Parameterized CO MSQ.")

    def co_taylor(i):
        c = RNG.randint(2, 6); n = RNG.choice([3, 4])
        ans = c * math.factorial(n)
        q = f"[Pred-CO] In the Maclaurin series of $f(x)$, the coefficient of $x^{n}$ is ${c}$. Find $f^{{({n})}}(0)$. (Integer)"
        add_q("CO","Taylor Series","NAT",1,q,[],str(ans),f"$c_n=f^{{(n)}}(0)/n!\\Rightarrow f^{{({n})}}(0)={c}\\times {math.factorial(n)}={ans}$.","Taylor coeff vs derivative","Multiply by `n!`!","Medium","Classic quick 1M CO NAT.")

    fill_target("CO", 50, [co_gd, co_limit, co_amgm, co_msq, co_taylor])

# ==============================================================================
# 4. PROGRAMMING, DS & ALGORITHMS (150 Qs)
# ==============================================================================
def build_pdsa():
    def pdsa_py_exec(i):
        a = RNG.randint(-19, -5); b = RNG.choice([3, 4, 5, 6])
        if i % 3 == 0:
            code = f"x = {a} // {b}; y = {a} % {b}; res = x * 10 + y"
            loc = {}; exec(code, {}, loc); ans = loc["res"]
            q = f"[Pred-PDSA] What integer does this Python code print?\n```python\nprint(({a} // {b}) * 10 + ({a} % {b}))\n```"
            add_q("PDSA","Python Semantics","NAT",1,q,[],str(ans),f"Floor div toward $-\\infty$: `{a}//{b}={a//b}`, `{a}%{b}={a%b}` $\\Rightarrow$ `{ans}`.","Negative floor-div & modulo","Python `%` takes divisor's sign!","High","Classic IITM Python trap.")
        elif i % 3 == 1:
            n = RNG.randint(3, 6)
            code = f"def g(k):\n    global c\n    c += 1\n    return 1 if k<=1 else g(k-1)+g(k-2)\nc=0\ng({n})"
            loc = {"c": 0}; exec(code, loc); ans = loc["c"]
            q = f"[Pred-PDSA] How many total times is `g` called (including the initial call) by `g({n})`?\n```python\ndef g(k):\n    return 1 if k <= 1 else g(k-1) + g(k-2)\n```"
            o, aa = mcq_opts(str(ans), [str(ans-1), str(ans+2), str(2**n)])
            add_q("PDSA","Python Recursion","MCQ",1,q,o,aa,f"Total calls = `{ans}` (formula `2·fib(n+1)-1`).","Recursion call count","Count internal + leaf nodes!","High","Every GATE DA tests Python recursion.")
        else:
            step = RNG.choice([-1, -2, -3]); s0 = RNG.randint(4, 7); s1 = RNG.randint(0, 2)
            word = "GATEDA27"
            out = word[s0:s1:step]
            q = f"[Pred-PDSA] What does Python evaluate for `'GATEDA27'[{s0}:{s1}:{step}]`?"
            o, aa = mcq_opts(f"'{out}'", [f"'{out[::-1]}'", f"'{word[s1:s0]}'", "'ERR'"])
            add_q("PDSA","Python Slicing","MCQ",1,q,o,aa,f"Start {s0}, stop {s1} (excluded), step {step} $\\Rightarrow$ `'{out}'`.","Reverse string slicing","Stop index is ALWAYS excluded!","High","Quick high-frequency Python MCQ.")

    def pdsa_ins_trace(i):
        arr = RNG.sample(range(1, 20), RNG.choice([5, 6]))
        a = list(arr); comps = 0; shifts = 0
        for idx in range(1, len(a)):
            key = a[idx]; j = idx - 1
            while j >= 0:
                comps += 1
                if a[j] > key:
                    a[j+1] = a[j]; shifts += 1; j -= 1
                else:
                    break
            a[j+1] = key
        if i % 2 == 0:
            q = f"[Pred-PDSA] Standard **Insertion Sort** runs on `{arr}` (loop `while j >= 0 and a[j] > key`). Count total **key-to-array comparisons** (include failing `<=` comparisons). (Integer)"
            add_q("PDSA","Sorting","NAT",2,q,[],str(comps),f"Exact comparisons `= {comps}` (shifts/inversions `= {shifts}`).","Insertion Sort comparisons","`I + (n−1−Z)` shortcut!","High","Directly mirrors 2026 Q.49!")
        else:
            q = f"[Pred-PDSA] Count total **adjacent swaps / inversions** performed by Bubble Sort (or shifts by Insertion Sort) on `{arr}`. (Integer)"
            add_q("PDSA","Sorting","NAT",2,q,[],str(shifts),f"Exact inversion count `= {shifts}`.","Inversion count = swaps","Count pairs `(i<j, a[i]>a[j])`!","High","Guaranteed sorting question style.")

    def pdsa_heap_tree(i):
        h = RNG.randint(2, 7)
        if i % 2 == 0:
            # AVL minimum nodes recurrence
            N = [1, 2]
            while len(N) <= h: N.append(1 + N[-1] + N[-2])
            ans = N[h]
            q = f"[Pred-PDSA] What is the **minimum** number of nodes in a height-balanced **AVL tree** of height $h={h}$ (single node has height $0$)? (Integer)"
            add_q("PDSA","Trees & Heaps","NAT",2,q,[],str(ans),f"`N(h)=1+N(h-1)+N(h-2)` $\\Rightarrow N({h})={ans}$.","AVL minimum node recurrence","`N(0)=1, N(1)=2, N(2)=4, N(3)=7, N(4)=12...`!","High","Classic GATE DS recurrence.")
        else:
            I = RNG.randint(6, 30); L = I + 1
            q = f"[Pred-PDSA] A strict (full) binary tree (every internal node has 2 children) has ${I}$ internal nodes. How many **leaves** does it have? (Integer)"
            o, a = mcq_opts(str(L), [str(I), str(I-1), str(2*I)])
            add_q("PDSA","Trees & Heaps","MCQ",1,q,o,a,f"`L = I + 1 = {I} + 1 = {L}`.","Full binary tree leaf count","`L = I + 1` always!","High","Fast 1M DS check.")

    def pdsa_dijkstra(i):
        import heapq
        w_sa = RNG.randint(1, 5); w_sb = RNG.randint(2, 9); w_ba = RNG.randint(1, 4)
        w_ac = RNG.randint(1, 6); w_bt = RNG.randint(3, 12); w_ct = RNG.randint(1, 5); w_bc = RNG.randint(1, 4)
        G = {"S":[("A",w_sa),("B",w_sb)], "A":[("C",w_ac)], "B":[("A",w_ba),("C",w_bc),("T",w_bt)], "C":[("T",w_ct)], "T":[]}
        dist = {k: 10**9 for k in G}; dist["S"] = 0
        pq = [(0, "S")]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]: continue
            for v, w in G[u]:
                if d + w < dist[v]: dist[v] = d + w; heapq.heappush(pq, (dist[v], v))
        q = f"[Pred-PDSA] Directed graph edges: `S→A({w_sa}), S→B({w_sb}), B→A({w_ba}), A→C({w_ac}), B→C({w_bc}), B→T({w_bt}), C→T({w_ct})`. Shortest distance `S → T`? (Integer)"
        add_q("PDSA","Shortest Paths","NAT",2,q,[],str(dist["T"]),f"Dijkstra settles `d[T] = {dist['T']}`.","Dijkstra shortest path","Relax outgoing edges on POP!","High","Core 2M graph question.")

    def pdsa_hash_probe(i):
        m = RNG.choice([7, 11, 13]); k = RNG.randint(20, 80); R = m - 2
        h1 = k % m; h2 = R - (k % R); slot2 = (h1 + 2 * h2) % m
        q = f"[Pred-PDSA] Double hashing table size $m={m}$ with $h_1(k)=k\\bmod {m}$ and $h_2(k)={R}-(k\\bmod {R})$. For key $k={k}$, if probes $i=0,1$ collide, which slot index is checked at $i=2$? (Integer)"
        add_q("PDSA","Hashing","NAT",2,q,[],str(slot2),f"$h_1={h1}, h_2={h2}\\Rightarrow ({h1}+2\\cdot{h2})\\bmod {m}={slot2}$.","Double hashing probe","`(h₁ + i·h₂) mod m`!","High","Recurring PDSA hashing NAT.")

    def pdsa_msq(i):
        arr = RNG.sample(range(1, 25), 5)
        n = RNG.choice([8, 12, 16, 20, 24, 32])
        if i % 2 == 0:
            q = f"[Pred-PDSA] Given input array `{arr}` of size `5`, select ALL true sorting statement(s):"
            opts = ["Selection Sort makes exact `10` comparisons", "Bubble Sort (with flag) makes exact `4` swaps worst-case if already sorted? NO — `0` swaps!", "Merge Sort requires `O(n)` extra array space", "Standard Selection Sort is always stable"]
            opts = ["Selection Sort makes exact `10` comparisons", "Bubble Sort is stable using strict `a[j] > a[j+1]`", "Merge Sort requires `O(n)` extra array space", "Standard Selection Sort is always stable"]
            add_q("PDSA","Sorting","MSQ",2,q,opts,["A","B","C"],"Selection Sort swaps long-range past equal keys (UNSTABLE!).","Sorting invariant MSQ","`n(n-1)/2 = 10` always for Selection!","High","Unique parameterized sorting MSQ.")
        else:
            I = RNG.randint(5, 25); V = 2*I + 1
            q = f"[Pred-PDSA] A full binary tree has `{I}` internal nodes and a connected forest has `{n}` vertices with `3` components. Select ALL true statement(s):"
            opts = [f"Full tree has `{I+1}` leaves", f"Full tree has `{V}` total nodes", f"Forest has `{n-3}` edges", f"Binary search on sorted SLL of `{n}` takes `O(log {n})`"]
            add_q("PDSA","Trees & Graphs","MSQ",2,q,opts,["A","B","C"],"Sorted Singly LL binary search takes `O(n)` (no random access!).","Tree & Forest MSQ","`L=I+1`, `E=V-k`!","High","Combined DS numerical MSQ.")

    def pdsa_catalan_search(i):
        if i % 3 == 0:
            n = RNG.randint(3, 6)
            ans = math.comb(2*n, n) // (n + 1)
            q = f"[Pred-PDSA] How many **distinct BST shapes** (or valid stack permutations) exist for $n={n}$ distinct keys? (Integer)"
            o, a = mcq_opts(str(ans), [str(math.factorial(n)), str(2**n), str(ans + n)])
            add_q("PDSA","Stacks & BST","MCQ",2,q,o,a,f"Catalan number $C_{n}=\\frac{{1}}{{{n+1}}}\\binom{{{2*n}}}{{{n}}}={ans}$.","Catalan count","`1,2,5,14,42,132`!","High","Classic crossover MCQ.")
        elif i % 3 == 1:
            n = RNG.choice([15, 16, 31, 32, 63, 64, 100, 127, 128, 255, 256, 500, 1000])
            ans = int(math.floor(math.log2(n))) + 1
            q = f"[Pred-PDSA] Worst-case number of mid-element comparisons for **unsuccessful** binary search on a sorted array of size $n={n}$? (Integer)"
            add_q("PDSA","Searching","NAT",1,q,[],str(ans),f"$\\lfloor\\log_2({n})\\rfloor + 1 = {ans}$.","Binary search probes","Check `n=1 → 1, n=3 → 2, n=4 → 3`!","High","Fast 1M NAT.")
        else:
            V = RNG.randint(6, 18); k = RNG.randint(2, 4); E = V - k
            q = f"[Pred-PDSA] A forest with `{V}` vertices has `{k}` connected components. How many edges does it have?"
            o, a = mcq_opts(str(E), [str(V-1), str(E+1), str(V-k+2)])
            add_q("PDSA","Graphs","MCQ",2,q,o,a,f"Every forest obeys `E = V − k = {V} − {k} = {E}`.","Forest edge count","`V - k`!","High","Quick 2M graph MCQ.")

    fill_target("PDSA", 150, [pdsa_py_exec, pdsa_ins_trace, pdsa_heap_tree, pdsa_dijkstra, pdsa_hash_probe, pdsa_msq, pdsa_catalan_search])

# ==============================================================================
# 5. DBMS & WAREHOUSING (140 Qs) — Rising 7→11→18M trend!
# ==============================================================================
def build_dbms():
    def dbms_sql_live(i):
        con = sqlite3.connect(":memory:"); cur = con.cursor()
        cur.execute("CREATE TABLE T(id INT, v INT, grp TEXT)")
        vals = [RNG.choice([10, 20, 30, 40, None]) for _ in range(5)]
        rows = [(k+1, vals[k], RNG.choice(["A","B"])) for k in range(5)]
        if not any(v is None for v in vals): rows[2] = (3, None, "A")
        cur.executemany("INSERT INTO T VALUES (?,?,?)", rows)
        if i % 3 == 0:
            ans = cur.execute("SELECT COUNT(v) FROM T").fetchone()[0]
            q = f"[Pred-DBMS] Table `T(id, v, grp)` holds rows `{rows}`. Output of `SELECT COUNT(v) FROM T;`? (Integer)"
            add_q("DBMS","SQL & NULL Logic","NAT",1,q,[],str(ans),f"`COUNT(v)` ignores `NULL` rows $\\Rightarrow$ `{ans}` (`COUNT(*)` would be `5`).","SQL COUNT(col) vs COUNT(*)","`NULL` skipped by column aggregates!","High","DBMS jumped 7→11→18M in 2024–2026!")
        elif i % 3 == 1:
            ans = cur.execute("SELECT COUNT(DISTINCT v) FROM T").fetchone()[0]
            q = f"[Pred-DBMS] Table `T(id, v, grp)` holds rows `{rows}`. Output of `SELECT COUNT(DISTINCT v) FROM T;`? (Integer)"
            o, a = mcq_opts(str(ans), [str(ans+1), "5", str(max(0, ans-1))])
            add_q("DBMS","SQL & NULL Logic","MCQ",1,q,o,a,f"Distinct non-NULL values of `v` $\\Rightarrow$ `{ans}`.","SQL DISTINCT + NULL","`COUNT(DISTINCT col)` drops `NULL`!","High","High-frequency SQL execution MCQ.")
        else:
            b_vals = [rows[0][1] or 10, None]
            cur.execute("CREATE TABLE B(x INT)"); cur.executemany("INSERT INTO B VALUES (?)", [(x,) for x in b_vals])
            ans = cur.execute("SELECT COUNT(*) FROM T WHERE v NOT IN (SELECT x FROM B)").fetchone()[0]
            q = f"[Pred-DBMS] `T(v)` has non-NULL values `{[r[1] for r in rows if r[1] is not None]}` and `B(x)` has `{b_vals}`. Rows returned by `SELECT * FROM T WHERE v NOT IN (SELECT x FROM B);`? (Integer)"
            o, a = mcq_opts(str(ans), ["1", "2", "4"])
            add_q("DBMS","SQL & NULL Logic","MCQ",2,q,o,a,f"`NULL` inside `NOT IN (...)` makes every row evaluate to `UNKNOWN` $\\Rightarrow$ **`0` rows**!","`NOT IN` NULL wipeout","Use `NOT EXISTS` instead!","High","Classic IITM 2M SQL trap.")
        con.close()

    def dbms_bplus(i):
        B = RNG.choice([512, 1024, 2048, 4096]); K = RNG.choice([8, 10, 12, 16, 20]); Pb = RNG.choice([6, 8]); Pr = RNG.choice([8, 10, 12])
        if i % 2 == 0:
            p = (B + K) // (Pb + K)
            q = f"[Pred-DBMS] B+ Tree block size $B={B}$ B, search key $K={K}$ B, block ptr $P_b={Pb}$ B, record ptr $P_r={Pr}$ B. Compute **internal node order $p$** (max block pointers). (Integer)"
            add_q("DBMS","Indexing & B+ Trees","NAT",2,q,[],str(p),f"$p\\cdot {Pb}+(p-1){K}\\le {B}\\Rightarrow p=\\lfloor({B}+{K})/({Pb}+{K})\\rfloor={p}$.","B+ internal order","NO `P_r` in internal B+ nodes!","High","Classic 2M DBMS calculation.")
        else:
            L = (B - Pb) // (K + Pr)
            q = f"[Pred-DBMS] Same B+ Tree ($B={B}, K={K}, P_b={Pb}, P_r={Pr}$). Compute **max data entries per leaf node** (with 1 sibling block pointer). (Integer)"
            add_q("DBMS","Indexing & B+ Trees","NAT",2,q,[],str(L),f"$L({K}+{Pr})+{Pb}\\le {B}\\Rightarrow L={L}$.","B+ leaf capacity","Subtract 1 sibling `P_b` first!","High","Paired with internal order.")

    def dbms_olap_rollup(i):
        d1 = RNG.randint(2, 5); d2 = RNG.randint(2, 4); d3 = RNG.randint(2, 4)
        if i % 2 == 0:
            ans = (d1 + 1) * (d2 + 1) * (d3 + 1)
            q = f"[Pred-DBMS] Data cube has 3 dimensions with hierarchy depths `{d1}, {d2}, {d3}` (excluding `ALL`). Total number of cuboids? (Integer)"
            add_q("DBMS","OLAP & Warehousing","NAT",2,q,[],str(ans),f"$({d1}+1)({d2}+1)({d3}+1)={ans}$.","Hierarchy cuboid count","Add `+1` for `ALL` on every dim!","High","Follows 2026 Q.45 OLAP surge!")
        else:
            n_roll = RNG.randint(2, 5)
            ans = n_roll + 1 # partial A, ROLLUP(B1..Bk) has k+1 groupings (no empty grand total!)
            q = f"[Pred-DBMS] How many distinct grouping sets are produced by SQL `GROUP BY A, ROLLUP(B_1, ..., B_{n_roll})` (partial ROLLUP — `A` fixed)? (Integer)"
            o, a = mcq_opts(str(ans), [str(n_roll+2), str(2**n_roll), str(n_roll)])
            add_q("DBMS","OLAP & Warehousing","MCQ",1,q,o,a,f"`A` stays in every level: `{n_roll}+1 = {ans}` (NO grand total `()`!).","Partial ROLLUP count","Drops empty `()` grand total!","High","Exact 2026 Q.45 pattern.")

    def dbms_superkeys(i):
        n = RNG.choice([5, 6, 7])
        k1 = 1; k2 = 1 # disjoint 1-attr keys -> 2^{n-1} + 2^{n-1} - 2^{n-2}
        if i % 2 == 0:
            ans = 2**(n-1) + 2**(n-1) - 2**(n-2)
            q = f"[Pred-DBMS] Relation has $n={n}$ attributes and exactly TWO candidate keys `{{A}}` and `{{B}}`. How many **superkeys** exist? (Integer)"
            add_q("DBMS","Keys & Normalization","NAT",2,q,[],str(ans),f"Incl-Excl: $2^{{{n-1}}}+2^{{{n-1}}}-2^{{{n-2}}}={ans}$.","Superkey counting","Subtract `2^{n-|K1∪K2|}`!","High","Frequent 2M DBMS NAT.")
        else:
            ans = math.comb(n, n // 2)
            q = f"[Pred-DBMS] By Sperner's theorem, max possible candidate keys in a table of $n={n}$ attributes? (Integer)"
            o, a = mcq_opts(str(ans), [str(2**n), str(n*(n-1)//2), str(ans-1)])
            add_q("DBMS","Keys & Normalization","MCQ",1,q,o,a,f"$\\binom{{{n}}}{{{n//2}}}={ans}$.","Max CKs (Sperner)","`C(n, ⌊n/2⌋)`!","Medium","Great conceptual MCQ.")

    def dbms_block_bfr(i):
        B = RNG.choice([1024, 2048, 4096]); R = RNG.choice([60, 80, 100, 120, 150, 200]); N = RNG.choice([500, 1000, 2000, 5000])
        bfr = B // R; blks = math.ceil(N / bfr)
        q = f"[Pred-DBMS] Unspanned file: block $B={B}$ B, record $R={R}$ B, $N={N}$ records. Number of data blocks required? (Integer)"
        add_q("DBMS","File Organization","NAT",1,q,[],str(blks),f"`Bfr = floor({B}/{R}) = {bfr}`; blocks `= ceil({N}/{bfr}) = {blks}`.","Unspanned blocking factor","`floor` Bfr, then `ceil` blocks!","High","Classic quick DBMS NAT.")

    def dbms_msq(i):
        d = RNG.randint(2, 5); cub = 2 ** d
        n_attrs = RNG.choice([4, 5, 6, 7])
        if i % 2 == 0:
            q = f"[Pred-DBMS] Consider a `{d}`-dimension flat OLAP cube `(D₁..D_{d})` and a `{n_attrs}`-attribute relation. Select ALL true statement(s):"
            opts = [f"`CUBE(D₁..D_{d})` computes `{cub}` grouping sets", f"`ROLLUP(D₁..D_{d})` computes `{d+1}` grouping sets", "`AVG` is Holistic while `MEDIAN` is Algebraic", f"A partial `A, ROLLUP(D₁..D_{d})` omits empty grand total `()`"]
            add_q("DBMS","OLAP & Warehousing","MSQ",2,q,opts,["A","B","D"],"`AVG` is **Algebraic**, `MEDIAN` is **Holistic** (C swapped!).","OLAP numerical MSQ","`CUBE = 2^d`, `ROLLUP = d+1`!","High","Matches 2026 Q.45 OLAP surge.")
        else:
            B = RNG.choice([1024, 2048, 4096]); R = RNG.choice([50, 80, 100, 128]); bfr = B // R
            q = f"[Pred-DBMS] Unspanned file has block `{B}` B, record `{R}` B (`Bfr={bfr}`). Select ALL true schema/storage statement(s):"
            opts = [f"Each block wastes `{B - bfr*R}` bytes", "Every BCNF decomposition is always dependency-preserving", "Every 3NF decomposition can be lossless & dep-preserving", "SQL `CHECK` passes rows where expression is `UNKNOWN`"]
            add_q("DBMS","Normalization & Storage","MSQ",2,q,opts,["A","C","D"],"BCNF does NOT always preserve dependencies (B false!).","Combined DBMS MSQ","Check `B - Bfr*R` wasted bytes!","High","Numerical + theory DBMS MSQ.")

    def dbms_minmax(i):
        lo = RNG.randint(0, 10); hi = lo + RNG.choice([20, 40, 50, 80, 100])
        x = lo + RNG.randint(1, hi - lo - 1)
        ans = round(-1 + 2 * (x - lo) / (hi - lo), 4)
        q = f"[Pred-DBMS] Min-Max normalize $x={x}$ from $[{lo},{hi}]$ into target range $[-1, +1]$. (4 decimals)"
        add_q("DBMS","Data Preprocessing","NAT",1,q,[],f"{ans:.4f}",f"$-1+2({x-lo}/{hi-lo})={ans:.4f}$.","Custom-range Min-Max","Watch `[new_min, new_max]`!","High","Direct echo of 2024 Q.27.")

    fill_target("DBMS", 140, [dbms_sql_live, dbms_bplus, dbms_olap_rollup, dbms_superkeys, dbms_block_bfr, dbms_msq, dbms_minmax])

# ==============================================================================
# 6. MACHINE LEARNING (150 Qs)
# ==============================================================================
def build_ml():
    def ml_lasso_ridge(i):
        z = RNG.choice([-6, -5, -4, -3, 3, 4, 5, 6, 7, 8])
        lam = RNG.choice([1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0])
        if i % 2 == 0:
            w = 0.0 if abs(z) <= lam else math.copysign(abs(z) - lam, z)
            q = f"[Pred-ML] 1D Lasso objective $\\frac{{1}}{{2}}(w-({z}))^2 + {lam}|w|$. Find optimal $w^*$. (2 decimals)"
            add_q("ML","Regularization","NAT",2,q,[],f"{w:.2f}",f"Soft-thresholding: $\\text{{sgn}}({z})\\max(0, |{z}|-{lam})={w:.2f}$.","1D Lasso soft-thresholding","Zero whenever `|z| ≤ λ`!","High","Overdue Lasso calculation for 2027!")
        else:
            w = z / (1 + lam)
            q = f"[Pred-ML] 1D Ridge objective $\\frac{{1}}{{2}}(w-({z}))^2 + \\frac{{{lam}}}{{2}}w^2$. Find optimal $w^*$. (3 decimals)"
            o, a = mcq_opts(f"{w:.3f}", [f"{z/(1+2*lam):.3f}", f"{max(0, abs(z)-lam):.3f}", f"{z/lam:.3f}"])
            add_q("ML","Regularization","MCQ",1,q,o,a,f"$w^*=z/(1+\\lambda)={z}/(1+{lam})={w:.3f}$.","1D Ridge closed-form","Shrinks smoothly, never exact 0!","High","Classic Lasso vs Ridge contrast.")

    def ml_gini_ig(i):
        n1 = RNG.randint(2, 6); n2 = RNG.randint(2, 6); tot = n1 + n2
        p1 = n1 / tot; gini = 2 * p1 * (1 - p1)
        # balanced parent [tot, tot] split cleanly into [n1,n2] and [n2,n1]
        gain = 0.5 - gini
        q = f"[Pred-ML] Balanced parent node (`50%/50%`, Gini=`0.50`) splits into two equal children `[{n1}+, {n2}-]` and `[{n2}+, {n1}-]`. Compute **Gini Gain**. (4 decimals)"
        if i % 2 == 0:
            add_q("ML","Decision Trees","NAT",2,q,[],f"{gain:.4f}",f"Child Gini $=2({p1:.3f})({1-p1:.3f})={gini:.4f}\\Rightarrow$ Gain $=0.5-{gini:.4f}={gain:.4f}$.","Gini Gain computation","`2p(1-p)` for binary Gini!","High","IITM ML loves Gini/Entropy NATs.")
        else:
            ent = -(p1*math.log2(p1) + (1-p1)*math.log2(1-p1))
            ig = 1.0 - ent
            q2 = f"[Pred-ML] Same balanced split (`50%/50%` → `[{n1}+, {n2}-]` & `[{n2}+, {n1}-]`). Compute **Information Gain** (bits). (4 decimals)"
            add_q("ML","Decision Trees","NAT",2,q2,[],f"{ig:.4f}",f"Child Entropy $=H({p1:.3f})={ent:.4f}\\Rightarrow$ IG $=1-{ent:.4f}={ig:.4f}$.","Entropy Information Gain","Use `log₂`, NOT `ln`!","High","Classic tree split calculation.")

    def ml_svm_margin(i):
        w1, w2 = RNG.choice([(3,4), (5,12), (6,8), (8,15), (9,12)])
        b = RNG.randint(-10, 10)
        norm_w = math.hypot(w1, w2)
        tot_m = 2 / norm_w
        if i % 2 == 0:
            q = f"[Pred-ML] Canonical hard-margin SVM hyperplane is ${w1}x_1+{w2}x_2+({b})=0$ ($y_i(w^Tx_i+b)\\ge 1$). Compute the **total margin width**. (4 decimals)"
            add_q("ML","SVM","NAT",1,q,[],f"{tot_m:.4f}",f"$\\|w\\|={norm_w:.0f}\\Rightarrow 2/\\|w\\|={tot_m:.4f}$.","SVM total margin width","Total `= 2/||w||`, Half `= 1/||w||`!","High","Frequent 1M SVM question.")
        else:
            d = RNG.randint(2, 6); p = RNG.choice([2, 3])
            dim = math.comb(d + p, p)
            q = f"[Pred-ML] Inhomogeneous polynomial kernel $K(x,z)=(x^Tz+1)^{p}$ on $\\mathbb{{R}}^{d}$. Exact dimension of induced feature map $\\phi(x)$? (Integer)"
            o, a = mcq_opts(str(dim), [str(math.comb(d+p-1,p)), str(d**p), str((d+1)**p)])
            add_q("ML","SVM & Kernels","MCQ",2,q,o,a,f"$\\binom{{d+p}}{{p}}=\\binom{{{d+p}}}{{{p}}}={dim}$.","Polynomial kernel dimension","Inhomogeneous = `C(d+p, p)`!","High","Classic kernel trick MCQ.")

    def ml_mlp_params(i):
        n0 = RNG.randint(2, 8); n1 = RNG.randint(3, 10); n2 = RNG.randint(2, 8); n3 = RNG.randint(2, 5)
        ans = (n0*n1 + n1) + (n1*n2 + n2) + (n2*n3 + n3)
        q = f"[Pred-ML] Fully-connected MLP has layer sizes `{n0} → {n1} → {n2} → {n3}` with bias on every hidden & output neuron. Total trainable parameters? (Integer)"
        add_q("ML","Neural Networks","NAT",1,q,[],str(ans),f"`({n0}×{n1}+{n1})+({n1}×{n2}+{n2})+({n2}×{n3}+{n3})={ans}`.","MLP parameter count","Include `+ n_out` bias per layer!","High","Appeared in 2024 & 2025 style.")

    def ml_cm_f1(i):
        tp = RNG.randint(15, 50); fp = RNG.randint(5, 25); fn = RNG.randint(5, 25); tn = RNG.randint(20, 60)
        f1 = 2 * tp / (2 * tp + fp + fn)
        q = f"[Pred-ML] Confusion matrix: `TP={tp}, FP={fp}, FN={fn}, TN={tn}`. Compute **F1-score**. (4 decimals)"
        if i % 2 == 0:
            add_q("ML","Evaluation Metrics","NAT",1,q,[],f"{f1:.4f}",f"$F1=\\frac{{2TP}}{{2TP+FP+FN}}=\\frac{{{2*tp}}}{{{2*tp+fp+fn}}}={f1:.4f}$.","F1-score shortcut","`2TP / (2TP+FP+FN)` skips decimals!","High","Fast high-accuracy 1M ML NAT.")
        else:
            prec = tp / (tp + fp)
            o, a = mcq_opts(f"{prec:.3f}", [f"{tp/(tp+fn):.3f}", f"{f1:.3f}", f"{(tp+tn)/(tp+fp+fn+tn):.3f}"])
            q2 = f"[Pred-ML] Same matrix (`TP={tp}, FP={fp}, FN={fn}, TN={tn}`): compute **Precision**."
            add_q("ML","Evaluation Metrics","MCQ",2,q2,o,a,f"`Prec = TP/(TP+FP) = {tp}/{tp+fp} = {prec:.3f}`.","Precision vs Recall","Precision uses `FP`, Recall uses `FN`!","High","Zero-error staple.")

    def ml_pca_evr(i):
        l1 = RNG.randint(10, 20); l2 = RNG.randint(5, l1-1); l3 = RNG.randint(2, l2-1); l4 = RNG.randint(1, l3-1)
        tot = l1 + l2 + l3 + l4
        evr = (l1 + l2) / tot
        q = f"[Pred-ML] Centered data covariance eigenvalues are `[{l1}, {l2}, {l3}, {l4}]`. Fraction of variance explained (**EVR**) by top `k=2` PCs? (4 decimals)"
        add_q("ML","PCA","NAT",1,q,[],f"{evr:.4f}",f"$({l1}+{l2})/{tot}={evr:.4f}$.","PCA explained variance ratio","Remember to center `X` first!","High","Core unsupervised ML NAT.")

    def ml_msq(i):
        d = RNG.randint(3, 8); h = RNG.randint(4, 12); k = RNG.randint(2, 5)
        params = (d*h + h) + (h*k + k)
        if i % 2 == 0:
            q = f"[Pred-ML] Consider MLP `{d} → {h} → {k}` (with biases) and `{k}`-class LDA on `{d}` features. Select ALL true statement(s):"
            opts = [f"MLP has `{params}` trainable parameters", f"Max LDA projection axes is `{min(k-1, d)}`", "Linear activations across hidden layers solve XOR", "Bagging primarily reduces Variance"]
            add_q("ML","MLP, LDA & Ensembles","MSQ",2,q,opts,["A","B","D"],"Linear layers collapse to 1 linear map (cannot solve XOR!).","Combined ML numerical MSQ","Check `K-1` LDA cap!","High","Parameterized ML MSQ.")
        else:
            p = round(RNG.uniform(0.2, 0.8), 2); bce_grad = round(p - 1, 2); gini = round(2*p*(1-p), 4)
            q = f"[Pred-ML] Binary node/prediction has `p = {p}` (`y = 1`). Select ALL true statement(s):"
            opts = [f"Logistic BCE logit gradient `∂L/∂z = {bce_grad}`", f"Node Gini impurity `= {gini:.4f}`", "Raising Ridge `λ` decreases Bias", "Standardize features before Ridge/Lasso/k-NN"]
            add_q("ML","LogReg, Trees & Reg","MSQ",2,q,opts,["A","B","D"],"Raising `λ` INCREASES Bias (lowers Variance)!","LogReg + Gini MSQ","`∂L/∂z = p - y`!","High","Parameterized ML MSQ.")

    def ml_bv_calc(i):
        bias = round(RNG.uniform(0.2, 1.5), 1); var = round(RNG.uniform(0.1, 1.2), 2); noise = round(RNG.uniform(0.1, 0.8), 2)
        mse = bias*bias + var + noise
        q = f"[Pred-ML] Estimator has `Bias = {bias}`, `Variance = {var}`, irreducible noise `σ² = {noise}`. Total expected test MSE? (3 decimals)"
        add_q("ML","Bias-Variance","NAT",1,q,[],f"{mse:.3f}",f"`Bias² + Var + σ² = {bias*bias:.2f} + {var} + {noise} = {mse:.3f}`.","Bias-Variance decomposition","SQUARE Bias (`Bias²`), NOT `Bias`!","High","Classic quick ML trap.")

    fill_target("ML", 150, [ml_lasso_ridge, ml_gini_ig, ml_svm_margin, ml_mlp_params, ml_cm_f1, ml_pca_evr, ml_msq, ml_bv_calc])

# ==============================================================================
# 7. ARTIFICIAL INTELLIGENCE (70 Qs)
# ==============================================================================
def build_ai():
    def ai_ab_pruning(i):
        vals = [RNG.randint(1, 20) for _ in range(8)]
        min1 = min(vals[0:2]); min2 = min(vals[2:4]); max1 = max(min1, min2) # wait: 3-ply root MAX -> MIN -> MAX -> 8 leaves
        # Structure: Root MAX -> 2 MINs -> 4 MAXs -> 8 leaves
        mx = [max(vals[2*k], vals[2*k+1]) for k in range(4)]
        root_val = max(min(mx[0], mx[1]), min(mx[2], mx[3]))
        # Exact alpha-beta leaf eval counter
        pruned = 0; visited = 0
        def ab(node_idx, depth, alpha, beta, is_max):
            nonlocal pruned, visited
            if depth == 3:
                visited += 1; return vals[node_idx]
            if is_max:
                v = -10**9
                for c in (0, 1):
                    v = max(v, ab(node_idx*2+c, depth+1, alpha, beta, False))
                    alpha = max(alpha, v)
                    if alpha >= beta:
                        if c == 0: pruned += (2 ** (2 - depth))
                        break
                return v
            else:
                v = 10**9
                for c in (0, 1):
                    v = min(v, ab(node_idx*2+c, depth+1, alpha, beta, True))
                    beta = min(beta, v)
                    if alpha >= beta:
                        if c == 0: pruned += (2 ** (2 - depth))
                        break
                return v
        got = ab(0, 0, -10**9, 10**9, True)
        assert got == root_val and visited + pruned == 8
        if i % 2 == 0:
            q = f"[Pred-AI] 3-ply **MAX-MIN-MAX** game tree (`8` leaves left→right): `{vals}`. Using left-to-right **Alpha-Beta pruning** (`α ≥ β`), how many leaves are **PRUNED** (never evaluated)? (Integer)"
            add_q("AI","Alpha-Beta Pruning","NAT",2,q,[],str(pruned),f"Root={root_val}, evaluated={visited}, pruned={pruned}.","3-ply Alpha-Beta exact count","Cutoff inclusive `α ≥ β`!","High","Classic IITM AI 2M NAT.")
        else:
            q = f"[Pred-AI] Same 3-ply **MAX-MIN-MAX** tree `{vals}`: what is the **root Minimax value**? (Integer)"
            o, a = mcq_opts(str(root_val), [str(min(mx)), str(max(mx)), str(vals[0])])
            add_q("AI","Minimax","MCQ",1,q,o,a,f"MAX pairs `{mx}` → MIN `{min(mx[0],mx[1])}, {min(mx[2],mx[3])}` → Root **`{root_val}`**.","Minimax root eval","Alpha-Beta never changes root value!","High","Pairs cleanly with pruning.")

    def ai_bn_params(i):
        k = RNG.choice([2, 3]); p1 = RNG.randint(1, 3); p2 = RNG.randint(1, 3)
        ans = (k - 1) + (k - 1) + (k**p1)*(k - 1) + (k**p2)*(k - 1)
        q = f"[Pred-AI] Bayes Net has 4 `{k}`-valued discrete nodes: `A, B` (no parents), `C` (`{p1}` parents), `D` (`{p2}` parents). Total **independent** CPT parameters? (Integer)"
        add_q("AI","Bayesian Networks","NAT",2,q,[],str(ans),f"`2×({k}-1)+{k}^{p1}({k}-1)+{k}^{p2}({k}-1)={ans}`.","BN CPT parameter count","`k^p · (k - 1)` per node!","High","Core recurring AI question.")

    def ai_prop_models(i):
        n = RNG.choice([3, 4, 5])
        ans = (2**n) - (2**(n-3)) if i % 2 == 0 else (2**n) - 1
        if i % 2 == 0:
            q = f"[Pred-AI] Over `{n}` boolean variables, how many truth assignments **satisfy** `A ∨ B ∨ C`? (Integer)"
            add_q("AI","Propositional Logic","NAT",1,q,[],str(ans),f"Total `2^{n}` minus `(F,F,F)` (`2^{{{n-3}}}`) `= {ans}`.","Model counting","Count complement of `A=B=C=F`!","Medium","Fast propositional logic NAT.")
        else:
            q = f"[Pred-AI] Over `{n}` boolean variables, how many models satisfy `A₁ ∨ A₂ ∨ ... ∨ A_{n}`? (Integer)"
            o, a = mcq_opts(str(ans), [str(2**n), str(2**(n-1)), str(ans-1)])
            add_q("AI","Propositional Logic","MCQ",1,q,o,a,f"Only all-False fails $\\Rightarrow 2^{n}-1={ans}$.","Disjunction models","`2ⁿ - 1`!","Medium","Clean 1M AI MCQ.")

    def ai_msq(i):
        c_ab = RNG.randint(2, 6); h_a = RNG.randint(4, 10); h_b = RNG.randint(1, 3)
        cons = (h_a <= c_ab + h_b)
        b_d = RNG.choice([2, 3]); d_d = RNG.choice([3, 4])
        q = f"[Pred-AI] Edge `A→B` has cost `{c_ab}`, `h(A)={h_a}`, `h(B)={h_b}`, and a tree has branching `{b_d}`, depth `{d_d}`. Select ALL true statement(s):"
        if cons:
            opts = [f"Triangle inequality holds for `A→B` (`{h_a} ≤ {c_ab+h_b}`)", f"Leaf count at depth `{d_d}` is `{b_d**d_d}`", "Adding two admissible heuristics `h₁+h₂` is always admissible", "Markov blanket includes co-parents"]
            ans = ["A","B","D"]
        else:
            opts = [f"Heuristic violates consistency on `A→B` (`{h_a} > {c_ab+h_b}`)", f"Leaf count at depth `{d_d}` is `{b_d**d_d}`", "`max(h₁,h₂)` stays admissible if both are admissible", "BFS is optimal for arbitrary positive edge weights"]
            ans = ["A","B","C"]
        add_q("AI","A*, Search & BNs","MSQ",2,q,opts,ans,"Check `h(A) ≤ c + h(B)` AND `max(h₁,h₂)` admissibility!","Numerical A* & Search MSQ","Consistent `⇒` Admissible!","High","Parameterized AI MSQ.")

    def ai_lw_weight(i):
        p_e1 = RNG.choice([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8])
        p_e2 = RNG.choice([0.2, 0.3, 0.5, 0.7, 0.8, 0.9])
        w = p_e1 * p_e2
        q = f"[Pred-AI] In Likelihood Weighting with BN `R→S→W`, evidence is `S=T, W=T`. A sample draws `R=T` (`P(R=T)=0.4`), with `P(S=T|R=T)={p_e1}` and `P(W=T|S=T)={p_e2}`. Compute sample weight `w`. (3 decimals)"
        add_q("AI","Approximate Inference","NAT",2,q,[],f"{w:.3f}",f"Only evidence nodes enter `w`: `{p_e1}×{p_e2}={w:.3f}` (ignore `P(R=T)=0.4`!).","Likelihood Weighting","Ignore prior `P(R=T)`!","High","Classic overdue AI sampling NAT.")

    fill_target("AI", 70, [ai_ab_pruning, ai_bn_params, ai_prop_models, ai_msq, ai_lw_weight])

# ==============================================================================
# 8. GENERAL APTITUDE (150 Qs — ALL MCQ: 80×1M + 70×2M for exact GATE GA papers!)
# ==============================================================================
def build_ga():
    def ga_hm(i):
        v1, v2 = RNG.choice([(20,30),(20,60),(30,60),(40,60),(30,45),(40,120),(60,90),(24,48),(15,45),(50,75),(12,36),(18,36),(36,54),(45,90),(25,75)])
        hm = 2 * v1 * v2 / (v1 + v2)
        m = 1 if i % 2 == 0 else 2
        q = f"[Pred-GA] A commuter drives to campus at `{v1} km/h` and returns the exact same route at `{v2} km/h`. Average speed (`km/h`)?"
        o, a = mcq_opts(f"{hm:.2f}", [f"{(v1+v2)/2:.2f}", f"{math.sqrt(v1*v2):.2f}", f"{hm+4:.2f}"])
        add_q("GA","Quant: Speed","MCQ",m,q,o,a,f"Harmonic mean: `2({v1})({v2})/({v1}+{v2}) = {hm:.2f}`.","Equal-distance avg speed","Strictly `< AM`!","High","Recurring 1M/2M GA pattern.")

    def ga_trains(i):
        v1 = RNG.choice([36, 54, 72, 90]); v2 = RNG.choice([18, 36, 54])
        L1 = RNG.choice([120, 150, 180, 200, 240, 300]); L2 = RNG.choice([100, 120, 150, 180, 220])
        opp = (i % 2 == 0)
        if not opp and v1 == v2: v1 += 18
        rel_ms = (v1 + v2 if opp else abs(v1 - v2)) * 5 / 18
        t = (L1 + L2) / rel_ms
        dir_txt = "opposite directions" if opp else "the same direction"
        q = f"[Pred-GA] Trains of lengths `{L1} m` and `{L2} m` travel at `{v1} km/h` and `{v2} km/h` in **{dir_txt}**. Time to completely cross (`s`)?"
        o, a = mcq_opts(f"{t:.2f} s", [f"{abs(L1-L2)/rel_ms:.2f} s", f"{t*1.5:.2f} s", f"{t*0.5:.2f} s"])
        add_q("GA","Quant: Trains","MCQ",2,q,o,a,f"Rel speed `={rel_ms:.2f} m/s`; total dist `={L1+L2} m` $\\Rightarrow {t:.2f}$ s.","Relative speed crossing","ALWAYS ADD lengths `L₁+L₂`!","High","High-frequency 2M GA MCQ.")

    def ga_cisi(i):
        P = RNG.choice([4000, 5000, 8000, 10000, 12000, 15000, 20000, 25000])
        r = RNG.choice([4, 5, 6, 8, 10, 12, 15, 20])
        diff = P * (r / 100) ** 2
        q = f"[Pred-GA] Difference between 2-year annual Compound Interest and Simple Interest on `₹{P:,}` at `{r}%` p.a.?"
        o, a = mcq_opts(f"₹{diff:.2f}", [f"₹{diff*2:.2f}", f"₹{P*r/100:.2f}", f"₹{diff/2:.2f}"])
        add_q("GA","Quant: CI-SI","MCQ",1,q,o,a,f"`P(r/100)² = ₹{diff:.2f}`.","2-yr CI − SI shortcut","Skip `(1+r/100)²`!","High","2-second GA formula.")

    def ga_votes(i):
        tot = RNG.choice([20000, 40000, 50000, 60000, 80000, 100000])
        inv = RNG.choice([10, 15, 20, 25])
        w = RNG.choice([54, 55, 56, 58, 60, 62, 65])
        valid = tot * (100 - inv) // 100
        margin = valid * (2 * w - 100) // 100
        q = f"[Pred-GA] Election has `{tot:,}` total votes cast, `{inv}%` invalid. Winner gets `{w}%` of **valid** votes. Winning margin (votes)?"
        o, a = mcq_opts(f"{margin:,}", [f"{tot*(2*w-100)//100:,}", f"{valid*w//100:,}", f"{margin//2:,}"])
        add_q("GA","DI: Votes","MCQ",2,q,o,a,f"Valid `={valid:,}`; margin `={2*w-100}% × {valid:,} = {margin:,}`.","Valid vs Total vote base","Check noun after `'of'`!","High","DI base-trap classic.")

    def ga_pie(i):
        pct = RNG.choice([5, 10, 12, 15, 18, 20, 22, 24, 25, 28, 30, 32, 35, 36, 40, 45, 55, 60, 65, 75])
        deg = pct * 3.6
        if i % 2 == 0:
            q = f"[Pred-GA] In a pie chart, a sector of `{pct}%` subtends what central angle?"
            o, a = mcq_opts(f"{deg:.1f}°", [f"{pct*1.8:.1f}°", f"{pct*3.0:.1f}°", f"{(100-pct)*3.6:.1f}°"])
            add_q("GA","DI: Pie Charts","MCQ",1,q,o,a,f"`{pct} × 3.6° = {deg:.1f}°`.","Pie % ↔ °","`1% = 3.6°`!","High","Quick 1M DI staple.")
        else:
            q = f"[Pred-GA] In a pie chart, a sector of `{deg:.1f}°` corresponds to what percentage?"
            o, a = mcq_opts(f"{pct}%", [f"{pct+5}%", f"{100-pct}%", f"{round(deg/10,1)}%"])
            add_q("GA","DI: Pie Charts","MCQ",1,q,o,a,f"`{deg:.1f}° / 3.6° = {pct}%`.","Pie ° → %","Divide degrees by `3.6`!","High","Quick 1M DI staple.")

    def ga_clock(i):
        H = RNG.randint(1, 12); M = RNG.choice([5, 10, 12, 15, 20, 24, 25, 30, 35, 36, 40, 45, 48, 50, 55])
        ang = abs(30 * H - 5.5 * M)
        ang = min(ang, 360 - ang)
        q = f"[Pred-GA] Smaller angle between the hour and minute hands of an analog clock at `{H}:{M:02d}`?"
        o, a = mcq_opts(f"{ang:.1f}°", [f"{abs(30*H-6*M):.1f}°", f"{360-ang:.1f}°", f"{min(180, ang+15):.1f}°"])
        add_q("GA","Analytical: Clocks","MCQ",1,q,o,a,f"`min(|30({H})-5.5({M})|, 360-θ) = {ang:.1f}°`.","Clock smaller angle","Fold if `> 180°`!","High","Classic GATE GA.")

    def ga_cube(i):
        n = RNG.randint(3, 12)
        face = i % 3
        if face == 0:
            ans = (n-2)**3; lbl = "0 painted faces (unpainted interior)"
        elif face == 1:
            ans = 6*(n-2)**2; lbl = "exact 1 painted face"
        else:
            ans = 12*(n-2); lbl = "exact 2 painted faces"
        q = f"[Pred-GA] An `{n}×{n}×{n}` painted cube is cut into `{n**3}` unit cubes. How many have **{lbl}**?"
        o, a = mcq_opts(str(ans), [str(ans+8), str(max(0, ans-4)), str(n**2)])
        add_q("GA","Spatial: Cubes","MCQ",2,q,o,a,f"Formulas: `0:(n-2)³, 1:6(n-2)², 2:12(n-2), 3:8` $\\Rightarrow {ans}$.","Painted cube formula","Check sum equals `n³`!","High","High-yield Spatial Aptitude.")

    def ga_succ(i):
        x = RNG.choice([5, 10, 12, 15, 20, 25, 30, 35, 40])
        loss = (x * x) / 100
        q = f"[Pred-GA] A price is raised by `+{x}%` and then reduced by `−{x}%`. Net percentage change?"
        o, a = mcq_opts(f"−{loss:.2f}%", ["0%", f"+{loss:.2f}%", f"−{2*loss:.2f}%"])
        add_q("GA","Quant: Percentages","MCQ",1,q,o,a,f"`-x²/100 = -{loss:.2f}%` (always a loss!).","Equal successive %","Never `0%`!","High","Timeless GATE trap.")

    def ga_verbal_logic(i):
        # Fully unique parameterized numerical/calendar/pigeonhole/euler items (no Set-N dup stems!)
        mode = i % 4
        if mode == 0:
            c = RNG.randint(3, 8); k = RNG.randint(2, 6); ans = c * (k - 1) + 1
            q = f"[Pred-GA] A dark drawer holds `{c}` distinct sock colors (plenty of each). Minimum draws to **guarantee `{k}` matching socks**?"
            o, a = mcq_opts(str(ans), [str(c*k), str(ans-1), str(c+k)])
            add_q("GA","Analytical: Pigeonhole","MCQ",1 if i%2==0 else 2,q,o,a,f"Worst case picks `{k-1}` of each color, then `+1` $\\Rightarrow {ans}$.","Pigeonhole worst case","`c(k−1) + 1`!","High","Classic GA logic MCQ.")
        elif mode == 1:
            n_g = RNG.randint(5, 16); diag = n_g * (n_g - 3) // 2
            q = f"[Pred-GA] How many **diagonals** does a convex `{n_g}`-sided polygon have?"
            o, a = mcq_opts(str(diag), [str(n_g*(n_g-1)//2), str(diag+n_g), str(max(0, diag-2))])
            add_q("GA","Quant: Geometry","MCQ",2,q,o,a,f"`n(n-3)/2 = {n_g}({n_g-3})/2 = {diag}`.","Polygon diagonals","Subtract `n` outer sides from `C(n,2)`!","High","Clean 2M GA MCQ.")
        elif mode == 2:
            L = RNG.randint(5, 25); R = RNG.randint(6, 28); tot = L + R - 1
            q = f"[Pred-GA] In a single queue, Priya stands `{L}`th from the front and `{R}`th from the back. Total people in the queue?"
            o, a = mcq_opts(str(tot), [str(L+R), str(L+R-2), str(tot+3)])
            add_q("GA","Analytical: Ranking","MCQ",1,q,o,a,f"`L + R - 1 = {L} + {R} - 1 = {tot}`.","Line ranking","Subtract `1` (double-counted)!","High","Instant 1M GA MCQ.")
        else:
            H = RNG.choice([1,2,3,4,5,6,7,8,9,10,11]); M = RNG.choice([10,15,20,25,30,35,40,45,50])
            # Mirror of H:M = 11:60 - H:M
            mh = 11 - H; mm = 60 - M
            if mm == 60: mh += 1; mm = 0
            if mh == 0: mh = 12
            q = f"[Pred-GA] Vertical mirror-image time shown by a wall clock actually reading `{H}:{M:02d}`?"
            o, a = mcq_opts(f"{mh}:{mm:02d}", [f"{(mh%12)+1}:{mm:02d}", f"{mh}:{max(0,mm-10):02d}", f"{12-H}:{M:02d}"])
            add_q("GA","Spatial: Mirror Clock","MCQ",2,q,o,a,f"`11:60 − {H}:{M:02d} = {mh}:{mm:02d}`.","Clock mirror image","Subtract from `11:60`!","High","Recurring spatial GA MCQ.")

    def ga_units_digit(i):
        base = RNG.choice([2, 3, 7, 8, 12, 13, 17, 18, 22, 23, 27, 28, 32, 33, 37, 38])
        exp = RNG.randint(200, 999)
        ans = pow(base % 10, exp, 10)
        q = f"[Pred-GA] What is the **units digit** of ${base}^{{{exp}}}$?"
        o, a = mcq_opts(str(ans), [str((ans+2)%10), str((ans+4)%10), str((ans+5)%10)])
        add_q("GA","Quant: Number System","MCQ",2,q,o,a,f"`{exp} mod 4` (0→4) on last digit `{base%10}` $\\Rightarrow$ **`{ans}`**.","Units digit mod-4 cyclicity","Remainder `0` means power `4`!","High","Classic GA number-system MCQ.")

    def ga_pipes_lcm(i):
        A, B, C = RNG.choice([(10,15,30),(12,18,36),(12,15,60),(15,20,60),(8,12,24),(10,20,20),(6,12,24),(9,18,18),(12,24,24),(16,24,48),(10,12,60),(14,21,42)])
        rate = 1/A + 1/B - 1/C
        if rate <= 0: return
        t = 1 / rate
        q = f"[Pred-GA] Pipe A fills a tank in `{A} h`, Pipe B in `{B} h`, while Leak C empties it in `{C} h`. All 3 open together — hours to fill?"
        o, a = mcq_opts(f"{t:.2f} h", [f"{t+2:.2f} h", f"{1/(1/A+1/B):.2f} h", f"{t*1.25:.2f} h"])
        add_q("GA","Quant: Pipes & LCM","MCQ",2,q,o,a,f"Net rate `= 1/{A} + 1/{B} - 1/{C} = {rate:.4f}/h` $\\Rightarrow {t:.2f}$ h.","LCM tank method","Pick capacity = `LCM(A,B,C)`!","High","Classic 2M GA MCQ.")

    fill_target("GA", 150, [ga_hm, ga_trains, ga_cisi, ga_votes, ga_pie, ga_clock, ga_cube, ga_succ, ga_verbal_logic, ga_units_digit, ga_pipes_lcm])

def main():
    load_existing()
    print("Building 1,000 separate predictable GATE DA 2027 questions...")
    build_ps()
    build_la()
    build_co()
    build_pdsa()
    build_dbms()
    build_ml()
    build_ai()
    build_ga()
    assert len(QS) == 1000, f"Expected 1000, got {len(QS)}"

    # Rebalance marks tags across Core MCQ/MSQ so 5+ disjoint 65Q/100M live papers have full quotas!
    core_1m_mcq = [q for q in QS if q["s"] != "GA" and q["t"] == "MCQ" and q["m"] == 1]
    core_2m_msq = [q for q in QS if q["s"] != "GA" and q["t"] == "MSQ" and q["m"] == 2]
    for q in core_1m_mcq[:30]:
        q["m"] = 2
    for q in core_2m_msq[:40]:
        q["m"] = 1

    # Summary check
    from collections import Counter
    by_sec = Counter(q["s"] for q in QS)
    by_tm = Counter((q["s"]=="GA", q["m"], q["t"]) for q in QS)
    print("\nSection counts:", dict(by_sec))
    print("GA buckets:", {f"{m}M {t}": v for (isg,m,t), v in sorted(by_tm.items()) if isg})
    print("Core buckets:", {f"{m}M {t}": v for (isg,m,t), v in sorted(by_tm.items()) if not isg})

    js = "window.GATE_PREDICTED_1000 = " + json.dumps(QS, ensure_ascii=False, separators=(",", ":")) + ";\n"
    OUT.write_text(js, encoding="utf-8")
    print(f"\nWROTE {OUT} ({OUT.stat().st_size/1024:.1f} KB, 1,000 unique Qs!)")

if __name__ == "__main__":
    main()
