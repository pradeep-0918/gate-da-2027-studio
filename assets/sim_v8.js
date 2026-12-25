/* ==========================================================================
   GATE DA 2027 Studio v8 — 10 Flagship Realistic Animated Simulators
   Rich SVG gradients, shadows, water waves, headlights, marbles, particles,
   Play/Pause/Speed/Reset & Side-by-Side Compare modes (100% Offline Pure SVG)
   ========================================================================== */
(function () {
  "use strict";
  const GV = window.GATE_VISUALS;
  if (!GV || !GV._V) return;

  const V = GV._V;
  const C = GV._C;
  const CATALOG = GV.catalog;
  const activeTimers = new Set();

  function trackTimer(id) { activeTimers.add(id); return id; }
  function killTimer(id) { if (id) { clearInterval(id); activeTimers.delete(id); } }
  function destroyAll() { activeTimers.forEach((id) => clearInterval(id)); activeTimers.clear(); }

  const DEFS = `<defs>
    <linearGradient id="gWater" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#38BDF8" stop-opacity="0.88"/><stop offset="100%" stop-color="#0284C7" stop-opacity="0.96"/></linearGradient>
    <linearGradient id="gGlass" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#fff" stop-opacity="0.35"/><stop offset="22%" stop-color="#fff" stop-opacity="0.06"/><stop offset="85%" stop-color="#fff" stop-opacity="0"/><stop offset="100%" stop-color="#fff" stop-opacity="0.22"/></linearGradient>
    <linearGradient id="gTrain1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1E40AF"/><stop offset="100%" stop-color="#0F172A"/></linearGradient>
    <linearGradient id="gTrain2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#C2410C"/><stop offset="100%" stop-color="#7C2D12"/></linearGradient>
    <linearGradient id="gSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#E0F2FE" stop-opacity="0.45"/><stop offset="100%" stop-color="#F8FAFC" stop-opacity="0.05"/></linearGradient>
    <linearGradient id="gBeam" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#FDE047" stop-opacity="0.7"/><stop offset="100%" stop-color="#FDE047" stop-opacity="0"/></linearGradient>
    <linearGradient id="gBeamL" x1="1" y1="0" x2="0" y2="0"><stop offset="0%" stop-color="#FDE047" stop-opacity="0.7"/><stop offset="100%" stop-color="#FDE047" stop-opacity="0"/></linearGradient>
    <radialGradient id="gOrbBlue" cx="35%" cy="30%" r="70%"><stop offset="0%" stop-color="#93C5FD"/><stop offset="60%" stop-color="#2563EB"/><stop offset="100%" stop-color="#1E3A8A"/></radialGradient>
    <radialGradient id="gOrbAmb" cx="35%" cy="30%" r="70%"><stop offset="0%" stop-color="#FDE68A"/><stop offset="60%" stop-color="#D97706"/><stop offset="100%" stop-color="#78350F"/></radialGradient>
    <radialGradient id="gOrbRed" cx="35%" cy="30%" r="70%"><stop offset="0%" stop-color="#FCA5A5"/><stop offset="60%" stop-color="#DC2626"/><stop offset="100%" stop-color="#7F1D1D"/></radialGradient>
    <linearGradient id="gValley" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#022448" stop-opacity="0.16"/><stop offset="100%" stop-color="#022448" stop-opacity="0.02"/></linearGradient>
    <marker id="arrG" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#0F6B4E"/></marker>
    <marker id="arrR" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#DC2626"/></marker>
    <marker id="arrP" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0,0 L7,3.5 L0,7 z" fill="#2563EB"/></marker>
  </defs>`;

  const svg = (w, h, inner, label) => `<svg viewBox="0 0 ${w} ${h}" class="viz-svg viz-svg-hd" role="img" aria-label="${label}">${DEFS}${inner}</svg>`;

  // 1. REALISTIC 100-PATIENT BAYES CLINIC GRID (SIDE-BY-SIDE RARE vs COMMON!)
  V.sim_bayes_crowd = (el) => {
    let prev = 5, sens = 95, spec = 90, compare = true;
    const renderGrid = (ox, oy, pv, title) => {
      const sickN = Math.max(1, Math.round(pv));
      const tp = Math.round(sickN * (sens / 100));
      const fn = sickN - tp;
      const healthyN = 100 - sickN;
      const fp = Math.round(healthyN * (1 - spec / 100));
      const tn = healthyN - fp;
      const ppv = (tp + fp) > 0 ? (100 * tp) / (tp + fp) : 0;
      let cells = "";
      for (let i = 0; i < 100; i++) {
        const r = Math.floor(i / 10), c = i % 10;
        const x = ox + c * 15, y = oy + r * 14;
        let fill = "#CBD5E1", stroke = "none";
        if (i < tp) { fill = "#0F6B4E"; stroke = "#064E3B"; }
        else if (i < sickN) { fill = "#F59E0B"; stroke = "#92400E"; }
        else if (i < sickN + fp) { fill = "#DC2626"; stroke = "#7F1D1D"; }
        cells += `<g><circle cx="${x + 5.5}" cy="${y + 3.5}" r="3.1" fill="${fill}"/><rect x="${x + 2.2}" y="${y + 7}" width="6.6" height="4.8" rx="2" fill="${fill}" stroke="${stroke}" stroke-width="0.4"/></g>`;
      }
      return `<rect x="${ox-8}" y="${oy-26}" width="166" height="196" rx="10" fill="${C.card}" stroke="${C.brd}" stroke-width="1.2"/>
        <text x="${ox+75}" y="${oy-10}" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">${title} (${pv}% sick)</text>
        ${cells}
        <text x="${ox+75}" y="${oy+150}" text-anchor="middle" font-size="11.5" font-weight="700" fill="${ppv >= 50 ? "#0F6B4E" : "#DC2626"}">P(Sick | +) = ${ppv.toFixed(1)}%</text>
        <text x="${ox+75}" y="${oy+164}" text-anchor="middle" font-size="9.5" fill="${C.mut}">TP:${tp} · FP:${fp} · FN:${fn} · TN:${tn}</text>`;
    };
    const draw = () => {
      const inner = compare
        ? `${renderGrid(44, 38, prev, "Your Base Rate")}${renderGrid(310, 38, 30, "Common Disease")}
           <line x1="260" y1="32" x2="260" y2="195" stroke="${C.brd}" stroke-dasharray="4,3"/>
           <text x="260" y="220" text-anchor="middle" font-size="10" font-weight="600" fill="${C.mut}">🟢 True Pos (sick &amp; +) · 🔴 False Alarm (healthy &amp; +) · 🟠 Missed (sick &amp; −) · ⚪ Healthy &amp; −</text>`
        : `${renderGrid(182, 38, prev, "100 Clinic Patients")}
           <text x="260" y="220" text-anchor="middle" font-size="10" font-weight="600" fill="${C.mut}">PPV = TP / (TP + FP) — shrink prevalence and watch red false alarms drown green true positives!</text>`;
      el.innerHTML = `<div class="viz-canvas">${svg(520, 232, inner, "100-Patient Bayes Clinic Grid")}</div>
        <div class="viz-controls">
          <label>Prior: <b>${prev}%</b> <input type="range" min="1" max="50" value="${prev}" data-k="p"/></label>
          <label>Sens: <b>${sens}%</b> <input type="range" min="60" max="99" value="${sens}" data-k="s"/></label>
          <label>Spec: <b>${spec}%</b> <input type="range" min="60" max="99" value="${spec}" data-k="sp"/></label>
          <button class="btn btn-sm ${compare?"btn-primary":""}" data-m="cmp">${compare?"Compare: ON":"Compare: OFF"}</button>
        </div>`;
      el.querySelector("[data-k='p']").addEventListener("input", (e) => { prev = Number(e.target.value); draw(); });
      el.querySelector("[data-k='s']").addEventListener("input", (e) => { sens = Number(e.target.value); draw(); });
      el.querySelector("[data-k='sp']").addEventListener("input", (e) => { spec = Number(e.target.value); draw(); });
      el.querySelector("[data-m='cmp']").addEventListener("click", () => { compare = !compare; draw(); });
    };
    draw();
  };

  // 2. LIVE 3-MARBLE GRADIENT DESCENT RACE (SMOOTH vs OSCILLATING vs DIVERGING!)
  V.sim_gd_race = (el) => {
    let tick = 0, timer = null, speed = 1;
    const stop = () => { killTimer(timer); timer = null; };
    const etas = [
      { eta: 0.22, col: "#2563EB", orb: "url(#gOrbBlue)", name: "Smooth (η=0.22)" },
      { eta: 0.86, col: "#D97706", orb: "url(#gOrbAmb)", name: "Oscillating (η=0.86)" },
      { eta: 1.07, col: "#DC2626", orb: "url(#gOrbRed)", name: "Diverging (η=1.07>1)" },
    ];
    const traj = etas.map(({ eta }) => {
      const a = [3.2];
      for (let i = 0; i < 10; i++) a.push(Math.max(-5.2, Math.min(5.2, a[a.length - 1] * (1 - 2 * eta))));
      return a;
    });
    const draw = () => {
      const sx = (w) => 40 + ((w + 4.4) / 8.8) * 440;
      const sy = (y) => 170 - (Math.min(18, y) / 18) * 130;
      let bowl = "";
      for (let i = 0; i <= 80; i++) {
        const w = -4.2 + 8.4 * (i / 80);
        bowl += `${i ? "L" : "M"}${sx(w).toFixed(1)},${sy(w * w).toFixed(1)}`;
      }
      const area = `${bowl} L${sx(4.2)},170 L${sx(-4.2)},170 Z`;
      const trails = traj.map((arr, idx) => {
        const e = etas[idx];
        const end = Math.min(arr.length - 1, tick);
        let segs = "";
        for (let i = 0; i < end; i++) {
          segs += `<line x1="${sx(arr[i]).toFixed(1)}" y1="${sy(arr[i]*arr[i]).toFixed(1)}" x2="${sx(arr[i+1]).toFixed(1)}" y2="${sy(arr[i+1]*arr[i+1]).toFixed(1)}" stroke="${e.col}" stroke-width="2" stroke-opacity="0.72" stroke-dasharray="${idx===2?"4,2":""}"/>`;
        }
        const cw = arr[end];
        const loss = (cw * cw).toFixed(2);
        return `${segs}<circle cx="${sx(cw).toFixed(1)}" cy="${sy(cw*cw).toFixed(1)}" r="8" fill="${e.orb}" stroke="#fff" stroke-width="1.5"/>
          <text x="${34 + idx * 165}" y="200" font-size="10.2" font-weight="700" fill="${e.col}">● ${e.name} → L=${loss}</text>`;
      }).join("");
      el.innerHTML = `<div class="viz-canvas">${svg(520, 212, `
        <rect x="20" y="18" width="480" height="162" rx="10" fill="url(#gSky)" stroke="${C.brd}" stroke-opacity="0.4"/>
        <path d="${area}" fill="url(#gValley)"/><path d="${bowl}" fill="none" stroke="${C.pri}" stroke-width="2.5"/>
        <line x1="${sx(0)}" y1="28" x2="${sx(0)}" y2="174" stroke="${C.ok}" stroke-dasharray="4,3"/>
        <text x="${sx(0)}" y="184" text-anchor="middle" font-size="9.5" font-weight="700" fill="${C.ok}">min w*=0</text>
        <text x="260" y="34" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">f(w)=w² (L=2, critical 2/L=1.00) · Iteration t = ${tick} / 10</text>
        ${trails}
      `, "3-Marble Gradient Descent Race")}</div>
      <div class="viz-controls">
        <div class="viz-btn-row">
          <button class="btn btn-sm btn-primary" data-p="play">${timer?"❚❚ Pause":"▶ Race Marbles"}</button>
          <button class="btn btn-sm" data-p="step">Step →</button>
          <button class="btn btn-sm btn-ghost" data-p="rst">Reset</button>
        </div>
        <div class="viz-btn-row">
          ${[0.5, 1, 2].map((sp) => `<button class="btn btn-sm ${speed===sp?"btn-secondary":""}" data-s="${sp}">${sp}×</button>`).join("")}
        </div>
      </div>`;
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        if (tick >= 10) tick = 0;
        timer = trackTimer(setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          tick++;
          if (tick >= 10) { tick = 10; stop(); }
          draw();
        }, Math.round(580 / speed)));
        draw();
      });
      el.querySelector("[data-p='step']").addEventListener("click", () => { stop(); tick = Math.min(10, tick + 1); draw(); });
      el.querySelector("[data-p='rst']").addEventListener("click", () => { stop(); tick = 0; draw(); });
      el.querySelectorAll("[data-s]").forEach((b) => b.addEventListener("click", () => { speed = Number(b.dataset.s); stop(); draw(); }));
    };
    draw();
  };

  // 3. CONTINUOUS MORPHING MATRIX & EIGENVECTOR LASER TRACKS
  V.sim_eigen_warp = (el) => {
    const presets = {
      stretch: { A: [1.7, 0.4, 0.4, 1.0], eig: [[0.89, 0.45], [-0.45, 0.89]], lbl: "Symmetric (2 real ⊥ lasers!)" },
      shear: { A: [1.0, 0.9, 0.0, 1.0], eig: [[1, 0]], lbl: "Shear (1 repeated laser!)" },
      rot90: { A: [0, -1, 1, 0], eig: [], lbl: "90° Rotation (0 real lasers!)" },
      proj: { A: [0.5, 0.5, 0.5, 0.5], eig: [[0.71, 0.71], [-0.71, 0.71]], lbl: "Projection (det=0 crushed!)" },
      reflect: { A: [0, 1, 1, 0], eig: [[0.71, 0.71], [-0.71, 0.71]], lbl: "Mirror y=x (λ=+1, −1)" },
    };
    let key = "stretch", t = 0, timer = null;
    const stop = () => { killTimer(timer); timer = null; };
    const draw = () => {
      const p = presets[key];
      const [a, b, c, d] = [1 + (p.A[0]-1)*t, p.A[1]*t, p.A[2]*t, 1 + (p.A[3]-1)*t];
      const cx = 260, cy = 104, sc = 46;
      const tr = (x, y) => [cx + (a*x + b*y)*sc, cy - (c*x + d*y)*sc];
      let grid = "";
      for (let k = -2; k <= 2; k++) {
        const p1 = tr(k, -2), p2 = tr(k, 2), q1 = tr(-2, k), q2 = tr(2, k);
        grid += `<line x1="${p1[0]}" y1="${p1[1]}" x2="${p2[0]}" y2="${p2[1]}" stroke="#2563EB" stroke-opacity="0.26" stroke-width="1"/>`;
        grid += `<line x1="${q1[0]}" y1="${q1[1]}" x2="${q2[0]}" y2="${q2[1]}" stroke="#2563EB" stroke-opacity="0.26" stroke-width="1"/>`;
      }
      const o = tr(0,0), u1 = tr(1,0), u2 = tr(1,1), u3 = tr(0,1);
      const det = a*d - b*c;
      const lasers = p.eig.map(([ex, ey], i) => {
        const col = i === 0 ? "#0F6B4E" : "#D97706";
        const tip = tr(ex * 1.4, ey * 1.4);
        return `<line x1="${cx-ex*120}" y1="${cy+ey*120}" x2="${cx+ex*120}" y2="${cy-ey*120}" stroke="${col}" stroke-width="1.6" stroke-dasharray="5,4" opacity="0.65"/>
                <line x1="${cx}" y1="${cy}" x2="${tip[0]}" y2="${tip[1]}" stroke="${col}" stroke-width="3.2"/>`;
      }).join("");
      const probe = tr(0.2, 1.1);
      el.innerHTML = `<div class="viz-canvas">${svg(520, 212, `
        ${grid}
        <polygon points="${o[0]},${o[1]} ${u1[0]},${u1[1]} ${u2[0]},${u2[1]} ${u3[0]},${u3[1]}" fill="${det<0?C.secTint:C.priTint}" stroke="${det<0?C.sec:C.pri}" stroke-width="1.8" opacity="0.82"/>
        ${lasers}
        <line x1="${cx}" y1="${cy}" x2="${probe[0]}" y2="${probe[1]}" stroke="#DC2626" stroke-width="2.5" stroke-dasharray="2,2" marker-end="url(#arrR)"/>
        <circle cx="${cx}" cy="${cy}" r="4" fill="${C.txt}"/>
        <text x="20" y="20" font-size="11.2" font-weight="700" fill="${C.pri}">${p.lbl} · Morph=${Math.round(t*100)}% · det(t)=${det.toFixed(2)}</text>
        <text x="260" y="204" text-anchor="middle" font-size="10" fill="${C.mut}">Green/Amber vectors stay ON their dashed laser tracks (eigenvectors!) · Red arrow spins off!</text>
      `, "Morphing Eigenvalue Space")}</div>
      <div class="viz-controls">
        <button class="btn btn-sm btn-primary" data-p="play">${timer?"❚❚ Stop":"▶ Morph Space"}</button>
        <label>Morph t: <b>${Math.round(t*100)}%</b> <input type="range" min="0" max="100" value="${Math.round(t*100)}" data-k="t"/></label>
        <div class="viz-btn-row">${Object.keys(presets).map((k)=>`<button class="btn btn-sm ${key===k?"btn-secondary":""}" data-m="${k}">${k}</button>`).join("")}</div>
      </div>`;
      el.querySelector("[data-k='t']").addEventListener("input", (e) => { stop(); t = Number(e.target.value)/100; draw(); });
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { key = b.dataset.m; t = 0; stop(); draw(); }));
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        let dir = t >= 0.99 ? -1 : 1;
        timer = trackTimer(setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          t = Math.max(0, Math.min(1, t + dir * 0.04));
          draw();
          if (t === 1 || t === 0) { stop(); draw(); }
        }, 45));
      });
    };
    draw();
  };

  // 4. REALISTIC GLASS TANK: TOGETHER vs ALTERNATE-HOUR TRAP!
  V.sim_pipe_realism = (el) => {
    let mode = "alt", hr = 0, timer = null, wave = 0;
    const stop = () => { killTimer(timer); timer = null; };
    // A fills in 6h (+5/h), Leak B drains in 10h (-3/h), LCM=30
    const cap = 30;
    const simLevel = (h) => {
      if (mode === "tog") return Math.min(cap, Math.max(0, (5 - 3) * h));
      let lvl = 0;
      for (let i = 0; i < Math.floor(h); i++) { lvl += (i % 2 === 0 ? 5 : -3); lvl = Math.max(0, lvl); if (lvl >= cap) return cap; }
      const frac = h - Math.floor(h);
      const curRate = Math.floor(h) % 2 === 0 ? 5 : -3;
      return Math.min(cap, Math.max(0, lvl + curRate * frac));
    };
    const draw = () => {
      const lvl = simLevel(hr);
      const pct = lvl / cap;
      const wh = pct * 116;
      const wy = 162 - wh;
      const aOpen = mode === "tog" || (Math.floor(hr) % 2 === 0 && lvl < cap);
      const bOpen = mode === "tog" || (Math.floor(hr) % 2 === 1 && lvl < cap);
      const wavePath = wh > 2 ? `M186,${wy.toFixed(1)} Q223,${(wy-4*Math.sin(wave)).toFixed(1)} 260,${wy.toFixed(1)} T334,${wy.toFixed(1)} L334,162 L186,162 Z` : "";
      const bubbles = wh > 18 ? [0,1,2,3].map((i) => `<circle cx="${205+i*32}" cy="${(wy + 12 + ((wave*12 + i*23) % Math.max(10, wh-14))).toFixed(1)}" r="${2+(i%2)}" fill="#fff" opacity="0.45"/>`).join("") : "";
      const ansTxt = mode === "tog" ? "Together net=+2/hr → Full at 15.0 h" : "Alt-Hour Trap: hr24=24, hr25=+5→29, hr26=−3→26, hr27=+5→FULL at 27.0 h!";
      el.innerHTML = `<div class="viz-canvas">${svg(520, 210, `
        <text x="260" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">${ansTxt}</text>
        <rect x="64" y="64" width="120" height="14" rx="3" fill="${aOpen?"#0F6B4E":"#94A3B8"}"/>
        <text x="120" y="57" text-anchor="middle" font-size="10" font-weight="700" fill="${aOpen?"#0F6B4E":C.mut}">Inflow A: 6h (+5/h) ${aOpen?"ON":"OFF"}</text>
        ${aOpen ? `<rect x="186" y="70" width="8" height="${Math.max(4, wy-70).toFixed(1)}" fill="#38BDF8" opacity="0.75"/>` : ""}
        <rect x="336" y="142" width="108" height="12" rx="3" fill="${bOpen?"#DC2626":"#94A3B8"}"/>
        <text x="392" y="135" text-anchor="middle" font-size="10" font-weight="700" fill="${bOpen?"#DC2626":C.mut}">Leak B: 10h (−3/h) ${bOpen?"ON":"OFF"}</text>
        ${bOpen && lvl > 0 ? `<rect x="442" y="148" width="8" height="${(18 + 6*Math.sin(wave*2)).toFixed(1)}" rx="3" fill="#38BDF8" opacity="0.8"/>` : ""}
        <rect x="184" y="44" width="152" height="120" rx="8" fill="${C.low}" stroke="${C.pri}" stroke-width="2.6"/>
        ${wavePath ? `<path d="${wavePath}" fill="url(#gWater)"/>${bubbles}` : ""}
        <rect x="184" y="44" width="152" height="120" rx="8" fill="url(#gGlass)" pointer-events="none"/>
        <text x="260" y="114" text-anchor="middle" font-size="18" font-weight="700" fill="${pct>0.55?"#fff":C.pri}">${lvl.toFixed(1)} / 30</text>
        <text x="260" y="186" text-anchor="middle" font-size="11" font-weight="700" fill="${lvl>=cap?"#0F6B4E":C.txt}">Clock: ${hr.toFixed(1)} hrs ${lvl>=cap?"✓ FULL!":""}</text>
      `, "Realistic Glass Tank Pipe Simulator")}</div>
      <div class="viz-controls">
        <div class="viz-btn-row">
          <button class="btn btn-sm ${mode==="tog"?"btn-primary":""}" data-m="tog">Together (15h)</button>
          <button class="btn btn-sm ${mode==="alt"?"btn-primary":""}" data-m="alt">Alternate Trap (27h!)</button>
          <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Pause":"▶ Run"}</button>
          <button class="btn btn-sm btn-ghost" data-p="rst">Reset</button>
        </div>
        <label>Hour: <b>${hr.toFixed(1)}h</b> <input type="range" min="0" max="27" step="0.5" value="${hr}" data-k="h"/></label>
      </div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { mode = b.dataset.m; hr = 0; stop(); draw(); }));
      el.querySelector("[data-k='h']").addEventListener("input", (e) => { stop(); hr = Number(e.target.value); wave += 0.6; draw(); });
      el.querySelector("[data-p='rst']").addEventListener("click", () => { stop(); hr = 0; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        if (simLevel(hr) >= cap) hr = 0;
        timer = trackTimer(setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          hr = Math.min(mode === "tog" ? 15 : 27, hr + 0.5);
          wave += 0.9;
          draw();
          if (simLevel(hr) >= cap) { stop(); draw(); }
        }, 120));
      });
    };
    draw();
  };

  // 5. REALISTIC EXPRESS TRAINS (POLE vs PLATFORM vs OPPOSITE vs SAME!)
  V.sim_train_station = (el) => {
    let mode = "platform", p = 0, timer = null;
    const stop = () => { killTimer(timer); timer = null; };
    const drawTrain = (x, y, w, grad, dirRight, lbl) => {
      const wins = [10,28,46,64].map((dx) => `<rect x="${x+dx}" y="${y+5}" width="12" height="9" rx="2" fill="#FEF08A" opacity="0.88"/>`).join("");
      const beam = dirRight ? `<polygon points="${x+w},${y+12} ${x+w+34},${y+2} ${x+w+34},${y+22}" fill="url(#gBeam)"/>` : `<polygon points="${x},${y+12} ${x-34},${y+2} ${x-34},${y+22}" fill="url(#gBeamL)"/>`;
      return `${beam}<rect x="${x}" y="${y}" width="${w}" height="24" rx="5" fill="${grad}"/>${wins}
        <circle cx="${x+16}" cy="${y+25}" r="4" fill="#334155"/><circle cx="${x+w-16}" cy="${y+25}" r="4" fill="#334155"/>
        <text x="${x+w/2}" y="${y-5}" text-anchor="middle" font-size="9.5" font-weight="700" fill="${C.pri}">${lbl}</text>`;
    };
    const draw = () => {
      const sleepers = Array.from({ length: 24 }, (_, i) => `<line x1="${24+i*20}" y1="126" x2="${24+i*20}" y2="132" stroke="#64748B" stroke-width="2"/>`).join("");
      let scene = "", info = "";
      if (mode === "pole") {
        const tx = 80 + p * 230;
        scene = `<rect x="275" y="42" width="6" height="86" fill="#475569"/><circle cx="278" cy="46" r="6" fill="#DC2626"/>
          ${drawTrain(tx, 96, 94, "url(#gTrain1)", true, "L=150m @ 54km/h (15m/s)")}`;
        info = `Pole: dist = L = 150m → t = 150/15 = 10.0 s (clock: ${(p*10).toFixed(1)}s)`;
      } else if (mode === "platform") {
        const tx = 40 + p * 310;
        scene = `<rect x="195" y="128" width="160" height="16" rx="3" fill="#64748B"/><text x="275" y="140" text-anchor="middle" font-size="9.5" fill="#fff" font-weight="700">Platform P = 210m</text>
          ${drawTrain(tx, 96, 94, "url(#gTrain1)", true, "L=150m @ 15m/s")}`;
        info = `Platform: dist = L+P = 360m → t = 360/15 = 24.0 s (clock: ${(p*24).toFixed(1)}s)`;
      } else if (mode === "opp") {
        const x1 = 44 + p * 240, x2 = 382 - p * 180;
        scene = `${drawTrain(x1, 82, 90, "url(#gTrain1)", true, "150m @ 54km/h →")}
          ${drawTrain(x2, 114, 90, "url(#gTrain2)", false, "← 150m @ 36km/h")}`;
        info = `Opposite: rel = 90km/h (25m/s) · dist = 300m → t = 12.0 s (${(p*12).toFixed(1)}s)`;
      } else {
        const x1 = 40 + p * 290, x2 = 160 + p * 120;
        scene = `${drawTrain(x1, 82, 90, "url(#gTrain1)", true, "150m @ 54km/h →")}
          ${drawTrain(x2, 114, 90, "url(#gTrain2)", true, "150m @ 36km/h →")}`;
        info = `Same Dir: rel = 18km/h (5m/s) · dist = 300m → t = 60.0 s (${(p*60).toFixed(1)}s)`;
      }
      el.innerHTML = `<div class="viz-canvas">${svg(520, 195, `
        <rect x="20" y="18" width="480" height="156" rx="10" fill="url(#gSky)" stroke="${C.brd}" stroke-opacity="0.4"/>
        <text x="260" y="34" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">${info}</text>
        <line x1="20" y1="126" x2="500" y2="126" stroke="#475569" stroke-width="2.5"/>${sleepers}
        ${scene}
        <text x="260" y="166" text-anchor="middle" font-size="10" fill="${C.mut}">Watch front bumper ENTER until last carriage EXITS — lengths ALWAYS add!</text>
      `, "Realistic Express Trains Simulator")}</div>
      <div class="viz-controls">
        <div class="viz-btn-row">
          ${[["pole","Pole"],["platform","Platform"],["opp","Opposite (+v)"],["same","Same (−v)"]].map(([k,l])=>`<button class="btn btn-sm ${mode===k?"btn-primary":""}" data-m="${k}">${l}</button>`).join("")}
          <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Pause":"▶ Run Train"}</button>
        </div>
        <label>Progress: <b>${Math.round(p*100)}%</b> <input type="range" min="0" max="100" value="${Math.round(p*100)}" data-k="p"/></label>
      </div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { mode = b.dataset.m; p = 0; stop(); draw(); }));
      el.querySelector("[data-k='p']").addEventListener("input", (e) => { stop(); p = Number(e.target.value)/100; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        if (p >= 1) p = 0;
        timer = trackTimer(setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          p += 0.035;
          if (p >= 1) { p = 1; stop(); }
          draw();
        }, 65));
      });
    };
    draw();
  };

  // 6. DBMS: DISK I/O RACE (FULL SCAN vs BINARY SEARCH vs B+ TREE)
  V.sim_btree_search = (el) => {
    let rows = 1000000, step = 0, timer = null;
    const stop = () => { killTimer(timer); timer = null; };
    const draw = () => {
      const scanBlks = Math.ceil(rows / 100);
      const binHops = Math.ceil(Math.log2(rows));
      const bplusHops = 1 + Math.ceil(Math.log(Math.ceil(rows / 170)) / Math.log(195));
      const pScan = Math.min(1, step / 20), pBin = Math.min(1, step / 8), pBp = Math.min(1, step / 3);
      const curScan = Math.round(scanBlks * pScan), curBin = Math.round(binHops * pBin), curBp = Math.round(bplusHops * pBp);
      const ms = (blks) => `${(blks * 0.5).toFixed(1)} ms`;
      const bar = (y, lbl, pct, col, stats) => `
        <text x="26" y="${y-6}" font-size="11" font-weight="700" fill="${col}">${lbl}</text>
        <text x="494" y="${y-6}" text-anchor="end" font-size="10.5" font-weight="700" fill="${C.txt}">${stats}</text>
        <rect x="26" y="${y}" width="468" height="22" rx="6" fill="${C.low}" stroke="${C.brd}"/>
        <rect x="26" y="${y}" width="${(468*pct).toFixed(1)}" height="22" rx="6" fill="${col}" opacity="0.88"/>`;
      el.innerHTML = `<div class="viz-canvas">${svg(520, 200, `
        <text x="260" y="20" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">Disk Read-Head Race for N = ${rows.toLocaleString()} Rows (0.5 ms / block I/O)</text>
        ${bar(48, "1. Full Table Scan (Linear)", pScan, "#DC2626", `${curScan.toLocaleString()} / ${scanBlks.toLocaleString()} I/Os (${ms(curScan)})`)}
        ${bar(100, "2. Sorted Array Binary Search", pBin, "#D97706", `${curBin} / ${binHops} I/Os (${ms(curBin)})`)}
        ${bar(152, "3. B+ Tree Index (p=195 fan-out!)", pBp, "#0F6B4E", `${curBp} / ${bplusHops} I/Os (${ms(curBp)}) ${pBp===1?"✓ FOUND!":""}`)}
      `, "Disk IO Lookup Race")}</div>
      <div class="viz-controls">
        <div class="viz-btn-row">
          <button class="btn btn-sm btn-primary" data-p="play">${timer?"❚❚ Pause":"▶ Race I/Os"}</button>
          <button class="btn btn-sm btn-ghost" data-p="rst">Reset</button>
        </div>
        <div class="viz-btn-row">${[10000, 100000, 1000000, 10000000].map((r)=>`<button class="btn btn-sm ${rows===r?"btn-secondary":""}" data-n="${r}">${r>=1e6?(r/1e6)+"M":(r/1e3)+"K"}</button>`).join("")}</div>
      </div>`;
      el.querySelectorAll("[data-n]").forEach((b) => b.addEventListener("click", () => { rows = Number(b.dataset.n); step = 0; stop(); draw(); }));
      el.querySelector("[data-p='rst']").addEventListener("click", () => { stop(); step = 0; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        step = 0;
        timer = trackTimer(setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          step++;
          draw();
          if (step >= 20) { stop(); draw(); }
        }, 160));
      });
    };
    draw();
  };

  // 7. AI: ANIMATED MAZE PATHFINDING (BFS vs GREEDY vs A*)
  V.sim_astar_maze = (el) => {
    const W = 9, H = 5, start = [0,2], goal = [8,2];
    const walls = new Set(["3,1","3,2","3,3","5,0","5,1","5,2","6,2"]);
    let algo = "astar", step = 0, timer = null;
    const stop = () => { killTimer(timer); timer = null; };
    const runSearch = (kind) => {
      const k = (x,y) => `${x},${y}`;
      const h = (x,y) => Math.abs(x-goal[0]) + Math.abs(y-goal[1]);
      const pq = [{ x:start[0], y:start[1], g:0, f:kind==="bfs"?0:h(start[0],start[1]), path:[start] }];
      const vis = new Set(), order = [];
      while (pq.length) {
        if (kind === "greedy") pq.sort((a,b) => h(a.x,a.y) - h(b.x,b.y));
        else if (kind === "astar") pq.sort((a,b) => (a.g+h(a.x,a.y)) - (b.g+h(b.x,b.y)));
        const cur = pq.shift();
        const ck = k(cur.x, cur.y);
        if (vis.has(ck)) continue;
        vis.add(ck); order.push(cur);
        if (cur.x === goal[0] && cur.y === goal[1]) return { order, path: cur.path };
        for (const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]) {
          const nx = cur.x+dx, ny = cur.y+dy;
          if (nx<0||nx>=W||ny<0||ny>=H||walls.has(k(nx,ny))||vis.has(k(nx,ny))) continue;
          pq.push({ x:nx, y:ny, g:cur.g+1, path:[...cur.path, [nx,ny]] });
        }
      }
      return { order, path: [] };
    };
    const draw = () => {
      const res = runSearch(algo);
      const shown = new Set(res.order.slice(0, step).map((n) => `${n.x},${n.y}`));
      const reached = step >= res.order.length;
      const pSet = new Set(reached ? res.path.map(([x,y]) => `${x},${y}`) : []);
      let grid = "";
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const key = `${x},${y}`, px = 98 + x*36, py = 34 + y*30;
        let fill = C.low, txt = "";
        if (walls.has(key)) fill = "#334155";
        else if (x===start[0]&&y===start[1]) { fill = "#0F6B4E"; txt = "S"; }
        else if (x===goal[0]&&y===goal[1]) { fill = "#D97706"; txt = "G"; }
        else if (pSet.has(key)) fill = "#2563EB";
        else if (shown.has(key)) fill = algo==="astar"?"#93C5FD":(algo==="greedy"?"#FCA5A5":"#CBD5E1");
        grid += `<rect x="${px}" y="${py}" width="33" height="27" rx="4" fill="${fill}" stroke="${C.brd}"/>${txt?`<text x="${px+16.5}" y="${py+18}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#fff">${txt}</text>`:""}`;
      }
      el.innerHTML = `<div class="viz-canvas">${svg(520, 200, `
        <text x="260" y="20" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">${algo.toUpperCase()} · Expanded: ${Math.min(step, res.order.length)} / ${res.order.length} nodes ${reached?`· Path cost = ${res.path.length-1} ✓`:""}</text>
        ${grid}
        <text x="260" y="194" text-anchor="middle" font-size="10" fill="${C.mut}">Compare Expanded count: A* (f=g+h) avoids BFS blind flooding AND Greedy dead-ends!</text>
      `, "Animated Maze Pathfinding")}</div>
      <div class="viz-controls">
        <div class="viz-btn-row">
          ${[["bfs","BFS (Blind)"],["greedy","Greedy (h only)"],["astar","A* (g+h Optimal!)"]].map(([k,l])=>`<button class="btn btn-sm ${algo===k?"btn-primary":""}" data-m="${k}">${l}</button>`).join("")}
        </div>
        <div class="viz-btn-row">
          <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Pause":"▶ Play Search"}</button>
          <button class="btn btn-sm btn-ghost" data-p="rst">Reset</button>
        </div>
      </div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { algo = b.dataset.m; step = 0; stop(); draw(); }));
      el.querySelector("[data-p='rst']").addEventListener("click", () => { stop(); step = 0; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        const maxS = runSearch(algo).order.length;
        if (step >= maxS) step = 0;
        timer = trackTimer(setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          step++;
          draw();
          if (step >= maxS) { stop(); draw(); }
        }, 120));
      });
    };
    draw();
  };

  // 8. PDSA: NEGATIVE-EDGE FAILURE ANIMATOR (DIJKSTRA vs BELLMAN-FORD)
  V.sim_dijk_neg = (el) => {
    let algo = "dijk", step = 0;
    const frames = {
      dijk: [
        { d: { S:0, A:"∞", B:"∞", T:"∞" }, lock:["S"], msg:"Step 0: Start at S (0)" },
        { d: { S:0, A:5, B:2, T:"∞" }, lock:["S","B"], msg:"Step 1: Pick smallest B(2) — Dijkstra LOCKS B forever!" },
        { d: { S:0, A:5, B:2, T:4 }, lock:["S","B","T"], msg:"Step 2: Expand B→T(+2=4); T LOCKED prematurely!" },
        { d: { S:0, A:5, B:2, T:4 }, lock:["S","B","A","T"], msg:"FAIL! A→B(−6) gives −1, T should be +1 — Dijkstra CANNOT unlock B!" },
      ],
      bf: [
        { d: { S:0, A:"∞", B:"∞", T:"∞" }, lock:[], msg:"Step 0: Bellman-Ford initializes S=0 (no permanent locks!)" },
        { d: { S:0, A:5, B:2, T:"∞" }, lock:[], msg:"Pass 1a: Relax S→A(5), S→B(2)" },
        { d: { S:0, A:5, B:-1, T:4 }, lock:[], msg:"Pass 1b: Relax A→B(5−6=−1)! B UPDATES safely!" },
        { d: { S:0, A:5, B:-1, T:1 }, lock:["T"], msg:"Pass 2: Relax B→T(−1+2=1) → TRUE SHORTEST PATH = 1 ✓!" },
      ]
    };
    const draw = () => {
      const fr = frames[algo][step];
      const N = { S:[80,104], A:[235,52], B:[235,156], T:[420,104] };
      const E = [["S","A","5"],["S","B","2"],["A","B","−6"],["B","T","2"]];
      const es = E.map(([u,v,w]) => `<line x1="${N[u][0]}" y1="${N[u][1]}" x2="${N[v][0]}" y2="${N[v][1]}" stroke="${w==="−6"?"#DC2626":C.brd}" stroke-width="${w==="−6"?3:2}" marker-end="url(#${w==="−6"?"arrR":"arrP"})"/>
        <text x="${(N[u][0]+N[v][0])/2+(u==="A"?16:0)}" y="${(N[u][1]+N[v][1])/2-6}" text-anchor="middle" font-size="11.5" font-weight="700" fill="${w==="−6"?"#DC2626":C.pri}">${w}</text>`).join("");
      const ns = Object.entries(N).map(([k,[x,y]]) => {
        const locked = fr.lock.includes(k);
        const failT = algo==="dijk" && step===3 && k==="T";
        const okT = algo==="bf" && step===3 && k==="T";
        const col = failT ? "#DC2626" : okT ? "#0F6B4E" : locked ? "#2563EB" : C.pri;
        return `<circle cx="${x}" cy="${y}" r="22" fill="${C.card}" stroke="${col}" stroke-width="2.6"/>
          <text x="${x}" y="${y-2}" text-anchor="middle" font-size="11" font-weight="700" fill="${col}">${k}</text>
          <text x="${x}" y="${y+13}" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.txt}">d=${fr.d[k]}</text>`;
      }).join("");
      el.innerHTML = `<div class="viz-canvas">${svg(520, 200, `<text x="260" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="${algo==="dijk"&&step===3?"#DC2626":C.pri}">${fr.msg}</text>${es}${ns}`, "Negative Edge Failure")}</div>
      <div class="viz-controls">
        <div class="viz-btn-row">
          <button class="btn btn-sm ${algo==="dijk"?"btn-primary":""}" data-m="dijk">Dijkstra (Fails!)</button>
          <button class="btn btn-sm ${algo==="bf"?"btn-primary":""}" data-m="bf">Bellman-Ford (Wins!)</button>
        </div>
        <div class="viz-btn-row">
          <button class="btn btn-sm" data-p="prev" ${step===0?"disabled":""}>← Prev</button>
          <button class="btn btn-sm btn-secondary" data-p="next" ${step===3?"disabled":""}>Step →</button>
        </div>
      </div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { algo = b.dataset.m; step = 0; draw(); }));
      el.querySelector("[data-p='prev']").addEventListener("click", () => { step = Math.max(0, step-1); draw(); });
      el.querySelector("[data-p='next']").addEventListener("click", () => { step = Math.min(3, step+1); draw(); });
    };
    draw();
  };

  // 9. ML: KERNEL TRICK LIFT (2D LINEAR FAILURE -> 3D SEPARATION!)
  V.sim_svm_kernel = (el) => {
    let lift = 0, timer = null;
    const stop = () => { killTimer(timer); timer = null; };
    const pts = [];
    for (let i = 0; i < 12; i++) {
      const a = (i / 12) * Math.PI * 2;
      pts.push([0.45*Math.cos(a), 0.45*Math.sin(a), 1]);
      pts.push([1.15*Math.cos(a+0.2), 1.15*Math.sin(a+0.2), 0]);
    }
    const draw = () => {
      const cx = 260, cy = 128;
      const dots = pts.map(([x, y, cls]) => {
        const r2 = x*x + y*y;
        const px = cx + x * 105;
        const py = cy - y * (44 * (1 - lift) + 18 * lift) - lift * r2 * 60 + lift * 22;
        return `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="5.5" fill="${cls?"#0F6B4E":"#DC2626"}" stroke="#fff" stroke-width="1"/>`;
      }).join("");
      const plane = lift > 0.35
        ? `<polygon points="105,${(cy-18).toFixed(1)} 415,${(cy-18).toFixed(1)} 380,${(cy+14).toFixed(1)} 140,${(cy+14).toFixed(1)}" fill="#2563EB" opacity="${(0.24*lift).toFixed(2)}" stroke="#2563EB" stroke-width="1.8"/>`
        : `<line x1="120" y1="112" x2="400" y2="112" stroke="#DC2626" stroke-width="2" stroke-dasharray="5,4"/>`;
      el.innerHTML = `<div class="viz-canvas">${svg(520, 200, `
        <text x="260" y="20" text-anchor="middle" font-size="11.5" font-weight="700" fill="${lift>0.6?"#0F6B4E":"#DC2626"}">Kernel Lift φ(x)=(x₁,x₂, x₁²+x₂²): ${Math.round(lift*100)}% · Linear Acc ≈ ${lift>0.55?"100% ✓!":"~50% (impossible in 2D!)"}</text>
        ${plane}${dots}
        <text x="260" y="190" text-anchor="middle" font-size="10" fill="${C.mut}">Outer red ring jumps UP (large r²), letting a FLAT hyperplane slice cleanly between classes!</text>
      `, "SVM Kernel Trick 3D Lift")}</div>
      <div class="viz-controls">
        <button class="btn btn-sm btn-primary" data-p="play">${timer?"❚❚ Stop":"▶ Animate 3D Lift"}</button>
        <label>Lift φ: <b>${Math.round(lift*100)}%</b> <input type="range" min="0" max="100" value="${Math.round(lift*100)}" data-k="l"/></label>
      </div>`;
      el.querySelector("[data-k='l']").addEventListener("input", (e) => { stop(); lift = Number(e.target.value)/100; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        const dir = lift >= 0.99 ? -1 : 1;
        timer = trackTimer(setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          lift = Math.max(0, Math.min(1, lift + dir * 0.05));
          draw();
          if (lift === 0 || lift === 1) { stop(); draw(); }
        }, 45));
      });
    };
    draw();
  };

  // 10. PS: LIVE DICE ROLLER & HISTOGRAM -> GAUSSIAN BELL (CLT!)
  V.sim_dice_clt = (el) => {
    let nDice = 2, counts = new Array(13).fill(0), rolls = 0, last = [3, 4], timer = null;
    const stop = () => { killTimer(timer); timer = null; };
    const rollOnce = () => {
      let s = 0; last = [];
      for (let i = 0; i < nDice; i++) { const d = 1 + Math.floor(Math.random()*6); s += d; last.push(d); }
      const bIdx = Math.min(12, Math.max(0, Math.round(((s / nDice - 1) / 5) * 12)));
      counts[bIdx]++; rolls++;
    };
    const drawDie = (x, y, val) => `<rect x="${x}" y="${y}" width="32" height="32" rx="6" fill="#fff" stroke="${C.pri}" stroke-width="2"/><text x="${x+16}" y="${y+22}" text-anchor="middle" font-size="16" font-weight="700" fill="${C.pri}">${val}</text>`;
    const draw = () => {
      const mx = Math.max(1, ...counts);
      const bars = counts.map((c, i) => {
        const bh = (c / mx) * 102, x = 42 + i * 33;
        return `<rect x="${x}" y="${158-bh}" width="26" height="${bh}" rx="3" fill="${nDice>=4?"#0F6B4E":(nDice===2?"#2563EB":"#D97706")}" opacity="0.88"/>
          <text x="${x+13}" y="172" text-anchor="middle" font-size="9" fill="${C.mut}">${(1+(i/12)*5).toFixed(1)}</text>`;
      }).join("");
      el.innerHTML = `<div class="viz-canvas">${svg(520, 192, `
        <text x="20" y="22" font-size="11.5" font-weight="700" fill="${C.pri}">Live ${nDice}-Dice Average · Rolls: ${rolls} (Peak → μ = 3.5!)</text>
        ${last.slice(0,5).map((v,i)=>drawDie(330 + i*36, 8, v)).join("")}
        <line x1="36" y1="158" x2="484" y2="158" stroke="${C.brd}" stroke-width="1.5"/>
        ${bars}
        <text x="260" y="187" text-anchor="middle" font-size="10" fill="${C.mut}">n=1 flat · n=2 triangle (sum 7 peaks!) · n=5 smooth Gaussian bell (CLT!)</text>
      `, "Animated Dice CLT Simulator")}</div>
      <div class="viz-controls">
        <div class="viz-btn-row">${[1,2,5].map((k)=>`<button class="btn btn-sm ${nDice===k?"btn-primary":""}" data-n="${k}">${k} ${k===1?"Die":"Dice"}</button>`).join("")}</div>
        <div class="viz-btn-row">
          <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Stop":"▶ Roll Live"}</button>
          <button class="btn btn-sm" data-p="b50">+50 Rolls</button>
          <button class="btn btn-sm btn-ghost" data-p="rst">Reset</button>
        </div>
      </div>`;
      el.querySelectorAll("[data-n]").forEach((b) => b.addEventListener("click", () => { stop(); nDice = Number(b.dataset.n); counts.fill(0); rolls = 0; last = Array(nDice).fill(3); draw(); }));
      el.querySelector("[data-p='b50']").addEventListener("click", () => { for(let i=0;i<50;i++) rollOnce(); draw(); });
      el.querySelector("[data-p='rst']").addEventListener("click", () => { stop(); counts.fill(0); rolls = 0; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        timer = trackTimer(setInterval(() => {
          if (!el.isConnected) { stop(); return; }
          rollOnce(); draw();
        }, 90));
      });
    };
    draw();
  };

  // Register all 10 flagship simulators cleanly at the front of CATALOG!
  const NEW_CAT = [
    ["sim_bayes_crowd", "PS", "100-Patient Bayes Clinic (PRO)", "Compare 5% rare disease vs 30% common side-by-side — watch false alarms shrink!", "ps-bayes"],
    ["sim_gd_race", "CO", "3-Marble GD Optimizer Race (PRO)", "Hit ▶ Race Marbles to watch Smooth vs Oscillating vs Diverging (η>2/L) live!", "co-opt-1d"],
    ["sim_eigen_warp", "LA", "Morphing Eigenvector Space (PRO)", "Hit ▶ Morph Space and watch Green/Amber eigenvectors stay pinned on laser tracks!", "la-eigen"],
    ["sim_pipe_realism", "GA", "Glass Tank & Alt-Hour Trap (PRO)", "Switch Together (15h) vs Alternate-Hour Trap (27h!) and hit ▶ Run!", "ga-arith"],
    ["sim_train_station", "GA", "Express Trains Crossing Lab (PRO)", "Compare Pole (L), Platform (L+P), Opposite (+v) & Same (−v) with headlights!", "ga-arith"],
    ["sim_btree_search", "DBMS", "Disk I/O Race: Scan vs B+ (PRO)", "Hit ▶ Race I/Os for 1M rows — watch B+ Tree finish in 3 hops vs 10,000!", "dbms-indexing"],
    ["sim_astar_maze", "AI", "BFS vs Greedy vs A* Maze (PRO)", "Run all 3 in the same walled maze — compare Expanded Nodes & optimality!", "ai-informed"],
    ["sim_dijk_neg", "PDSA", "Dijkstra Fail vs Bellman-Ford (PRO)", "Step through A→B (−6) to see Dijkstra lock the WRONG answer permanently!", "pdsa-shortest-path"],
    ["sim_svm_kernel", "ML", "SVM 2D→3D Kernel Trick Lift (PRO)", "Hit ▶ Animate 3D Lift to see a flat plane slice concentric rings at 100%!", "ml-svm"],
    ["sim_dice_clt", "PS", "Live Dice Roller → CLT Bell (PRO)", "Switch 1 Die → 2 Dice → 5 Dice and click +50 Rolls to watch the bell emerge!", "ps-clt"],
  ];

  NEW_CAT.slice().reverse().forEach((row) => CATALOG.unshift(row));
  GV.kinds = Object.keys(V);
  GV.destroyAll = destroyAll;
})();
