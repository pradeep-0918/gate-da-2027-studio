/* ==========================================================================
   GATE DA 2027 Studio v11 — Interactive GATE Mini-Solvers Engine
   1. FD / Closure / Candidate Keys / Normal Form (1NF–BCNF) Solver
   2. B+ Tree & Disk Block I/O Calculator
   3. 2×2 & 3×3 Matrix Inspector (Det, Rank, Eigen, SVD/κ₂, LU, Definiteness)
   4. Bayes Confusion Tree, Odds & Sequential Test Solver (+ Live SVG Tree)
   5. ML Confusion Matrix + 1D Ridge / Lasso Solver
   6. PS Normal z-Score, CI & Poisson Calculator
   100% Client-Side · Zero eval() · Theme-Aware
   ========================================================================== */
(function () {
  "use strict";

  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  const fmt = (n, d = 4) => (Number.isFinite(n) ? Number(n.toFixed(d)).toString() : "—");

  // ------------------------------------------------------------------------
  // 1. FD / CLOSURE / CANDIDATE KEYS / NORMAL FORM SOLVER
  // ------------------------------------------------------------------------
  function parseAttrs(str) {
    return Array.from(new Set(
      String(str || "").toUpperCase().replace(/[^A-Z0-9,\s]/g, "").split(/[\s,]+/).filter(Boolean)
    ));
  }
  function parseFds(str, attrs) {
    const raw = String(str || "").toUpperCase().replace(/→/g, "->").split(/[,;\n]+/).map((s) => s.trim()).filter(Boolean);
    const out = [];
    for (const item of raw) {
      const m = item.split("->");
      if (m.length !== 2) continue;
      const lhs = m[0].replace(/[^A-Z0-9]/g, "").split("").filter((c) => !attrs.length || attrs.includes(c));
      const rhs = m[1].replace(/[^A-Z0-9]/g, "").split("").filter((c) => !attrs.length || attrs.includes(c));
      if (lhs.length && rhs.length) out.push([Array.from(new Set(lhs)), Array.from(new Set(rhs))]);
    }
    return out;
  }
  function closureOf(seedArr, fds) {
    const cl = new Set(seedArr);
    const steps = [`Start: {${Array.from(cl).sort().join(", ")}}`];
    let changed = true, guard = 0;
    while (changed && guard++ < 40) {
      changed = false;
      for (const [lhs, rhs] of fds) {
        if (lhs.every((a) => cl.has(a))) {
          const added = rhs.filter((a) => !cl.has(a));
          if (added.length) {
            added.forEach((a) => cl.add(a));
            steps.push(`Apply ${lhs.join("")} → ${rhs.join("")} : add {${added.join(", ")}} → {${Array.from(cl).sort().join(", ")}}`);
            changed = true;
          }
        }
      }
    }
    return { set: cl, str: Array.from(cl).sort().join(""), steps };
  }
  function solveFD(inp) {
    const attrs = parseAttrs(inp.attrs);
    if (!attrs.length) return { err: "Enter at least 1 attribute (e.g. A,B,C,D)." };
    if (attrs.length > 10) return { err: "Keep attributes ≤ 10 for instant exact candidate-key search." };
    const fds = parseFds(inp.fds, attrs);
    const seed = parseAttrs(String(inp.closureOf || attrs[0]).split("").join(","));
    const clRes = closureOf(seed.filter((x) => attrs.includes(x)), fds);

    const onRhs = new Set();
    fds.forEach(([, r]) => r.forEach((a) => onRhs.add(a)));
    const essential = attrs.filter((a) => !onRhs.has(a));
    const optional = attrs.filter((a) => onRhs.has(a));

    const cks = [];
    const isSuperset = (sub) => cks.some((ck) => ck.every((x) => sub.includes(x)));
    const check = (arr) => {
      if (isSuperset(arr)) return;
      if (closureOf(arr, fds).set.size === attrs.length) cks.push(arr.slice().sort());
    };
    check(essential);
    if (!cks.length || optional.length <= 8) {
      const m = optional.length;
      for (let sz = 1; sz <= m; sz++) {
        const rec = (start, chosen) => {
          if (chosen.length === sz) {
            check(essential.concat(chosen));
            return;
          }
          for (let i = start; i <= m - (sz - chosen.length); i++) {
            const next = chosen.concat(optional[i]);
            if (!isSuperset(essential.concat(next))) rec(i + 1, next);
          }
        };
        rec(0, []);
      }
    }
    const isSuperkey = (arr) => cks.some((ck) => ck.every((x) => arr.includes(x)));
    const prime = new Set();
    cks.forEach((ck) => ck.forEach((a) => prime.add(a)));
    const nonPrime = attrs.filter((a) => !prime.has(a));

    const partialViol = [], nf3Viol = [], bcnfViol = [];
    for (const [lhs, rhs] of fds) {
      for (const a of rhs) {
        if (lhs.includes(a)) continue; // trivial
        const fdTxt = `${lhs.join("")} → ${a}`;
        const sk = isSuperkey(lhs);
        if (!sk) bcnfViol.push(fdTxt);
        if (!sk && !prime.has(a)) nf3Viol.push(fdTxt);
        if (!prime.has(a) && cks.some((ck) => lhs.length < ck.length && lhs.every((x) => ck.includes(x)))) {
          partialViol.push(fdTxt);
        }
      }
    }
    let highest = "BCNF";
    if (partialViol.length) highest = "1NF (fails 2NF)";
    else if (nf3Viol.length) highest = "2NF (fails 3NF)";
    else if (bcnfViol.length) highest = "3NF (fails BCNF)";
    return { attrs, fds, clRes, essential, cks, prime: Array.from(prime).sort(), nonPrime, partialViol, nf3Viol, bcnfViol, highest };
  }

  // ------------------------------------------------------------------------
  // 2. B+ TREE & DISK BLOCK CALCULATOR
  // ------------------------------------------------------------------------
  function solveBPlus(inp) {
    const B = Math.max(64, Number(inp.B) || 4096);
    const P = Math.max(1, Number(inp.P) || 6);
    const K = Math.max(1, Number(inp.K) || 9);
    const R = Math.max(1, Number(inp.R) || 8);
    const N = Math.max(1, Math.floor(Number(inp.N) || 100000));
    const Rec = Math.max(1, Number(inp.Rec) || 128);

    const pInt = Math.floor((B + K) / (P + K));
    const mLeaf = Math.floor((B - P) / (K + R));
    const bfr = Math.floor(B / Rec);
    const dataBlocks = bfr > 0 ? Math.ceil(N / bfr) : Infinity;

    const minIntFan = Math.ceil(pInt / 2);
    const minLeafFill = Math.ceil(mLeaf / 2);

    const calcHeight = (fan, leafCap) => {
      if (fan < 2 || leafCap < 1) return { leaves: Infinity, levels: Infinity };
      const leaves = Math.ceil(N / leafCap);
      let nodes = leaves, internalLevels = 0;
      while (nodes > 1 && internalLevels < 20) {
        nodes = Math.ceil(nodes / fan);
        internalLevels++;
      }
      return { leaves, internalLevels, totalLevels: internalLevels + 1 };
    };
    return {
      B, P, K, R, N, Rec, pInt, mLeaf, bfr, dataBlocks,
      minIntFan, minLeafFill,
      best: calcHeight(pInt, mLeaf),
      worst: calcHeight(Math.max(2, minIntFan), Math.max(1, minLeafFill)),
    };
  }

  // ------------------------------------------------------------------------
  // 3. 2×2 & 3×3 MATRIX INSPECTOR
  // ------------------------------------------------------------------------
  function det2(m) { return m[0][0] * m[1][1] - m[0][1] * m[1][0]; }
  function det3(m) {
    return m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
         - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
         + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]);
  }
  function rankOf(mat) {
    const a = mat.map((r) => r.slice());
    const n = a.length;
    let r = 0;
    for (let c = 0; c < n && r < n; c++) {
      let piv = r;
      for (let i = r + 1; i < n; i++) if (Math.abs(a[i][c]) > Math.abs(a[piv][c])) piv = i;
      if (Math.abs(a[piv][c]) < 1e-9) continue;
      [a[r], a[piv]] = [a[piv], a[r]];
      const pv = a[r][c];
      for (let i = r + 1; i < n; i++) {
        const f = a[i][c] / pv;
        for (let j = c; j < n; j++) a[i][j] -= f * a[r][j];
      }
      r++;
    }
    return r;
  }
  function doolittle(mat) {
    const n = mat.length;
    const L = Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => (i === j ? 1 : 0)));
    const U = Array.from({ length: n }, () => Array(n).fill(0));
    for (let i = 0; i < n; i++) {
      for (let j = i; j < n; j++) {
        let s = 0; for (let k = 0; k < i; k++) s += L[i][k] * U[k][j];
        U[i][j] = mat[i][j] - s;
      }
      if (Math.abs(U[i][i]) < 1e-9) return { ok: false, reason: `Zero pivot at U[${i+1},${i+1}] — needs row permutation (PA=LU).` };
      for (let j = i + 1; j < n; j++) {
        let s = 0; for (let k = 0; k < i; k++) s += L[j][k] * U[k][i];
        L[j][i] = (mat[j][i] - s) / U[i][i];
      }
    }
    return { ok: true, L, U };
  }
  function jacobiSym(mat) {
    const n = mat.length;
    const a = mat.map((r) => r.slice());
    for (let sweep = 0; sweep < 36; sweep++) {
      let max = 0, p = 0, q = 1;
      for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
        if (Math.abs(a[i][j]) > max) { max = Math.abs(a[i][j]); p = i; q = j; }
      }
      if (max < 1e-11) break;
      const diff = a[q][q] - a[p][p];
      const theta = Math.abs(diff) < 1e-12 ? Math.PI / 4 : 0.5 * Math.atan2(2 * a[p][q], diff);
      const c = Math.cos(theta), s = Math.sin(theta);
      const app = a[p][p], aqq = a[q][q], apq = a[p][q];
      a[p][p] = c * c * app - 2 * s * c * apq + s * s * aqq;
      a[q][q] = s * s * app + 2 * s * c * apq + c * c * aqq;
      a[p][q] = a[q][p] = 0;
      for (let k = 0; k < n; k++) {
        if (k === p || k === q) continue;
        const akp = a[k][p], akq = a[k][q];
        a[k][p] = a[p][k] = c * akp - s * akq;
        a[k][q] = a[q][k] = s * akp + c * akq;
      }
    }
    return Array.from({ length: n }, (_, i) => a[i][i]).sort((x, y) => y - x);
  }
  function solveMatrix(size, rawVals) {
    const n = size === 3 ? 3 : 2;
    const nums = String(rawVals || "").split(/[\s,;]+/).filter(Boolean).map(Number);
    if (nums.length !== n * n || nums.some((x) => !Number.isFinite(x))) {
      return { err: `Enter exactly ${n * n} valid numbers separated by commas or spaces.` };
    }
    const M = Array.from({ length: n }, (_, i) => nums.slice(i * n, (i + 1) * n));
    const trace = M.reduce((s, r, i) => s + r[i], 0);
    const det = n === 2 ? det2(M) : det3(M);
    const rank = rankOf(M);
    const nullity = n - rank;
    const frob = Math.sqrt(nums.reduce((s, x) => s + x * x, 0));
    let sym = true;
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (Math.abs(M[i][j] - M[j][i]) > 1e-9) sym = false;
    const lu = doolittle(M);

    let eigenStr = [], sigs = [], condStr = "—", defStr = "N/A (non-symmetric)";
    if (n === 2) {
      const disc = trace * trace - 4 * det;
      if (disc >= 0) {
        const s = Math.sqrt(disc);
        const l1 = (trace + s) / 2, l2 = (trace - s) / 2;
        eigenStr = [fmt(l1, 4), fmt(l2, 4)];
        if (sym) {
          if (l1 > 1e-9 && l2 > 1e-9) defStr = "Positive Definite (PD)";
          else if (l1 >= -1e-9 && l2 >= -1e-9) defStr = "Positive Semi-Definite (PSD)";
          else if (l1 < -1e-9 && l2 < -1e-9) defStr = "Negative Definite (ND)";
          else if (l1 <= 1e-9 && l2 <= 1e-9) defStr = "Negative Semi-Definite (NSD)";
          else defStr = "Indefinite (saddle)";
        }
      } else {
        const re = fmt(trace / 2, 3), im = fmt(Math.sqrt(-disc) / 2, 3);
        eigenStr = [`${re} + ${im}i`, `${re} − ${im}i`];
      }
      // Exact SVD for 2x2 via A^T A
      const ata = [
        [M[0][0]*M[0][0] + M[1][0]*M[1][0], M[0][0]*M[0][1] + M[1][0]*M[1][1]],
        [M[0][0]*M[0][1] + M[1][0]*M[1][1], M[0][1]*M[0][1] + M[1][1]*M[1][1]],
      ];
      const t = ata[0][0] + ata[1][1], d = det2(ata);
      const sd = Math.sqrt(Math.max(0, t * t - 4 * d));
      const s1 = Math.sqrt(Math.max(0, (t + sd) / 2));
      const s2 = Math.sqrt(Math.max(0, (t - sd) / 2));
      sigs = [s1, s2];
      condStr = s2 < 1e-9 ? "∞ (singular)" : fmt(s1 / s2, 3);
    } else if (sym) {
      const evs = jacobiSym(M);
      eigenStr = evs.map((x) => fmt(x, 4));
      sigs = evs.map((x) => Math.abs(x)).sort((x, y) => y - x);
      condStr = sigs[2] < 1e-9 ? "∞ (singular)" : fmt(sigs[0] / sigs[2], 3);
      if (evs.every((x) => x > 1e-9)) defStr = "Positive Definite (PD)";
      else if (evs.every((x) => x >= -1e-9)) defStr = "Positive Semi-Definite (PSD)";
      else if (evs.every((x) => x < -1e-9)) defStr = "Negative Definite (ND)";
      else if (evs.every((x) => x <= 1e-9)) defStr = "Negative Semi-Definite (NSD)";
      else defStr = "Indefinite (saddle)";
    } else {
      eigenStr = ["Compute AᵀA via sym preset or 2×2 for exact roots"];
    }
    return { n, M, trace, det, rank, nullity, frob, sym, lu, eigenStr, sigs, condStr, defStr };
  }

  // ------------------------------------------------------------------------
  // 4. BAYES CONFUSION TREE & ODDS SOLVER
  // ------------------------------------------------------------------------
  function solveBayes(inp) {
    const prev = Math.min(0.999, Math.max(0.001, Number(inp.prev) || 0.05));
    const sens = Math.min(0.999, Math.max(0.001, Number(inp.sens) || 0.92));
    const spec = Math.min(0.999, Math.max(0.001, Number(inp.spec) || 0.90));
    const fpr = 1 - spec, fnr = 1 - sens;
    const tp = prev * sens, fn = prev * fnr, fp = (1 - prev) * fpr, tn = (1 - prev) * spec;
    const pPos = tp + fp, pNeg = fn + tn;
    const ppv = tp / pPos, npv = tn / pNeg;
    const lrPlus = sens / fpr;
    const priorOdds = prev / (1 - prev);
    const postOdds = priorOdds * lrPlus;
    const tp2 = prev * sens * sens, fp2 = (1 - prev) * fpr * fpr;
    const ppv2 = tp2 / (tp2 + fp2);
    const svg = `<svg viewBox="0 0 600 220" class="fc-svg" xmlns="http://www.w3.org/2000/svg">
      <line x1="80" y1="110" x2="225" y2="56" stroke="var(--primary)" stroke-width="2.2"/>
      <line x1="80" y1="110" x2="225" y2="164" stroke="var(--text-faint)" stroke-width="2.2"/>
      <line x1="295" y1="56" x2="445" y2="28" stroke="var(--success)" stroke-width="2"/>
      <line x1="295" y1="56" x2="445" y2="86" stroke="var(--error)" stroke-width="1.6"/>
      <line x1="295" y1="164" x2="445" y2="134" stroke="var(--secondary)" stroke-width="2"/>
      <line x1="295" y1="164" x2="445" y2="192" stroke="var(--text-faint)" stroke-width="1.6"/>
      <circle cx="62" cy="110" r="24" fill="var(--primary)" />
      <text x="62" y="114" text-anchor="middle" fill="#fff" font-size="11" font-weight="700">10,000</text>
      <rect x="225" y="38" width="72" height="36" rx="8" fill="var(--primary-tint)" stroke="var(--primary)"/>
      <text x="261" y="54" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--on-primary-tint)">D (${(prev*100).toFixed(1)}%)</text>
      <text x="261" y="68" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">${Math.round(prev*10000)}</text>
      <rect x="225" y="146" width="72" height="36" rx="8" fill="var(--surface-low)" stroke="var(--border)"/>
      <text x="261" y="162" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">Dᶜ (${((1-prev)*100).toFixed(1)}%)</text>
      <text x="261" y="176" text-anchor="middle" font-size="9.5" fill="var(--text-muted)">${Math.round((1-prev)*10000)}</text>
      <rect x="445" y="12" width="144" height="32" rx="7" fill="var(--success-container)" stroke="var(--success)"/>
      <text x="517" y="32" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--on-success-container)">TP: ${(tp*10000).toFixed(1)} (${(tp*100).toFixed(2)}%)</text>
      <rect x="445" y="70" width="144" height="32" rx="7" fill="var(--error-container)" stroke="var(--error)"/>
      <text x="517" y="90" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--on-error-container)">FN: ${(fn*10000).toFixed(1)} (${(fn*100).toFixed(2)}%)</text>
      <rect x="445" y="118" width="144" height="32" rx="7" fill="var(--secondary-tint)" stroke="var(--secondary)"/>
      <text x="517" y="138" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--on-secondary-tint)">FP: ${(fp*10000).toFixed(1)} (${(fp*100).toFixed(2)}%)</text>
      <rect x="445" y="176" width="144" height="32" rx="7" fill="var(--surface-low)" stroke="var(--border)"/>
      <text x="517" y="196" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">TN: ${(tn*10000).toFixed(1)} (${(tn*100).toFixed(2)}%)</text>
      <text x="366" y="29" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--success)" stroke="var(--surface-lowest)" stroke-width="3" paint-order="stroke">Sens ${(sens*100).toFixed(0)}%</text>
      <text x="366" y="92" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--error)" stroke="var(--surface-lowest)" stroke-width="3" paint-order="stroke">FNR ${(fnr*100).toFixed(0)}%</text>
      <text x="366" y="135" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--secondary)" stroke="var(--surface-lowest)" stroke-width="3" paint-order="stroke">FPR ${(fpr*100).toFixed(0)}%</text>
      <text x="366" y="198" text-anchor="middle" font-size="9.5" font-weight="700" fill="var(--text-faint)" stroke="var(--surface-lowest)" stroke-width="3" paint-order="stroke">Spec ${(spec*100).toFixed(0)}%</text>
    </svg>`;
    return { prev, sens, spec, fpr, fnr, tp, fp, fn, tn, pPos, pNeg, ppv, npv, lrPlus, priorOdds, postOdds, ppv2, svg };
  }

  // ------------------------------------------------------------------------
  // 5. ML CONFUSION MATRIX + 1D RIDGE / LASSO SOLVER
  // ------------------------------------------------------------------------
  function solveML(inp) {
    const tp = Math.max(0, Math.floor(Number(inp.tp) || 0));
    const fp = Math.max(0, Math.floor(Number(inp.fp) || 0));
    const fn = Math.max(0, Math.floor(Number(inp.fn) || 0));
    const tn = Math.max(0, Math.floor(Number(inp.tn) || 0));
    const w = Number.isFinite(Number(inp.w)) ? Number(inp.w) : 3.0;
    const lam = Math.max(0, Number(inp.lam) || 0.8);
    const total = Math.max(1, tp + fp + fn + tn);
    const acc = (tp + tn) / total;
    const prec = tp + fp > 0 ? tp / (tp + fp) : 0;
    const rec = tp + fn > 0 ? tp / (tp + fn) : 0;
    const spec = tn + fp > 0 ? tn / (tn + fp) : 0;
    const fpr = 1 - spec;
    const f1 = prec + rec > 0 ? (2 * prec * rec) / (prec + rec) : 0;
    const balAcc = 0.5 * (rec + spec);
    const mccDen = Math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn));
    const mcc = mccDen > 0 ? (tp * tn - fp * fn) / mccDen : 0;
    const wRidge = w / (1 + lam);
    const wLasso = Math.sign(w) * Math.max(0, Math.abs(w) - lam);
    return { tp, fp, fn, tn, total, acc, prec, rec, spec, fpr, f1, balAcc, mcc, w, lam, wRidge, wLasso };
  }

  // ------------------------------------------------------------------------
  // 6. PS NORMAL z-SCORE, CONFIDENCE INTERVAL & POISSON SOLVER
  // ------------------------------------------------------------------------
  function erf(x) {
    const s = x < 0 ? -1 : 1;
    x = Math.abs(x);
    const t = 1 / (1 + 0.3275911 * x);
    const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
    return s * y;
  }
  function normCdf(z) { return 0.5 * (1 + erf(z / Math.SQRT2)); }
  function solveStats(inp) {
    const mu = Number.isFinite(Number(inp.mu)) ? Number(inp.mu) : 50;
    const sd = Math.max(0.001, Number(inp.sd) || 10);
    const x = Number.isFinite(Number(inp.x)) ? Number(inp.x) : 65;
    const n = Math.max(1, Math.floor(Number(inp.n) || 25));
    const lam = Math.max(0.01, Number(inp.lam) || 2.5);
    const conf = Number(inp.conf) || 95;
    const zTable = { 90: 1.6449, 95: 1.96, 98: 2.3263, 99: 2.5758 };
    const zCrit = zTable[conf] || 1.96;
    const z = (x - mu) / sd;
    const cdf = normCdf(z);
    const tail = 1 - cdf;
    const sym = normCdf(Math.abs(z)) - normCdf(-Math.abs(z));
    const se = sd / Math.sqrt(n);
    const me = zCrit * se;
    const p0 = Math.exp(-lam), p1 = lam * p0, pGe1 = 1 - p0;
    return { mu, sd, x, n, lam, conf, zCrit, z, cdf, tail, sym, se, me, lo: x - me, hi: x + me, width: 2 * me, p0, p1, pGe1 };
  }

  const fmtMat = (M) => `<table class="mat-mini"><tbody>${M.map((r) => `<tr>${r.map((x) => `<td>${fmt(x, 3)}</td>`).join("")}</tr>`).join("")}</tbody></table>`;

  function mount(container, state, onChange) {
    const kind = state.kind || "fd";
    const s = state;

    let body = "";
    if (kind === "fd") {
      const fd = s.fd || { attrs: "A,B,C,D", fds: "A->B, B->C, C->D", closureOf: "A" };
      const res = solveFD(fd);
      body = `
        <div class="solver-presets">
          <span>Presets:</span>
          <button type="button" class="cat-pill" data-preset="fd1">Chain (BCNF check)</button>
          <button type="button" class="cat-pill" data-preset="fd2">3NF NOT BCNF</button>
          <button type="button" class="cat-pill" data-preset="fd3">Multiple CKs</button>
        </div>
        <div class="solver-form">
          <label>Attributes (comma-separated)<input class="input" id="svFdAttrs" value="${esc(fd.attrs)}" placeholder="A,B,C,D" /></label>
          <label>Closure Target X⁺<input class="input" id="svFdSeed" value="${esc(fd.closureOf)}" placeholder="A" /></label>
          <label style="grid-column:1 / -1;">Functional Dependencies (use -> or →, comma-separated)<input class="input" id="svFdFds" value="${esc(fd.fds)}" placeholder="A->B, B->C, C->D" /></label>
        </div>
        ${res.err ? `<div class="sim-err-friendly">${esc(res.err)}</div>` : `
          <div class="solver-kpi-row">
            <div class="solver-kpi"><span>Highest Normal Form</span><strong>${esc(res.highest)}</strong></div>
            <div class="solver-kpi"><span>Closure ${esc(fd.closureOf.toUpperCase())}⁺</span><strong>{${esc(res.clRes.str || "∅")}}</strong></div>
            <div class="solver-kpi"><span>Candidate Key(s) (${res.cks.length})</span><strong>${res.cks.length ? res.cks.map((c) => c.join("")).join(", ") : "None"}</strong></div>
            <div class="solver-kpi"><span>Prime / Non-Prime</span><strong>{${res.prime.join(",") || "—"}} / {${res.nonPrime.join(",") || "—"}}</strong></div>
          </div>
          <div class="solver-trace">
            <div><strong>Essential Attrs (never on RHS):</strong> ${res.essential.length ? res.essential.join(", ") : "None (all appear on RHS — check cycles!)"}</div>
            <div style="margin-top:6px;"><strong>Closure Derivation Trace:</strong><ol>${res.clRes.steps.map((st) => `<li>${esc(st)}</li>`).join("")}</ol></div>
            <div style="margin-top:6px;">
              <strong>Violations:</strong>
              2NF: <code class="inline-code">${res.partialViol.length ? esc(res.partialViol.join(", ")) : "None ✓"}</code> ·
              3NF: <code class="inline-code">${res.nf3Viol.length ? esc(res.nf3Viol.join(", ")) : "None ✓"}</code> ·
              BCNF: <code class="inline-code">${res.bcnfViol.length ? esc(res.bcnfViol.join(", ")) : "None ✓"}</code>
            </div>
          </div>`}`;
    } else if (kind === "bplus") {
      const bp = s.bplus || { B: 4096, P: 6, K: 9, R: 8, N: 100000, Rec: 128 };
      const r = solveBPlus(bp);
      body = `
        <div class="solver-presets">
          <span>Presets:</span>
          <button type="button" class="cat-pill" data-preset="bp1">GATE Classic 4KB</button>
          <button type="button" class="cat-pill" data-preset="bp2">Small 512B Block</button>
          <button type="button" class="cat-pill" data-preset="bp3">1M Rows Index</button>
        </div>
        <div class="solver-form">
          <label>Block Size B (bytes)<input type="number" class="input" id="svBpB" value="${bp.B}" /></label>
          <label>Block Ptr P (bytes)<input type="number" class="input" id="svBpP" value="${bp.P}" /></label>
          <label>Key Size K (bytes)<input type="number" class="input" id="svBpK" value="${bp.K}" /></label>
          <label>Record Ptr R (bytes)<input type="number" class="input" id="svBpR" value="${bp.R}" /></label>
          <label>Total Records N<input type="number" class="input" id="svBpN" value="${bp.N}" /></label>
          <label>Data Record Size (bytes)<input type="number" class="input" id="svBpRec" value="${bp.Rec}" /></label>
        </div>
        <div class="solver-kpi-row">
          <div class="solver-kpi"><span>Internal Order p (ignore R!)</span><strong>${r.pInt}</strong></div>
          <div class="solver-kpi"><span>Leaf Max Pairs m</span><strong>${r.mLeaf}</strong></div>
          <div class="solver-kpi"><span>Unspanned Bfr / Blocks</span><strong>${r.bfr} / ${Number.isFinite(r.dataBlocks) ? r.dataBlocks.toLocaleString() : "—"}</strong></div>
          <div class="solver-kpi"><span>Height (Best / Half-Full)</span><strong>${r.best.totalLevels} / ${r.worst.totalLevels} lvls</strong></div>
        </div>
        <div class="solver-trace">
          <div><strong>Formulas Used:</strong> Internal <code>p = ⌊(${r.B}+${r.K})/(${r.P}+${r.K})⌋ = ${r.pInt}</code> · Leaf <code>m = ⌊(${r.B}−${r.P})/(${r.K}+${r.R})⌋ = ${r.mLeaf}</code> · Unspanned <code>Bfr = ⌊${r.B}/${r.Rec}⌋ = ${r.bfr}</code></div>
          <div style="margin-top:6px;"><strong>Worst-Case Disk I/Os (point query):</strong> <strong>${r.worst.totalLevels + 1} I/Os</strong> (${r.worst.totalLevels} index reads + 1 data block fetch) · Full-packed leaves: ${r.best.leaves.toLocaleString()} | Half-full leaves: ${r.worst.leaves.toLocaleString()}.</div>
        </div>`;
    } else if (kind === "matrix") {
      const mx = s.matrix || { size: 2, vals: "4,1,2,3" };
      const r = solveMatrix(mx.size, mx.vals);
      body = `
        <div class="solver-presets">
          <span>Presets:</span>
          <button type="button" class="cat-pill" data-preset="mx1">2×2 Non-Sym</button>
          <button type="button" class="cat-pill" data-preset="mx2">2×2 Sym PD</button>
          <button type="button" class="cat-pill" data-preset="mx3">3×3 Sym</button>
          <button type="button" class="cat-pill" data-preset="mx4">3×3 Singular</button>
        </div>
        <div class="solver-form">
          <label>Matrix Size<select class="input" id="svMxSz"><option value="2" ${mx.size===2?"selected":""}>2×2</option><option value="3" ${mx.size===3?"selected":""}>3×3</option></select></label>
          <label style="grid-column:span 2;">Row-Major Entries (comma or space separated)<input class="input" id="svMxVals" value="${esc(mx.vals)}" placeholder="4,1,2,3" /></label>
        </div>
        ${r.err ? `<div class="sim-err-friendly">${esc(r.err)}</div>` : `
          <div class="solver-kpi-row">
            <div class="solver-kpi"><span>det(A) / tr(A)</span><strong>${fmt(r.det, 3)} / ${fmt(r.trace, 3)}</strong></div>
            <div class="solver-kpi"><span>Rank / Nullity</span><strong>${r.rank} / ${r.nullity}</strong></div>
            <div class="solver-kpi"><span>Eigenvalues</span><strong style="font-size:13.5px;">${r.eigenStr.join(", ")}</strong></div>
            <div class="solver-kpi"><span>||A||_F / κ₂</span><strong>${fmt(r.frob, 3)} / ${r.condStr}</strong></div>
          </div>
          <div class="solver-trace">
            <div style="display:flex;gap:14px;flex-wrap:wrap;align-items:flex-start;">
              <div><strong>Input Matrix A</strong>${fmtMat(r.M)}</div>
              ${r.lu.ok ? `<div><strong>Doolittle L</strong>${fmtMat(r.lu.L)}</div><div><strong>Doolittle U</strong>${fmtMat(r.lu.U)}</div>` : `<div style="max-width:260px;"><strong>LU Check:</strong> ${esc(r.lu.reason)}</div>`}
            </div>
            <div style="margin-top:8px;"><strong>Definiteness:</strong> ${esc(r.defStr)} ${r.sigs.length ? `· <strong>Singular Values σ:</strong> [${r.sigs.map((x) => fmt(x, 3)).join(", ")}]` : ""} · <strong>Symmetric:</strong> ${r.sym ? "Yes ✓" : "No"}</div>
          </div>`}`;
    } else if (kind === "ml") {
      const ml = s.ml || { tp: 40, fp: 10, fn: 8, tn: 42, w: 3.0, lam: 1.2 };
      const r = solveML(ml);
      body = `
        <div class="solver-presets">
          <span>Presets:</span>
          <button type="button" class="cat-pill" data-preset="ml1">Balanced Classifier</button>
          <button type="button" class="cat-pill" data-preset="ml2">Rare Fraud (Imbalanced)</button>
          <button type="button" class="cat-pill" data-preset="ml3">Lasso Zero-Out</button>
        </div>
        <div class="solver-form">
          <label>TP (Actual +, Pred +)<input type="number" class="input" id="svMlTp" value="${r.tp}" /></label>
          <label>FP (Actual −, Pred +)<input type="number" class="input" id="svMlFp" value="${r.fp}" /></label>
          <label>FN (Actual +, Pred −)<input type="number" class="input" id="svMlFn" value="${r.fn}" /></label>
          <label>TN (Actual −, Pred −)<input type="number" class="input" id="svMlTn" value="${r.tn}" /></label>
          <label>1D OLS weight w_OLS<input type="number" step="0.1" class="input" id="svMlW" value="${r.w}" /></label>
          <label>Penalty λ (≥ 0)<input type="number" step="0.1" class="input" id="svMlLam" value="${r.lam}" /></label>
        </div>
        <div class="solver-kpi-row">
          <div class="solver-kpi"><span>Precision / Recall</span><strong>${(r.prec*100).toFixed(1)}% / ${(r.rec*100).toFixed(1)}%</strong></div>
          <div class="solver-kpi"><span>F₁ Score / Accuracy</span><strong>${fmt(r.f1, 4)} / ${(r.acc*100).toFixed(1)}%</strong></div>
          <div class="solver-kpi"><span>Specificity / FPR</span><strong>${(r.spec*100).toFixed(1)}% / ${(r.fpr*100).toFixed(1)}%</strong></div>
          <div class="solver-kpi"><span>Ridge w* / Lasso w*</span><strong>${fmt(r.wRidge, 3)} / ${fmt(r.wLasso, 3)}</strong></div>
        </div>
        <div class="solver-trace">
          <table class="mat-mini" style="margin-bottom:8px;">
            <thead><tr><th></th><th>Pred +</th><th>Pred −</th></tr></thead>
            <tbody>
              <tr><td><strong>Actual +</strong></td><td style="background:var(--success-container);">TP = ${r.tp}</td><td style="background:var(--error-container);">FN = ${r.fn}</td></tr>
              <tr><td><strong>Actual −</strong></td><td style="background:var(--secondary-tint);">FP = ${r.fp}</td><td style="background:var(--success-container);">TN = ${r.tn}</td></tr>
            </tbody>
          </table>
          <div><strong>Balanced Acc:</strong> ${(r.balAcc*100).toFixed(2)}% · <strong>MCC:</strong> ${fmt(r.mcc, 4)} · <strong>1D Formulas:</strong> Ridge <code>${r.w}/(1+${r.lam}) = ${fmt(r.wRidge, 3)}</code> · Lasso <code>sign(${r.w})·max(|${r.w}|−${r.lam}, 0) = ${fmt(r.wLasso, 3)}</code></div>
        </div>`;
    } else if (kind === "stats") {
      const st = s.stats || { mu: 50, sd: 10, x: 65, n: 25, lam: 2.5, conf: 95 };
      const r = solveStats(st);
      body = `
        <div class="solver-presets">
          <span>Presets:</span>
          <button type="button" class="cat-pill" data-preset="st1">Standard Z (μ=50, σ=10)</button>
          <button type="button" class="cat-pill" data-preset="st2">99% CI (n=100)</button>
          <button type="button" class="cat-pill" data-preset="st3">Rare Poisson (λ=0.8)</button>
        </div>
        <div class="solver-form">
          <label>Mean μ<input type="number" step="0.5" class="input" id="svStMu" value="${r.mu}" /></label>
          <label>Std Dev σ (&gt; 0)<input type="number" step="0.5" class="input" id="svStSd" value="${r.sd}" /></label>
          <label>Observed x / x̄<input type="number" step="0.5" class="input" id="svStX" value="${r.x}" /></label>
          <label>Sample Size n<input type="number" class="input" id="svStN" value="${r.n}" /></label>
          <label>Poisson Rate λ<input type="number" step="0.1" class="input" id="svStLam" value="${r.lam}" /></label>
          <label>CI Level (%)<select class="input" id="svStConf">${[90,95,98,99].map((c) => `<option value="${c}" ${r.conf===c?"selected":""}>${c}% (z=${{90:1.645,95:1.96,98:2.326,99:2.576}[c]})</option>`).join("")}</select></label>
        </div>
        <div class="solver-kpi-row">
          <div class="solver-kpi"><span>z = (x − μ) / σ</span><strong>${fmt(r.z, 3)}</strong></div>
          <div class="solver-kpi"><span>Φ(z) / Upper Tail</span><strong>${fmt(r.cdf, 4)} / ${fmt(r.tail, 4)}</strong></div>
          <div class="solver-kpi"><span>SE / Margin of Error</span><strong>${fmt(r.se, 3)} / ±${fmt(r.me, 3)}</strong></div>
          <div class="solver-kpi"><span>Pois P(0) / P(≥1)</span><strong>${fmt(r.p0, 4)} / ${fmt(r.pGe1, 4)}</strong></div>
        </div>
        <div class="solver-trace">
          <div><strong>${r.conf}% CI around ${r.x}:</strong> <code>[${fmt(r.lo, 3)}, ${fmt(r.hi, 3)}]</code> · <strong>Total Width:</strong> <code>${fmt(r.width, 3)}</code> (= 2 × ME) · <strong>4× Rule:</strong> halving SE requires <code>n = ${4*r.n}</code>.</div>
          <div style="margin-top:5px;"><strong>Symmetric Band:</strong> <code>P(|Z| ≤ ${fmt(Math.abs(r.z), 2)}) = ${fmt(r.sym, 4)}</code> · <strong>Poisson:</strong> <code>P(X=1) = ${fmt(r.p1, 4)}</code>, <code>Mean = Var = ${r.lam}</code>.</div>
        </div>`;
    } else {
      const by = s.bayes || { prev: 0.05, sens: 0.92, spec: 0.90 };
      const r = solveBayes(by);
      body = `
        <div class="solver-presets">
          <span>Presets:</span>
          <button type="button" class="cat-pill" data-preset="by1">Rare Disease (1%)</button>
          <button type="button" class="cat-pill" data-preset="by2">Classic GATE (5%)</button>
          <button type="button" class="cat-pill" data-preset="by3">High Prior (30%)</button>
        </div>
        <div class="solver-form">
          <label>Prevalence P(D): <b id="svByLP">${(r.prev*100).toFixed(1)}%</b><input type="range" id="svByPrev" min="0.005" max="0.80" step="0.005" value="${r.prev}" /></label>
          <label>Sensitivity P(+|D): <b id="svByLSe">${(r.sens*100).toFixed(0)}%</b><input type="range" id="svBySens" min="0.50" max="0.99" step="0.01" value="${r.sens}" /></label>
          <label>Specificity P(−|Dᶜ): <b id="svByLSp">${(r.spec*100).toFixed(0)}%</b><input type="range" id="svBySpec" min="0.50" max="0.99" step="0.01" value="${r.spec}" /></label>
        </div>
        <div class="solver-kpi-row" id="svByKpis">
          <div class="solver-kpi"><span>PPV = P(D | +)</span><strong>${(r.ppv*100).toFixed(2)}%</strong></div>
          <div class="solver-kpi"><span>NPV = P(Dᶜ | −)</span><strong>${(r.npv*100).toFixed(2)}%</strong></div>
          <div class="solver-kpi"><span>2 Positive Tests P(D|+,+)</span><strong>${(r.ppv2*100).toFixed(2)}%</strong></div>
          <div class="solver-kpi"><span>LR+ / Post Odds</span><strong>${fmt(r.lrPlus, 2)} / ${fmt(r.postOdds, 3)}</strong></div>
        </div>
        <div class="fc-wrap" id="svBySvg" style="margin-top:10px;">${r.svg}</div>
        <div class="solver-trace" id="svByTrace">
          <code>FPR = 1 − Spec = ${(r.fpr*100).toFixed(1)}%</code> · <code>P(+) = TP + FP = ${(r.pPos*100).toFixed(3)}%</code> · <code>PriorOdds = ${fmt(r.priorOdds, 4)} × LR+ ${fmt(r.lrPlus, 2)} = ${fmt(r.postOdds, 3)}</code>
        </div>`;
    }

    container.innerHTML = `
      <div class="solver-tabs">
        ${[["fd", "FD / BCNF Checker"], ["bplus", "B+ Tree & Disk"], ["matrix", "2×2 / 3×3 Matrix"], ["bayes", "Bayes Tree & Odds"], ["ml", "ML Metrics & Ridge/Lasso"], ["stats", "Normal / CI / Poisson"]]
          .map(([k, lb]) => `<button type="button" class="atlas-tab ${kind===k?"active":""}" data-svkind="${k}">${lb}</button>`).join("")}
      </div>
      <div class="solver-card">${body}</div>`;

    container.querySelectorAll("[data-svkind]").forEach((b) => b.addEventListener("click", () => {
      state.kind = b.dataset.svkind; onChange(state);
    }));
    const applyPreset = (p) => {
      if (p === "fd1") state.fd = { attrs: "A,B,C,D", fds: "A->B, B->C, C->D", closureOf: "A" };
      else if (p === "fd2") state.fd = { attrs: "C,S,Z", fds: "CS->Z, Z->C", closureOf: "CS" };
      else if (p === "fd3") state.fd = { attrs: "A,B,C,D", fds: "AB->C, C->D, D->A", closureOf: "AB" };
      else if (p === "bp1") state.bplus = { B: 4096, P: 6, K: 9, R: 8, N: 100000, Rec: 128 };
      else if (p === "bp2") state.bplus = { B: 512, P: 6, K: 8, R: 10, N: 10000, Rec: 64 };
      else if (p === "bp3") state.bplus = { B: 4096, P: 8, K: 12, R: 10, N: 1000000, Rec: 200 };
      else if (p === "mx1") state.matrix = { size: 2, vals: "4,1,2,3" };
      else if (p === "mx2") state.matrix = { size: 2, vals: "2,3,3,5" };
      else if (p === "mx3") state.matrix = { size: 3, vals: "2,1,0,1,3,1,0,1,2" };
      else if (p === "mx4") state.matrix = { size: 3, vals: "1,2,3,2,4,6,1,1,1" };
      else if (p === "by1") state.bayes = { prev: 0.01, sens: 0.99, spec: 0.99 };
      else if (p === "by2") state.bayes = { prev: 0.05, sens: 0.92, spec: 0.90 };
      else if (p === "by3") state.bayes = { prev: 0.30, sens: 0.85, spec: 0.80 };
      else if (p === "ml1") state.ml = { tp: 40, fp: 10, fn: 8, tn: 42, w: 3.0, lam: 1.2 };
      else if (p === "ml2") state.ml = { tp: 9, fp: 11, fn: 1, tn: 979, w: 4.0, lam: 0.5 };
      else if (p === "ml3") state.ml = { tp: 25, fp: 5, fn: 5, tn: 65, w: 1.4, lam: 2.0 };
      else if (p === "st1") state.stats = { mu: 50, sd: 10, x: 65, n: 25, lam: 2.5, conf: 95 };
      else if (p === "st2") state.stats = { mu: 100, sd: 15, x: 112, n: 100, lam: 4.0, conf: 99 };
      else if (p === "st3") state.stats = { mu: 0, sd: 1, x: 1.96, n: 16, lam: 0.8, conf: 90 };
      onChange(state);
    };
    container.querySelectorAll("[data-preset]").forEach((b) => b.addEventListener("click", () => applyPreset(b.dataset.preset)));

    const bind = (id, fn) => {
      const el = container.querySelector(id);
      if (el) el.addEventListener("input", () => { fn(el.value); onChange(state, id); });
    };
    if (kind === "fd") {
      bind("#svFdAttrs", (v) => { state.fd = Object.assign({}, state.fd, { attrs: v }); });
      bind("#svFdSeed", (v) => { state.fd = Object.assign({}, state.fd, { closureOf: v }); });
      bind("#svFdFds", (v) => { state.fd = Object.assign({}, state.fd, { fds: v }); });
    } else if (kind === "bplus") {
      ["B", "P", "K", "R", "N", "Rec"].forEach((k) => {
        bind("#svBp" + k, (v) => { state.bplus = Object.assign({}, state.bplus, { [k]: Number(v) }); });
      });
    } else if (kind === "matrix") {
      const sz = container.querySelector("#svMxSz");
      if (sz) sz.addEventListener("change", () => {
        const ns = Number(sz.value);
        state.matrix = { size: ns, vals: ns === 3 ? "2,1,0,1,3,1,0,1,2" : "4,1,2,3" };
        onChange(state);
      });
      bind("#svMxVals", (v) => { state.matrix = Object.assign({}, state.matrix, { vals: v }); });
    } else if (kind === "ml") {
      [["Tp","tp"],["Fp","fp"],["Fn","fn"],["Tn","tn"],["W","w"],["Lam","lam"]].forEach(([idS, key]) => {
        bind("#svMl" + idS, (v) => { state.ml = Object.assign({}, state.ml, { [key]: Number(v) }); });
      });
    } else if (kind === "stats") {
      [["Mu","mu"],["Sd","sd"],["X","x"],["N","n"],["Lam","lam"]].forEach(([idS, key]) => {
        bind("#svSt" + idS, (v) => { state.stats = Object.assign({}, state.stats, { [key]: Number(v) }); });
      });
      const cf = container.querySelector("#svStConf");
      if (cf) cf.addEventListener("change", () => { state.stats = Object.assign({}, state.stats, { conf: Number(cf.value) }); onChange(state); });
    } else {
      const patchBayes = () => {
        const rr = solveBayes(state.bayes);
        const setT = (id, t) => { const el = container.querySelector(id); if (el) el.textContent = t; };
        const setH = (id, h) => { const el = container.querySelector(id); if (el) el.innerHTML = h; };
        setT("#svByLP", `${(rr.prev*100).toFixed(1)}%`);
        setT("#svByLSe", `${(rr.sens*100).toFixed(0)}%`);
        setT("#svByLSp", `${(rr.spec*100).toFixed(0)}%`);
        setH("#svByKpis", `<div class="solver-kpi"><span>PPV = P(D | +)</span><strong>${(rr.ppv*100).toFixed(2)}%</strong></div><div class="solver-kpi"><span>NPV = P(Dᶜ | −)</span><strong>${(rr.npv*100).toFixed(2)}%</strong></div><div class="solver-kpi"><span>2 Positive Tests P(D|+,+)</span><strong>${(rr.ppv2*100).toFixed(2)}%</strong></div><div class="solver-kpi"><span>LR+ / Post Odds</span><strong>${fmt(rr.lrPlus, 2)} / ${fmt(rr.postOdds, 3)}</strong></div>`);
        setH("#svBySvg", rr.svg);
        setH("#svByTrace", `<code>FPR = 1 − Spec = ${(rr.fpr*100).toFixed(1)}%</code> · <code>P(+) = TP + FP = ${(rr.pPos*100).toFixed(3)}%</code> · <code>PriorOdds = ${fmt(rr.priorOdds, 4)} × LR+ ${fmt(rr.lrPlus, 2)} = ${fmt(rr.postOdds, 3)}</code>`);
      };
      ["Prev", "Sens", "Spec"].forEach((k) => {
        const key = k === "Prev" ? "prev" : (k === "Sens" ? "sens" : "spec");
        const el = container.querySelector("#svBy" + k);
        if (el) el.addEventListener("input", () => {
          state.bayes = Object.assign({}, state.bayes, { [key]: Number(el.value) });
          patchBayes();
        });
      });
    }
  }

  window.GATE_SOLVERS = { mount, solveFD, solveBPlus, solveMatrix, solveBayes, solveML, solveStats };
})();
