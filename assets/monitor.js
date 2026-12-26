/* ==========================================================================
   GATE DA 2027 Studio v5 — Runtime Error Boundary & Self-Health Monitor
   100% Privacy-Respecting · Zero External Tracking · Local Diagnostics Only
   ========================================================================== */
(function () {
  "use strict";

  const errors = [];
  const startedAt = new Date().toISOString();

  function recordError(kind, msg, src, line) {
    const entry = {
      ts: new Date().toISOString(),
      kind,
      msg: String(msg || "Unknown error").slice(0, 320),
      src: String(src || "").replace(/^.*\//, ""),
      line: line || 0,
    };
    errors.unshift(entry);
    if (errors.length > 25) errors.length = 25;
    showBanner(entry);
    updateBadge();
  }

  function updateBadge() {
    const btn = document.getElementById("healthCheckBtn");
    if (!btn) return;
    if (errors.length === 0) {
      btn.textContent = "Health: OK";
      btn.classList.remove("health-warn");
    } else {
      btn.textContent = `Health: ${errors.length} err`;
      btn.classList.add("health-warn");
    }
  }

  function showBanner(entry) {
    if (document.getElementById("gateErrBanner")) return;
    const bar = document.createElement("div");
    bar.id = "gateErrBanner";
    bar.className = "err-banner";
    bar.setAttribute("role", "alert");
    bar.innerHTML = `
      <span><strong>Recovered from an unexpected UI issue:</strong> ${escapeLite(entry.msg.slice(0, 110))}</span>
      <div style="display:flex;gap:6px;flex-wrap:wrap;">
        <button class="btn btn-sm" id="ebDiagBtn">Diagnostics</button>
        <button class="btn btn-sm" id="ebReloadBtn">Safe Reload</button>
        <button class="btn btn-sm btn-ghost" id="ebCloseBtn" aria-label="Dismiss">✕</button>
      </div>
    `;
    (document.body || document.documentElement).appendChild(bar);
    const d = document.getElementById("ebDiagBtn");
    const r = document.getElementById("ebReloadBtn");
    const c = document.getElementById("ebCloseBtn");
    if (d) d.onclick = () => openHealthModal();
    if (r) r.onclick = () => location.reload();
    if (c) c.onclick = () => bar.remove();
  }

  function escapeLite(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  window.addEventListener("error", (ev) => {
    // Ignore third-party font/CDN script noise gracefully without scaring offline students
    if (ev && ev.target && (ev.target.tagName === "LINK" || ev.target.tagName === "SCRIPT")) {
      const url = ev.target.href || ev.target.src || "";
      if (/fonts\.googleapis|fonts\.gstatic|cdn\.jsdelivr/.test(url)) return;
    }
    recordError("error", ev.message || "Script error", ev.filename, ev.lineno);
  }, true);

  window.addEventListener("unhandledrejection", (ev) => {
    const reason = ev && ev.reason ? (ev.reason.message || String(ev.reason)) : "Unhandled Promise rejection";
    recordError("promise", reason, "", 0);
  });

  function runChecks() {
    const w = window;
    const atlasCount = Object.values(w.GATE_ATLAS_PARTS || {}).reduce((a, x) => a + (Array.isArray(x) ? x.length : 0), 0);
    const deepCount = Object.keys(w.GATE_ATLAS_DEEP || {}).length;
    const extraCount = Object.keys(w.GATE_ATLAS_EXTRA || {}).length;
    const extraExTotal = Object.values(w.GATE_ATLAS_EXTRA || {}).reduce((a, x) => a + ((x && x.varExamples) ? x.varExamples.length : 0), 0);
    const v6Count = Object.keys(w.GATE_ATLAS_V6 || {}).length;
    const pyqYears = (((w.GATE_PYQ_REPORT || {}).years) || []).length;
    const plSecs = Object.keys(w.GATE_PLAYLISTS || {}).length;
    const ftSecs = Object.keys(w.GATE_FORMULA_TABLES || {}).length;
    const simExCnt = Object.keys(w.GATE_SIM_EXAMPLES || {}).length;
    const topicSimCnt = Object.keys(w.GATE_TOPIC_SIMS || {}).length;
    const cqCount = Object.values(w.GATE_CONCEPT_QS || {}).reduce((a, x) => a + (Array.isArray(x) ? x.length : 0), 0);
    const ga = w.GATE_GA_MASTER || {};
    const bankLoaded = Object.values(w.GATE_BANK_PARTS || {}).reduce((a, x) => a + (Array.isArray(x) ? x.length : 0), 0);
    const c100Loaded = Object.values(w.GATE_C100_PARTS || {}).reduce((a, b) => a + Object.values(b || {}).reduce((s, l) => s + (Array.isArray(l) ? l.length : 0), 0), 0);
    const v11 = w.GATE_V11_DATA || {};
    const fcs = (w.GATE_FLOWCHARTS && w.GATE_FLOWCHARTS.list) || [];
    const pred1k = Array.isArray(w.GATE_PREDICTED_1000) ? w.GATE_PREDICTED_1000.length : 0;

    let lsOk = true, lsKb = 0;
    try {
      const k = "__gate_ls_probe__";
      localStorage.setItem(k, "1");
      localStorage.removeItem(k);
      let bytes = 0;
      for (let i = 0; i < localStorage.length; i++) {
        const key = localStorage.key(i);
        bytes += (key.length + (localStorage.getItem(key) || "").length) * 2;
      }
      lsKb = (bytes / 1024).toFixed(1);
    } catch { lsOk = false; }

    return [
      ["Editorial Questions", (w.GATE_QUESTIONS || []).length, "expected 800", (w.GATE_QUESTIONS || []).length === 800],
      ["Playbook Notes", (w.GATE_NOTES || []).length + " sections", "expected 8", (w.GATE_NOTES || []).length === 8],
      ["Visual Concept Atlas", atlasCount + " topics", "expected 103", atlasCount === 103],
      ["Deep + Tanglish Packs", deepCount + " topics", "expected 103", deepCount === 103],
      ["v5 Variation Examples", extraCount + " topics / " + extraExTotal + " ex", "expected 103", extraCount === 103],
      ["v6 Analogy & Concept Graph", v6Count + " topics", "expected 103", v6Count === 103],
      ["PYQ Hardness Report (24–26)", pyqYears + " official years", "expected 3", pyqYears === 3],
      ["YouTube Playlist Guide", plSecs + " / 8 sections", "expected 8", plSecs === 8],
      ["KaTeX Formula Tables", ftSecs + " / 8 sections", "expected 8", ftSecs === 8],
      ["Concept Quiz Bank", cqCount + " Qs", "expected 1,030", cqCount === 1030],
      ["Concept 100-Q Pool (103×100)", c100Loaded ? `${c100Loaded.toLocaleString()} / 10,300 loaded` : "Lazy (loads in Atlas Quiz)", "10,300 on demand", !c100Loaded || c100Loaded === 10300],
      ["GA Master Lab v6", `${(ga.formulaSheet||[]).length} FS · ${(ga.patterns||[]).length} pat · ${(ga.extraQuestions||[]).length} Qs`, "18 / 52 / 550", (ga.formulaSheet||[]).length === 18 && (ga.patterns||[]).length === 52 && (ga.extraQuestions||[]).length === 550],
      ["Flagship Predicted 2027", (w.GATE_PREDICTED_2027 || []).length + " Qs", "expected 65", (w.GATE_PREDICTED_2027 || []).length === 65],
      ["Predictable 1,000 Pool", pred1k ? `${pred1k} Qs (loaded)` : "Lazy (loads in Live Center)", "1,000 on demand", true],
      ["10K Practice Bank", bankLoaded ? `${bankLoaded.toLocaleString()} / 10,000 loaded` : "Lazy (loads per section)", "10,000 on demand", true],
      ["Interactive Visualizers", ((w.GATE_VISUALS || {}).kinds || []).length + " kinds", "expected ≥70", ((w.GATE_VISUALS || {}).kinds || []).length >= 70],
      ["Side-by-Side Sim Examples", simExCnt + " pairs", "expected ≥36", simExCnt >= 36],
      ["Topic → PRO Sim Mapping", topicSimCnt + " / 103 topics", "expected 103", topicSimCnt === 103],
      ["v11 Mini-Solvers & Showdowns", `${typeof w.GATE_SOLVERS === "object" && typeof w.GATE_SOLVERS.solveML === "function" ? 6 : 4} solvers · ${(v11.comparators||[]).length} cmp · ${fcs.length} FC`, "6 / 10 / 5", typeof w.GATE_SOLVERS === "object" && typeof w.GATE_SOLVERS.solveML === "function" && typeof w.GATE_SOLVERS.solveStats === "function" && (v11.comparators||[]).length === 10 && fcs.length === 5],
      ["v12 Proofs & Micro Checks", `${Object.keys(v11.derivations||{}).length} proofs · ${Object.keys(v11.microChecks||{}).length}/103 checks`, "24 / 103", Object.keys(v11.derivations||{}).length === 24 && Object.keys(v11.microChecks||{}).length === 103],
      ["PWA & Hash Deep-Linking", (typeof navigator !== "undefined" && navigator.serviceWorker) ? "SW Ready + #hash routing" : "Offline fallback / #hash ready", "manifest + sw.js", true],
      ["Curated Resources", (((w.GATE_RESOURCES || {}).links) || []).length + " links", "expected ≥48", (((w.GATE_RESOURCES || {}).links) || []).length >= 48],
      ["KaTeX Math Renderer", typeof w.renderMathInElement === "function" ? "Loaded (CDN)" : "Offline fallback active", "graceful fallback", true],
      ["Local Auto-Save Storage", lsOk ? `OK (${lsKb} KB used)` : "Blocked / Full", "localStorage", lsOk],
      ["Runtime Errors Logged", String(errors.length), "target 0", errors.length === 0],
    ];
  }

  function openHealthModal() {
    const old = document.getElementById("gateHealthModal");
    if (old) old.remove();
    const checks = runChecks();
    const passCnt = checks.filter((c) => c[3]).length;
    const modal = document.createElement("div");
    modal.id = "gateHealthModal";
    modal.className = "modal-backdrop";
    modal.innerHTML = `
      <div class="modal-card" role="dialog" aria-label="Site Health & Diagnostics">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px;">
          <div>
            <h3 style="font-size:19px;">Site Health &amp; Live Diagnostics (v12.2)</h3>
            <div style="font-size:12px;color:var(--text-muted);">${passCnt}/${checks.length} checks healthy · Started ${escapeLite(startedAt.slice(0,19).replace("T"," "))} UTC</div>
          </div>
          <button class="btn btn-sm" id="hmClose">Close</button>
        </div>
        <div class="table-wrap">
          <table class="data-table" style="font-size:12.5px;">
            <thead><tr><th>Component</th><th>Live Status</th><th>Target</th><th>Check</th></tr></thead>
            <tbody>
              ${checks.map(([name, val, tgt, ok]) => `
                <tr>
                  <td><strong>${escapeLite(name)}</strong></td>
                  <td style="font-family:var(--font-mono);font-size:11.5px;">${escapeLite(val)}</td>
                  <td style="color:var(--text-faint);font-size:11.5px;">${escapeLite(tgt)}</td>
                  <td><span class="chip ${ok ? "chip-success" : "chip-error"}">${ok ? "OK" : "ISSUE"}</span></td>
                </tr>`).join("")}
            </tbody>
          </table>
        </div>
        ${errors.length ? `
          <div style="margin-top:12px;">
            <strong style="font-size:12.5px;color:var(--error);">Captured Error Log (${errors.length})</strong>
            <pre class="code-block" style="max-height:130px;overflow:auto;font-size:11px;">${escapeLite(JSON.stringify(errors, null, 2))}</pre>
          </div>` : `<div style="margin-top:12px;font-size:12.5px;color:var(--success);font-weight:600;">Zero JavaScript runtime errors captured in this session.</div>`}
        <div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:14px;">
          <button class="btn btn-sm btn-primary" id="hmCopy">Copy Report JSON</button>
          <button class="btn btn-sm" id="hmClear">Clear Error Log</button>
          <button class="btn btn-sm" id="hmReload">Reload Latest Version</button>
        </div>
      </div>`;
    document.body.appendChild(modal);
    modal.addEventListener("click", (e) => { if (e.target === modal) modal.remove(); });
    document.getElementById("hmClose").onclick = () => modal.remove();
    document.getElementById("hmClear").onclick = () => { errors.length = 0; updateBadge(); modal.remove(); openHealthModal(); };
    document.getElementById("hmReload").onclick = () => { location.href = location.pathname + "?fresh=" + Date.now(); };
    document.getElementById("hmCopy").onclick = () => {
      const payload = JSON.stringify({ url: location.href, ua: navigator.userAgent, checks, errors }, null, 2);
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(payload).then(() => { document.getElementById("hmCopy").textContent = "Copied ✓"; });
      }
    };
  }

  window.GATE_MONITOR = { errors, runChecks, openHealthModal, updateBadge };
  document.addEventListener("DOMContentLoaded", updateBadge);
})();
