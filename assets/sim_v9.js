/* ==========================================================================
   GATE DA 2027 Studio v9 — 16 Additional Topic-Specific PRO Animated Sims
   Brings total to 70 Interactive Labs (26 PRO Realistic + 44 Core Smooth)
   Safe error boundary, rich gradients, Play/Pause/Step/Reset & Dark-Mode OK
   ========================================================================== */
(function () {
  "use strict";
  const GV = window.GATE_VISUALS;
  if (!GV || !GV._V) return;
  const V = GV._V;
  const C = GV._C;
  const CATALOG = GV.catalog;
  const timers = new Set();
  const track = (id) => { timers.add(id); return id; };
  const kill = (id) => { if (id) { clearInterval(id); timers.delete(id); } };
  const prevDestroy = GV.destroyAll || (() => {});
  GV.destroyAll = () => { prevDestroy(); timers.forEach((id) => clearInterval(id)); timers.clear(); };

  const svg = (w, h, inner, lbl) => `<svg viewBox="0 0 ${w} ${h}" class="viz-svg viz-svg-hd" role="img" aria-label="${lbl}">${inner}</svg>`;
  const erf = (x) => { const s = x >= 0 ? 1 : -1; x = Math.abs(x); const t = 1 / (1 + 0.3275911 * x); return s * (1 - (((((1.061405429*t - 1.453152027)*t) + 1.421413741)*t - 0.284496736)*t + 0.254829592)*t*Math.exp(-x*x)); };
  const ncdf = (z) => 0.5 * (1 + erf(z / Math.SQRT2));
  const npdf = (z) => Math.exp(-0.5 * z * z) / Math.sqrt(2 * Math.PI);
  const fact = (n) => { let r = 1; for (let i = 2; i <= n; i++) r *= i; return r; };

  // 1. PS: CONDITIONAL PROBABILITY TABLE SLICING
  V.sim_cond_prob = (el) => {
    let slice = "all"; // all | B | notB | A
    const T = { ab: 24, anb: 16, nab: 16, nanb: 44 }; // total 100
    const draw = () => {
      const box = (x, y, w, h, val, lbl, active, col) => `
        <rect x="${x}" y="${y}" width="${w}" height="${h}" rx="7" fill="${active?col:C.low}" opacity="${active?0.88:0.32}" stroke="${active?col:C.brd}" stroke-width="${active?2.2:1}"/>
        <text x="${x+w/2}" y="${y+h/2-2}" text-anchor="middle" font-size="16" font-weight="700" fill="${active?"#fff":C.mut}">${val}</text>
        <text x="${x+w/2}" y="${y+h/2+14}" text-anchor="middle" font-size="9.5" fill="${active?"#fff":C.fnt}">${lbl}</text>`;
      const msg = slice === "all" ? "Full Table (100): P(A)=40%, P(B)=40%, P(A∩B)=24%"
        : slice === "B" ? "Given B (40 rows left!): P(A|B) = 24 / 40 = 60.0%!"
        : slice === "notB" ? "Given ¬B (60 rows left!): P(A|¬B) = 16 / 60 = 26.7%!"
        : "Given A (40 rows left!): P(B|A) = 24 / 40 = 60.0% (denominator flipped!)";
      el.innerHTML = `<div class="viz-canvas">${svg(520, 185, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">${msg}</text>
        <text x="190" y="42" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.txt}">Event B (40)</text>
        <text x="350" y="42" text-anchor="middle" font-size="10.5" font-weight="700" fill="${C.txt}">Event ¬B (60)</text>
        <text x="82" y="82" text-anchor="end" font-size="10.5" font-weight="700" fill="${C.txt}">A (40)</text>
        <text x="82" y="140" text-anchor="end" font-size="10.5" font-weight="700" fill="${C.txt}">¬A (60)</text>
        ${box(120, 50, 140, 52, T.ab, "A ∩ B", slice==="all"||slice==="B"||slice==="A", "#0F6B4E")}
        ${box(274, 50, 152, 52, T.anb, "A ∩ ¬B", slice==="all"||slice==="notB"||slice==="A", "#2563EB")}
        ${box(120, 110, 140, 52, T.nab, "¬A ∩ B", slice==="all"||slice==="B", "#DC2626")}
        ${box(274, 110, 152, 52, T.nanb, "¬A ∩ ¬B", slice==="all"||slice==="notB", "#64748B")}
        <text x="260" y="178" text-anchor="middle" font-size="9.8" fill="${C.mut}">Conditioning throws away faded rows and re-normalizes over the bright universe!</text>
      `, "Conditional Probability Table Slice")}</div>
      <div class="viz-controls"><div class="viz-btn-row">
        ${[["all","Full Space"],["B","Given B (P(A|B))"],["notB","Given ¬B"],["A","Given A (P(B|A))"]].map(([k,l])=>`<button class="btn btn-sm ${slice===k?"btn-primary":""}" data-m="${k}">${l}</button>`).join("")}
      </div></div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { slice = b.dataset.m; draw(); }));
    };
    draw();
  };

  // 2. PS: ANIMATED POISSON RAINDROPS & WINDOW SCALING
  V.sim_poisson_rain = (el) => {
    let lam = 2.0, win = 1, drops = [], t = 0, timer = null;
    const stop = () => { kill(timer); timer = null; };
    const spawn = () => {
      drops = [];
      const eff = lam * win;
      for (let i = 0; i < Math.min(28, Math.round(eff * 1.4 + 2)); i++) {
        drops.push([54 + Math.random() * 182, 48 + Math.random() * 102, 2 + Math.random() * 2.5]);
      }
    };
    spawn();
    const draw = () => {
      const eff = lam * win;
      const bars = Array.from({ length: 11 }, (_, k) => Math.exp(-eff) * Math.pow(eff, k) / fact(k));
      const mx = Math.max(0.05, ...bars) * 1.15;
      const barSvg = bars.map((p, k) => {
        const bh = (p / mx) * 98, x = 266 + k * 21;
        return `<rect x="${x}" y="${152-bh}" width="17" height="${bh}" rx="2" fill="${Math.abs(k-eff)<0.8?"#DC2626":"#2563EB"}" opacity="0.88"/>
          <text x="${x+8.5}" y="164" text-anchor="middle" font-size="8.8" fill="${C.mut}">${k}</text>`;
      }).join("");
      const dSvg = drops.map(([x,y,r]) => `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r.toFixed(1)}" fill="#0284C7" opacity="0.72"/>`).join("");
      el.innerHTML = `<div class="viz-canvas">${svg(520, 184, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">Rate λ=${lam.toFixed(1)}/hr × ${win}h → λ_eff=${eff.toFixed(1)} (Mean = Var = ${eff.toFixed(1)}!)</text>
        <rect x="44" y="40" width="202" height="118" rx="8" fill="#E0F2FE" stroke="#0284C7" stroke-width="2" opacity="0.85"/>
        ${dSvg}<text x="145" y="172" text-anchor="middle" font-size="9.8" fill="${C.mut}">1 Tile Window (P(0) = e^{−λ_eff} = ${(Math.exp(-eff)).toFixed(3)})</text>
        <line x1="262" y1="152" x2="500" y2="152" stroke="${C.brd}"/>${barSvg}
        <text x="380" y="44" text-anchor="middle" font-size="10" font-weight="700" fill="${C.pri}">PMF P(X=k)</text>
      `, "Poisson Raindrop Window Scaling")}</div>
      <div class="viz-controls">
        <label>Rate λ/hr: <b>${lam.toFixed(1)}</b> <input type="range" min="5" max="40" step="5" value="${Math.round(lam*10)}" data-k="l"/></label>
        <div class="viz-btn-row">${[1,2,3].map((w)=>`<button class="btn btn-sm ${win===w?"btn-primary":""}" data-w="${w}">${w}h Window</button>`).join("")}
          <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Stop":"▶ Rain"}</button>
        </div>
      </div>`;
      el.querySelector("[data-k='l']").addEventListener("input", (e) => { lam = Number(e.target.value)/10; spawn(); draw(); });
      el.querySelectorAll("[data-w]").forEach((b) => b.addEventListener("click", () => { win = Number(b.dataset.w); spawn(); draw(); }));
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        timer = track(setInterval(() => { if (!el.isConnected) { stop(); return; } t++; spawn(); draw(); }, 450));
        draw();
      });
    };
    draw();
  };

  // 3. PS: INTERACTIVE NORMAL BELL Z-SCORE SHADER (68-95-99.7%!)
  V.sim_normal_z = (el) => {
    let z1 = -1.0, z2 = 1.0;
    const draw = () => {
      const lo = Math.min(z1, z2), hi = Math.max(z1, z2);
      const area = ncdf(hi) - ncdf(lo);
      const sx = (z) => 38 + ((z + 4) / 8) * 444;
      const sy = (y) => 152 - (y / 0.42) * 116;
      let line = "", shade = `M${sx(lo)},152 `;
      for (let i = 0; i <= 100; i++) {
        const z = -4 + 8 * (i / 100);
        line += `${i?"L":"M"}${sx(z).toFixed(1)},${sy(npdf(z)).toFixed(1)}`;
        if (z >= lo && z <= hi) shade += `L${sx(z).toFixed(1)},${sy(npdf(z)).toFixed(1)} `;
      }
      shade += `L${sx(hi)},152 Z`;
      el.innerHTML = `<div class="viz-canvas">${svg(520, 184, `
        <text x="260" y="20" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">P(${lo.toFixed(1)} ≤ Z ≤ ${hi.toFixed(1)}) = ${(area*100).toFixed(2)}% · ±1σ=68.3% · ±2σ=95.4% · ±3σ=99.7%</text>
        <path d="${shade}" fill="#0F6B4E" opacity="0.34"/>
        <path d="${line}" fill="none" stroke="${C.pri}" stroke-width="2.6"/>
        <line x1="38" y1="152" x2="482" y2="152" stroke="${C.brd}" stroke-width="1.5"/>
        ${[-3,-2,-1,0,1,2,3].map((k)=>`<line x1="${sx(k)}" y1="148" x2="${sx(k)}" y2="156" stroke="${C.mut}"/><text x="${sx(k)}" y="168" text-anchor="middle" font-size="9.8" fill="${C.mut}">${k===0?"0":(k>0?"+":"")+k+"σ"}</text>`).join("")}
      `, "Normal Distribution Z-Score Area")}</div>
      <div class="viz-controls">
        <label>z₁: <b>${z1.toFixed(1)}</b> <input type="range" min="-35" max="30" step="5" value="${Math.round(z1*10)}" data-k="z1"/></label>
        <label>z₂: <b>${z2.toFixed(1)}</b> <input type="range" min="-30" max="35" step="5" value="${Math.round(z2*10)}" data-k="z2"/></label>
        <div class="viz-btn-row">${[[1,"±1σ"],[2,"±2σ"],[3,"±3σ"]].map(([k,l])=>`<button class="btn btn-sm btn-secondary" data-m="${k}">${l}</button>`).join("")}</div>
      </div>`;
      el.querySelector("[data-k='z1']").addEventListener("input", (e) => { z1 = Number(e.target.value)/10; draw(); });
      el.querySelector("[data-k='z2']").addEventListener("input", (e) => { z2 = Number(e.target.value)/10; draw(); });
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { const k = Number(b.dataset.m); z1 = -k; z2 = k; draw(); }));
    };
    draw();
  };

  // 4. LA: FLASHLIGHT SHADOW PROJECTION & PYTHAGORAS ERROR
  V.sim_proj_shadow = (el) => {
    let deg = 48;
    const draw = () => {
      const th = (deg * Math.PI) / 180;
      const ox = 110, oy = 152, len = 135;
      const bx = ox + len * Math.cos(th), by = oy - len * Math.sin(th);
      el.innerHTML = `<div class="viz-canvas">${svg(520, 190, `
        <text x="260" y="20" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">Flashlight Beam: Shadow ||p||=${Math.cos(th).toFixed(2)} · ⊥ Error ||e||=${Math.sin(th).toFixed(2)} (||p||²+||e||²=1.00)</text>
        <polygon points="${bx-12},34 ${bx+12},34 ${bx+28},${oy} ${bx-28},${oy}" fill="#FEF08A" opacity="0.22"/>
        <circle cx="${bx}" cy="34" r="9" fill="#F59E0B"/>
        <line x1="60" y1="${oy}" x2="450" y2="${oy}" stroke="#475569" stroke-width="3"/>
        <line x1="${ox}" y1="${oy}" x2="${bx}" y2="${oy}" stroke="#0F6B4E" stroke-width="5"/>
        <line x1="${bx}" y1="${oy}" x2="${bx}" y2="${by}" stroke="#DC2626" stroke-width="2.4" stroke-dasharray="5,3"/>
        <line x1="${ox}" y1="${oy}" x2="${bx}" y2="${by}" stroke="#2563EB" stroke-width="3"/>
        <rect x="${bx-9}" y="${oy-9}" width="9" height="9" fill="none" stroke="#0F6B4E" stroke-width="1.6"/>
        <text x="${(ox+bx)/2}" y="${oy+18}" text-anchor="middle" font-size="11" font-weight="700" fill="#0F6B4E">Shadow p = Pb</text>
        <text x="${bx+12}" y="${(oy+by)/2}" font-size="10.5" font-weight="700" fill="#DC2626">e = (I−P)b ⊥ desk</text>
      `, "Flashlight Projection Shadow")}</div>
      <div class="viz-controls"><label>Vector Angle θ: <b>${deg}°</b> <input type="range" min="10" max="82" value="${deg}" data-k="d"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { deg = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 5. LA: SVD RANK-k COMPRESSION & ECKART-YOUNG ERROR
  V.sim_svd_compress = (el) => {
    let k = 1;
    const sigs = [42, 18, 9, 4, 2, 0.8];
    const tot2 = sigs.reduce((a, s) => a + s * s, 0);
    const draw = () => {
      const kept2 = sigs.slice(0, k).reduce((a, s) => a + s * s, 0);
      const evr = (100 * kept2) / tot2;
      const errF = Math.sqrt(Math.max(0, tot2 - kept2));
      const err2 = k < sigs.length ? sigs[k] : 0;
      const bars = sigs.map((s, i) => {
        const bh = (s / 45) * 98, x = 58 + i * 38;
        const on = i < k;
        return `<rect x="${x}" y="${148-bh}" width="26" height="${bh}" rx="3" fill="${on?"#0F6B4E":"#94A3B8"}" opacity="${on?0.9:0.4}"/>
          <text x="${x+13}" y="${144-bh}" text-anchor="middle" font-size="9.2" font-weight="700" fill="${C.txt}">${s}</text>
          <text x="${x+13}" y="162" text-anchor="middle" font-size="9.5" fill="${C.mut}">σ${i+1}</text>`;
      }).join("");
      // Pixel fidelity preview block
      const blur = Math.max(0, 6 - k);
      const cellS = 14;
      let grid = "";
      for (let r = 0; r < 6; r++) for (let c = 0; c < 6; c++) {
        const v = Math.round(60 + 180 * Math.abs(Math.sin((r + c * 0.5) / (1 + blur * 0.45))));
        grid += `<rect x="${340+c*cellS}" y="${58+r*cellS}" width="${cellS-1}" height="${cellS-1}" rx="2" fill="rgb(${Math.round(v*0.2)},${Math.round(v*0.5)},${v})"/>`;
      }
      el.innerHTML = `<div class="viz-canvas">${svg(520, 186, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">Rank-${k} SVD Keep: ${evr.toFixed(1)}% energy · ||A−A_k||₂=${err2} · ||A−A_k||_F=${errF.toFixed(2)}</text>
        <line x1="48" y1="148" x2="290" y2="148" stroke="${C.brd}"/>${bars}${grid}
        <text x="382" y="158" text-anchor="middle" font-size="9.8" font-weight="700" fill="${C.pri}">Approx A_${k} (Top ${k})</text>
        <text x="260" y="179" text-anchor="middle" font-size="9.8" fill="${C.mut}">Eckart–Young: green singular values kept, gray dropped → exact Frobenius error!</text>
      `, "SVD Low-Rank Compression")}</div>
      <div class="viz-controls"><label>Keep Rank k: <b>${k}</b> / 6 <input type="range" min="1" max="6" value="${k}" data-k="k"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { k = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 6. CO: ANIMATED TAYLOR POLYNOMIAL MORPH (sin / cos / exp)
  V.sim_taylor_morph = (el) => {
    let fn = "sin", deg = 1, timer = null;
    const stop = () => { kill(timer); timer = null; };
    const draw = () => {
      const real = (x) => fn === "sin" ? Math.sin(x) : (fn === "cos" ? Math.cos(x) : Math.exp(x));
      const tay = (x) => {
        let s = 0;
        for (let k = 0; k <= deg; k++) {
          if (fn === "exp") s += Math.pow(x, k) / fact(k);
          else if (fn === "sin" && k % 2 === 1) s += Math.pow(-1, (k - 1) / 2) * Math.pow(x, k) / fact(k);
          else if (fn === "cos" && k % 2 === 0) s += Math.pow(-1, k / 2) * Math.pow(x, k) / fact(k);
        }
        return s;
      };
      const sx = (x) => 36 + ((x + 4.2) / 8.4) * 448;
      const ymin = fn === "exp" ? -1 : -2.2, ymax = fn === "exp" ? 10 : 2.2;
      const sy = (y) => 152 - ((Math.max(ymin - 1, Math.min(ymax + 1, y)) - ymin) / (ymax - ymin)) * 120;
      let d1 = "", d2 = "";
      for (let i = 0; i <= 100; i++) {
        const x = -4.2 + 8.4 * (i / 100);
        d1 += `${i?"L":"M"}${sx(x).toFixed(1)},${sy(real(x)).toFixed(1)}`;
        d2 += `${i?"L":"M"}${sx(x).toFixed(1)},${sy(tay(x)).toFixed(1)}`;
      }
      el.innerHTML = `<div class="viz-canvas">${svg(520, 180, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">Solid: ${fn}(x) · Dashed Orange: Taylor Degree ≤ ${deg} (coeff = f⁽ᵏ⁾(0)/k!)</text>
        <line x1="36" y1="${sy(0)}" x2="484" y2="${sy(0)}" stroke="${C.brd}"/>
        <line x1="${sx(0)}" y1="28" x2="${sx(0)}" y2="156" stroke="${C.brd}"/>
        <path d="${d1}" fill="none" stroke="${C.pri}" stroke-width="2.5"/>
        <path d="${d2}" fill="none" stroke="#DC2626" stroke-width="2.2" stroke-dasharray="6,4"/>
        <circle cx="${sx(0)}" cy="${sy(real(0))}" r="5" fill="#0F6B4E"/>
        <text x="260" y="172" text-anchor="middle" font-size="10" fill="${C.mut}">Watch degree grow from 1 → 9 as the dashed clone hugs further outward from x₀=0!</text>
      `, "Taylor Polynomial Morph")}</div>
      <div class="viz-controls">
        <div class="viz-btn-row">${["sin","cos","exp"].map((k)=>`<button class="btn btn-sm ${fn===k?"btn-primary":""}" data-m="${k}">${k}(x)</button>`).join("")}
          <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Pause":"▶ Animate 1→9"}</button>
        </div>
        <label>Degree: <b>${deg}</b> <input type="range" min="1" max="9" value="${deg}" data-k="d"/></label>
      </div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { fn = b.dataset.m; deg = 1; stop(); draw(); }));
      el.querySelector("[data-k='d']").addEventListener("input", (e) => { stop(); deg = Number(e.target.value); draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        deg = 1; draw();
        timer = track(setInterval(() => { if (!el.isConnected) { stop(); return; } deg++; if (deg > 9) { deg = 9; stop(); } draw(); }, 520));
      });
    };
    draw();
  };

  // 7. PDSA: ANIMATED PYTHON RECURSION CALL-STACK (fib(4) = 9 calls!)
  V.sim_python_stack = (el) => {
    const seq = [
      { stk:["f(4)"], cnt:1, msg:"Call f(4)" },
      { stk:["f(4)","f(3)"], cnt:2, msg:"f(4) calls f(3)" },
      { stk:["f(4)","f(3)","f(2)"], cnt:3, msg:"f(3) calls f(2)" },
      { stk:["f(4)","f(3)","f(2)","f(1)=1"], cnt:4, msg:"Base case f(1) returns 1" },
      { stk:["f(4)","f(3)","f(2)","f(0)=0"], cnt:5, msg:"Base case f(0) returns 0 → f(2)=1" },
      { stk:["f(4)","f(3)","f(1)=1"], cnt:6, msg:"f(3) calls f(1)=1 → f(3)=2" },
      { stk:["f(4)","f(2)"], cnt:7, msg:"f(4) calls f(2) (recomputed!)" },
      { stk:["f(4)","f(2)","f(1)=1"], cnt:8, msg:"f(2) calls f(1)=1" },
      { stk:["f(4)","f(2)","f(0)=0"], cnt:9, msg:"f(2) calls f(0)=0 → f(4) returns 3! (9 total calls!)" },
    ];
    let step = 0, timer = null;
    const stop = () => { kill(timer); timer = null; };
    const draw = () => {
      const f = seq[step];
      const frames = f.stk.map((s, i) => {
        const y = 142 - i * 31;
        return `<rect x="165" y="${y}" width="190" height="27" rx="5" fill="${i===f.stk.length-1?"#2563EB":C.priTint}" stroke="#2563EB" stroke-width="1.5"/>
          <text x="260" y="${y+17}" text-anchor="middle" font-size="11.5" font-weight="700" fill="${i===f.stk.length-1?"#fff":C.pri}">${s}</text>`;
      }).join("");
      el.innerHTML = `<div class="viz-canvas">${svg(520, 190, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">Step ${step+1}/9: ${f.msg}</text>
        ${frames}
        <text x="260" y="182" text-anchor="middle" font-size="10.2" font-weight="700" fill="#DC2626">Total Activations = ${f.cnt} · Stack Depth = ${f.stk.length} (Notice: return 3 ≠ 9 calls!)</text>
      `, "Python Recursion Call Stack")}</div>
      <div class="viz-controls"><div class="viz-btn-row">
        <button class="btn btn-sm" data-p="prev" ${step===0?"disabled":""}>← Prev</button>
        <button class="btn btn-sm btn-primary" data-p="next" ${step===seq.length-1?"disabled":""}>Step →</button>
        <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Pause":"▶ Play Trace"}</button>
        <button class="btn btn-sm btn-ghost" data-p="rst">Reset</button>
      </div></div>`;
      el.querySelector("[data-p='prev']").addEventListener("click", () => { stop(); step = Math.max(0, step-1); draw(); });
      el.querySelector("[data-p='next']").addEventListener("click", () => { stop(); step = Math.min(seq.length-1, step+1); draw(); });
      el.querySelector("[data-p='rst']").addEventListener("click", () => { stop(); step = 0; draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        if (step >= seq.length - 1) step = 0;
        timer = track(setInterval(() => { if (!el.isConnected) { stop(); return; } step++; if (step >= seq.length - 1) { step = seq.length - 1; stop(); } draw(); }, 650));
        draw();
      });
    };
    draw();
  };

  // 8. PDSA: HASH TABLE LINEAR PROBING & TOMBSTONE TRAP
  V.sim_hash_probe = (el) => {
    let table = [null, 15, 22, "DEL", 18, null, null]; // size 7
    let msg = "h(x) = x mod 7 · Slot 3 has TOMBSTONE ('DEL') so search(18) keeps probing!";
    let hi = 4;
    const draw = () => {
      const cells = table.map((v, i) => {
        const x = 52 + i * 60;
        const fill = i===hi ? "#FEF08A" : (v==="DEL"?"#FEE2E2":(v!==null?"#DCFCE7":C.low));
        const txt = v === null ? "EMPTY" : (v === "DEL" ? "DEL" : String(v));
        return `<rect x="${x}" y="68" width="54" height="44" rx="6" fill="${fill}" stroke="${i===hi?"#D97706":C.pri}" stroke-width="${i===hi?2.5:1.5}"/>
          <text x="${x+27}" y="58" text-anchor="middle" font-size="10" fill="${C.mut}">[${i}]</text>
          <text x="${x+27}" y="94" text-anchor="middle" font-size="11" font-weight="700" fill="${v==="DEL"?"#DC2626":C.pri}">${txt}</text>`;
      }).join("");
      el.innerHTML = `<div class="viz-canvas">${svg(520, 150, `
        <text x="260" y="22" text-anchor="middle" font-size="10.8" font-weight="700" fill="${C.pri}">${msg}</text>
        ${cells}
        <text x="260" y="136" text-anchor="middle" font-size="9.8" fill="${C.mut}">Never overwrite deleted slot with EMPTY — linear probe would terminate early and miss 18!</text>
      `, "Hash Table Linear Probing")}</div>
      <div class="viz-controls"><div class="viz-btn-row">
        <button class="btn btn-sm btn-primary" data-a="ins29">Insert 29 (29%7=1)</button>
        <button class="btn btn-sm" data-a="find18">Search 18 (18%7=4)</button>
        <button class="btn btn-sm btn-secondary" data-a="del15">Delete 15 → DEL</button>
        <button class="btn btn-sm btn-ghost" data-a="rst">Reset</button>
      </div></div>`;
      el.querySelector("[data-a='ins29']").addEventListener("click", () => {
        let i = 29 % 7, steps = 0;
        while (table[i] !== null && table[i] !== "DEL" && steps < 7) { i = (i + 1) % 7; steps++; }
        if (steps < 7) { table[i] = 29; hi = i; msg = `Inserted 29 at slot [${i}] (${steps} collision hops; reuses DEL!)`; }
        else msg = "Table full!";
        draw();
      });
      el.querySelector("[data-a='find18']").addEventListener("click", () => {
        let i = 18 % 7, steps = 0;
        while (table[i] !== null && steps < 7) { if (table[i] === 18) { hi = i; msg = `Found 18 at [${i}] in ${steps+1} probe(s) (jumped over DEL!)`; break; } i = (i+1)%7; steps++; }
        draw();
      });
      el.querySelector("[data-a='del15']").addEventListener("click", () => {
        const idx = table.indexOf(15);
        if (idx >= 0) { table[idx] = "DEL"; hi = idx; msg = `Marked [${idx}] as TOMBSTONE ('DEL') — keeps probe chain intact!`; }
        draw();
      });
      el.querySelector("[data-a='rst']").addEventListener("click", () => { table = [null, 15, 22, "DEL", 18, null, null]; hi = 4; msg = "Reset! Slot [3] holds DEL tombstone."; draw(); });
    };
    draw();
  };

  // 9. PDSA: LIVE SORTING COMPARISON RACE (ALMOST-SORTED vs REVERSED!)
  V.sim_sort_race = (el) => {
    let input = "almost";
    const data = {
      almost: { lbl: "Almost Sorted [1,2,3,5,4,6,7,8]", ins: 8, bub: 14, sel: 28, mrg: 15 },
      sorted: { lbl: "Already Sorted [1..8]", ins: 7, bub: 7, sel: 28, mrg: 13 },
      rev: { lbl: "Reverse Sorted [8..1]", ins: 28, bub: 28, sel: 28, mrg: 16 },
    };
    const draw = () => {
      const d = data[input];
      const bar = (y, name, comps, col, note) => `
        <text x="26" y="${y+14}" font-size="11" font-weight="700" fill="${col}">${name}</text>
        <rect x="165" y="${y}" width="250" height="20" rx="5" fill="${C.low}" stroke="${C.brd}"/>
        <rect x="165" y="${y}" width="${((comps/28)*250).toFixed(1)}" height="20" rx="5" fill="${col}" opacity="0.88"/>
        <text x="424" y="${y+14}" font-size="10.5" font-weight="700" fill="${C.txt}">${comps} comps · ${note}</text>`;
      el.innerHTML = `<div class="viz-canvas">${svg(520, 178, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">Comparisons Race — ${d.lbl}</text>
        ${bar(40, "Insertion Sort", d.ins, "#0F6B4E", d.ins<=8?"KING! O(n)":"O(n²)")}
        ${bar(74, "Bubble (early-exit)", d.bub, "#2563EB", d.bub<=7?"O(n)":"O(n²)")}
        ${bar(108, "Selection Sort", d.sel, "#DC2626", "ALWAYS n(n−1)/2!")}
        ${bar(142, "Mergesort", d.mrg, "#D97706", "Always Θ(n log n)")}
      `, "Sorting Comparisons Race")}</div>
      <div class="viz-controls"><div class="viz-btn-row">
        ${[["almost","Almost Sorted"],["sorted","Already Sorted"],["rev","Reversed Worst"]].map(([k,l])=>`<button class="btn btn-sm ${input===k?"btn-primary":""}" data-m="${k}">${l}</button>`).join("")}
      </div></div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { input = b.dataset.m; draw(); }));
    };
    draw();
  };

  // 10. DBMS: INTERACTIVE SQL 3-VALUED NULL & NOT IN WIPEOUT
  V.sim_sql_null = (el) => {
    let hasNull = true;
    const draw = () => {
      const emp = hasNull ? "[10, 20, NULL]" : "[10, 20]";
      const notIn = hasNull ? "0 ROWS! (UNKNOWN wipes all!)" : "[30] (1 row returned ✓)";
      const notEx = "[30] (1 row returned ✓ — IMMUNE!)";
      el.innerHTML = `<div class="viz-canvas">${svg(520, 172, `
        <text x="260" y="22" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">Dept = [10, 20, 30] &nbsp;|&nbsp; Emp.did = ${emp}</text>
        <rect x="26" y="42" width="224" height="100" rx="8" fill="${hasNull?"#FEE2E2":"#DCFCE7"}" stroke="${hasNull?"#DC2626":"#0F6B4E"}" stroke-width="2"/>
        <text x="138" y="64" text-anchor="middle" font-size="11" font-weight="700" fill="${hasNull?"#DC2626":"#0F6B4E"}">WHERE did NOT IN (Emp.did)</text>
        <text x="138" y="92" text-anchor="middle" font-size="12.5" font-weight="700" fill="${C.txt}">${notIn}</text>
        <text x="138" y="118" text-anchor="middle" font-size="9.5" fill="${C.mut}">${hasNull?"30 != NULL → UNKNOWN → dropped!":"Clean 2-value FALSE/TRUE works"}</text>
        <rect x="270" y="42" width="224" height="100" rx="8" fill="#DCFCE7" stroke="#0F6B4E" stroke-width="2"/>
        <text x="382" y="64" text-anchor="middle" font-size="11" font-weight="700" fill="#0F6B4E">WHERE NOT EXISTS (...)</text>
        <text x="382" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="${C.txt}">${notEx}</text>
        <text x="382" y="118" text-anchor="middle" font-size="9.5" fill="${C.mut}">EXISTS checks row presence, never NULL=x</text>
        <text x="260" y="162" text-anchor="middle" font-size="10" fill="${C.mut}">3-Valued SQL: TRUE, FALSE, UNKNOWN — NULL = NULL evaluates to UNKNOWN!</text>
      `, "SQL NULL NOT IN Wipeout")}</div>
      <div class="viz-controls"><div class="viz-btn-row">
        <button class="btn btn-sm ${hasNull?"btn-primary":""}" data-m="1">Include 1 NULL in Emp</button>
        <button class="btn btn-sm ${!hasNull?"btn-primary":""}" data-m="0">Remove NULL</button>
      </div></div>`;
      el.querySelectorAll("[data-m]").forEach((b) => b.addEventListener("click", () => { hasNull = b.dataset.m === "1"; draw(); }));
    };
    draw();
  };

  // 11. DBMS: OLAP CUBE vs FULL ROLLUP vs PARTIAL ROLLUP ROW COUNTER
  V.sim_olap_rollup = (el) => {
    let a = 2, b = 3, c = 4;
    const draw = () => {
      const cube = (a+1)*(b+1)*(c+1);
      const roll = a*b*c + a*b + a + 1;
      const part = a*b*c + a*b + a;
      const mx = cube;
      const row = (y, lbl, val, col, eq) => `
        <text x="26" y="${y+14}" font-size="10.8" font-weight="700" fill="${col}">${lbl}</text>
        <rect x="195" y="${y}" width="${Math.max(8, (val/mx)*230).toFixed(1)}" height="20" rx="4" fill="${col}" opacity="0.88"/>
        <text x="434" y="${y+14}" font-size="11" font-weight="700" fill="${C.txt}">${val} rows (${eq})</text>`;
      el.innerHTML = `<div class="viz-canvas">${svg(520, 166, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">Cardinalities: |A|=${a}, |B|=${b}, |C|=${c} (all combos present, no NULLs)</text>
        ${row(42, "CUBE(A, B, C)", cube, "#DC2626", "Π(|Dᵢ|+1)")}
        ${row(78, "ROLLUP(A, B, C)", roll, "#2563EB", "abc+ab+a+1")}
        ${row(114, "A, ROLLUP(B, C)", part, "#0F6B4E", "no grand total!")}
        <text x="260" y="154" text-anchor="middle" font-size="9.8" fill="${C.mut}">Partial ROLLUP drops the single grand-total row → ${roll} − 1 = ${part} rows!</text>
      `, "OLAP CUBE vs ROLLUP Counter")}</div>
      <div class="viz-controls">
        <label>|A|: <b>${a}</b> <input type="range" min="2" max="5" value="${a}" data-k="a"/></label>
        <label>|B|: <b>${b}</b> <input type="range" min="2" max="5" value="${b}" data-k="b"/></label>
        <label>|C|: <b>${c}</b> <input type="range" min="2" max="5" value="${c}" data-k="c"/></label>
      </div>`;
      el.querySelectorAll("input").forEach((inp) => inp.addEventListener("input", () => {
        if (inp.dataset.k==="a") a=Number(inp.value);
        if (inp.dataset.k==="b") b=Number(inp.value);
        if (inp.dataset.k==="c") c=Number(inp.value);
        draw();
      }));
    };
    draw();
  };

  // 12. ML: LASSO (L1) vs RIDGE (L2) PENALTY SHRINKAGE PATH (λ: 0 → 5!)
  V.sim_lasso_race = (el) => {
    let lam = 1.5;
    const wOls = 3.0;
    const draw = () => {
      const wL1 = Math.max(0, wOls - lam);
      const wL2 = wOls / (1 + lam);
      const sx = (l) => 48 + (l / 5) * 432;
      const sy = (w) => 148 - (w / 3.4) * 112;
      let p1 = "", p2 = "";
      for (let i = 0; i <= 50; i++) {
        const l = i / 10;
        p1 += `${i?"L":"M"}${sx(l).toFixed(1)},${sy(Math.max(0, wOls-l)).toFixed(1)}`;
        p2 += `${i?"L":"M"}${sx(l).toFixed(1)},${sy(wOls/(1+l)).toFixed(1)}`;
      }
      el.innerHTML = `<div class="viz-canvas">${svg(520, 180, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">w_OLS = 3.0, λ = ${lam.toFixed(1)} → Lasso w* = ${wL1.toFixed(2)} ${wL1===0?"(EXACT 0!)":""} · Ridge w* = ${wL2.toFixed(2)}</text>
        <line x1="48" y1="148" x2="480" y2="148" stroke="${C.brd}" stroke-width="1.5"/>
        <line x1="48" y1="28" x2="48" y2="148" stroke="${C.brd}" stroke-width="1.5"/>
        <path d="${p1}" fill="none" stroke="#0F6B4E" stroke-width="2.6"/>
        <path d="${p2}" fill="none" stroke="#2563EB" stroke-width="2.6" stroke-dasharray="5,3"/>
        <line x1="${sx(lam)}" y1="28" x2="${sx(lam)}" y2="148" stroke="#DC2626" stroke-width="1.6" stroke-dasharray="3,2"/>
        <circle cx="${sx(lam)}" cy="${sy(wL1)}" r="6" fill="#0F6B4E"/>
        <circle cx="${sx(lam)}" cy="${sy(wL2)}" r="6" fill="#2563EB"/>
        <text x="260" y="170" text-anchor="middle" font-size="10" fill="${C.mut}">Green = Lasso L₁ (hits exact 0 at λ ≥ |w_OLS|=3!) · Blue = Ridge L₂ (never exact 0!)</text>
      `, "Lasso vs Ridge Shrinkage Path")}</div>
      <div class="viz-controls"><label>Penalty λ: <b>${lam.toFixed(1)}</b> <input type="range" min="0" max="50" value="${Math.round(lam*10)}" data-k="l"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { lam = Number(e.target.value)/10; draw(); });
    };
    draw();
  };

  // 13. ML: INTERACTIVE DECISION TREE SPLIT THRESHOLD (INFORMATION GAIN!)
  V.sim_tree_split = (el) => {
    let thr = 5;
    // Classes: 0=red, 1=green at x=1..10
    const pts = [[1,0],[2,0],[3,0],[4,0],[5,1],[6,1],[7,0],[8,1],[9,1],[10,1]];
    const ent = (arr) => {
      if (!arr.length) return 0;
      const p = arr.filter((x) => x[1]===1).length / arr.length;
      if (p===0||p===1) return 0;
      return -(p*Math.log2(p)+(1-p)*Math.log2(1-p));
    };
    const draw = () => {
      const L = pts.filter((p) => p[0] <= thr), R = pts.filter((p) => p[0] > thr);
      const hP = ent(pts);
      const hAfter = (L.length/pts.length)*ent(L) + (R.length/pts.length)*ent(R);
      const ig = hP - hAfter;
      const sx = (x) => 40 + ((x - 0.5) / 10) * 440;
      const dots = pts.map(([x,c]) => `<circle cx="${sx(x)}" cy="92" r="11" fill="${c?"#0F6B4E":"#DC2626"}" stroke="#fff" stroke-width="1.5"/>
        <text x="${sx(x)}" y="96" text-anchor="middle" font-size="10" font-weight="700" fill="#fff">${x}</text>`).join("");
      el.innerHTML = `<div class="viz-canvas">${svg(520, 166, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">Split x ≤ ${thr}: IG = ${ig.toFixed(3)} bits (Parent H=${hP.toFixed(2)} → After=${hAfter.toFixed(2)})</text>
        <rect x="30" y="54" width="${sx(thr+0.5)-30}" height="74" rx="6" fill="#FEE2E2" opacity="0.45"/>
        <rect x="${sx(thr+0.5)}" y="54" width="${490-sx(thr+0.5)}" height="74" rx="6" fill="#DCFCE7" opacity="0.45"/>
        <line x1="${sx(thr+0.5)}" y1="42" x2="${sx(thr+0.5)}" y2="140" stroke="#2563EB" stroke-width="2.6" stroke-dasharray="5,3"/>
        ${dots}
        <text x="260" y="154" text-anchor="middle" font-size="10" fill="${C.mut}">Left H=${ent(L).toFixed(2)} (${L.length} pts) · Right H=${ent(R).toFixed(2)} (${R.length} pts) — Best split at x ≤ 4!</text>
      `, "Decision Tree Split Threshold")}</div>
      <div class="viz-controls"><label>Threshold x ≤ <b>${thr}</b> <input type="range" min="1" max="9" value="${thr}" data-k="t"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { thr = Number(e.target.value); draw(); });
    };
    draw();
  };

  // 14. ML: ANIMATED PCA ROTATING PROJECTION LAMP (MAX VAR = MIN SSE!)
  V.sim_pca_shadow = (el) => {
    const pts = [[-1.6,-0.9],[-1.1,-0.5],[-0.7,-0.5],[-0.2,-0.1],[0.3,0.3],[0.8,0.4],[1.2,0.8],[1.7,1.0]];
    let deg = 0, timer = null;
    const stop = () => { kill(timer); timer = null; };
    const draw = () => {
      const th = (deg * Math.PI) / 180, ux = Math.cos(th), uy = Math.sin(th);
      const cx = 260, cy = 98, sc = 70;
      let varP = 0, sse = 0, lines = "", dots = "";
      for (const [x,y] of pts) {
        const d = x*ux + y*uy; varP += d*d;
        const px = d*ux, py = d*uy; sse += (x-px)**2 + (y-py)**2;
        lines += `<line x1="${cx+x*sc}" y1="${cy-y*sc}" x2="${cx+px*sc}" y2="${cy-py*sc}" stroke="#DC2626" stroke-width="1.3" stroke-dasharray="3,2"/>`;
        dots += `<circle cx="${cx+x*sc}" cy="${cy-y*sc}" r="4.5" fill="#2563EB"/><circle cx="${cx+px*sc}" cy="${cy-py*sc}" r="3" fill="#0F6B4E"/>`;
      }
      el.innerHTML = `<div class="viz-canvas">${svg(520, 192, `
        <text x="260" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="${C.pri}">θ=${deg}° · Shadow Var = ${(varP/pts.length).toFixed(2)} · ⊥ Error SSE = ${(sse/pts.length).toFixed(2)} (Sum = 1.66 fixed!)</text>
        <line x1="${cx-ux*180}" y1="${cy+uy*180}" x2="${cx+ux*180}" y2="${cy-uy*180}" stroke="#0F6B4E" stroke-width="2.6"/>
        ${lines}${dots}
        <text x="260" y="182" text-anchor="middle" font-size="10" fill="${C.mut}">Watch θ≈31°: green shadow spread PEAKS while red perpendicular errors SHRINK to minimum!</text>
      `, "Animated PCA Axis Search")}</div>
      <div class="viz-controls">
        <button class="btn btn-sm btn-secondary" data-p="play">${timer?"❚❚ Stop":"▶ Auto-Sweep θ"}</button>
        <label>Axis θ: <b>${deg}°</b> <input type="range" min="0" max="175" value="${deg}" data-k="d"/></label>
      </div>`;
      el.querySelector("[data-k='d']").addEventListener("input", (e) => { stop(); deg = Number(e.target.value); draw(); });
      el.querySelector("[data-p='play']").addEventListener("click", () => {
        if (timer) { stop(); draw(); return; }
        timer = track(setInterval(() => { if (!el.isConnected) { stop(); return; } deg = (deg + 3) % 180; draw(); }, 55));
      });
    };
    draw();
  };

  // 15. AI: STEP-BY-STEP 3-PLY ALPHA-BETA LIVE SCISSORS
  V.sim_alphabeta_live = (el) => {
    const steps = [
      { msg:"Start at MAX root: α = −∞, β = +∞", cut:false, hi:0 },
      { msg:"Left MIN gets max(6,12)=12 & max(3,9)=9 → min=9 → sets root α = 9!", cut:false, hi:1 },
      { msg:"Right MIN reads first child = 4 → sets β = 4 ≤ α = 9!", cut:false, hi:2 },
      { msg:"✂ PRUNE [11, 8]! Because β (4) ≤ α (9), MAX never chooses right branch. Root = 9!", cut:true, hi:3 },
    ];
    let st = 0;
    const draw = () => {
      const f = steps[st];
      el.innerHTML = `<div class="viz-canvas">${svg(520, 192, `
        <text x="260" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="${f.cut?"#DC2626":C.pri}">${f.msg}</text>
        <line x1="260" y1="54" x2="140" y2="92" stroke="${C.pri}" stroke-width="2"/>
        <line x1="260" y1="54" x2="380" y2="92" stroke="${C.pri}" stroke-width="2"/>
        <line x1="140" y1="92" x2="80" y2="140" stroke="${C.pri}" stroke-width="2"/>
        <line x1="140" y1="92" x2="200" y2="140" stroke="${C.pri}" stroke-width="2"/>
        <line x1="380" y1="92" x2="320" y2="140" stroke="${C.pri}" stroke-width="2"/>
        <line x1="380" y1="92" x2="440" y2="140" stroke="${f.cut?"#DC2626":C.pri}" stroke-width="2.2" ${f.cut?'stroke-dasharray="5,4"':""}/>
        <rect x="218" y="34" width="84" height="24" rx="5" fill="#022448"/><text x="260" y="50" text-anchor="middle" font-size="10.5" fill="#fff" font-weight="700">MAX ${st>=1?"α=9":"α=−∞"}</text>
        <rect x="98" y="80" width="84" height="24" rx="5" fill="#DCFCE7" stroke="#0F6B4E"/><text x="140" y="96" text-anchor="middle" font-size="10" fill="#0F6B4E" font-weight="700">MIN: 9</text>
        <rect x="338" y="80" width="84" height="24" rx="5" fill="#FEE2E2" stroke="#DC2626"/><text x="380" y="96" text-anchor="middle" font-size="10" fill="#DC2626" font-weight="700">MIN ${st>=2?"β≤4":"β=+∞"}</text>
        ${[[80,"MAX[6,12]=12",st>=1],[200,"MAX[3,9]=9",st>=1],[320,"MAX[4,2]=4",st>=2],[440,f.cut?"✂ CUT!":"[11,8]",f.cut]].map(([x,t,on])=>`<rect x="${x-42}" y="136" width="84" height="26" rx="5" fill="${f.cut&&x===440?"#FEE2E2":(on?"#DBEAFE":C.low)}" stroke="${f.cut&&x===440?"#DC2626":C.brd}"/><text x="${x}" y="153" text-anchor="middle" font-size="9.8" font-weight="700" fill="${f.cut&&x===440?"#DC2626":C.txt}">${t}</text>`).join("")}
      `, "Alpha-Beta Live Stepper")}</div>
      <div class="viz-controls"><div class="viz-btn-row">
        <button class="btn btn-sm" data-p="prev" ${st===0?"disabled":""}>← Prev</button>
        <button class="btn btn-sm btn-primary" data-p="next" ${st===3?"disabled":""}>Step →</button>
        <button class="btn btn-sm btn-ghost" data-p="rst">Reset</button>
      </div></div>`;
      el.querySelector("[data-p='prev']").addEventListener("click", () => { st = Math.max(0, st-1); draw(); });
      el.querySelector("[data-p='next']").addEventListener("click", () => { st = Math.min(3, st+1); draw(); });
      el.querySelector("[data-p='rst']").addEventListener("click", () => { st = 0; draw(); });
    };
    draw();
  };

  // 16. GA: LIVE CLOCK ANGLE & MIRROR SIDE-BY-SIDE (11:60 - H:M!)
  V.sim_clock_race = (el) => {
    let mins = 260; // 4:20
    const clockSvg = (cx, cy, H, M, title) => {
      const aH = ((H % 12) * 30 + M * 0.5) * Math.PI / 180;
      const aM = (M * 6) * Math.PI / 180;
      return `<circle cx="${cx}" cy="${cy}" r="54" fill="${C.card}" stroke="${C.pri}" stroke-width="2.5"/>
        <line x1="${cx}" y1="${cy}" x2="${(cx+30*Math.sin(aH)).toFixed(1)}" y2="${(cy-30*Math.cos(aH)).toFixed(1)}" stroke="${C.pri}" stroke-width="4" stroke-linecap="round"/>
        <line x1="${cx}" y1="${cy}" x2="${(cx+44*Math.sin(aM)).toFixed(1)}" y2="${(cy-44*Math.cos(aM)).toFixed(1)}" stroke="#DC2626" stroke-width="2.5" stroke-linecap="round"/>
        <circle cx="${cx}" cy="${cy}" r="3.5" fill="${C.txt}"/>
        <text x="${cx}" y="${cy+72}" text-anchor="middle" font-size="11" font-weight="700" fill="${C.pri}">${title}: ${H}:${String(M).padStart(2,"0")}</text>`;
    };
    const draw = () => {
      const H = Math.floor(mins / 60) || 12, M = mins % 60;
      const rawA = Math.abs(30 * (H % 12) - 5.5 * M);
      const ang = Math.min(rawA, 360 - rawA);
      const mTot = (720 - (mins % 720)) % 720;
      const mH = Math.floor(mTot / 60) || 12, mM = mTot % 60;
      el.innerHTML = `<div class="viz-canvas">${svg(520, 186, `
        <text x="260" y="20" text-anchor="middle" font-size="11.5" font-weight="700" fill="${C.pri}">Smaller Angle = min(|30H−5.5M|, 360−θ) = ${ang.toFixed(1)}°</text>
        ${clockSvg(145, 92, H, M, "Real Clock")}
        <line x1="260" y1="36" x2="260" y2="154" stroke="${C.brd}" stroke-width="2" stroke-dasharray="5,4"/>
        <text x="260" y="170" text-anchor="middle" font-size="9.5" fill="${C.mut}">Mirror (11:60−t)</text>
        ${clockSvg(375, 92, mH, mM, "Mirror Image")}
      `, "Clock Angle and Mirror Side-by-Side")}</div>
      <div class="viz-controls"><label>Time: <b>${H}:${String(M).padStart(2,"0")}</b> <input type="range" min="0" max="715" step="5" value="${mins}" data-k="m"/></label></div>`;
      el.querySelector("input").addEventListener("input", (e) => { mins = Number(e.target.value); draw(); });
    };
    draw();
  };

  // Register 16 new PRO topic sims!
  const CAT9 = [
    ["sim_cond_prob", "PS", "Table-Slice Conditional Prob (PRO)", "Click 'Given B' vs 'Given A' to watch faded rows vanish and denominators flip!", "ps-joint-cond"],
    ["sim_poisson_rain", "PS", "Poisson Raindrops & Window (PRO)", "Switch 1h→3h window to see Mean=Var=λ_eff scale linearly while P(0) shrinks!", "ps-poisson"],
    ["sim_normal_z", "PS", "Normal Z-Score Bell Shader (PRO)", "Click ±1σ / ±2σ / ±3σ or slide z₁, z₂ to verify the 68-95-99.7% rule!", "ps-normal"],
    ["sim_proj_shadow", "LA", "Flashlight Projection Shadow (PRO)", "Drag θ from 10°→82° to verify shadow ||p||² + beam ||e||² = 1.00 always!", "la-projection"],
    ["sim_svd_compress", "LA", "SVD Low-Rank Compression (PRO)", "Slide rank k=1→6 to watch block image sharpen & Frobenius error drop!", "la-svd"],
    ["sim_taylor_morph", "CO", "Taylor Degree 1→9 Morph (PRO)", "Hit ▶ Animate 1→9 to watch polynomial clone hug sin/cos/exp further!", "co-taylor"],
    ["sim_python_stack", "PDSA", "Python Recursion Stack Trace (PRO)", "Play fib(4) to see return value (3) ≠ total recursive calls (9)!", "pdsa-python"],
    ["sim_hash_probe", "PDSA", "Hash Probing & Tombstone (PRO)", "Click Search 18 — see why 'DEL' tombstone stops early termination bugs!", "pdsa-hash"],
    ["sim_sort_race", "PDSA", "Sorting Comparisons Race (PRO)", "Toggle Almost Sorted vs Reversed — watch Insertion crush Selection 8 vs 28!", "pdsa-insertion"],
    ["sim_sql_null", "DBMS", "SQL NULL & NOT IN Wipeout (PRO)", "Toggle 1 NULL in Emp — watch NOT IN collapse to 0 rows while NOT EXISTS lives!", "dbms-sql"],
    ["sim_olap_rollup", "DBMS", "OLAP CUBE vs ROLLUP Counter (PRO)", "Slide |A|,|B|,|C| to compare Π(|Dᵢ|+1) vs full vs partial ROLLUP!", "dbms-olap"],
    ["sim_lasso_race", "ML", "Lasso vs Ridge Path (λ: 0→5) (PRO)", "Drag λ past 3.0 — Lasso hits EXACT 0 while Ridge never reaches zero!", "ml-ridge-lasso"],
    ["sim_tree_split", "ML", "Decision Tree Split Gain (PRO)", "Slide x threshold from 1→9 to hunt peak Information Gain at x ≤ 4!", "ml-trees"],
    ["sim_pca_shadow", "ML", "PCA Rotating Variance Lamp (PRO)", "Hit ▶ Auto-Sweep θ — max shadow variance hits min red SSE at ~31°!", "ml-pca"],
    ["sim_alphabeta_live", "AI", "Alpha-Beta Scissors Stepper (PRO)", "Step forward until β (4) ≤ α (9) snips [11, 8] while keeping root = 9!", "ai-adversarial"],
    ["sim_clock_race", "GA", "Live Clock & Mirror Side-by-Side (PRO)", "Drag time slider to watch real clock & 11:60 mirror move symmetrically!", "ga-num-rel"],
  ];

  // Put new CAT9 right after existing 10 PRO sims
  CATALOG.splice(10, 0, ...CAT9);
  GV.kinds = Object.keys(V);

  // Friendly Error-Boundary Wrapper around GV.mount()!
  const rawMount = GV.mount;
  GV.mount = (container, spec) => {
    try {
      rawMount(container, spec);
    } catch (err) {
      if (container) {
        container.innerHTML = `<div class="sim-err-friendly">
          <strong>Simulator paused safely</strong>
          <p style="margin:4px 0 8px;font-size:12.5px;">Don't worry — your study progress is completely safe! (${String((err && err.message) || err).slice(0, 90)})</p>
          <button class="btn btn-sm btn-primary" type="button">Reload Visual</button>
        </div>`;
        const b = container.querySelector && container.querySelector("button");
        if (b && b.addEventListener) b.addEventListener("click", () => { try { rawMount(container, spec); } catch {} });
      }
    }
  };
})();
