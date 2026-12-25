/* ==========================================================================
   GATE DA 2027 Studio v3 — Interactive Mathematical & CS Visualizer Engine
   100% Offline · Pure Inline SVG / Canvas · Light & Dark Token Aware
   Covers all 8 GATE DA sections with live sliders, toggles & steppers!
   ========================================================================== */
window.GATE_VISUALS = (function () {
  "use strict";

  const C = {
    pri: "var(--primary)",
    priTint: "var(--primary-tint)",
    sec: "var(--secondary)",
    secTint: "var(--secondary-tint)",
    ok: "var(--success)",
    okTint: "var(--success-container)",
    warn: "var(--warning)",
    warnTint: "var(--warning-container)",
    err: "var(--error)",
    errTint: "var(--error-container)",
    txt: "var(--text)",
    mut: "var(--text-muted)",
    fnt: "var(--text-faint)",
    brd: "var(--border)",
    card: "var(--surface-lowest)",
    low: "var(--surface-low)",
    mid: "var(--surface-mid)",
  };

  function normPdf(x, mu = 0, sd = 1) {
    return (1 / (sd * Math.sqrt(2 * Math.PI))) * Math.exp(-0.5 * ((x - mu) / sd) ** 2);
  }
  function erf(x) {
    const sign = x >= 0 ? 1 : -1;
    x = Math.abs(x);
    const t = 1 / (1 + 0.3275911 * x);
    const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
    return sign * y;
  }
  function normCdf(z) { return 0.5 * (1 + erf(z / Math.sqrt(2))); }
  function fact(n) { let r = 1; for (let i = 2; i <= n; i++) r *= i; return r; }
  function comb(n, k) { if (k < 0 || k > n) return 0; return fact(n) / (fact(k) * fact(n - k)); }
  function gammaLn(z) {
    const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
    let x = z, y = z, tmp = x + 5.5;
    tmp -= (x + 0.5) * Math.log(tmp);
    let ser = 1.000000000190015;
    for (let j = 0; j < 6; j++) ser += c[j] / ++y;
    return -tmp + Math.log(2.5066282746310005 * ser / x);
  }
  function chiPdf(x, k) {
    if (x <= 0.001) return 0;
    return Math.exp((k / 2 - 1) * Math.log(x) - x / 2 - (k / 2) * Math.log(2) - gammaLn(k / 2));
  }
  function tPdf(x, v) {
    return Math.exp(gammaLn((v + 1) / 2) - gammaLn(v / 2)) / Math.sqrt(v * Math.PI) * Math.pow(1 + (x * x) / v, -(v + 1) / 2);
  }
  function svgWrap(w, h, inner, label = "Interactive Diagram") {
    return `<svg viewBox="0 0 ${w} ${h}" class="viz-svg" role="img" aria-label="${label}">${inner}</svg>`;
  }

  // ========================================================================
  // VISUALIZERS REGISTRY
  // ========================================================================
  const V = {};

  // 1. BAYES THEOREM AREA RECTANGLE
  V.bayes_tree = (el, p = {}) => {
    let prev = p.prev ?? 0.10, sens = p.sens ?? 0.90, spec = p.spec ?? 0.85;
    const draw = () => {
      const fpr = 1 - spec;
      const tp = prev * sens, fp = (1 - prev) * fpr, fn = prev * (1 - sens), tn = (1 - prev) * spec;
      const pos = tp + fp, post = pos > 0 ? tp / pos : 0;
      const W = 520, H = 190, x0 = 24, y0 = 26, bw = 300, bh = 130;
      const wD = Math.max(8, bw * prev), wH = bw - wD;
      const hTP = bh * sens, hFP = bh * fpr;
      const svg = svgWrap(W, H, `
        <rect x="${x0}" y="${y0}" width="${wD}" height="${hTP}" fill="${C.ok}" opacity="0.85" rx="3"/>
        <rect x="${x0}" y="${y0 + hTP}" width="${wD}" height="${bh - hTP}" fill="${C.errTint}" stroke="${C.err}" stroke-width="1"/>
        <rect x="${x0 + wD}" y="${y0}" width="${wH}" height="${hFP}" fill="${C.sec}" opacity="0.82" rx="3"/>
        <rect x="${x0 + wD}" y="${y0 + hFP}" width="${wH}" height="${bh - hFP}" fill="${C.mid}" stroke="${C.brd}" stroke-width="1"/>
        <text x="${x0 + wD / 2}" y="${y0 - 8}" text-anchor="middle" font-size="11" fill="${C.txt}" font-weight="600">D (${(prev*100).toFixed(0)}%)</text>
        <text x="${x0 + wD + wH / 2}" y="${y0 - 8}" text-anchor="middle" font-size="11" fill="${C.mut}">¬D (${((1-prev)*100).toFixed(0)}%)</text>
        ${hTP >= 18 && wD >= 22 ? `<text x="${x0 + wD / 2}" y="${y0 + hTP/2 + 4}" text-anchor="middle" font-size="10.5" fill="#fff" font-weight="600">TP</text>` : ""}
        ${hFP >= 18 && wH >= 22 ? `<text x="${x0 + wD + wH / 2}" y="${y0 + hFP/2 + 4}" text-anchor="middle" font-size="10.5" fill="#fff" font-weight="600">FP</text>` : ""}
        <text x="348" y="42" font-size="11.5" font-weight="700" fill="${C.pri}">Posterior P(D | +)</text>
        <rect x="348" y="54" width="150" height="22" rx="5" fill="${C.mid}"/>
        <rect x="348" y="54" width="${(150 * post).toFixed(1)}" height="22" rx="5" fill="${C.ok}"/>
        <text x="423" y="69" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.txt}">${(post*100).toFixed(1)}%</text>
        <text x="348" y="99" font-size="10.5" fill="${C.mut}">TP = ${(tp*100).toFixed(2)}% (Green)</text>
        <text x="348" y="116" font-size="10.5" fill="${C.mut}">FP = ${(fp*100).toFixed(2)}% (Coral)</text>
        <text x="348" y="133" font-size="10.5" fill="${C.mut}">P(+) = ${(pos*100).toFixed(2)}%</text>
        <text x="348" y="152" font-size="10" fill="${C.fnt}">Base-rate fallacy becomes visual!</text>
      `, "Bayes Area Diagram");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <label>Prior P(D): <b>${(prev*100).toFixed(0)}%</b> <input type="range" min="1" max="60" value="${Math.round(prev*100)}" data-k="prev"/></label>
          <label>Sensitivity: <b>${(sens*100).toFixed(0)}%</b> <input type="range" min="50" max="99" value="${Math.round(sens*100)}" data-k="sens"/></label>
          <label>Specificity: <b>${(spec*100).toFixed(0)}%</b> <input type="range" min="50" max="99" value="${Math.round(spec*100)}" data-k="spec"/></label>
        </div>`;
      el.querySelectorAll("input").forEach((inp) => inp.addEventListener("input", () => {
        if (inp.dataset.k === "prev") prev = Number(inp.value) / 100;
        if (inp.dataset.k === "sens") sens = Number(inp.value) / 100;
        if (inp.dataset.k === "spec") spec = Number(inp.value) / 100;
        draw();
      }));
    };
    draw();
  };

  // 2. PROBABILITY DISTRIBUTIONS (Normal, Exp, Poisson, Binomial, Uniform, ChiSq, t)
  V.dist_plot = (el, p = {}) => {
    const mode = p.dist || "normal";
    let a = p.a ?? (mode === "binomial" ? 10 : mode === "poisson" ? 3 : mode === "exp" ? 1.2 : mode === "chisq" ? 5 : mode === "t" ? 4 : 0);
    let b = p.b ?? (mode === "binomial" ? 0.4 : mode === "uniform" ? 6 : 1);
    const draw = () => {
      const W = 520, H = 195, px = 38, py = 18, pw = 456, ph = 142;
      let inner = `<line x1="${px}" y1="${py+ph}" x2="${px+pw}" y2="${py+ph}" stroke="${C.brd}" stroke-width="1.5"/>
                   <line x1="${px}" y1="${py}" x2="${px}" y2="${py+ph}" stroke="${C.brd}" stroke-width="1.2"/>`;
      let info = "", ctrls = "";
      if (mode === "binomial") {
        const n = Math.max(2, Math.round(a)), prob = b;
        const bars = Array.from({ length: n + 1 }, (_, k) => comb(n, k) * (prob ** k) * ((1 - prob) ** (n - k)));
        const mx = Math.max(...bars) * 1.15;
        const bw = pw / (n + 1);
        bars.forEach((v, k) => {
          const bh = (v / mx) * ph;
          inner += `<rect x="${px + k * bw + 2}" y="${py + ph - bh}" width="${Math.max(4, bw - 4)}" height="${bh}" rx="3" fill="${C.pri}" opacity="0.85"/>`;
          if (n <= 14 || k % 2 === 0) inner += `<text x="${px + k * bw + bw / 2}" y="${py + ph + 14}" text-anchor="middle" font-size="9.5" fill="${C.mut}">${k}</text>`;
        });
        info = `Mean = ${(n*prob).toFixed(2)}, Var = ${(n*prob*(1-prob)).toFixed(2)}`;
        ctrls = `<label>n: <b>${n}</b> <input type="range" min="3" max="18" value="${n}" data-k="a"/></label>
                 <label>p: <b>${prob.toFixed(2)}</b> <input type="range" min="5" max="95" value="${Math.round(prob*100)}" data-k="b"/></label>`;
      } else if (mode === "poisson") {
        const lam = a, kMax = Math.max(12, Math.ceil(lam + 4 * Math.sqrt(lam)));
        const bars = Array.from({ length: kMax + 1 }, (_, k) => Math.exp(-lam) * (lam ** k) / fact(k));
        const mx = Math.max(...bars) * 1.15;
        const bw = pw / (kMax + 1);
        bars.forEach((v, k) => {
          const bh = (v / mx) * ph;
          inner += `<rect x="${px + k * bw + 1.5}" y="${py + ph - bh}" width="${Math.max(3, bw - 3)}" height="${bh}" rx="2" fill="${C.sec}" opacity="0.85"/>`;
          if (k % Math.max(1, Math.floor(kMax / 10)) === 0) inner += `<text x="${px + k * bw + bw / 2}" y="${py + ph + 14}" text-anchor="middle" font-size="9.5" fill="${C.mut}">${k}</text>`;
        });
        info = `Mean = λ = ${lam.toFixed(1)}, Var = λ = ${lam.toFixed(1)}`;
        ctrls = `<label>Rate λ: <b>${lam.toFixed(1)}</b> <input type="range" min="5" max="120" value="${Math.round(lam*10)}" data-k="a"/></label>`;
      } else {
        let xmin = -4, xmax = 4, fn = (x) => normPdf(x, a, b);
        if (mode === "exp") { xmin = 0; xmax = 6; fn = (x) => a * Math.exp(-a * x); info = `Mean = ${(1/a).toFixed(2)}, Var = ${(1/(a*a)).toFixed(2)}`; ctrls = `<label>Rate λ: <b>${a.toFixed(2)}</b> <input type="range" min="3" max="30" value="${Math.round(a*10)}" data-k="a"/></label>`; }
        else if (mode === "uniform") { xmin = -1; xmax = 10; const lo = Math.min(a, b - 1), hi = Math.max(b, lo + 1); fn = (x) => (x >= lo && x <= hi ? 1 / (hi - lo) : 0); info = `U[${lo.toFixed(0)}, ${hi.toFixed(0)}] · Mean=${((lo+hi)/2).toFixed(1)}, Var=${(((hi-lo)**2)/12).toFixed(2)}`; ctrls = `<label>a: <b>${lo.toFixed(0)}</b> <input type="range" min="0" max="5" value="${lo}" data-k="a"/></label><label>b: <b>${hi.toFixed(0)}</b> <input type="range" min="2" max="9" value="${hi}" data-k="b"/></label>`; }
        else if (mode === "chisq") { xmin = 0; xmax = 26; fn = (x) => chiPdf(x, Math.max(1, Math.round(a))); info = `χ²(${Math.round(a)}) · Mean=${Math.round(a)}, Var=${2*Math.round(a)} (right-skewed!)`; ctrls = `<label>df k: <b>${Math.round(a)}</b> <input type="range" min="2" max="14" value="${Math.round(a)}" data-k="a"/></label>`; }
        else if (mode === "t") { xmin = -5; xmax = 5; fn = (x) => tPdf(x, Math.max(1, Math.round(a))); info = `t(${Math.round(a)}) vs dashed N(0,1) — heavier tails!`; ctrls = `<label>df ν: <b>${Math.round(a)}</b> <input type="range" min="1" max="30" value="${Math.round(a)}" data-k="a"/></label>`; }
        else { info = `N(μ=${a.toFixed(1)}, σ=${b.toFixed(1)}) · 68-95-99.7% rule`; ctrls = `<label>μ: <b>${a.toFixed(1)}</b> <input type="range" min="-20" max="20" value="${Math.round(a*10)}" data-k="a"/></label><label>σ: <b>${b.toFixed(1)}</b> <input type="range" min="5" max="22" value="${Math.round(b*10)}" data-k="b"/></label>`; }
        const N = 120, pts = [];
        let ymax = 0.01;
        for (let i = 0; i <= N; i++) {
          const x = xmin + (xmax - xmin) * (i / N);
          const y = fn(x);
          ymax = Math.max(ymax, y);
          pts.push([x, y]);
        }
        ymax *= 1.15;
        const sx = (x) => px + ((x - xmin) / (xmax - xmin)) * pw;
        const sy = (y) => py + ph - (y / ymax) * ph;
        const lineD = pts.map(([x, y], i) => `${i === 0 ? "M" : "L"}${sx(x).toFixed(1)},${sy(y).toFixed(1)}`).join(" ");
        const areaD = lineD + ` L${sx(xmax).toFixed(1)},${(py+ph).toFixed(1)} L${sx(xmin).toFixed(1)},${(py+ph).toFixed(1)} Z`;
        inner += `<path d="${areaD}" fill="${C.priTint}" opacity="0.75"/><path d="${lineD}" fill="none" stroke="${C.pri}" stroke-width="2.5"/>`;
        if (mode === "t") {
          const refD = pts.map(([x], i) => `${i === 0 ? "M" : "L"}${sx(x).toFixed(1)},${sy(normPdf(x, 0, 1)).toFixed(1)}`).join(" ");
          inner += `<path d="${refD}" fill="none" stroke="${C.sec}" stroke-width="1.6" stroke-dasharray="5,4"/>`;
        }
        for (let t = 0; t <= 4; t++) {
          const xv = xmin + (xmax - xmin) * (t / 4);
          inner += `<text x="${sx(xv)}" y="${py + ph + 15}" text-anchor="middle" font-size="9.5" fill="${C.mut}">${xv.toFixed(1)}</text>`;
        }
      }
      inner += `<text x="${px + pw}" y="${py + 12}" text-anchor="end" font-size="11" font-weight="600" fill="${C.pri}">${info}</text>`;
      el.innerHTML = `<div class="viz-canvas">${svgWrap(W, H, inner, "Distribution Plot")}</div><div class="viz-controls">${ctrls}</div>`;
      el.querySelectorAll("input").forEach((inp) => inp.addEventListener("input", () => {
        const v = Number(inp.value);
        if (mode === "binomial") { if (inp.dataset.k === "a") a = v; else b = v / 100; }
        else if (mode === "poisson" || mode === "exp") a = v / 10;
        else if (mode === "normal") { if (inp.dataset.k === "a") a = v / 10; else b = v / 10; }
        else if (mode === "uniform") { if (inp.dataset.k === "a") a = v; else b = Math.max(a + 1, v); }
        else a = v;
        draw();
      }));
    };
    draw();
  };

  // 3. CENTRAL LIMIT THEOREM LIVE SIMULATOR
  V.clt_sim = (el) => {
    let n = 1, src = "uniform";
    const draw = () => {
      const bins = new Array(20).fill(0);
      const trials = 1600;
      for (let t = 0; t < trials; t++) {
        let s = 0;
        for (let i = 0; i < n; i++) {
          s += src === "uniform" ? Math.random() : (-Math.log(1 - Math.random() + 1e-9) / 2);
        }
        const m = Math.max(0, Math.min(0.999, s / n));
        bins[Math.floor(m * 20)]++;
      }
      const mx = Math.max(...bins) * 1.15;
      const W = 520, H = 175, px = 28, py = 20, pw = 464, ph = 128;
      let bars = "";
      bins.forEach((c, i) => {
        const bh = (c / mx) * ph;
        bars += `<rect x="${px + i * (pw/20) + 1.5}" y="${py + ph - bh}" width="${pw/20 - 3}" height="${bh}" rx="2" fill="${n >= 10 ? C.ok : C.pri}" opacity="0.86"/>`;
      });
      const svg = svgWrap(W, H, `
        <line x1="${px}" y1="${py+ph}" x2="${px+pw}" y2="${py+ph}" stroke="${C.brd}" stroke-width="1.5"/>
        ${bars}
        <text x="${px+pw}" y="15" text-anchor="end" font-size="11" font-weight="600" fill="${C.pri}">1,600 sample means · source=${src} · n=${n}</text>
        <text x="${px+pw/2}" y="${H-6}" text-anchor="middle" font-size="10" fill="${C.mut}">Watch non-normal parent shape morph into a Gaussian bell curve as n increases!</text>
      `, "CLT Simulator");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <div class="viz-btn-row">${[1, 2, 5, 15, 30].map((k) => `<button class="btn btn-sm ${n===k?"btn-primary":""}" data-n="${k}">n=${k}</button>`).join("")}</div>
          <div class="viz-btn-row">
            <button class="btn btn-sm ${src==="uniform"?"btn-secondary":""}" data-s="uniform">Uniform</button>
            <button class="btn btn-sm ${src==="exp"?"btn-secondary":""}" data-s="exp">Skewed Exp</button>
          </div>
        </div>`;
      el.querySelectorAll("[data-n]").forEach((b) => b.addEventListener("click", () => { n = Number(b.dataset.n); draw(); }));
      el.querySelectorAll("[data-s]").forEach((b) => b.addEventListener("click", () => { src = b.dataset.s; draw(); }));
    };
    draw();
  };

  // 4. HYPOTHESIS TEST REJECTION REGION
  V.hyp_test = (el) => {
    let alpha = 0.05, zObs = 2.1;
    const draw = () => {
      const zCrit = alpha <= 0.01 ? 2.576 : alpha <= 0.05 ? 1.96 : 1.645;
      const pVal = 2 * (1 - normCdf(Math.abs(zObs)));
      const reject = Math.abs(zObs) >= zCrit;
      const W = 520, H = 185, px = 30, py = 22, pw = 460, ph = 130;
      const sx = (z) => px + ((z + 4) / 8) * pw;
      const sy = (y) => py + ph - (y / 0.44) * ph;
      let curve = "", leftTail = "", rightTail = "";
      for (let i = 0; i <= 120; i++) {
        const z = -4 + 8 * (i / 120), y = normPdf(z);
        curve += `${i ? "L" : "M"}${sx(z).toFixed(1)},${sy(y).toFixed(1)}`;
        if (z <= -zCrit) leftTail += `${leftTail ? "L" : `M${sx(-4)},${py+ph} L`}${sx(z).toFixed(1)},${sy(y).toFixed(1)}`;
        if (z >= zCrit) rightTail += `${rightTail ? "L" : `M${sx(z).toFixed(1)},${py+ph} L`}${sx(z).toFixed(1)},${sy(y).toFixed(1)}`;
      }
      leftTail += ` L${sx(-zCrit)},${py+ph} Z`;
      rightTail += ` L${sx(4)},${py+ph} Z`;
      const svg = svgWrap(W, H, `
        <path d="${leftTail}" fill="${C.err}" opacity="0.45"/>
        <path d="${rightTail}" fill="${C.err}" opacity="0.45"/>
        <path d="${curve}" fill="none" stroke="${C.pri}" stroke-width="2.4"/>
        <line x1="${px}" y1="${py+ph}" x2="${px+pw}" y2="${py+ph}" stroke="${C.brd}" stroke-width="1.5"/>
        <line x1="${sx(zObs)}" y1="${py}" x2="${sx(zObs)}" y2="${py+ph}" stroke="${reject ? C.err : C.ok}" stroke-width="2.5" stroke-dasharray="4,3"/>
        <text x="${sx(zObs)}" y="${py+10}" text-anchor="middle" font-size="10.5" font-weight="700" fill="${reject ? C.err : C.ok}">z=${zObs.toFixed(1)}</text>
        <text x="${sx(-zCrit)}" y="${py+ph+14}" text-anchor="middle" font-size="9.5" fill="${C.err}">−${zCrit}</text>
        <text x="${sx(zCrit)}" y="${py+ph+14}" text-anchor="middle" font-size="9.5" fill="${C.err}">+${zCrit}</text>
        <text x="${px+pw}" y="14" text-anchor="end" font-size="11" font-weight="700" fill="${reject ? C.err : C.ok}">p=${pVal.toFixed(4)} → ${reject ? "REJECT H₀" : "FAIL TO REJECT H₀"}</text>
      `, "Hypothesis Test Region");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <div class="viz-btn-row">${[0.10, 0.05, 0.01].map((a) => `<button class="btn btn-sm ${alpha===a?"btn-primary":""}" data-a="${a}">α=${a}</button>`).join("")}</div>
          <label>Observed z: <b>${zObs.toFixed(1)}</b> <input type="range" min="-36" max="36" value="${Math.round(zObs*10)}" data-k="z"/></label>
        </div>`;
      el.querySelectorAll("[data-a]").forEach((b) => b.addEventListener("click", () => { alpha = Number(b.dataset.a); draw(); }));
      el.querySelector("[data-k='z']").addEventListener("input", (e) => { zObs = Number(e.target.value) / 10; draw(); });
    };
    draw();
  };

  // 5. COVARIANCE & CORRELATION SCATTER (including nonlinear y=x^2 trap!)
  V.cov_corr = (el) => {
    let mode = "pos";
    const draw = () => {
      const pts = [];
      for (let i = -9; i <= 9; i++) {
        const x = i / 9;
        const noise = Math.sin(i * 12.9898) * 0.16;
        const y = mode === "pos" ? 0.85 * x + noise : mode === "neg" ? -0.85 * x + noise : mode === "zero" ? Math.sin(i * 7.1) * 0.65 : (x * x - 0.35) * 1.4;
        pts.push([x, y]);
      }
      const mx = pts.reduce((a, p) => a + p[0], 0) / pts.length;
      const my = pts.reduce((a, p) => a + p[1], 0) / pts.length;
      const num = pts.reduce((a, p) => a + (p[0] - mx) * (p[1] - my), 0);
      const den = Math.sqrt(pts.reduce((a, p) => a + (p[0] - mx) ** 2, 0) * pts.reduce((a, p) => a + (p[1] - my) ** 2, 0));
      const r = den ? num / den : 0;
      const W = 520, H = 180, cx = 260, cy = 92, sx = 180, sy = 64;
      const dots = pts.map(([x, y]) => `<circle cx="${(cx + x*sx).toFixed(1)}" cy="${(cy - y*sy).toFixed(1)}" r="4.5" fill="${mode==="quad"?C.sec:C.pri}" opacity="0.88"/>`).join("");
      const msg = mode === "quad" ? "r ≈ 0 YET strongly dependent (Y = X²)! Classic GATE trap." : `Pearson correlation r = ${r.toFixed(2)}`;
      el.innerHTML = `<div class="viz-canvas">${svgWrap(W, H, `
        <line x1="60" y1="${cy}" x2="460" y2="${cy}" stroke="${C.brd}" stroke-width="1"/>
        <line x1="${cx}" y1="16" x2="${cx}" y2="${H-16}" stroke="${C.brd}" stroke-width="1"/>
        ${dots}
        <text x="260" y="16" text-anchor="middle" font-size="11.5" font-weight="700" fill="${mode==="quad"?C.sec:C.pri}">${msg}</text>
      `, "Correlation Plot")}</div>
      <div class="viz-controls"><div class="viz-btn-row">
        ${[["pos","Positive (+0.9)"],["neg","Negative (−0.9)"],["zero","Uncorrelated (≈0)"],["quad","Dependent Y=X² (r=0!)"]].map(([k,l]) =>
          `<button class="btn btn-sm ${mode===k?"btn-primary":""}" data-m="${k}">${l}</button>`).join("")}
      </div></div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { mode = b.dataset.m; draw(); }));
    };
    draw();
  };

  // 6. COUNTING / STARS AND BARS VISUAL
  V.counting_perm = (el) => {
    let n = 6, k = 3;
    const draw = () => {
      const nonneg = comb(n + k - 1, k - 1), pos = n >= k ? comb(n - 1, k - 1) : 0;
      let icons = "";
      const xStart = 36;
      for (let i = 0; i < n; i++) icons += `<circle cx="${xStart + i * 32}" cy="58" r="10" fill="${C.pri}"/>`;
      for (let j = 0; j < k - 1; j++) {
        const bx = xStart + n * 32 + 12 + j * 28;
        icons += `<rect x="${bx}" y="38" width="6" height="40" rx="2" fill="${C.sec}"/>`;
      }
      const svg = svgWrap(520, 130, `
        ${icons}
        <text x="26" y="24" font-size="11.5" font-weight="700" fill="${C.pri}">${n} Stars (●) + ${k-1} Bars (┃) = ${n+k-1} total slots</text>
        <text x="26" y="102" font-size="11.5" fill="${C.txt}">Non-negative (xᵢ ≥ 0): <tspan font-weight="700" fill="${C.ok}">C(${n+k-1}, ${k-1}) = ${nonneg}</tspan>  ·  Positive (xᵢ ≥ 1): <tspan font-weight="700" fill="${C.sec}">C(${n-1}, ${k-1}) = ${pos}</tspan></text>
      `, "Stars and Bars");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <label>Sum n: <b>${n}</b> <input type="range" min="3" max="10" value="${n}" data-k="n"/></label>
          <label>Vars k: <b>${k}</b> <input type="range" min="2" max="5" value="${k}" data-k="k"/></label>
        </div>`;
      el.querySelector("[data-k='n']").addEventListener("input", (e) => { n = Number(e.target.value); draw(); });
      el.querySelector("[data-k='k']").addEventListener("input", (e) => { k = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 7. 2D LINEAR TRANSFORMATION + DETERMINANT AREA
  V.la_transform = (el) => {
    const presets = {
      id: [1, 0, 0, 1, "Identity (det = 1)"],
      shear: [1, 1, 0, 1, "Shear (det = 1, area kept)"],
      scale: [1.6, 0, 0, 0.8, "Scale (det = 1.28)"],
      rot: [0.71, -0.71, 0.71, 0.71, "Rotation 45° (orthogonal!)"],
      proj: [0.5, 0.5, 0.5, 0.5, "Projection (idempotent, det=0!)"],
      ref: [1, 0, 0, -1, "Reflection (orthogonal, det=−1)"],
    };
    let key = "shear";
    const draw = () => {
      const [a, b, c, d, lbl] = presets[key];
      const det = a * d - b * c;
      const cx = 260, cy = 105, u = 52;
      const pt = (x, y) => [cx + (a * x + b * y) * u, cy - (c * x + d * y) * u];
      const o = pt(0, 0), p1 = pt(1, 0), p2 = pt(1, 1), p3 = pt(0, 1);
      const grid = [];
      for (let t = -3; t <= 3; t++) {
        grid.push(`<line x1="${cx+t*u}" y1="15" x2="${cx+t*u}" y2="195" stroke="${C.brd}" stroke-opacity="0.3"/>`);
        grid.push(`<line x1="80" y1="${cy+t*30}" x2="440" y2="${cy+t*30}" stroke="${C.brd}" stroke-opacity="0.3"/>`);
      }
      const svg = svgWrap(520, 210, `
        ${grid.join("")}
        <polygon points="${o[0]},${o[1]} ${p1[0]},${p1[1]} ${p2[0]},${p2[1]} ${p3[0]},${p3[1]}" fill="${det < 0 ? C.secTint : C.priTint}" stroke="${det < 0 ? C.sec : C.pri}" stroke-width="1.5" opacity="0.85"/>
        <line x1="${cx}" y1="${cy}" x2="${p1[0]}" y2="${p1[1]}" stroke="${C.ok}" stroke-width="3"/>
        <line x1="${cx}" y1="${cy}" x2="${p3[0]}" y2="${p3[1]}" stroke="${C.sec}" stroke-width="3"/>
        <circle cx="${cx}" cy="${cy}" r="3.5" fill="${C.txt}"/>
        <text x="20" y="22" font-size="11.5" font-weight="700" fill="${C.pri}">${lbl}</text>
        <text x="20" y="40" font-size="11" fill="${C.mut}">Signed area = det(A) = ${det.toFixed(2)} · tr(A) = ${(a+d).toFixed(2)}</text>
      `, "Matrix Linear Transformation");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls"><div class="viz-btn-row">${Object.keys(presets).map((k) =>
          `<button class="btn btn-sm ${key===k?"btn-primary":""}" data-k="${k}">${k}</button>`).join("")}</div></div>`;
      el.querySelectorAll("[data-k]").forEach((btn) => btn.addEventListener("click", () => { key = btn.dataset.k; draw(); }));
    };
    draw();
  };

  // 8. ORTHOGONAL PROJECTION & RESIDUAL
  V.la_proj = (el) => {
    let deg = 52;
    const draw = () => {
      const th = (deg * Math.PI) / 180;
      const ox = 110, oy = 155, len = 140;
      const bx = ox + len * Math.cos(th), by = oy - len * Math.sin(th);
      const px = ox + len * Math.cos(th), py = oy;
      const svg = svgWrap(520, 195, `
        <line x1="60" y1="${oy}" x2="450" y2="${oy}" stroke="${C.brd}" stroke-width="2"/>
        <line x1="${ox}" y1="${oy}" x2="${px}" y2="${py}" stroke="${C.ok}" stroke-width="4"/>
        <line x1="${px}" y1="${py}" x2="${bx}" y2="${by}" stroke="${C.sec}" stroke-width="2.5" stroke-dasharray="5,4"/>
        <line x1="${ox}" y1="${oy}" x2="${bx}" y2="${by}" stroke="${C.pri}" stroke-width="3"/>
        <rect x="${px-10}" y="${oy-10}" width="10" height="10" fill="none" stroke="${C.ok}" stroke-width="1.5"/>
        <text x="${(ox+bx)/2-18}" y="${(oy+by)/2-6}" font-size="11.5" font-weight="700" fill="${C.pri}">b</text>
        <text x="${(ox+px)/2}" y="${oy+18}" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.ok}">p = Pb (||p||=${(Math.cos(th)).toFixed(2)}||b||)</text>
        <text x="${px+10}" y="${(oy+by)/2}" font-size="11" font-weight="700" fill="${C.sec}">e = b−Pb ⊥ u</text>
        <text x="330" y="34" font-size="11" fill="${C.mut}">Pythagoras: ||b||² = ||p||² + ||e||²</text>
        <text x="330" y="52" font-size="11" fill="${C.pri}">${Math.cos(th)**2 > 0 ? `${(Math.cos(th)**2).toFixed(2)} + ${(Math.sin(th)**2).toFixed(2)} = 1.00` : ""}</text>
      `, "Orthogonal Projection");
      el.innerHTML = `<div class="viz-canvas">${svg}</div><div class="viz-controls"><label>Angle θ: <b>${deg}°</b> <input type="range" min="10" max="82" value="${deg}" data-k="d"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { deg = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 9. SVD UNIT CIRCLE -> ELLIPSE
  V.la_svd = (el) => {
    let s1 = 1.7, s2 = 0.7;
    const draw = () => {
      const svg = svgWrap(520, 185, `
        <circle cx="115" cy="95" r="48" fill="${C.priTint}" stroke="${C.pri}" stroke-width="2"/>
        <line x1="115" y1="95" x2="163" y2="95" stroke="${C.ok}" stroke-width="2.5"/>
        <line x1="115" y1="95" x2="115" y2="47" stroke="${C.sec}" stroke-width="2.5"/>
        <text x="115" y="168" text-anchor="middle" font-size="11" fill="${C.txt}" font-weight="600">Unit Circle (v₁, v₂)</text>
        <text x="215" y="99" text-anchor="middle" font-size="14" font-weight="700" fill="${C.pri}">→ UΣVᵀ →</text>
        <g transform="translate(360 95) rotate(-22)">
          <ellipse cx="0" cy="0" rx="${(48*s1).toFixed(1)}" ry="${(48*s2).toFixed(1)}" fill="${C.secTint}" stroke="${C.sec}" stroke-width="2"/>
          <line x1="0" y1="0" x2="${(48*s1).toFixed(1)}" y2="0" stroke="${C.ok}" stroke-width="3"/>
          <line x1="0" y1="0" x2="0" y2="${(-48*s2).toFixed(1)}" stroke="${C.sec}" stroke-width="3"/>
        </g>
        <text x="360" y="168" text-anchor="middle" font-size="11" fill="${C.txt}" font-weight="600">Ellipse (σ₁=${s1.toFixed(1)}, σ₂=${s2.toFixed(1)}) · κ₂=${(s1/s2).toFixed(2)}</text>
      `, "SVD Geometry");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <label>σ₁: <b>${s1.toFixed(1)}</b> <input type="range" min="10" max="22" value="${Math.round(s1*10)}" data-k="s1"/></label>
          <label>σ₂: <b>${s2.toFixed(1)}</b> <input type="range" min="2" max="14" value="${Math.round(s2*10)}" data-k="s2"/></label>
        </div>`;
      el.querySelector("[data-k='s1']").addEventListener("input", (e) => { s1 = Number(e.target.value)/10; draw(); });
      el.querySelector("[data-k='s2']").addEventListener("input", (e) => { s2 = Math.min(s1, Number(e.target.value)/10); draw(); });
    };
    draw();
  };

  // 10. QUADRATIC FORMS CONTOUR
  V.la_quad = (el) => {
    let kind = "pd";
    const draw = () => {
      const cx = 260, cy = 96;
      let inner = "";
      if (kind === "pd") {
        [1, 2, 3, 4].forEach((r) => inner += `<ellipse cx="${cx}" cy="${cy}" rx="${r*38}" ry="${r*20}" fill="none" stroke="${C.ok}" stroke-width="1.8" opacity="${1 - r*0.16}"/>`);
        inner += `<circle cx="${cx}" cy="${cy}" r="4" fill="${C.ok}"/><text x="20" y="24" font-size="11.5" font-weight="700" fill="${C.ok}">Positive Definite (Bowl): λ₁, λ₂ &gt; 0 · Unique Min</text>`;
      } else if (kind === "psd") {
        [-45, -25, -10, 10, 25, 45].forEach((dy) => inner += `<line x1="120" y1="${cy+dy}" x2="400" y2="${cy+dy}" stroke="${C.warn}" stroke-width="1.8"/>`);
        inner += `<text x="20" y="24" font-size="11.5" font-weight="700" fill="${C.warn}">PSD (Trough): λ₁ &gt; 0, λ₂ = 0 · Valley of Mins</text>`;
      } else {
        inner += `<path d="M120,28 Q260,96 400,28 M120,164 Q260,96 400,164" fill="none" stroke="${C.err}" stroke-width="2"/>
                  <path d="M190,18 Q260,96 190,174 M330,18 Q260,96 330,174" fill="none" stroke="${C.pri}" stroke-width="2" stroke-dasharray="4,3"/>
                  <circle cx="${cx}" cy="${cy}" r="4" fill="${C.err}"/>
                  <text x="20" y="24" font-size="11.5" font-weight="700" fill="${C.err}">Indefinite (Saddle): λ₁ &gt; 0, λ₂ &lt; 0</text>`;
      }
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 185, inner, "Quadratic Form Contours")}</div>
        <div class="viz-controls"><div class="viz-btn-row">
          ${[["pd","PD (Bowl)"],["psd","PSD (Trough)"],["ind","Indefinite (Saddle)"]].map(([k,l]) => `<button class="btn btn-sm ${kind===k?"btn-primary":""}" data-k="${k}">${l}</button>`).join("")}
        </div></div>`;
      el.querySelectorAll("[data-k]").forEach((b) => b.addEventListener("click", () => { kind = b.dataset.k; draw(); }));
    };
    draw();
  };

  // 11. FOUR FUNDAMENTAL SUBSPACES (Interactive m × n & Rank r!)
  V.la_subspaces = (el) => {
    let m = 4, n = 5, r = 2;
    const draw = () => {
      const rMax = Math.min(m, n);
      r = Math.max(1, Math.min(rMax, r));
      const nullA = n - r, leftNull = m - r;
      const cls = (r === m && r === n) ? "Invertible (Unique Ax=b)"
        : (r === m) ? "Full Row Rank (Onto · ∞ or unique)"
        : (r === n) ? "Full Col Rank (1-to-1 · 0 or 1 sol)"
        : "Rank-Deficient (Both nullspaces > 0)";
      const hRow = Math.max(30, Math.round(124 * (r / Math.max(1, n))));
      const hNull = Math.max(24, 124 - hRow);
      const hCol = Math.max(30, Math.round(124 * (r / Math.max(1, m))));
      const hLNull = Math.max(24, 124 - hCol);
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 200, `
        <text x="115" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="${C.txt}">Domain ℝⁿ (n=${n})</text>
        <rect x="28" y="30" width="175" height="${hRow}" rx="7" fill="${C.priTint}" stroke="${C.pri}" stroke-width="1.8"/>
        <text x="115" y="${30+hRow/2-2}" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">Row Space C(Aᵀ)</text>
        <text x="115" y="${30+hRow/2+12}" text-anchor="middle" font-size="10" fill="${C.mut}">dim = r = ${r}</text>
        <rect x="28" y="${36+hRow}" width="175" height="${hNull}" rx="7" fill="${C.secTint}" stroke="${C.sec}" stroke-width="1.8"/>
        <text x="115" y="${36+hRow+hNull/2-1}" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.sec}">Null N(A): ${nullA}</text>
        <text x="404" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="${C.txt}">Codomain ℝᵐ (m=${m})</text>
        <rect x="317" y="30" width="175" height="${hCol}" rx="7" fill="${C.okTint}" stroke="${C.ok}" stroke-width="1.8"/>
        <text x="404" y="${30+hCol/2-2}" text-anchor="middle" font-size="11" font-weight="700" fill="${C.ok}">Col Space C(A)</text>
        <text x="404" y="${30+hCol/2+12}" text-anchor="middle" font-size="10" fill="${C.mut}">dim = r = ${r}</text>
        <rect x="317" y="${36+hCol}" width="175" height="${hLNull}" rx="7" fill="${C.warnTint}" stroke="${C.warn}" stroke-width="1.8"/>
        <text x="404" y="${36+hCol+hLNull/2-1}" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.warn}">Left Null N(Aᵀ): ${leftNull}</text>
        <line x1="205" y1="${30+hRow/2}" x2="314" y2="${30+hCol/2}" stroke="${C.ok}" stroke-width="2.2"/>
        <text x="260" y="${26+Math.min(hRow,hCol)/2}" text-anchor="middle" font-size="9.5" font-weight="700" fill="${C.ok}">bijection</text>
        <text x="260" y="186" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">${m}×${n}, r=${r} → ${cls} · Sum=${nullA+leftNull}</text>
      `, "Four Fundamental Subspaces")}</div>
      <div class="viz-controls">
        <label>Rows m: <b>${m}</b> <input type="range" min="1" max="6" value="${m}" data-k="m"/></label>
        <label>Cols n: <b>${n}</b> <input type="range" min="1" max="6" value="${n}" data-k="n"/></label>
        <label>Rank r: <b>${r}</b> <input type="range" min="1" max="${rMax}" value="${r}" data-k="r"/></label>
      </div>`;
      el.querySelector("[data-k='m']").addEventListener("input", (e) => { m = Number(e.target.value); draw(); });
      el.querySelector("[data-k='n']").addEventListener("input", (e) => { n = Number(e.target.value); draw(); });
      el.querySelector("[data-k='r']").addEventListener("input", (e) => { r = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 12. TAYLOR SERIES OVERLAY
  V.co_taylor = (el) => {
    let deg = 3, fnKey = "sin";
    const draw = () => {
      const xmin = -4, xmax = 4, W = 520, H = 190, px = 32, py = 20, pw = 456, ph = 142;
      const realFn = (x) => fnKey === "sin" ? Math.sin(x) : Math.exp(x);
      const taylor = (x) => {
        let s = 0;
        for (let k = 0; k <= deg; k++) {
          if (fnKey === "exp") s += (x ** k) / fact(k);
          else if (k % 2 === 1) s += ((-1) ** ((k - 1) / 2)) * (x ** k) / fact(k);
        }
        return s;
      };
      const ymin = fnKey === "sin" ? -2.2 : -1, ymax = fnKey === "sin" ? 2.2 : 12;
      const sx = (x) => px + ((x - xmin) / (xmax - xmin)) * pw;
      const sy = (y) => py + ph - ((Math.max(ymin - 1, Math.min(ymax + 1, y)) - ymin) / (ymax - ymin)) * ph;
      let d1 = "", d2 = "";
      for (let i = 0; i <= 120; i++) {
        const x = xmin + (xmax - xmin) * (i / 120);
        d1 += `${i ? "L" : "M"}${sx(x).toFixed(1)},${sy(realFn(x)).toFixed(1)}`;
        d2 += `${i ? "L" : "M"}${sx(x).toFixed(1)},${sy(taylor(x)).toFixed(1)}`;
      }
      const svg = svgWrap(W, H, `
        <line x1="${px}" y1="${sy(0)}" x2="${px+pw}" y2="${sy(0)}" stroke="${C.brd}"/>
        <line x1="${sx(0)}" y1="${py}" x2="${sx(0)}" y2="${py+ph}" stroke="${C.brd}"/>
        <path d="${d1}" fill="none" stroke="${C.pri}" stroke-width="2.5"/>
        <path d="${d2}" fill="none" stroke="${C.sec}" stroke-width="2.2" stroke-dasharray="6,4"/>
        <text x="${px+pw}" y="14" text-anchor="end" font-size="11" font-weight="700" fill="${C.pri}">Solid: ${fnKey}(x) · Dashed: Taylor deg ≤ ${deg}</text>
      `, "Taylor Series Approximation");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <div class="viz-btn-row">
            <button class="btn btn-sm ${fnKey==="sin"?"btn-primary":""}" data-f="sin">sin(x)</button>
            <button class="btn btn-sm ${fnKey==="exp"?"btn-primary":""}" data-f="exp">exp(x)</button>
          </div>
          <label>Degree: <b>${deg}</b> <input type="range" min="1" max="7" value="${deg}" data-k="d"/></label>
        </div>`;
      el.querySelectorAll("[data-f]").forEach((b) => b.addEventListener("click", () => { fnKey = b.dataset.f; draw(); }));
      el.querySelector("input").addEventListener("input", (e) => { deg = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 13. GRADIENT DESCENT STABILITY (L = 2, critical η = 2/L = 1.0!)
  V.co_gd = (el) => {
    let eta = 0.25, animStep = 7, timer = null;
    const stop = () => { if (timer) { clearInterval(timer); timer = null; } };
    const draw = () => {
      const L = 2; // f(w) = w^2, f'(w) = 2w, max stable eta = 1.0
      const ws = [3.0];
      for (let t = 0; t < animStep; t++) ws.push(ws[ws.length - 1] * (1 - eta * L));
      const W = 520, H = 190, px = 30, py = 24, pw = 460, ph = 140;
      const sx = (w) => px + ((Math.max(-4.5, Math.min(4.5, w)) + 4.5) / 9) * pw;
      const sy = (y) => py + ph - (Math.min(18, y) / 18) * ph;
      let path = "";
      for (let i = 0; i <= 80; i++) {
        const w = -4.2 + 8.4 * (i / 80);
        path += `${i ? "L" : "M"}${sx(w).toFixed(1)},${sy(w * w).toFixed(1)}`;
      }
      let steps = "";
      for (let t = 0; t < ws.length - 1; t++) {
        const w0 = ws[t], w1 = ws[t + 1];
        steps += `<line x1="${sx(w0)}" y1="${sy(w0*w0)}" x2="${sx(w1)}" y2="${sy(w1*w1)}" stroke="${eta>=1?C.err:C.sec}" stroke-width="2"/>`;
        steps += `<circle cx="${sx(w0)}" cy="${sy(w0*w0)}" r="4" fill="${eta>=1?C.err:C.ok}"/>`;
      }
      const lastW = ws[ws.length - 1];
      steps += `<circle cx="${sx(lastW)}" cy="${sy(lastW*lastW)}" r="5" fill="${eta>=1?C.err:C.pri}"/>`;
      const status = eta < 0.5 ? "Smooth monotonic descent" : eta < 1.0 ? "Oscillating, STILL converges (η < 2/L)" : eta === 1.0 ? "Permanent oscillation (η = 2/L!)" : "DIVERGING! (η > 2/L)";
      const svg = svgWrap(W, H, `
        <path d="${path}" fill="none" stroke="${C.pri}" stroke-width="2.2"/>
        ${steps}
        <text x="${px+pw}" y="15" text-anchor="end" font-size="11" font-weight="700" fill="${eta>=1?C.err:C.ok}">f(w)=w² (L=2) · ${status}</text>
      `, "Gradient Descent Stability");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <label>Step size η: <b>${eta.toFixed(2)}</b> (critical 2/L = 1.00) <input type="range" min="5" max="115" step="5" value="${Math.round(eta*100)}" data-k="e"/></label>
          <button class="btn btn-sm btn-secondary" data-p="play">${timer ? "❚❚ Pause" : "▶ Replay"}</button>
        </div>`;
      el.querySelector("input").addEventListener("input", (e) => { stop(); animStep = 7; eta = Number(e.target.value) / 100; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        animStep = 0; draw();
        timer = setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          animStep++;
          if (animStep >= 7) { animStep = 7; stop(); }
          draw();
        }, 420);
      });
    };
    draw();
  };

  // 14. CONTINUITY & DIFFERENTIABILITY KINKS
  V.co_continuity = (el) => {
    let kind = "corner";
    const draw = () => {
      const inner = kind === "corner"
        ? `<path d="M90,40 L260,150 L430,40" fill="none" stroke="${C.pri}" stroke-width="3"/><circle cx="260" cy="150" r="5" fill="${C.sec}"/><text x="260" y="25" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.sec}">|x|: Continuous everywhere, NOT differentiable at x=0 (LHD=−1 ≠ RHD=+1)</text>`
        : kind === "jump"
        ? `<line x1="90" y1="130" x2="260" y2="130" stroke="${C.pri}" stroke-width="3"/><circle cx="260" cy="130" r="5" fill="${C.card}" stroke="${C.pri}" stroke-width="2.5"/><line x1="260" y1="70" x2="430" y2="70" stroke="${C.pri}" stroke-width="3"/><circle cx="260" cy="70" r="5" fill="${C.sec}"/><text x="260" y="25" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.sec}">Jump discontinuity: LHL ≠ RHL</text>`
        : `<path d="M100,155 Q260,95 420,35" fill="none" stroke="${C.pri}" stroke-width="3"/><circle cx="260" cy="95" r="5.5" fill="${C.card}" stroke="${C.err}" stroke-width="2.5"/><circle cx="260" cy="50" r="5" fill="${C.ok}"/><text x="260" y="25" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.err}">Removable hole: limit exists, ≠ f(0)</text>`;
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 180, inner, "Continuity vs Differentiability")}</div>
        <div class="viz-controls"><div class="viz-btn-row">
          ${[["corner","Corner |x|"],["jump","Jump Discont."],["hole","Removable Hole"]].map(([k,l]) => `<button class="btn btn-sm ${kind===k?"btn-primary":""}" data-k="${k}">${l}</button>`).join("")}
        </div></div>`;
      el.querySelectorAll("[data-k]").forEach((b) => b.addEventListener("click", () => { kind = b.dataset.k; draw(); }));
    };
    draw();
  };

  // 15. STACK / QUEUE / LINKED LIST
  V.ds_linear = (el, p = {}) => {
    const kind = p.kind || "stack";
    let items = [10, 20, 30], nxt = 40;
    const draw = () => {
      let body = "";
      if (kind === "stack") {
        items.forEach((v, i) => {
          const y = 140 - i * 32;
          body += `<rect x="200" y="${y}" width="120" height="28" rx="5" fill="${i===items.length-1?C.pri:C.priTint}" stroke="${C.pri}"/>
                   <text x="260" y="${y+18}" text-anchor="middle" font-size="12" font-weight="700" fill="${i===items.length-1?"#fff":C.pri}">${v}${i===items.length-1?" ← TOP":""}</text>`;
        });
      } else {
        items.forEach((v, i) => {
          const x = 60 + i * 74;
          body += `<rect x="${x}" y="72" width="60" height="36" rx="5" fill="${i===0?C.okTint:(i===items.length-1?C.secTint:C.priTint)}" stroke="${i===0?C.ok:C.pri}"/>
                   <text x="${x+30}" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="${C.txt}">${v}</text>`;
          if (kind === "ll" && i < items.length - 1) body += `<line x1="${x+60}" y1="90" x2="${x+74}" y2="90" stroke="${C.pri}" stroke-width="2"/>`;
        });
        if (items.length) body += `<text x="90" y="60" text-anchor="middle" font-size="10" fill="${C.ok}" font-weight="700">${kind==="ll"?"HEAD":"FRONT"}</text>`;
        if (items.length) body += `<text x="${90+(items.length-1)*74}" y="125" text-anchor="middle" font-size="10" fill="${C.sec}" font-weight="700">${kind==="ll"?"TAIL → NULL":"REAR"}</text>`;
      }
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 180, `<text x="20" y="22" font-size="11.5" font-weight="700" fill="${C.pri}">${kind==="stack"?"STACK (LIFO — Last In First Out)":kind==="queue"?"QUEUE (FIFO — First In First Out)":"LINKED LIST (Pointer Chain — O(1) Head Insert)"}</text>${body}`, "Linear DS")}</div>
        <div class="viz-controls"><div class="viz-btn-row">
          <button class="btn btn-sm btn-primary" data-a="push">${kind==="queue"?"Enqueue":"Push"} ${nxt}</button>
          <button class="btn btn-sm" data-a="pop">${kind==="queue"?"Dequeue":"Pop"}</button>
          <button class="btn btn-sm btn-ghost" data-a="rst">Reset</button>
        </div></div>`;
      el.querySelector("[data-a='push']").addEventListener("click", () => { if (items.length < (kind==="stack"?4:6)) { items.push(nxt); nxt += 10; draw(); } });
      el.querySelector("[data-a='pop']").addEventListener("click", () => { if (kind === "queue") items.shift(); else items.pop(); draw(); });
      el.querySelector("[data-a='rst']").addEventListener("click", () => { items = [10, 20, 30]; nxt = 40; draw(); });
    };
    draw();
  };

  // 16. INTERACTIVE MIN/MAX HEAP (Insert, Extract-Root, Toggle Min<->Max)
  V.ds_tree_heap = (el) => {
    let isMin = true, vals = [4, 9, 7, 15, 12, 11, 20], hi = [];
    const pool = [3, 6, 8, 14, 2, 18, 5, 25, 1];
    let pIdx = 0;
    const cmp = (a, b) => (isMin ? a < b : a > b);
    const heapifyAll = () => {
      for (let i = Math.floor(vals.length / 2) - 1; i >= 0; i--) {
        let cur = i;
        while (true) {
          let best = cur, l = 2 * cur + 1, r = 2 * cur + 2;
          if (l < vals.length && cmp(vals[l], vals[best])) best = l;
          if (r < vals.length && cmp(vals[r], vals[best])) best = r;
          if (best === cur) break;
          [vals[cur], vals[best]] = [vals[best], vals[cur]];
          cur = best;
        }
      }
    };
    const push = (x) => {
      if (vals.length >= 11) return;
      vals.push(x); let i = vals.length - 1; hi = [i];
      while (i > 0) {
        const p = Math.floor((i - 1) / 2);
        if (!cmp(vals[i], vals[p])) break;
        [vals[i], vals[p]] = [vals[p], vals[i]]; i = p; hi.push(i);
      }
    };
    const pop = () => {
      if (!vals.length) return;
      if (vals.length === 1) { vals.pop(); hi = []; return; }
      vals[0] = vals.pop(); let i = 0; hi = [0];
      while (true) {
        let best = i, l = 2 * i + 1, r = 2 * i + 2;
        if (l < vals.length && cmp(vals[l], vals[best])) best = l;
        if (r < vals.length && cmp(vals[r], vals[best])) best = r;
        if (best === i) break;
        [vals[i], vals[best]] = [vals[best], vals[i]]; i = best; hi.push(i);
      }
    };
    const draw = () => {
      const n = vals.length;
      const pos = [];
      for (let i = 0; i < n; i++) {
        const lvl = Math.floor(Math.log2(i + 1));
        const slots = 1 << lvl;
        const off = i + 1 - slots;
        pos.push([46 + ((off + 0.5) / slots) * 428, 36 + lvl * 42]);
      }
      let edges = "", nodes = "", arr = "";
      for (let i = 0; i < n; i++) {
        if (2 * i + 1 < n) edges += `<line x1="${pos[i][0]}" y1="${pos[i][1]}" x2="${pos[2*i+1][0]}" y2="${pos[2*i+1][1]}" stroke="${C.brd}" stroke-width="1.8"/>`;
        if (2 * i + 2 < n) edges += `<line x1="${pos[i][0]}" y1="${pos[i][1]}" x2="${pos[2*i+2][0]}" y2="${pos[2*i+2][1]}" stroke="${C.brd}" stroke-width="1.8"/>`;
        const isHi = hi.includes(i);
        nodes += `<circle cx="${pos[i][0]}" cy="${pos[i][1]}" r="15" fill="${i===0?C.pri:(isHi?C.secTint:C.priTint)}" stroke="${isHi?C.sec:C.pri}" stroke-width="${isHi?2.4:1.6}"/>
                  <text x="${pos[i][0]}" y="${pos[i][1]+4}" text-anchor="middle" font-size="11" font-weight="700" fill="${i===0?"#fff":C.pri}">${vals[i]}</text>`;
        const cw = Math.min(38, 410 / Math.max(1, n));
        arr += `<rect x="${90 + i*cw}" y="176" width="${cw-3}" height="22" rx="4" fill="${i===0?C.priTint:C.low}" stroke="${isHi?C.sec:C.brd}"/>
                <text x="${90 + i*cw + (cw-3)/2}" y="191" text-anchor="middle" font-size="10.5" font-weight="600" fill="${C.txt}">${vals[i]}</text>`;
      }
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 210, `
        <text x="20" y="16" font-size="10.5" font-weight="700" fill="${C.pri}">${isMin?"MIN-HEAP":"MAX-HEAP"} (n=${n}) · Parent=⌊i/2⌋, Left=2i, Right=2i+1 · Leaves: [${Math.floor(n/2)+1}..${n}]</text>
        ${edges}${nodes}${arr}<text x="20" y="191" font-size="10" fill="${C.mut}" font-weight="600">H[1..${n}]:</text>
      `, "Interactive Binary Heap")}</div>
      <div class="viz-controls"><div class="viz-btn-row">
        <button class="btn btn-sm btn-primary" data-a="push">+ Insert ${pool[pIdx % pool.length]}</button>
        <button class="btn btn-sm" data-a="pop">Extract ${isMin?"Min":"Max"}</button>
        <button class="btn btn-sm btn-secondary" data-a="flip">Switch → ${isMin?"Max":"Min"}-Heap</button>
        <button class="btn btn-sm btn-ghost" data-a="rst">Reset</button>
      </div></div>`;
      el.querySelector("[data-a='push']").addEventListener("click", () => { push(pool[pIdx++ % pool.length]); draw(); });
      el.querySelector("[data-a='pop']").addEventListener("click", () => { pop(); draw(); });
      el.querySelector("[data-a='flip']").addEventListener("click", () => { isMin = !isMin; heapifyAll(); hi = []; draw(); });
      el.querySelector("[data-a='rst']").addEventListener("click", () => { vals = [4, 9, 7, 15, 12, 11, 20]; isMin = true; hi = []; pIdx = 0; draw(); });
    };
    draw();
  };

  // 17. LIVE SORTING STEP VISUALIZER (Insertion / Selection / Bubble)
  V.algo_sort = (el, p = {}) => {
    const algo = p.algo || "insertion";
    const initArr = [24, 10, 32, 8, 18, 14];
    let step = 0, frames = [], timer = null;
    const stop = () => { if (timer) { clearInterval(timer); timer = null; } };
    const build = () => {
      frames = [{ a: [...initArr], hi: [], msg: "Initial unsorted array" }];
      const a = [...initArr];
      if (algo === "selection") {
        for (let i = 0; i < a.length - 1; i++) {
          let m = i;
          for (let j = i + 1; j < a.length; j++) if (a[j] < a[m]) m = j;
          [a[i], a[m]] = [a[m], a[i]];
          frames.push({ a: [...a], hi: [i, m], msg: `Pass ${i+1}: placed min ${a[i]} at index ${i}` });
        }
      } else if (algo === "bubble") {
        for (let i = 0; i < a.length - 1; i++) {
          let sw = 0;
          for (let j = 0; j < a.length - 1 - i; j++) if (a[j] > a[j+1]) { [a[j], a[j+1]] = [a[j+1], a[j]]; sw++; }
          frames.push({ a: [...a], hi: [a.length - 1 - i], msg: `Pass ${i+1}: ${sw} swaps — bubbled ${a[a.length-1-i]} right` });
          if (!sw) break;
        }
      } else {
        for (let i = 1; i < a.length; i++) {
          const key = a[i]; let j = i - 1;
          while (j >= 0 && a[j] > key) { a[j+1] = a[j]; j--; }
          a[j+1] = key;
          frames.push({ a: [...a], hi: [j + 1], msg: `Insert key ${key} → index ${j+1} (sorted prefix 0..${i})` });
        }
      }
      frames.push({ a: [...a], hi: [], msg: "Sorted ✓" });
    };
    build();
    const draw = () => {
      const f = frames[step];
      const bars = f.a.map((v, i) => {
        const bh = v * 3.4, x = 85 + i * 58;
        return `<rect x="${x}" y="${152 - bh}" width="42" height="${bh}" rx="4" fill="${f.hi.includes(i)?C.sec:C.pri}" opacity="0.88"/>
                <text x="${x+21}" y="${146 - bh}" text-anchor="middle" font-size="11" font-weight="700" fill="${C.txt}">${v}</text>`;
      }).join("");
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 174, `<text x="20" y="20" font-size="11" font-weight="700" fill="${C.pri}">${algo.toUpperCase()} SORT · Step ${step}/${frames.length-1}: ${f.msg}</text>${bars}`, "Sorting Visualizer")}</div>
        <div class="viz-controls"><div class="viz-btn-row">
          <button class="btn btn-sm" data-s="prev" ${step===0?"disabled":""}>← Prev</button>
          <button class="btn btn-sm btn-primary" data-s="next" ${step===frames.length-1?"disabled":""}>Step →</button>
          <button class="btn btn-sm btn-secondary" data-s="play">${timer?"❚❚ Pause":"▶ Play"}</button>
          <button class="btn btn-sm btn-ghost" data-s="rst">Reset</button>
        </div></div>`;
      el.querySelector("[data-s='prev']").addEventListener("click", () => { stop(); step = Math.max(0, step-1); draw(); });
      el.querySelector("[data-s='next']").addEventListener("click", () => { stop(); step = Math.min(frames.length-1, step+1); draw(); });
      el.querySelector("[data-s='rst']").addEventListener("click", () => { stop(); step = 0; draw(); });
      el.querySelector("[data-s='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        if (step >= frames.length - 1) step = 0;
        draw();
        timer = setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          step++;
          if (step >= frames.length - 1) { step = frames.length - 1; stop(); }
          draw();
        }, 700);
      });
    };
    draw();
  };

  // 18. GRAPH TRAVERSAL (BFS / DFS / Dijkstra)
  V.algo_graph = (el, p = {}) => {
    const orders = {
      bfs: ["S", "A", "B", "C", "D", "T"],
      dfs: ["S", "A", "C", "T", "D", "B"],
      dijkstra: ["S(0)", "A(2)", "B(3)", "C(5)", "D(6)", "T(8)"]
    };
    let mode = p.mode || "dijkstra";
    const draw = () => {
      const N = { S:[80,95], A:[195,45], B:[195,145], C:[325,45], D:[325,145], T:[440,95] };
      const E = [["S","A",2],["S","B",4],["A","B",1],["A","C",3],["B","D",3],["C","T",3],["D","T",2]];
      const es = E.map(([u,v,w]) => `<line x1="${N[u][0]}" y1="${N[u][1]}" x2="${N[v][0]}" y2="${N[v][1]}" stroke="${C.brd}" stroke-width="2"/>
        <text x="${(N[u][0]+N[v][0])/2}" y="${(N[u][1]+N[v][1])/2-5}" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.sec}">${w}</text>`).join("");
      const ns = Object.entries(N).map(([k,[x,y]]) => `<circle cx="${x}" cy="${y}" r="18" fill="${k==="S"?C.okTint:k==="T"?C.secTint:C.priTint}" stroke="${k==="S"?C.ok:k==="T"?C.sec:C.pri}" stroke-width="2"/>
        <text x="${x}" y="${y+4}" text-anchor="middle" font-size="12" font-weight="700" fill="${C.txt}">${k}</text>`).join("");
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 185, `${es}${ns}<text x="20" y="20" font-size="11" font-weight="700" fill="${C.pri}">${mode.toUpperCase()} visit order: ${orders[mode].join(" → ")}</text>`, "Graph Algorithms")}</div>
        <div class="viz-controls"><div class="viz-btn-row">${["bfs","dfs","dijkstra"].map((m) => `<button class="btn btn-sm ${mode===m?"btn-primary":""}" data-m="${m}">${m.toUpperCase()}</button>`).join("")}</div></div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { mode = b.dataset.m; draw(); }));
    };
    draw();
  };

  // 19. INTERACTIVE ER -> 3NF TABLE MAPPING & STAR/SNOWFLAKE SCHEMA
  V.db_er_star = (el, p = {}) => {
    let mode = p.mode || "mn";
    const info = {
      "11": { t: "1:1 (Total) → 1 Table", note: "Merge both entities into 1 table (PK = either key) — zero extra joins!", l: "1", r: "1", mid: "HAS" },
      "1n": { t: "1:N → 2 Tables (FK on N side!)", note: "Put Dept PK as FK inside Employee (the 'N' side) — NO separate relationship table!", l: "1", r: "N", mid: "EMPLOYS" },
      "mn": { t: "M:N → 3 Tables (Junction Table!)", note: "Always spawns new table ENROLLS(sid FK, cid FK, PK={sid,cid})!", l: "M", r: "N", mid: "ENROLLS" },
      "weak": { t: "Weak Entity → 2 Tables (Double Rect)", note: "Weak entity stores Owner PK + partial discriminator; no extra rel table needed!", l: "1", r: "N", mid: "OWNS" },
      "star": { t: "Star Schema (Denormalized OLAP)", note: "Central SALES Fact + flat Dimension tables → fewer joins, blazing aggregation!", l: "", r: "", mid: "" },
      "snow": { t: "Snowflake Schema (Normalized OLAP)", note: "Dims split into sub-dims (Product→Category→Brand) → less redundancy, extra joins!", l: "", r: "", mid: "" },
    };
    const draw = () => {
      const m = info[mode];
      let svg = "";
      if (mode === "star" || mode === "snow") {
        svg = svgWrap(520, 192, `
          <rect x="195" y="66" width="130" height="58" rx="8" fill="${C.pri}"/>
          <text x="260" y="90" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">SALES FACT</text>
          <text x="260" y="108" text-anchor="middle" font-size="9.5" fill="#dce8ff">qty, revenue (FKs)</text>
          <rect x="30" y="20" width="106" height="36" rx="6" fill="${C.okTint}" stroke="${C.ok}"/><text x="83" y="42" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.ok}">Dim_Time</text>
          <rect x="380" y="20" width="106" height="36" rx="6" fill="${C.okTint}" stroke="${C.ok}"/><text x="433" y="42" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.ok}">Dim_Product</text>
          ${mode==="snow"?`<rect x="384" y="76" width="102" height="28" rx="5" fill="${C.warnTint}" stroke="${C.warn}"/><text x="435" y="94" text-anchor="middle" font-size="9.5" font-weight="700" fill="${C.warn}">Sub_Category</text><line x1="433" y1="56" x2="433" y2="76" stroke="${C.warn}" stroke-width="1.8"/>`:""}
          <rect x="30" y="132" width="106" height="36" rx="6" fill="${C.okTint}" stroke="${C.ok}"/><text x="83" y="154" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.ok}">Dim_Store</text>
          <rect x="380" y="132" width="106" height="36" rx="6" fill="${C.okTint}" stroke="${C.ok}"/><text x="433" y="154" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.ok}">Dim_Customer</text>
          <line x1="136" y1="38" x2="195" y2="82" stroke="${C.brd}" stroke-width="1.8"/>
          <line x1="380" y1="38" x2="325" y2="82" stroke="${C.brd}" stroke-width="1.8"/>
          <line x1="136" y1="150" x2="195" y2="112" stroke="${C.brd}" stroke-width="1.8"/>
          <line x1="380" y1="150" x2="325" y2="112" stroke="${C.brd}" stroke-width="1.8"/>
          <text x="260" y="182" text-anchor="middle" font-size="10.5" font-weight="600" fill="${C.pri}">${m.t}: ${m.note}</text>
        `, "OLAP Schema");
      } else {
        svg = svgWrap(520, 165, `
          <rect x="30" y="52" width="110" height="48" rx="6" fill="${C.priTint}" stroke="${C.pri}" stroke-width="2"/>
          <text x="85" y="80" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">${mode==="weak"?"ORDER":"ENTITY A"}</text>
          <polygon points="260,34 322,76 260,118 198,76" fill="${C.warnTint}" stroke="${C.warn}" stroke-width="${mode==="weak"?3:2}"/>
          <text x="260" y="80" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.warn}">${m.mid}</text>
          <rect x="380" y="52" width="110" height="48" rx="6" fill="${C.okTint}" stroke="${C.ok}" stroke-width="${mode==="weak"?3.5:2}"/>
          <text x="435" y="80" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.ok}">${mode==="weak"?"ITEM (weak)":"ENTITY B"}</text>
          <line x1="140" y1="76" x2="198" y2="76" stroke="${C.txt}" stroke-width="2"/>
          <line x1="322" y1="76" x2="380" y2="76" stroke="${C.txt}" stroke-width="${mode==="weak"?3.5:2}"/>
          <text x="169" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="${C.sec}">${m.l}</text>
          <text x="351" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="${C.sec}">${m.r}</text>
          <text x="260" y="142" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">${m.t}</text>
          <text x="260" y="157" text-anchor="middle" font-size="10" fill="${C.mut}">${m.note}</text>
        `, "ER to Relational Mapping");
      }
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls"><div class="viz-btn-row">
          ${[["11","1:1"],["1n","1:N"],["mn","M:N"],["weak","Weak"],["star","Star"],["snow","Snowflake"]].map(([k,l])=>`<button class="btn btn-sm ${mode===k?"btn-primary":""}" data-m="${k}">${l}</button>`).join("")}
        </div></div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { mode = b.dataset.m; draw(); }));
    };
    draw();
  };

  // 20. INTERACTIVE B+ TREE FAN-OUT & HEIGHT CALCULATOR
  V.db_bplus = (el) => {
    let B = 4096, K = 11, P = 10, R = 12;
    const draw = () => {
      const pInt = Math.max(2, Math.floor((B + K) / (P + K)));
      const pBtree = Math.max(2, Math.floor((B + K) / (P + K + R)));
      const mLeaf = Math.max(2, Math.floor((B - P) / (K + R)));
      const N = 1000000;
      const leaves = Math.ceil(N / mLeaf);
      const hBplus = 1 + Math.ceil(Math.log(leaves) / Math.log(pInt));
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 185, `
        <rect x="145" y="18" width="230" height="36" rx="6" fill="${C.priTint}" stroke="${C.pri}" stroke-width="2"/>
        <text x="260" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">Internal Order p = ${pInt} (no rec ptr R!)</text>
        <rect x="35" y="88" width="125" height="40" rx="6" fill="${C.okTint}" stroke="${C.ok}" stroke-width="1.8"/><text x="97" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.ok}">Leaf: ${mLeaf} keys</text>
        <rect x="197" y="88" width="125" height="40" rx="6" fill="${C.okTint}" stroke="${C.ok}" stroke-width="1.8"/><text x="260" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.ok}">Leaf: ${mLeaf} keys</text>
        <rect x="360" y="88" width="125" height="40" rx="6" fill="${C.okTint}" stroke="${C.ok}" stroke-width="1.8"/><text x="422" y="112" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.ok}">Leaf: ${mLeaf} keys</text>
        <line x1="205" y1="54" x2="97" y2="88" stroke="${C.pri}" stroke-width="1.8"/><line x1="260" y1="54" x2="260" y2="88" stroke="${C.pri}" stroke-width="1.8"/><line x1="315" y1="54" x2="422" y2="88" stroke="${C.pri}" stroke-width="1.8"/>
        <line x1="160" y1="108" x2="197" y2="108" stroke="${C.sec}" stroke-width="2.4"/><line x1="322" y1="108" x2="360" y2="108" stroke="${C.sec}" stroke-width="2.4"/>
        <text x="260" y="154" text-anchor="middle" font-size="11" font-weight="700" fill="${C.sec}">B+ Tree: ${pInt} fan-out vs Regular B-Tree: ${pBtree} fan-out (+${Math.round(100*(pInt/pBtree-1))}%!)</text>
        <text x="260" y="172" text-anchor="middle" font-size="10.5" fill="${C.mut}">For 1M rows → ${leaves.toLocaleString()} leaves → ONLY ${hBplus} disk I/Os (levels)!</text>
      `, "B+ Tree Order Calculator")}</div>
      <div class="viz-controls">
        <label>Block B: <b>${B}B</b> <input type="range" min="512" max="8192" step="512" value="${B}" data-k="B"/></label>
        <label>Key K: <b>${K}B</b> <input type="range" min="4" max="32" value="${K}" data-k="K"/></label>
        <label>RecPtr R: <b>${R}B</b> <input type="range" min="4" max="24" value="${R}" data-k="R"/></label>
      </div>`;
      el.querySelectorAll("input").forEach((inp) => inp.addEventListener("input", () => {
        if (inp.dataset.k === "B") B = Number(inp.value);
        if (inp.dataset.k === "K") K = Number(inp.value);
        if (inp.dataset.k === "R") R = Number(inp.value);
        draw();
      }));
    };
    draw();
  };

  // 21. OLAP 3D DATA CUBE
  V.db_olap = (el) => {
    let op = "rollup";
    const draw = () => {
      const desc = op === "rollup" ? "ROLL-UP: Day → Month → Quarter → Year (climb hierarchy!)"
        : op === "slice" ? "SLICE: Fix 1 dimension (e.g., Year = 2026) → 2D table"
        : "DICE: Range-filter 2+ dimensions → smaller sub-cube";
      const svg = svgWrap(520, 185, `
        <polygon points="180,60 280,60 280,145 180,145" fill="${op==="slice"?C.secTint:C.priTint}" stroke="${C.pri}" stroke-width="2"/>
        <polygon points="180,60 225,28 325,28 280,60" fill="${C.okTint}" stroke="${C.pri}" stroke-width="1.8"/>
        <polygon points="280,60 325,28 325,113 280,145" fill="${op==="dice"?C.warnTint:C.mid}" stroke="${C.pri}" stroke-width="1.8"/>
        <text x="230" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">Product × Time</text>
        <text x="255" y="47" text-anchor="middle" font-size="10" fill="${C.ok}" font-weight="700">Region</text>
        <text x="260" y="170" text-anchor="middle" font-size="11" font-weight="600" fill="${C.sec}">${desc}</text>
      `, "OLAP 3D Cube");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls"><div class="viz-btn-row">${[["rollup","Roll-Up"],["slice","Slice"],["dice","Dice"]].map(([k,l]) => `<button class="btn btn-sm ${op===k?"btn-primary":""}" data-o="${k}">${l}</button>`).join("")}</div></div>`;
      el.querySelectorAll("[data-o]").forEach((b) => b.addEventListener("click", () => { op = b.dataset.o; draw(); }));
    };
    draw();
  };

  // 22. INTERACTIVE FEATURE SCALING & OUTLIER EFFECT
  V.db_norm = (el) => {
    let outVal = 100;
    const draw = () => {
      const raw = [10, 15, 20, 25, outVal];
      const maxR = Math.max(...raw), minR = Math.min(...raw);
      const mm = raw.map((x) => (x - minR) / Math.max(1, maxR - minR));
      const mean = raw.reduce((a, b) => a + b) / raw.length;
      const sd = Math.sqrt(raw.reduce((a, b) => a + (b - mean) ** 2, 0) / raw.length) || 1;
      const zs = raw.map((x) => (x - mean) / sd);
      const dec = raw.map((x) => x / Math.pow(10, Math.ceil(Math.log10(Math.max(1, maxR) + 1))));
      const med = 20, iqr = 10;
      const rob = raw.map((x) => Math.max(-2, Math.min(4, (x - med) / iqr)));
      const dotRow = (y, vals, lo, hi, lbl, col) =>
        `<text x="16" y="${y+4}" font-size="10.2" font-weight="700" fill="${col}">${lbl}</text>
         <line x1="125" y1="${y}" x2="495" y2="${y}" stroke="${C.brd}" stroke-width="1.5"/>` +
        vals.map((v, idx) => `<circle cx="${(125 + Math.max(0, Math.min(1, (v-lo)/(hi-lo)))*370).toFixed(1)}" cy="${y}" r="${idx===4?6.5:4.5}" fill="${idx===4?C.err:col}"/>`).join("");
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 178, `
        ${dotRow(30, raw, 0, Math.max(105, outVal + 5), "Raw Data", C.pri)}
        ${dotRow(66, mm, 0, 1, "Min-Max [0,1]", C.sec)}
        ${dotRow(102, zs, -1.5, 2.5, "z-score (μ=0)", C.ok)}
        ${dotRow(138, rob, -1.5, 4, "Robust (IQR)", C.warn)}
        <text x="310" y="168" text-anchor="middle" font-size="10" fill="${C.mut}">Red dot = outlier (${outVal}) · Min-Max span of normal 4 pts shrinks to ${((15/(maxR-minR))*100).toFixed(0)}%!</text>
      `, "Feature Scaling")}</div>
      <div class="viz-controls"><label>Outlier value: <b>${outVal}</b> <input type="range" min="30" max="250" step="10" value="${outVal}" data-k="o"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { outVal = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 23. LASSO (L1 DIAMOND) VS RIDGE (L2 CIRCLE)
  V.ml_lasso_ridge = (el) => {
    let reg = "l1";
    const draw = () => {
      const cx = 260, cy = 100;
      const shape = reg === "l1"
        ? `<polygon points="${cx},${cy-52} ${cx+52},${cy} ${cx},${cy+52} ${cx-52},${cy}" fill="${C.okTint}" stroke="${C.ok}" stroke-width="2.4"/>
           <circle cx="${cx}" cy="${cy-52}" r="5" fill="${C.sec}"/>`
        : `<circle cx="${cx}" cy="${cy}" r="52" fill="${C.priTint}" stroke="${C.pri}" stroke-width="2.4"/>
           <circle cx="${cx+22}" cy="${cy-47}" r="5" fill="${C.sec}"/>`;
      const svg = svgWrap(520, 195, `
        <line x1="90" y1="${cy}" x2="430" y2="${cy}" stroke="${C.brd}"/>
        <line x1="${cx}" y1="15" x2="${cx}" y2="180" stroke="${C.brd}"/>
        ${shape}
        <ellipse cx="315" cy="24" rx="52" ry="26" transform="rotate(-18 315 24)" fill="none" stroke="${C.sec}" stroke-width="1.6" stroke-dasharray="4,3"/>
        <ellipse cx="315" cy="24" rx="82" ry="42" transform="rotate(-18 315 24)" fill="none" stroke="${C.sec}" stroke-width="1.6" opacity="0.65"/>
        <text x="16" y="24" font-size="11.5" font-weight="700" fill="${reg==="l1"?C.ok:C.pri}">${reg==="l1"?"L1 Lasso: hits corner (w₁=0 → SPARSE!)":"L2 Ridge: smooth tangent (both weights ≠ 0)"}</text>
      `, "Lasso vs Ridge Geometry");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls"><div class="viz-btn-row">
          <button class="btn btn-sm ${reg==="l1"?"btn-primary":""}" data-r="l1">L1 Lasso (Diamond)</button>
          <button class="btn btn-sm ${reg==="l2"?"btn-primary":""}" data-r="l2">L2 Ridge (Circle)</button>
        </div></div>`;
      el.querySelectorAll("[data-r]").forEach((b) => b.addEventListener("click", () => { reg = b.dataset.r; draw(); }));
    };
    draw();
  };

  // 24. SIGMOID & DERIVATIVE
  V.ml_sigmoid = (el) => {
    let z0 = 0;
    const draw = () => {
      const s = (z) => 1 / (1 + Math.exp(-z));
      const sx = (z) => 36 + ((z + 6) / 12) * 448;
      const sy = (y) => 152 - y * 124;
      let d1 = "", d2 = "";
      for (let i = 0; i <= 100; i++) {
        const z = -6 + 12 * (i / 100), p = s(z);
        d1 += `${i ? "L" : "M"}${sx(z).toFixed(1)},${sy(p).toFixed(1)}`;
        d2 += `${i ? "L" : "M"}${sx(z).toFixed(1)},${sy(p * (1 - p)).toFixed(1)}`;
      }
      const p0 = s(z0), dp0 = p0 * (1 - p0);
      const svg = svgWrap(520, 180, `
        <line x1="36" y1="${sy(0)}" x2="484" y2="${sy(0)}" stroke="${C.brd}"/>
        <line x1="${sx(0)}" y1="22" x2="${sx(0)}" y2="${sy(0)}" stroke="${C.brd}"/>
        <path d="${d1}" fill="none" stroke="${C.pri}" stroke-width="2.5"/>
        <path d="${d2}" fill="none" stroke="${C.sec}" stroke-width="2" stroke-dasharray="5,3"/>
        <circle cx="${sx(z0)}" cy="${sy(p0)}" r="5" fill="${C.pri}"/>
        <circle cx="${sx(z0)}" cy="${sy(dp0)}" r="5" fill="${C.sec}"/>
        <text x="484" y="18" text-anchor="end" font-size="11" font-weight="700" fill="${C.pri}">σ(${z0.toFixed(1)})=${p0.toFixed(3)} · σ'=${dp0.toFixed(3)} (max 0.25!)</text>
      `, "Sigmoid and Derivative");
      el.innerHTML = `<div class="viz-canvas">${svg}</div><div class="viz-controls"><label>Logit z: <b>${z0.toFixed(1)}</b> <input type="range" min="-55" max="55" value="${Math.round(z0*10)}" data-k="z"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { z0 = Number(e.target.value)/10; draw(); });
    };
    draw();
  };

  // 25. SVM MARGIN
  V.ml_svm = (el) => {
    let m = 42;
    const draw = () => {
      const svg = svgWrap(520, 180, `
        <line x1="60" y1="90" x2="460" y2="90" stroke="${C.pri}" stroke-width="2.5"/>
        <line x1="60" y1="${90-m}" x2="460" y2="${90-m}" stroke="${C.ok}" stroke-width="1.5" stroke-dasharray="6,4"/>
        <line x1="60" y1="${90+m}" x2="460" y2="${90+m}" stroke="${C.sec}" stroke-width="1.5" stroke-dasharray="6,4"/>
        ${[[140,90-m],[360,90-m],[220,90-m-22],[300,90-m-30]].map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="6" fill="${C.ok}" stroke="${i<2?C.txt:"none"}" stroke-width="2"/>`).join("")}
        ${[[250,90+m],[160,90+m+24],[380,90+m+18]].map(([x,y],i)=>`<rect x="${x-5}" y="${y-5}" width="10" height="10" fill="${C.sec}" stroke="${i===0?C.txt:"none"}" stroke-width="2"/>`).join("")}
        <text x="20" y="20" font-size="11.5" font-weight="700" fill="${C.pri}">Total Margin = 2/||w|| (outlined points = Support Vectors!)</text>
      `, "SVM Margin");
      el.innerHTML = `<div class="viz-canvas">${svg}</div><div class="viz-controls"><label>Margin width: <b>${(m/20).toFixed(2)}</b> <input type="range" min="18" max="58" value="${m}" data-k="m"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { m = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 26. IMPURITY CURVES (Entropy / Gini / Class Error)
  V.ml_impurity = (el) => {
    let p = 0.5;
    const draw = () => {
      const ent = (q) => q<=0||q>=1 ? 0 : -(q*Math.log2(q)+(1-q)*Math.log2(1-q));
      const gini = (q) => 2 * q * (1 - q);
      const err = (q) => 1 - Math.max(q, 1 - q);
      const sx = (q) => 38 + q * 444, sy = (y) => 154 - y * 124;
      const pathOf = (f) => Array.from({length:81},(_,i)=>{const q=i/80;return`${i?"L":"M"}${sx(q).toFixed(1)},${sy(f(q)).toFixed(1)}`;}).join("");
      const svg = svgWrap(520, 180, `
        <line x1="38" y1="${sy(0)}" x2="482" y2="${sy(0)}" stroke="${C.brd}"/>
        <path d="${pathOf(ent)}" fill="none" stroke="${C.pri}" stroke-width="2.4"/>
        <path d="${pathOf(gini)}" fill="none" stroke="${C.ok}" stroke-width="2.4"/>
        <path d="${pathOf(err)}" fill="none" stroke="${C.sec}" stroke-width="2" stroke-dasharray="5,3"/>
        <line x1="${sx(p)}" y1="22" x2="${sx(p)}" y2="${sy(0)}" stroke="${C.warn}" stroke-width="1.8"/>
        <text x="482" y="16" text-anchor="end" font-size="10.5" font-weight="700" fill="${C.pri}">p=${p.toFixed(2)} · H=${ent(p).toFixed(2)} · Gini=${gini(p).toFixed(2)} · Err=${err(p).toFixed(2)}</text>
      `, "Impurity Curves");
      el.innerHTML = `<div class="viz-canvas">${svg}</div><div class="viz-controls"><label>Class prob p: <b>${p.toFixed(2)}</b> <input type="range" min="0" max="100" value="${Math.round(p*100)}" data-k="p"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { p = Number(e.target.value)/100; draw(); });
    };
    draw();
  };

  // 27. INTERACTIVE BIAS-VARIANCE U-CURVE + BAGGING/BOOSTING
  V.ml_bias_var = (el) => {
    let comp = 5, ens = "std";
    const draw = () => {
      const bScale = ens === "boost" ? 0.55 : 1.0;
      const vScale = ens === "bag" ? 0.50 : 1.0;
      const bias2 = (x) => bScale * Math.pow((10 - x) / 9, 2.1) * 1.1;
      const vari = (x) => vScale * Math.pow((x - 1) / 9, 2.3) * 1.1;
      const noise = 0.14;
      const mse = (x) => bias2(x) + vari(x) + noise;
      const sx = (x) => 46 + ((x - 1) / 9) * 432;
      const sy = (y) => 148 - Math.min(1.35, y) * 88;
      const pathOf = (f) => Array.from({ length: 46 }, (_, i) => { const x = 1 + (9 * i) / 45; return `${i ? "L" : "M"}${sx(x).toFixed(1)},${sy(f(x)).toFixed(1)}`; }).join("");
      const zone = comp <= 3 ? "UNDERFIT (High Bias!)" : comp >= 8 ? "OVERFIT (High Variance!)" : "SWEET SPOT (Balanced!)";
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 185, `
        <line x1="46" y1="148" x2="482" y2="148" stroke="${C.brd}" stroke-width="1.5"/>
        <line x1="46" y1="22" x2="46" y2="148" stroke="${C.brd}" stroke-width="1.5"/>
        <line x1="46" y1="${sy(noise).toFixed(1)}" x2="482" y2="${sy(noise).toFixed(1)}" stroke="${C.fnt}" stroke-dasharray="3,3"/>
        <path d="${pathOf(bias2)}" fill="none" stroke="${C.ok}" stroke-width="2.2"/>
        <path d="${pathOf(vari)}" fill="none" stroke="${C.sec}" stroke-width="2.2"/>
        <path d="${pathOf(mse)}" fill="none" stroke="${C.pri}" stroke-width="2.8"/>
        <line x1="${sx(comp)}" y1="24" x2="${sx(comp)}" y2="148" stroke="${C.warn}" stroke-width="2" stroke-dasharray="4,3"/>
        <circle cx="${sx(comp)}" cy="${sy(mse(comp))}" r="5" fill="${C.pri}" stroke="#fff" stroke-width="1.5"/>
        <text x="260" y="16" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">d=${comp} · ${zone} · MSE=${mse(comp).toFixed(2)} (Bias²=${bias2(comp).toFixed(2)}, Var=${vari(comp).toFixed(2)}, σ²=0.14)</text>
        <text x="266" y="170" text-anchor="middle" font-size="10" fill="${C.mut}">← Simple (Bias²) · Complexity · Complex (Variance) →</text>
      `, "Bias Variance Trade-off")}</div>
      <div class="viz-controls">
        <label>Complexity d: <b>${comp}</b> <input type="range" min="1" max="10" value="${comp}" data-k="c"/></label>
        <div class="viz-btn-row">
          ${[["std","Standard"],["bag","Bagging (↓Var)"],["boost","Boosting (↓Bias)"]].map(([k,l])=>`<button class="btn btn-sm ${ens===k?"btn-primary":""}" data-e="${k}">${l}</button>`).join("")}
        </div>
      </div>`;
      el.querySelector("input").addEventListener("input", (e) => { comp = Number(e.target.value); draw(); });
      el.querySelectorAll("[data-e]").forEach((b) => b.addEventListener("click", () => { ens = b.dataset.e; draw(); }));
    };
    draw();
  };

  // 28. INTERACTIVE PCA PROJECTION AXIS
  V.ml_pca_kmeans = (el) => {
    const pts = [[-1.6,-0.9],[-1.1,-0.5],[-0.7,-0.6],[-0.2,-0.1],[0.3,0.3],[0.8,0.4],[1.2,0.8],[1.7,1.1]];
    let deg = 30;
    const draw = () => {
      const th = (deg * Math.PI) / 180, ux = Math.cos(th), uy = Math.sin(th);
      const cx = 260, cy = 96, sc = 72;
      let varP = 0, sse = 0, lines = "", dots = "";
      for (const [x, y] of pts) {
        const dot = x * ux + y * uy;
        varP += dot * dot;
        const px = dot * ux, py = dot * uy;
        sse += (x - px) ** 2 + (y - py) ** 2;
        lines += `<line x1="${cx+x*sc}" y1="${cy-y*sc}" x2="${cx+px*sc}" y2="${cy-py*sc}" stroke="${C.sec}" stroke-width="1.3" stroke-dasharray="3,2"/>`;
        dots += `<circle cx="${cx+x*sc}" cy="${cy-y*sc}" r="4.5" fill="${C.pri}"/>`;
      }
      const svg = svgWrap(520, 190, `
        <line x1="${cx-ux*180}" y1="${cy+uy*180}" x2="${cx+ux*180}" y2="${cy-uy*180}" stroke="${C.ok}" stroke-width="2.5"/>
        ${lines}${dots}
        <text x="16" y="20" font-size="11" font-weight="700" fill="${C.ok}">Projected Var = ${(varP/pts.length).toFixed(2)} · Recon SSE = ${(sse/pts.length).toFixed(2)} (max var ↔ min SSE!)</text>
      `, "PCA Projection Axis");
      el.innerHTML = `<div class="viz-canvas">${svg}</div><div class="viz-controls"><label>Axis angle θ: <b>${deg}°</b> <input type="range" min="0" max="175" value="${deg}" data-k="d"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { deg = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 29. INTERACTIVE MLP PARAMETER & ACTIVATION LAB
  V.ml_mlp = (el) => {
    let nIn = 3, nH = 4, nOut = 2, useBias = true, act = "ReLU";
    const draw = () => {
      const ys = (cnt) => Array.from({ length: cnt }, (_, i) => 92 + (i - (cnt - 1) / 2) * Math.min(34, 120 / Math.max(1, cnt)));
      const l1 = ys(nIn), l2 = ys(nH), l3 = ys(nOut);
      let links = "";
      l1.forEach((y1) => l2.forEach((y2) => links += `<line x1="120" y1="${y1}" x2="260" y2="${y2}" stroke="${C.brd}" stroke-width="0.9"/>`));
      l2.forEach((y1) => l3.forEach((y2) => links += `<line x1="260" y1="${y1}" x2="400" y2="${y2}" stroke="${C.brd}" stroke-width="0.9"/>`));
      const col = (x, arr, fill, lbl) => arr.map((y) => `<circle cx="${x}" cy="${y}" r="${Math.min(12, 46/arr.length + 4)}" fill="${fill}" stroke="${C.pri}" stroke-width="1.5"/>`).join("") + `<text x="${x}" y="172" text-anchor="middle" font-size="10" fill="${C.mut}" font-weight="600">${lbl}</text>`;
      const p1 = nIn * nH + (useBias ? nH : 0), p2 = nH * nOut + (useBias ? nOut : 0);
      const maxG = act === "Sigmoid" ? "0.25 (vanishes!)" : act === "tanh" ? "1.0" : "1.0 (for z>0)";
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 186, `${links}${col(120,l1,C.priTint,`In (${nIn})`)}${col(260,l2,C.okTint,`${act} (${nH})`)}${col(400,l3,C.secTint,`Out (${nOut})`)}
        <text x="260" y="16" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">Params = (${nIn}×${nH}${useBias?`+${nH}`:""}) + (${nH}×${nOut}${useBias?`+${nOut}`:""}) = ${p1+p2} · max f' = ${maxG}</text>`, "Interactive MLP Architecture")}</div>
        <div class="viz-controls">
          <label>In: <b>${nIn}</b> <input type="range" min="1" max="6" value="${nIn}" data-k="i"/></label>
          <label>Hid: <b>${nH}</b> <input type="range" min="2" max="7" value="${nH}" data-k="h"/></label>
          <label>Out: <b>${nOut}</b> <input type="range" min="1" max="4" value="${nOut}" data-k="o"/></label>
          <div class="viz-btn-row">
            <button class="btn btn-sm ${useBias?"btn-primary":""}" data-b="1">Bias: ${useBias?"ON":"OFF"}</button>
            <button class="btn btn-sm btn-secondary" data-act="1">${act}</button>
          </div>
        </div>`;
      el.querySelector("[data-k='i']").addEventListener("input", (e) => { nIn = Number(e.target.value); draw(); });
      el.querySelector("[data-k='h']").addEventListener("input", (e) => { nH = Number(e.target.value); draw(); });
      el.querySelector("[data-k='o']").addEventListener("input", (e) => { nOut = Number(e.target.value); draw(); });
      el.querySelector("[data-b='1']").addEventListener("click", () => { useBias = !useBias; draw(); });
      el.querySelector("[data-act='1']").addEventListener("click", () => { act = act === "ReLU" ? "Sigmoid" : (act === "Sigmoid" ? "tanh" : "ReLU"); draw(); });
    };
    draw();
  };

  // 30. 3-PLY ALPHA-BETA PRUNING TREE
  V.ai_ab_tree = (el) => {
    let showCut = true;
    const draw = () => {
      const svg = svgWrap(520, 195, `
        <line x1="260" y1="30" x2="140" y2="78" stroke="${C.pri}" stroke-width="2"/>
        <line x1="260" y1="30" x2="380" y2="78" stroke="${C.pri}" stroke-width="2"/>
        <line x1="140" y1="78" x2="80" y2="128" stroke="${C.pri}" stroke-width="2"/>
        <line x1="140" y1="78" x2="200" y2="128" stroke="${C.pri}" stroke-width="2"/>
        <line x1="380" y1="78" x2="320" y2="128" stroke="${C.pri}" stroke-width="2"/>
        <line x1="380" y1="78" x2="440" y2="128" stroke="${showCut?C.err:C.pri}" stroke-width="2" ${showCut?'stroke-dasharray="5,4"':''}/>
        <rect x="232" y="14" width="56" height="24" rx="5" fill="${C.pri}"/><text x="260" y="30" text-anchor="middle" font-size="10.5" fill="#fff" font-weight="700">MAX: 9</text>
        <rect x="112" y="66" width="56" height="24" rx="5" fill="${C.okTint}" stroke="${C.ok}"/><text x="140" y="82" text-anchor="middle" font-size="10.5" fill="${C.ok}" font-weight="700">MIN: 9</text>
        <rect x="352" y="66" width="56" height="24" rx="5" fill="${C.secTint}" stroke="${C.sec}"/><text x="380" y="82" text-anchor="middle" font-size="10.5" fill="${C.sec}" font-weight="700">MIN: ≤4</text>
        ${[[80,"[6,12]=12",false],[200,"[3,9]=9",false],[320,"[4,2]=4",false],[440,showCut?"[11,8] CUT!":"[11,8]=11",showCut]].map(([x,t,cut])=>
          `<rect x="${x-42}" y="124" width="84" height="26" rx="5" fill="${cut?C.errTint:C.low}" stroke="${cut?C.err:C.brd}"/><text x="${x}" y="141" text-anchor="middle" font-size="10" font-weight="700" fill="${cut?C.err:C.txt}">${t}</text>`).join("")}
        <text x="260" y="176" text-anchor="middle" font-size="10.5" fill="${C.sec}" font-weight="600">Left MIN sets root α = 9. Right first child returns 4 → β = 4 ≤ α = 9 → PRUNE [11, 8]!</text>
      `, "Alpha Beta Tree");
      el.innerHTML = `<div class="viz-canvas">${svg}</div><div class="viz-controls"><button class="btn btn-sm ${showCut?"btn-secondary":"btn-primary"}" data-t="1">${showCut?"Show Unpruned Full Minimax":"Show Alpha-Beta Cutoff"}</button></div>`;
      el.querySelector("button").addEventListener("click", () => { showCut = !showCut; draw(); });
    };
    draw();
  };

  // 31. INTERACTIVE BAYES-BALL d-SEPARATION PLAYGROUND
  V.ai_dsep = (el) => {
    let motif = "collider", obs = false;
    const draw = () => {
      const open = motif === "collider" ? obs : !obs;
      const arr = motif === "chain"
        ? `<line x1="128" y1="86" x2="232" y2="86" stroke="${C.pri}" stroke-width="2.5"/><text x="180" y="76" text-anchor="middle" font-size="12" fill="${C.pri}">→</text><line x1="288" y1="86" x2="392" y2="86" stroke="${C.pri}" stroke-width="2.5"/><text x="340" y="76" text-anchor="middle" font-size="12" fill="${C.pri}">→</text>`
        : motif === "fork"
        ? `<line x1="128" y1="86" x2="232" y2="86" stroke="${C.pri}" stroke-width="2.5"/><text x="180" y="76" text-anchor="middle" font-size="12" fill="${C.pri}">←</text><line x1="288" y1="86" x2="392" y2="86" stroke="${C.pri}" stroke-width="2.5"/><text x="340" y="76" text-anchor="middle" font-size="12" fill="${C.pri}">→</text>`
        : `<line x1="128" y1="86" x2="232" y2="86" stroke="${C.pri}" stroke-width="2.5"/><text x="180" y="76" text-anchor="middle" font-size="12" fill="${C.pri}">→</text><line x1="288" y1="86" x2="392" y2="86" stroke="${C.pri}" stroke-width="2.5"/><text x="340" y="76" text-anchor="middle" font-size="12" fill="${C.pri}">←</text>`;
      const svg = svgWrap(520, 165, `
        <path d="M100,115 Q260,${open?155:115} 420,115" fill="none" stroke="${open?C.err:C.ok}" stroke-width="2.5" stroke-dasharray="${open?"6,3":"3,3"}"/>
        ${arr}
        <circle cx="100" cy="86" r="24" fill="${C.priTint}" stroke="${C.pri}" stroke-width="2"/><text x="100" y="91" text-anchor="middle" font-size="13" font-weight="700" fill="${C.pri}">A</text>
        <circle cx="260" cy="86" r="24" fill="${obs?C.warnTint:C.card}" stroke="${obs?C.warn:C.brd}" stroke-width="2.5"/><text x="260" y="91" text-anchor="middle" font-size="13" font-weight="700" fill="${C.txt}">C</text>
        <circle cx="420" cy="86" r="24" fill="${C.priTint}" stroke="${C.pri}" stroke-width="2"/><text x="420" y="91" text-anchor="middle" font-size="13" font-weight="700" fill="${C.pri}">B</text>
        <text x="260" y="26" text-anchor="middle" font-size="12" font-weight="700" fill="${open?C.err:C.ok}">${open?"ACTIVE PATH (A and B dependent!)":"BLOCKED (A ⊥ B guaranteed!)"}</text>
        <text x="260" y="154" text-anchor="middle" font-size="10.5" fill="${C.mut}">${motif==="collider"?"Collider flips OPPOSITE: observing C (or its descendant!) OPENS the path!":"Chain / Fork: observing C BLOCKS information flow."}</text>
      `, "d-separation playground");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <div class="viz-btn-row">${["chain","fork","collider"].map((m) => `<button class="btn btn-sm ${motif===m?"btn-primary":""}" data-m="${m}">${m}</button>`).join("")}</div>
          <button class="btn btn-sm ${obs?"btn-secondary":""}" data-o="1">${obs?"Unobserve C":"Observe C (Condition on C)"}</button>
        </div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { motif = b.dataset.m; draw(); }));
      el.querySelector("[data-o='1']").addEventListener("click", () => { obs = !obs; draw(); });
    };
    draw();
  };

  // 32. PAINTED CUBE & CLOCK ANGLE
  V.ga_spatial = (el, p = {}) => {
    let n = 4, hr = 3, mn = 30;
    const mode = p.mode || "cube";
    const draw = () => {
      if (mode === "clock") {
        const angH = (hr % 12) * 30 + mn * 0.5, angM = mn * 6;
        const diff = Math.min(Math.abs(angH - angM), 360 - Math.abs(angH - angM));
        const hx = 260 + 38 * Math.sin(angH * Math.PI / 180), hy = 90 - 38 * Math.cos(angH * Math.PI / 180);
        const mx = 260 + 56 * Math.sin(angM * Math.PI / 180), my = 90 - 56 * Math.cos(angM * Math.PI / 180);
        el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 180, `
          <circle cx="260" cy="90" r="68" fill="${C.low}" stroke="${C.pri}" stroke-width="2.5"/>
          <line x1="260" y1="90" x2="${hx}" y2="${hy}" stroke="${C.pri}" stroke-width="4" stroke-linecap="round"/>
          <line x1="260" y1="90" x2="${mx}" y2="${my}" stroke="${C.sec}" stroke-width="2.5" stroke-linecap="round"/>
          <circle cx="260" cy="90" r="4" fill="${C.txt}"/>
          <text x="20" y="26" font-size="12" font-weight="700" fill="${C.pri}">${hr}:${String(mn).padStart(2,"0")} → Angle = ${diff.toFixed(1)}°</text>
        `, "Clock Angle")}</div>
        <div class="viz-controls">
          <label>Hour: <b>${hr}</b> <input type="range" min="1" max="12" value="${hr}" data-k="h"/></label>
          <label>Min: <b>${mn}</b> <input type="range" min="0" max="59" value="${mn}" data-k="m"/></label>
        </div>`;
        el.querySelector("[data-k='h']").addEventListener("input", (e) => { hr = Number(e.target.value); draw(); });
        el.querySelector("[data-k='m']").addEventListener("input", (e) => { mn = Number(e.target.value); draw(); });
        return;
      }
      const f0 = (n-2)**3, f1 = 6*(n-2)**2, f2 = 12*(n-2), f3 = 8;
      let grid = "";
      for (let r = 0; r < n; r++) for (let c = 0; c < n; c++) {
        const edge = (r === 0 || r === n-1) && (c === 0 || c === n-1) ? C.sec : (r === 0 || r === n-1 || c === 0 || c === n-1 ? C.warn : C.ok);
        const s = 110 / n;
        grid += `<rect x="${120+c*s}" y="${36+r*s}" width="${s-1}" height="${s-1}" fill="${edge}" opacity="0.86"/>`;
      }
      el.innerHTML = `<div class="viz-canvas">${svgWrap(520, 175, `
        ${grid}
        <text x="260" y="58" font-size="12" font-weight="700" fill="${C.pri}">${n}×${n}×${n} = ${n**3} unit cubes</text>
        <text x="260" y="82" font-size="11" fill="${C.sec}">3 painted (corners): <b>${f3}</b></text>
        <text x="260" y="102" font-size="11" fill="${C.warn}">2 painted (edges): <b>${f2}</b> = 12(n−2)</text>
        <text x="260" y="122" font-size="11" fill="${C.ok}">1 painted (faces): <b>${f1}</b> = 6(n−2)²</text>
        <text x="260" y="142" font-size="11" fill="${C.mut}">0 painted (inside): <b>${f0}</b> = (n−2)³</text>
      `, "Painted Cube")}</div>
      <div class="viz-controls"><label>Side n: <b>${n}</b> <input type="range" min="3" max="8" value="${n}" data-k="n"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { n = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 33. GA: INTERACTIVE 2-SET VENN DIAGRAM
  V.ga_venn = (el) => {
    let U = 120, A = 65, B = 55, I = 25;
    const draw = () => {
      const maxI = Math.min(A, B), minI = Math.max(0, A + B - U);
      I = Math.max(minI, Math.min(maxI, I));
      const onlyA = A - I, onlyB = B - I, neither = U - (onlyA + onlyB + I);
      const svg = svgWrap(520, 185, `
        <rect x="28" y="18" width="464" height="148" rx="10" fill="${C.low}" stroke="${C.brd}" stroke-width="1.5"/>
        <circle cx="205" cy="92" r="56" fill="${C.priTint}" stroke="${C.pri}" stroke-width="2" opacity="0.88"/>
        <circle cx="290" cy="92" r="56" fill="${C.okTint}" stroke="${C.ok}" stroke-width="2" opacity="0.8"/>
        <text x="176" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="${C.pri}">${onlyA}</text>
        <text x="176" y="112" text-anchor="middle" font-size="9.5" fill="${C.mut}">Only A</text>
        <text x="247" y="96" text-anchor="middle" font-size="14" font-weight="700" fill="${C.sec}">${I}</text>
        <text x="247" y="112" text-anchor="middle" font-size="9.5" fill="${C.sec}">Both</text>
        <text x="318" y="96" text-anchor="middle" font-size="13" font-weight="700" fill="${C.ok}">${onlyB}</text>
        <text x="318" y="112" text-anchor="middle" font-size="9.5" fill="${C.mut}">Only B</text>
        <text x="435" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="${C.txt}">U = ${U}</text>
        <text x="435" y="148" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.warn}">Neither = ${neither}</text>
      `, "Interactive Venn Diagram");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <label>|A|: <b>${A}</b> <input type="range" min="20" max="95" value="${A}" data-k="A"/></label>
          <label>|B|: <b>${B}</b> <input type="range" min="20" max="95" value="${B}" data-k="B"/></label>
          <label>|A∩B|: <b>${I}</b> <input type="range" min="${minI}" max="${maxI}" value="${I}" data-k="I"/></label>
        </div>`;
      el.querySelectorAll("input").forEach((inp) => inp.addEventListener("input", () => {
        if (inp.dataset.k === "A") A = Number(inp.value);
        if (inp.dataset.k === "B") B = Number(inp.value);
        if (inp.dataset.k === "I") I = Number(inp.value);
        draw();
      }));
    };
    draw();
  };

  // 34. GA: ANIMATED TRAIN RELATIVE-SPEED CROSSING SIMULATOR
  V.ga_speed = (el) => {
    let dir = "opp", prog = 0, timer = null, L1 = 150, L2 = 150, v1 = 54, v2 = 36;
    const stop = () => { if (timer) { clearInterval(timer); timer = null; } };
    const draw = () => {
      const relKmh = dir === "opp" ? (v1 + v2) : Math.abs(v1 - v2);
      const relMs = relKmh * (5 / 18);
      const tCross = relMs > 0 ? (L1 + L2) / relMs : 0;
      const x1 = 60 + prog * 180;
      const x2 = dir === "opp" ? (360 - prog * 160) : (160 + prog * 80);
      const svg = svgWrap(520, 165, `
        <line x1="20" y1="74" x2="500" y2="74" stroke="${C.brd}" stroke-width="2"/>
        <line x1="20" y1="118" x2="500" y2="118" stroke="${C.brd}" stroke-width="2"/>
        <rect x="${x1.toFixed(1)}" y="50" width="90" height="24" rx="4" fill="${C.pri}"/>
        <text x="${(x1+45).toFixed(1)}" y="66" text-anchor="middle" font-size="10" fill="#fff" font-weight="700">T1: ${L1}m →</text>
        <rect x="${x2.toFixed(1)}" y="94" width="90" height="24" rx="4" fill="${C.sec}"/>
        <text x="${(x2+45).toFixed(1)}" y="110" text-anchor="middle" font-size="10" fill="#fff" font-weight="700">${dir==="opp"?"← ":""}T2: ${L2}m${dir==="same"?" →":""}</text>
        <text x="260" y="24" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">Rel Speed = ${relKmh} km/h (${relMs.toFixed(2)} m/s) · Total Dist = ${L1+L2}m · Cross Time = ${tCross.toFixed(2)} s</text>
        <text x="260" y="148" text-anchor="middle" font-size="10" fill="${C.mut}">Both SAME &amp; OPPOSITE directions add lengths (L₁ + L₂)!</text>
      `, "Train Relative Speed");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <div class="viz-btn-row">
            <button class="btn btn-sm ${dir==="opp"?"btn-primary":""}" data-d="opp">Opposite (+v)</button>
            <button class="btn btn-sm ${dir==="same"?"btn-primary":""}" data-d="same">Same (−v)</button>
            <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Pause":"▶ Animate"}</button>
            <button class="btn btn-sm btn-ghost" data-p="rst">Reset</button>
          </div>
          <label>v₁: <b>${v1}</b> <input type="range" min="36" max="108" step="9" value="${v1}" data-k="v1"/></label>
        </div>`;
      el.querySelectorAll("[data-d]").forEach((b) => b.addEventListener("click", () => { dir = b.dataset.d; prog = 0; stop(); draw(); }));
      el.querySelector("[data-k='v1']").addEventListener("input", (e) => { v1 = Number(e.target.value); draw(); });
      el.querySelector("[data-p='rst']").addEventListener("click", () => { stop(); prog = 0; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        timer = setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          prog = (prog + 0.04) % 1.04;
          draw();
        }, 70);
      });
    };
    draw();
  };

  // 35. GA: INTERACTIVE PIE CHART DEGREE <-> PERCENT
  V.ga_pie = (el) => {
    let pct = 25;
    const draw = () => {
      const deg = pct * 3.6;
      const rad = (deg - 90) * Math.PI / 180;
      const cx = 140, cy = 90, r = 62;
      const x = cx + r * Math.cos(rad), y = cy + r * Math.sin(rad);
      const large = deg > 180 ? 1 : 0;
      const slice = pct >= 100
        ? `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${C.pri}"/>`
        : `<path d="M${cx},${cy} L${cx},${cy-r} A${r},${r} 0 ${large},1 ${x.toFixed(1)},${y.toFixed(1)} Z" fill="${C.pri}" opacity="0.88"/>`;
      const svg = svgWrap(520, 180, `
        <circle cx="${cx}" cy="${cy}" r="${r}" fill="${C.mid}" stroke="${C.brd}" stroke-width="1.5"/>
        ${slice}
        <text x="245" y="62" font-size="13" font-weight="700" fill="${C.pri}">Share = ${pct}%  ⟺  Angle = ${deg.toFixed(1)}°</text>
        <text x="245" y="88" font-size="11.5" fill="${C.mut}">Formula: 1% = 360°/100 = <tspan font-weight="700" fill="${C.sec}">3.6°</tspan></text>
        <text x="245" y="114" font-size="11.5" fill="${C.mut}">Remainder = ${100-pct}% = ${(360-deg).toFixed(1)}°</text>
        <text x="245" y="140" font-size="10.5" fill="${C.ok}">Ratio to rest: ${pct}:${100-pct} (totals cancel!)</text>
      `, "Pie Angle Converter");
      el.innerHTML = `<div class="viz-canvas">${svg}</div><div class="viz-controls"><label>Sector %: <b>${pct}%</b> <input type="range" min="5" max="95" value="${pct}" data-k="p"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { pct = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 36. GA: INTERACTIVE CALENDAR LEAP & ODD-DAY INSPECTOR
  V.ga_calendar = (el) => {
    let yr = 2028;
    const isLeap = (y) => (y % 400 === 0) || (y % 4 === 0 && y % 100 !== 0);
    const draw = () => {
      const lp = isLeap(yr);
      const cent = yr % 100 === 0;
      const reason = yr % 400 === 0 ? "Divisible by 400 → LEAP (+2 odd days)!"
        : cent ? "Century NOT ÷ 400 → NOT leap (+1 odd day)!"
        : yr % 4 === 0 ? "Divisible by 4 (non-century) → LEAP (+2 odd days)!"
        : "Not divisible by 4 → Normal (+1 odd day).";
      const svg = svgWrap(520, 145, `
        <rect x="60" y="24" width="400" height="96" rx="10" fill="${lp?C.okTint:C.low}" stroke="${lp?C.ok:C.brd}" stroke-width="2"/>
        <text x="260" y="56" text-anchor="middle" font-size="22" font-weight="700" fill="${lp?C.ok:C.pri}">Year ${yr} — ${lp?"LEAP (366d)":"NORMAL (365d)"}</text>
        <text x="260" y="84" text-anchor="middle" font-size="12" font-weight="600" fill="${C.txt}">${reason}</text>
        <text x="260" y="106" text-anchor="middle" font-size="10.5" fill="${C.mut}">Try 1900 vs 2000! Odd-day rule: 100y=5, 200y=3, 300y=1, 400y=0</text>
      `, "Calendar Leap Year Checker");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls"><div class="viz-btn-row">${[1900, 2000, 2024, 2027, 2028, 2100].map((y) => `<button class="btn btn-sm ${yr===y?"btn-primary":""}" data-y="${y}">${y}</button>`).join("")}</div></div>`;
      el.querySelectorAll("[data-y]").forEach((b) => b.addEventListener("click", () => { yr = Number(b.dataset.y); draw(); }));
    };
    draw();
  };

  // 37. GA: ANIMATED LCM TANK / PIPES & LEAK SIMULATOR
  V.ga_work_pipes = (el) => {
    let A = 12, B = 18, L = 36, t = 0, timer = null;
    const gcd = (a, b) => (b ? gcd(b, a % b) : a);
    const lcm = (a, b) => (a * b) / gcd(a, b);
    const stop = () => { if (timer) { clearInterval(timer); timer = null; } };
    const draw = () => {
      const cap = lcm(lcm(A, B), L);
      const rA = cap / A, rB = cap / B, rL = cap / L, net = rA + rB - rL;
      const tFull = net > 0 ? cap / net : Infinity;
      const filled = Math.max(0, Math.min(cap, net * t));
      const pct = filled / cap;
      const h = pct * 108;
      const svg = svgWrap(520, 185, `
        <text x="260" y="22" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">LCM Tank = ${cap} units · A(+${rA}) + B(+${rB}) − Leak(${rL}) = ${net >= 0 ? "+" : ""}${net}/hr ${net > 0 ? `→ Full in ${tFull.toFixed(2)}h` : "→ NEVER FILLS!"}</text>
        <rect x="190" y="42" width="140" height="114" rx="6" fill="${C.low}" stroke="${C.pri}" stroke-width="2.5"/>
        <rect x="192" y="${(154 - h).toFixed(1)}" width="136" height="${h.toFixed(1)}" rx="3" fill="${C.priTint}" stroke="none"/>
        <rect x="192" y="${(154 - h).toFixed(1)}" width="136" height="${h > 0 ? 4 : 0}" fill="${C.pri}" opacity="0.65"/>
        <text x="260" y="106" text-anchor="middle" font-size="15" font-weight="700" fill="${C.pri}">${Math.round(pct * 100)}%</text>
        <text x="260" y="124" text-anchor="middle" font-size="10.5" fill="${C.mut}">t = ${t.toFixed(2)}h (${filled.toFixed(1)}/${cap})</text>
        <line x1="120" y1="60" x2="190" y2="60" stroke="${C.ok}" stroke-width="4"/><text x="115" y="64" text-anchor="end" font-size="10.5" font-weight="700" fill="${C.ok}">A: ${A}h (+${rA})</text>
        <line x1="120" y1="90" x2="190" y2="90" stroke="${C.ok}" stroke-width="4"/><text x="115" y="94" text-anchor="end" font-size="10.5" font-weight="700" fill="${C.ok}">B: ${B}h (+${rB})</text>
        <line x1="330" y1="142" x2="400" y2="142" stroke="${C.err}" stroke-width="4"/><text x="406" y="146" font-size="10.5" font-weight="700" fill="${C.err}">Leak: ${L}h (−${rL})</text>
      `, "LCM Pipes and Leak Simulator");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <div class="viz-btn-row">
            <button class="btn btn-sm btn-secondary" data-p="play">${timer ? "❚❚ Pause" : "▶ Fill Tank"}</button>
            <button class="btn btn-sm btn-ghost" data-p="rst">Reset</button>
          </div>
          <label>A: <b>${A}h</b> <input type="range" min="6" max="24" step="2" value="${A}" data-k="A"/></label>
          <label>Leak: <b>${L}h</b> <input type="range" min="12" max="48" step="6" value="${L}" data-k="L"/></label>
        </div>`;
      el.querySelector("[data-k='A']").addEventListener("input", (e) => { stop(); A = Number(e.target.value); t = 0; draw(); });
      el.querySelector("[data-k='L']").addEventListener("input", (e) => { stop(); L = Number(e.target.value); t = 0; draw(); });
      el.querySelector("[data-p='rst']").addEventListener("click", () => { stop(); t = 0; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        if (net <= 0) return;
        if (t >= tFull) t = 0;
        timer = setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          t = Math.min(tFull, t + tFull / 40);
          draw();
          if (t >= tFull) { stop(); draw(); }
        }, 70);
      });
    };
    draw();
  };

  // 38. GA: INTERACTIVE ALLIGATION & MIXTURE BALANCE BEAM
  V.ga_alligation = (el) => {
    let c1 = 20, c2 = 60, m = 35;
    const draw = () => {
      m = Math.max(c1 + 2, Math.min(c2 - 2, m));
      const dLeft = m - c1, dRight = c2 - m;
      const frac = dLeft / (dLeft + dRight); // fulcrum shifts closer to heavier qty!
      const fx = 110 + frac * 300;
      const svg = svgWrap(520, 175, `
        <text x="260" y="22" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">Alligation Ratio = Qty(c₁) : Qty(c₂) = (c₂−m) : (m−c₁) = ${dRight} : ${dLeft}</text>
        <line x1="110" y1="88" x2="410" y2="88" stroke="${C.pri}" stroke-width="5" stroke-linecap="round"/>
        <polygon points="${fx.toFixed(1)},88 ${(fx-14).toFixed(1)},126 ${(fx+14).toFixed(1)},126" fill="${C.sec}"/>
        <text x="${fx.toFixed(1)}" y="144" text-anchor="middle" font-size="11" font-weight="700" fill="${C.sec}">Target m = ${m}</text>
        <circle cx="110" cy="68" r="22" fill="${C.okTint}" stroke="${C.ok}" stroke-width="2"/>
        <text x="110" y="72" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.ok}">${c1}</text>
        <text x="110" y="114" text-anchor="middle" font-size="10.5" fill="${C.ok}">Weight: ${dRight} (${Math.round(100*dRight/(dLeft+dRight))}%)</text>
        <circle cx="410" cy="68" r="22" fill="${C.warnTint}" stroke="${C.warn}" stroke-width="2"/>
        <text x="410" y="72" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.warn}">${c2}</text>
        <text x="410" y="114" text-anchor="middle" font-size="10.5" fill="${C.warn}">Weight: ${dLeft} (${Math.round(100*dLeft/(dLeft+dRight))}%)</text>
        <text x="260" y="166" text-anchor="middle" font-size="10" fill="${C.mut}">Closer target m sits to c₁ → MORE of c₁ needed (cross-subtraction lever law!)</text>
      `, "Alligation Balance Beam");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <label>Target m: <b>${m}</b> <input type="range" min="${c1+2}" max="${c2-2}" value="${m}" data-k="m"/></label>
          <label>c₂: <b>${c2}</b> <input type="range" min="45" max="90" value="${c2}" data-k="c2"/></label>
        </div>`;
      el.querySelector("[data-k='m']").addEventListener("input", (e) => { m = Number(e.target.value); draw(); });
      el.querySelector("[data-k='c2']").addEventListener("input", (e) => { c2 = Number(e.target.value); if (m >= c2 - 2) m = c2 - 4; draw(); });
    };
    draw();
  };

  // 39. GA: INTERACTIVE 2D CUBE NET -> OPPOSITE FACE FINDER
  V.ga_cube_net = (el) => {
    const nets = [
      { name: "Cross Net", cells: { A:[1,0], B:[1,1], C:[1,2], D:[1,3], E:[0,1], F:[2,1] }, opp: { A:"C", C:"A", B:"D", D:"B", E:"F", F:"E" } },
      { name: "T-Net", cells: { A:[0,0], B:[1,0], C:[2,0], D:[1,1], E:[1,2], F:[1,3] }, opp: { A:"C", C:"A", B:"E", E:"B", D:"F", F:"D" } },
      { name: "Z-Stair Net", cells: { A:[0,0], B:[1,0], C:[1,1], D:[2,1], E:[2,2], F:[3,2] }, opp: { A:"D", D:"A", B:"E", E:"B", C:"F", F:"C" } },
    ];
    let ni = 0, sel = "A";
    const draw = () => {
      const net = nets[ni];
      const oppF = net.opp[sel];
      const S = 44, ox = 165, oy = 24;
      const rects = Object.entries(net.cells).map(([k, [r, c]]) => {
        const isSel = k === sel, isOpp = k === oppF;
        const fill = isSel ? C.pri : (isOpp ? C.sec : C.low);
        const txtC = (isSel || isOpp) ? "#fff" : C.txt;
        return `<g data-face="${k}" style="cursor:pointer;">
          <rect x="${ox + c*S}" y="${oy + r*S}" width="${S-3}" height="${S-3}" rx="6" fill="${fill}" stroke="${C.pri}" stroke-width="1.5"/>
          <text x="${ox + c*S + (S-3)/2}" y="${oy + r*S + (S-3)/2 + 5}" text-anchor="middle" font-size="14" font-weight="700" fill="${txtC}">${k}</text>
        </g>`;
      }).join("");
      const pairs = Object.entries(net.opp).filter(([a, b]) => a < b).map(([a, b]) => `${a}↔${b}`).join(" · ");
      const svg = svgWrap(520, 198, `
        ${rects}
        <text x="260" y="182" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">Clicked: ${sel} (navy) ⟺ Opposite: ${oppF} (coral) &nbsp;|&nbsp; All pairs: ${pairs}</text>
      `, "Interactive Cube Net");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <div class="viz-btn-row">${nets.map((n, idx) => `<button class="btn btn-sm ${idx===ni?"btn-primary":""}" data-n="${idx}">${n.name}</button>`).join("")}</div>
          <span style="font-size:11.5px;color:var(--text-muted);">Click any face square to highlight its exact opposite!</span>
        </div>`;
      el.querySelectorAll("[data-n]").forEach((b) => b.addEventListener("click", () => { ni = Number(b.dataset.n); sel = "A"; draw(); }));
      el.querySelectorAll("[data-face]").forEach((g) => g.addEventListener("click", () => { sel = g.dataset.face; draw(); }));
    };
    draw();
  };

  // 40. GA: ANIMATED BOATS & STREAMS SIMULATOR
  V.ga_boats = (el) => {
    let b = 12, s = 4, prog = 0, timer = null;
    const stop = () => { if (timer) { clearInterval(timer); timer = null; } };
    const draw = () => {
      const D = b + s, U = Math.max(1, b - s), d = 48;
      const tDown = d / D, tUp = d / U, tTot = tDown + tUp, tStill = (2 * d) / b;
      const xDown = 70 + prog * 340, xUp = 410 - prog * 340;
      const arrows = [100,180,260,340,420].map((ax) => `<text x="${ax}" y="93" text-anchor="middle" font-size="12" fill="${C.pri}" opacity="0.45">→</text>`).join("");
      const svg = svgWrap(520, 175, `
        <text x="260" y="20" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">Downstream=${D} · Upstream=${U} · 48km Round-Trip: ${tTot.toFixed(2)}h vs Still Water ${tStill.toFixed(2)}h (ALWAYS slower!)</text>
        <rect x="40" y="42" width="440" height="96" rx="10" fill="${C.priTint}" stroke="${C.brd}"/>
        ${arrows}
        <rect x="${xDown.toFixed(1)}" y="52" width="44" height="20" rx="6" fill="${C.ok}"/>
        <text x="${(xDown+22).toFixed(1)}" y="66" text-anchor="middle" font-size="9.5" fill="#fff" font-weight="700">+${D}→</text>
        <rect x="${xUp.toFixed(1)}" y="106" width="44" height="20" rx="6" fill="${C.sec}"/>
        <text x="${(xUp+22).toFixed(1)}" y="120" text-anchor="middle" font-size="9.5" fill="#fff" font-weight="700">←${U}</text>
        <text x="260" y="158" text-anchor="middle" font-size="10.5" fill="${C.mut}">Boat = (D+U)/2 = ${b} km/h · Stream = (D−U)/2 = ${s} km/h · Delay = +${(tTot-tStill).toFixed(2)}h</text>
      `, "Boats and Streams Simulator");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Pause":"▶ Race Boats"}</button>
          <label>Boat b: <b>${b}</b> <input type="range" min="8" max="20" value="${b}" data-k="b"/></label>
          <label>Stream s: <b>${s}</b> <input type="range" min="1" max="6" value="${s}" data-k="s"/></label>
        </div>`;
      el.querySelector("[data-k='b']").addEventListener("input", (e) => { stop(); b = Number(e.target.value); draw(); });
      el.querySelector("[data-k='s']").addEventListener("input", (e) => { stop(); s = Number(e.target.value); draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        timer = setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          prog = (prog + 0.03) % 1.02;
          draw();
        }, 70);
      });
    };
    draw();
  };

  // 41. GA: COMPOUND VS SIMPLE INTEREST GAP CHART
  V.ga_cisi = (el) => {
    let r = 10, n = 4;
    const draw = () => {
      const P = 10000;
      const si = P * (1 + (r / 100) * n);
      const ci = P * Math.pow(1 + r / 100, n);
      const maxY = ci * 1.08;
      let bars = "";
      for (let yr = 1; yr <= n; yr++) {
        const sV = P * (1 + (r / 100) * yr);
        const cV = P * Math.pow(1 + r / 100, yr);
        const gx = 56 + (yr - 1) * (410 / n);
        const bw = Math.min(34, 150 / n);
        const hs = (sV / maxY) * 110, hc = (cV / maxY) * 110;
        bars += `<rect x="${gx}" y="${142 - hs}" width="${bw}" height="${hs}" rx="3" fill="${C.pri}" opacity="0.78"/>
                 <rect x="${gx + bw + 4}" y="${142 - hc}" width="${bw}" height="${hc}" rx="3" fill="${C.sec}"/>
                 <text x="${gx + bw}" y="156" text-anchor="middle" font-size="10" fill="${C.mut}">Yr ${yr}</text>`;
      }
      const svg = svgWrap(520, 178, `
        <line x1="40" y1="142" x2="490" y2="142" stroke="${C.brd}"/>
        ${bars}
        <text x="260" y="18" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">₹10k @ ${r}% for ${n}y · SI=₹${Math.round(si).toLocaleString()} · CI=₹${Math.round(ci).toLocaleString()} · Gap=₹${Math.round(ci-si).toLocaleString()}</text>
      `, "CI vs SI Growth");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls">
          <label>Rate r: <b>${r}%</b> <input type="range" min="4" max="20" step="2" value="${r}" data-k="r"/></label>
          <label>Years n: <b>${n}</b> <input type="range" min="2" max="8" value="${n}" data-k="n"/></label>
        </div>`;
      el.querySelector("[data-k='r']").addEventListener("input", (e) => { r = Number(e.target.value); draw(); });
      el.querySelector("[data-k='n']").addEventListener("input", (e) => { n = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 42. ML: INTERACTIVE CONFUSION MATRIX & ROC THRESHOLD SLIDER
  V.ml_roc = (el) => {
    let tau = 0.0;
    const draw = () => {
      // Negative ~ N(-1, 1), Positive ~ N(+1, 1)
      const tpr = 1 - normCdf(tau - 1);
      const fpr = 1 - normCdf(tau + 1);
      const tnr = 1 - fpr, fnr = 1 - tpr;
      const prec = (tpr + fpr) > 0 ? tpr / (tpr + fpr) : 0;
      const f1 = (prec + tpr) > 0 ? (2 * prec * tpr) / (prec + tpr) : 0;
      const sx = (x) => 30 + ((x + 4) / 8) * 280;
      const sy = (y) => 145 - y * 240;
      let dN = "", dP = "";
      for (let i = 0; i <= 80; i++) {
        const x = -4 + 8 * (i / 80);
        dN += `${i?"L":"M"}${sx(x).toFixed(1)},${sy(normPdf(x,-1,1)).toFixed(1)}`;
        dP += `${i?"L":"M"}${sx(x).toFixed(1)},${sy(normPdf(x,1,1)).toFixed(1)}`;
      }
      // Mini ROC curve on right
      let roc = "";
      for (let i = 0; i <= 40; i++) {
        const tt = -3.5 + 7 * (i / 40);
        const rf = 1 - normCdf(tt + 1), rt = 1 - normCdf(tt - 1);
        roc += `${i?"L":"M"}${(355 + rf * 130).toFixed(1)},${(145 - rt * 115).toFixed(1)}`;
      }
      const svg = svgWrap(520, 178, `
        <line x1="30" y1="145" x2="310" y2="145" stroke="${C.brd}"/>
        <path d="${dN}" fill="none" stroke="${C.sec}" stroke-width="2.2"/>
        <path d="${dP}" fill="none" stroke="${C.ok}" stroke-width="2.2"/>
        <line x1="${sx(tau)}" y1="26" x2="${sx(tau)}" y2="145" stroke="${C.pri}" stroke-width="2.5" stroke-dasharray="4,3"/>
        <text x="170" y="18" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">τ=${tau.toFixed(1)} · Recall=${(tpr*100).toFixed(0)}% · FPR=${(fpr*100).toFixed(0)}% · F1=${f1.toFixed(2)}</text>
        <rect x="355" y="30" width="130" height="115" fill="${C.low}" stroke="${C.brd}"/>
        <line x1="355" y1="145" x2="485" y2="30" stroke="${C.brd}" stroke-dasharray="3,3"/>
        <path d="${roc}" fill="none" stroke="${C.pri}" stroke-width="2.2"/>
        <circle cx="${(355 + fpr * 130).toFixed(1)}" cy="${(145 - tpr * 115).toFixed(1)}" r="5" fill="${C.sec}"/>
        <text x="420" y="162" text-anchor="middle" font-size="10" fill="${C.mut}">ROC (dot = current τ)</text>
        <text x="170" y="166" text-anchor="middle" font-size="10" fill="${C.mut}">Prec=${(prec*100).toFixed(0)}% · Spec=${(tnr*100).toFixed(0)}% · FNR=${(fnr*100).toFixed(0)}%</text>
      `, "ROC Threshold Slider");
      el.innerHTML = `<div class="viz-canvas">${svg}</div><div class="viz-controls"><label>Threshold τ: <b>${tau.toFixed(1)}</b> <input type="range" min="-25" max="25" value="${Math.round(tau*10)}" data-k="t"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { tau = Number(e.target.value) / 10; draw(); });
    };
    draw();
  };

  // 43. ML: ANIMATED 2D k-MEANS LLOYD STEPPER
  V.ml_kmeans_anim = (el) => {
    const pts = [[1.0,1.2],[1.4,1.8],[1.8,1.1],[2.0,2.1],[5.2,4.8],[5.6,4.2],[6.0,5.0],[5.4,5.4],[1.5,5.1],[2.1,5.5],[1.2,4.6],[2.3,4.8]];
    const initC = [[1.0, 3.0], [5.8, 3.0], [3.5, 5.5]];
    const cols = [C.pri, C.sec, C.ok];
    let step = 0, timer = null;
    const stop = () => { if (timer) { clearInterval(timer); timer = null; } };
    const states = [];
    const build = () => {
      let c = initC.map((x) => [...x]);
      for (let it = 0; it < 5; it++) {
        const assign = pts.map(([x, y]) => {
          let bi = 0, bd = 1e9;
          c.forEach(([cx, cy], k) => { const d = (x-cx)**2 + (y-cy)**2; if (d < bd) { bd = d; bi = k; } });
          return bi;
        });
        const sse = pts.reduce((a, [x, y], i) => a + (x-c[assign[i]][0])**2 + (y-c[assign[i]][1])**2, 0);
        states.push({ c: c.map((x)=>[...x]), a: assign, sse, msg: `Iter ${it}: Assign → SSE = ${sse.toFixed(2)}` });
        const nc = c.map((_, k) => {
          const grp = pts.filter((__, i) => assign[i] === k);
          if (!grp.length) return c[k];
          return [grp.reduce((s,p)=>s+p[0],0)/grp.length, grp.reduce((s,p)=>s+p[1],0)/grp.length];
        });
        if (nc.every((p, k) => Math.hypot(p[0]-c[k][0], p[1]-c[k][1]) < 1e-3)) break;
        c = nc;
      }
    };
    build();
    const draw = () => {
      const st = states[step];
      const sx = (x) => 70 + (x / 7) * 380, sy = (y) => 160 - (y / 6.5) * 130;
      const lines = pts.map(([x, y], i) => `<line x1="${sx(x)}" y1="${sy(y)}" x2="${sx(st.c[st.a[i]][0])}" y2="${sy(st.c[st.a[i]][1])}" stroke="${cols[st.a[i]]}" stroke-width="1" opacity="0.45"/>`).join("");
      const dots = pts.map(([x, y], i) => `<circle cx="${sx(x)}" cy="${sy(y)}" r="5" fill="${cols[st.a[i]]}"/>`).join("");
      const cens = st.c.map(([cx, cy], k) => `<rect x="${sx(cx)-7}" y="${sy(cy)-7}" width="14" height="14" rx="3" fill="${cols[k]}" stroke="#fff" stroke-width="2"/>`).join("");
      const svg = svgWrap(520, 178, `
        <text x="260" y="18" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">k-Means Lloyd · ${st.msg}</text>
        ${lines}${dots}${cens}
      `, "k-Means Lloyd Animation");
      el.innerHTML = `<div class="viz-canvas">${svg}</div>
        <div class="viz-controls"><div class="viz-btn-row">
          <button class="btn btn-sm" data-s="prev" ${step===0?"disabled":""}>← Prev</button>
          <button class="btn btn-sm btn-primary" data-s="next" ${step===states.length-1?"disabled":""}>Step →</button>
          <button class="btn btn-sm btn-secondary" data-s="play">${timer?"❚❚ Pause":"▶ Play"}</button>
          <button class="btn btn-sm btn-ghost" data-s="rst">Reset</button>
        </div></div>`;
      el.querySelector("[data-s='prev']").addEventListener("click", () => { stop(); step = Math.max(0, step-1); draw(); });
      el.querySelector("[data-s='next']").addEventListener("click", () => { stop(); step = Math.min(states.length-1, step+1); draw(); });
      el.querySelector("[data-s='rst']").addEventListener("click", () => { stop(); step = 0; draw(); });
      el.querySelector("[data-s='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        if (step >= states.length - 1) step = 0;
        timer = setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          step++;
          if (step >= states.length - 1) { step = states.length - 1; stop(); }
          draw();
        }, 700);
      });
    };
    draw();
  };

  // 44. CO: INTERACTIVE LAGRANGE MULTIPLIER TANGENT CONTOUR
  V.co_lagrange = (el) => {
    let c = 4.0;
    const draw = () => {
      // Minimize f(x,y) = x^2 + y^2 s.t. x + y = c  => optimal x*=y*=c/2, f*=c^2/2
      const cx = 260, cy = 110, sc = 22;
      const xo = c / 2, yo = c / 2;
      const rOpt = Math.hypot(xo, yo) * sc;
      const rings = [0.6, 1.0, 1.4, 1.8].map((k) => `<circle cx="${cx}" cy="${cy}" r="${(rOpt*k).toFixed(1)}" fill="none" stroke="${C.pri}" stroke-width="${k===1?2.3:1.2}" opacity="${k===1?0.95:0.35}"/>`).join("");
      const x1 = cx + (-2) * sc, y1 = cy - (c - (-2)) * sc;
      const x2 = cx + (c + 2) * sc, y2 = cy - (-2) * sc;
      const ox = cx + xo * sc, oy = cy - yo * sc;
      const svg = svgWrap(520, 185, `
        <line x1="90" y1="${cy}" x2="430" y2="${cy}" stroke="${C.brd}"/>
        <line x1="${cx}" y1="20" x2="${cx}" y2="170" stroke="${C.brd}"/>
        ${rings}
        <line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${C.sec}" stroke-width="2.5"/>
        <circle cx="${ox}" cy="${oy}" r="5.5" fill="${C.ok}" stroke="#fff" stroke-width="1.5"/>
        <line x1="${ox}" y1="${oy}" x2="${ox+24}" y2="${oy-24}" stroke="${C.ok}" stroke-width="2.4"/>
        <text x="20" y="20" font-size="11.5" font-weight="700" fill="${C.pri}">min x²+y² s.t. x+y=${c.toFixed(1)} → (${xo.toFixed(1)}, ${yo.toFixed(1)}), f*=${(c*c/2).toFixed(1)}</text>
        <text x="20" y="38" font-size="10.5" fill="${C.ok}">At tangency: ∇f = λ∇g (parallel arrows, λ=${c.toFixed(1)})!</text>
      `, "Lagrange Multipliers");
      el.innerHTML = `<div class="viz-canvas">${svg}</div><div class="viz-controls"><label>Constraint c (x+y=c): <b>${c.toFixed(1)}</b> <input type="range" min="15" max="55" step="5" value="${Math.round(c*10)}" data-k="c"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { c = Number(e.target.value) / 10; draw(); });
    };
    draw();
  };

  const CATALOG = [
    ["bayes_tree", "PS", "Bayes Area & Base-Rate Diagram", "Drop Prior P(D) to 2% with 95% sensitivity — watch false positives dominate!", "ps-bayes"],
    ["counting_perm", "PS", "Counting & Stars-and-Bars", "Raise Sum n and Vars k to compare xᵢ≥0 vs strict xᵢ≥1 divider slots.", "ps-counting"],
    ["dist_plot", "PS", "PDF / PMF Live Distribution Plot", "Slide μ and σ to watch bell width & peak height shift while area stays 1.", "ps-normal"],
    ["cov_corr", "PS", "Covariance & Correlation Scatter", "Click 'Dependent Y=X²' to see r≈0 despite 100% deterministic curvature!", "ps-cov-corr"],
    ["clt_sim", "PS", "Central Limit Theorem Simulator", "Switch to 'Skewed Exp' and bump n from 1 → 30 to see the bell emerge.", "ps-clt"],
    ["hyp_test", "PS", "Hypothesis Test α / β / Power", "Drag observed z past ±1.96 (α=0.05) and watch p-value flip Reject H₀.", "ps-tests"],
    ["la_transform", "LA", "2D Linear Transform & Eigenvectors", "Try 'proj' (det=0 crushed!) vs 'ref' (det=−1 flipped handedness!).", "la-eigen"],
    ["la_proj", "LA", "Orthogonal Projection & Error", "Sweep θ from 10°→82° and verify cos²θ + sin²θ = 1.00 always holds.", "la-projection"],
    ["la_svd", "LA", "SVD Stretch-Rotate Geometry", "Increase σ₁/σ₂ ratio to watch condition number κ₂ explode!", "la-svd"],
    ["la_quad", "LA", "Quadratic Forms (PD/PSD/Saddle)", "Compare Bowl (PD) vs Trough (PSD) vs Pringle Saddle (Indefinite).", "la-quad-forms"],
    ["la_subspaces", "LA", "Four Fundamental Subspaces", "Slide m, n, and rank r to watch Nullity & Left-Nullity rebalance live!", "la-rank-nullity"],
    ["co_taylor", "CO", "Taylor Series Overlay", "Toggle sin(x)/exp(x) and raise Degree 1→7 to watch approximation hug the curve.", "co-taylor"],
    ["co_gd", "CO", "Animated Gradient Descent (η < 2/L)", "Push η above 1.00 (=2/L) to watch oscillation blow up into divergence!", "co-opt-1d"],
    ["co_continuity", "CO", "Continuity vs Differentiability", "Compare |x| sharp corner (continuous, not diff.) vs Jump vs Hole.", "co-cont-diff"],
    ["co_lagrange", "CO", "Lagrange Multiplier Tangency (NEW)", "Slide c to verify optimal (c/2, c/2) always sits where contour kisses line!", "co-opt-1d"],
    ["ds_linear", "PDSA", "Stack / Queue / Linked List", "Push & Pop values to cement LIFO vs FIFO order under exam tracing.", "pdsa-stacks"],
    ["ds_tree_heap", "PDSA", "Interactive Min/Max Binary Heap", "Insert, Extract-Root, and flip Min↔Max — trace array H[1..n] indices!", "pdsa-trees"],
    ["algo_sort", "PDSA", "Animated Sorting Stepper", "Hit ▶ Play to trace Insertion Sort placing each key into sorted prefix.", "pdsa-insertion"],
    ["algo_graph", "PDSA", "BFS / DFS / Dijkstra Graph", "Compare visit order across BFS ripples, DFS depth & Dijkstra min-dist.", "pdsa-shortest-path"],
    ["db_er_star", "DBMS", "ER Mapping & Star/Snowflake", "Switch 1:1 / 1:N / M:N / Weak / Star / Snowflake to memorize table counts!", "dbms-er"],
    ["db_bplus", "DBMS", "B+ Tree Order & Height Calc", "Slide Block B & Key K — watch B+ fan-out crush B-Tree for 1M rows!", "dbms-indexing"],
    ["db_olap", "DBMS", "OLAP 3D Data Cube", "Toggle Roll-Up, Slice & Dice to lock in multi-dimensional wording.", "dbms-olap"],
    ["db_norm", "DBMS", "Feature Scaling Outlier Effect", "Drag Outlier 30→250 to see Min-Max crush normal points vs Robust IQR!", "dbms-normalization"],
    ["ml_lasso_ridge", "ML", "L1 Lasso vs L2 Ridge Geometry", "Compare sharp diamond corner (w₁=0 sparse!) vs smooth L2 circle.", "ml-ridge-lasso"],
    ["ml_sigmoid", "ML", "Sigmoid & Derivative Curve", "Slide |z| past 3 — watch σ'(z) vanish toward 0 (max only 0.25 at z=0!).", "ml-logreg"],
    ["ml_svm", "ML", "SVM Margin & Support Vectors", "Drag margin width and notice only outlined boundary points matter.", "ml-svm"],
    ["ml_impurity", "ML", "Entropy / Gini / Class Error", "Sweep p from 0→1: Entropy peaks 1.0, Gini 0.5, Error 0.5 at p=0.5.", "ml-trees"],
    ["ml_bias_var", "ML", "Bias–Variance U-Curve Lab", "Slide complexity d=1..10 & toggle Bagging (↓Var) vs Boosting (↓Bias)!", "ml-bv"],
    ["ml_pca_kmeans", "ML", "Interactive PCA Projection Axis", "Rotate axis θ until Projected Variance peaks — Recon SSE hits minimum!", "ml-pca"],
    ["ml_mlp", "ML", "Interactive MLP Params & Act", "Adjust In/Hid/Out + Bias toggle & check Sigmoid vs ReLU max gradient!", "ml-mlp"],
    ["ml_roc", "ML", "ROC & Confusion Threshold (NEW)", "Slide τ left/right and watch Recall rise while FPR climbs on the ROC dot!", "ml-reg-clf"],
    ["ml_kmeans_anim", "ML", "Animated k-Means Lloyd (NEW)", "Hit ▶ Play to watch centroids settle & SSE strictly decrease each iteration!", "ml-kmeans"],
    ["ai_ab_tree", "AI", "3-Ply Alpha-Beta Pruning Tree", "Toggle pruning on/off — root value stays 9 while [11, 8] gets pruned!", "ai-adversarial"],
    ["ai_dsep", "AI", "Bayes-Ball d-Separation Lab", "Switch to Collider A→C←B and click 'Observe C' — BLOCKED flips ACTIVE!", "ai-bn-dsep"],
    ["ga_spatial", "GA", "Painted Cube & Clock Angle", "Slide side n=3..8 and verify 8 + 12(n−2) + 6(n−2)² + (n−2)³ = n³!", "ga-spatial"],
    ["ga_venn", "GA", "Interactive 2-Set Venn Diagram", "Drag |A∩B| and watch Only A, Only B & Neither stay balanced inside U.", "ga-stat-prob"],
    ["ga_speed", "GA", "Animated Train Relative Speed", "Toggle Opposite vs Same and hit ▶ Animate — lengths ALWAYS add!", "ga-arith"],
    ["ga_pie", "GA", "Pie Chart % ↔ ° Converter", "Drag % slider to internalize instant anchors (25%=90°, 15%=54°, 1%=3.6°).", "ga-di"],
    ["ga_calendar", "GA", "Calendar Leap & Odd-Day Lab", "Compare 1900 (NOT leap!) vs 2000 (LEAP!) vs 2100 instantly.", "ga-num-rel"],
    ["ga_work_pipes", "GA", "Animated LCM Tank & Leak (NEW)", "Set Leak faster than fill vs slower and hit ▶ Fill Tank to see net rate!", "ga-arith"],
    ["ga_alligation", "GA", "Alligation Balance Beam (NEW)", "Drag Target m closer to c₁ — watch fulcrum prove more c₁ is needed!", "ga-arith"],
    ["ga_cube_net", "GA", "Interactive Cube Net Finder (NEW)", "Switch Cross/T/Z-Stair nets and click ANY square to see its opposite!", "ga-spatial"],
    ["ga_boats", "GA", "Animated Boats & Streams (NEW)", "Raise stream s — verify round-trip time is ALWAYS slower than still water!", "ga-arith"],
    ["ga_cisi", "GA", "CI vs SI Compounding Gap (NEW)", "Drag Years n=2→8 & Rate r to watch exponential CI pull away from SI!", "ga-arith"],
  ];

  // Zero-Jank Smart DOM Target: keeps <input type="range"> alive during drag & animations!
  const NOOP_EL = { addEventListener() {}, removeEventListener() {}, setAttribute() {}, value: "", checked: false, disabled: false };
  function makeSmartTarget(root) {
    let canvasBox = null, ctrlBox = null, lastSig = "", freshCtrls = true;
    const canParse = typeof DOMParser === "function" && typeof root.querySelector === "function";
    const ctrlSig = (node) => node ? Array.from(node.querySelectorAll("input,button,select")).map((e) =>
      `${e.tagName}:${e.getAttribute("data-k")||""}:${e.getAttribute("data-m")||""}:${e.getAttribute("data-a")||""}:${e.getAttribute("data-p")||""}:${e.getAttribute("data-n")||""}:${e.getAttribute("data-s")||""}:${e.getAttribute("data-d")||""}:${e.getAttribute("data-f")||""}:${e.getAttribute("data-e")||""}:${e.getAttribute("data-b")||""}:${e.getAttribute("data-act")||""}:${e.getAttribute("data-y")||""}:${e.getAttribute("data-o")||""}:${e.getAttribute("data-r")||""}:${e.getAttribute("data-t")||""}:${e.getAttribute("data-w")||""}`
    ).join("|") : "";

    const patchInPlace = (nextHtml) => {
      if (!canParse) { root.innerHTML = nextHtml; freshCtrls = true; return; }
      const doc = new DOMParser().parseFromString(`<div>${nextHtml}</div>`, "text/html");
      const wrap = doc.body.firstChild;
      const nc = wrap.querySelector(".viz-canvas");
      const nt = wrap.querySelector(".viz-controls");
      if (!nc) { root.innerHTML = nextHtml; canvasBox = null; ctrlBox = null; lastSig = ""; freshCtrls = true; return; }

      const nextSig = ctrlSig(nt);
      if (!canvasBox || !canvasBox.isConnected || nextSig !== lastSig || (!nt && ctrlBox) || (nt && !ctrlBox)) {
        root.innerHTML = nextHtml;
        canvasBox = root.querySelector(".viz-canvas");
        ctrlBox = root.querySelector(".viz-controls");
        lastSig = nextSig;
        freshCtrls = true;
        return;
      }
      // Patch ONLY canvas innerHTML (leaves <input> drag handle untouched!)
      canvasBox.innerHTML = nc.innerHTML;
      freshCtrls = false;
      if (ctrlBox && nt) {
        const oldB = ctrlBox.querySelectorAll("b"), newB = nt.querySelectorAll("b");
        oldB.forEach((b, i) => { if (newB[i]) b.textContent = newB[i].textContent; });
        const oldBtns = ctrlBox.querySelectorAll("button"), newBtns = nt.querySelectorAll("button");
        oldBtns.forEach((b, i) => {
          if (newBtns[i]) {
            b.className = newBtns[i].className;
            b.textContent = newBtns[i].textContent;
            b.disabled = newBtns[i].disabled;
          }
        });
        const oldInps = ctrlBox.querySelectorAll("input"), newInps = nt.querySelectorAll("input");
        oldInps.forEach((inp, i) => {
          if (newInps[i]) {
            const ni = newInps[i];
            if (inp.min !== ni.min) inp.min = ni.min;
            if (inp.max !== ni.max) inp.max = ni.max;
            if (document.activeElement !== inp && inp.value !== ni.value) inp.value = ni.value;
          }
        });
        // Preserve dynamic label text around sliders without touching <input>
        const oldLbls = ctrlBox.querySelectorAll("label"), newLbls = nt.querySelectorAll("label");
        oldLbls.forEach((lb, i) => {
          if (newLbls[i]) {
            const ob = lb.querySelector("b"), nb = newLbls[i].querySelector("b");
            if (ob && nb) ob.textContent = nb.textContent;
          }
        });
      }
    };

    const proxy = {
      get isConnected() { return root.isConnected; },
      get innerHTML() { return root.innerHTML; },
      set innerHTML(h) { patchInPlace(h); },
      appendChild(c) { return root.appendChild(c); },
      querySelector(sel) {
        if (sel.includes("data-face") && canvasBox) return canvasBox.querySelector(sel);
        if (!freshCtrls) return NOOP_EL;
        return root.querySelector(sel);
      },
      querySelectorAll(sel) {
        if (sel.includes("data-face") && canvasBox) return canvasBox.querySelectorAll(sel);
        if (!freshCtrls) return [];
        return root.querySelectorAll(sel);
      },
    };
    return proxy;
  }

  function mount(container, spec) {
    if (!container || !spec) return;
    const fn = V[spec.kind];
    if (!fn) { container.innerHTML = ""; return; }
    const target = makeSmartTarget(container);
    fn(target, spec.params || {});
    if (spec.caption) {
      const cap = document.createElement("div");
      cap.className = "viz-caption";
      cap.textContent = spec.caption;
      container.appendChild(cap);
    }
  }

  return { mount, kinds: Object.keys(V), catalog: CATALOG, _V: V, _makeSmartTarget: makeSmartTarget, _C: C };
})();
