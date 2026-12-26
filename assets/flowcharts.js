/* ==========================================================================
   GATE DA 2027 Studio v11 — 5 Crisp Inline SVG "When-To-Use" Decision Flowcharts
   Theme-aware (uses CSS variables so Light & Dark modes look sharp!)
   ========================================================================== */
(function () {
  "use strict";

  const node = (x, y, w, h, line1, line2, kind = "q") => {
    const fill = kind === "ans" ? "var(--success-container)" : (kind === "warn" ? "var(--secondary-tint)" : "var(--surface-lowest)");
    const stroke = kind === "ans" ? "var(--success)" : (kind === "warn" ? "var(--secondary)" : "var(--primary)");
    const tc = kind === "ans" ? "var(--on-success-container)" : (kind === "warn" ? "var(--on-secondary-tint)" : "var(--text)");
    const rx = kind === "ans" ? 10 : 8;
    const t2 = line2 ? `<text x="${x + w / 2}" y="${y + h / 2 + 12}" text-anchor="middle" font-size="10.2" fill="${tc}" opacity="0.88">${line2}</text>` : "";
    const ty = line2 ? y + h / 2 - 2 : y + h / 2 + 4;
    return `<g>
      <rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="${stroke}" stroke-width="1.6"/>
      <text x="${x + w / 2}" y="${ty}" text-anchor="middle" font-size="11.2" font-weight="700" fill="${tc}">${line1}</text>
      ${t2}
    </g>`;
  };

  const edge = (x1, y1, x2, y2, lbl = "", lx, ly) => {
    const tag = lbl ? `<text x="${lx ?? (x1 + x2) / 2}" y="${ly ?? (y1 + y2) / 2 - 4}" text-anchor="middle" font-size="9.6" font-weight="700" fill="var(--primary)">${lbl}</text>` : "";
    return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="var(--text-faint)" stroke-width="1.4" marker-end="url(#fcArr)"/>${tag}`;
  };

  const wrap = (w, h, inner) => `
    <svg viewBox="0 0 ${w} ${h}" class="fc-svg" role="img" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <marker id="fcArr" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto">
          <polygon points="0 0, 7 3.5, 0 7" fill="var(--text-faint)"/>
        </marker>
      </defs>
      ${inner}
    </svg>`;

  const CHARTS = {
    dist: {
      id: "dist", sec: "PS", title: "Which Probability Distribution?",
      sub: "Follow Discrete vs Continuous & counting vs waiting to pick the exact formula in 3 seconds.",
      svg: wrap(680, 294, [
        node(245, 10, 190, 42, "Is the outcome discrete?", "Countable vs measurable"),
        edge(295, 52, 165, 92, "YES (Counts)", 196, 68),
        edge(385, 52, 515, 92, "NO (Time / Cont.)", 482, 68),
        node(65, 94, 200, 42, "Fixed n independent trials?", "Or rare events / first hit?"),
        node(415, 94, 200, 42, "Memoryless wait time?", "Or bell / flat interval?"),
        edge(105, 136, 68, 178, "Fixed n", 58, 152),
        edge(165, 136, 182, 178, "Rare/rate", 136, 162),
        edge(225, 136, 286, 178, "1st hit", 282, 152),
        edge(455, 136, 408, 178, "Wait λ", 398, 152),
        edge(515, 136, 516, 178, "Flat [a,b]", 484, 162),
        edge(575, 136, 620, 178, "Bell/CLT", 626, 152),
        node(8, 180, 118, 52, "Binomial(n,p)", "μ=np, σ²=npq", "ans"),
        node(134, 180, 96, 52, "Poisson(λ)", "μ=σ²=λ", "ans"),
        node(238, 180, 102, 52, "Geom(p)", "E[X]=1/p", "ans"),
        node(354, 180, 108, 52, "Exp(rate λ)", "P(>s+t|>s)=e⁻λᵗ", "ans"),
        node(470, 180, 92, 52, "Unif(a,b)", "σ²=(b−a)²/12", "ans"),
        node(570, 180, 102, 52, "Normal(μ,σ²)", "z=(x−μ)/σ", "ans"),
        node(12, 244, 656, 42, "Shortcut: Bin(n,p) ≈ Pois(np) if n large &amp; p tiny", "Bin(n,p) ≈ N(np, npq) if np, nq ≥ 5", "warn"),
      ].join("")),
    },
    test: {
      id: "test", sec: "PS", title: "Which Hypothesis Test?",
      sub: "Instant GATE selector for z, t, 2-sample t, χ², and Power traps.",
      svg: wrap(680, 278, [
        node(240, 10, 200, 42, "Categorical counts / table?", "Observed vs Expected freqs"),
        edge(290, 52, 135, 96, "YES (Counts)", 182, 74),
        edge(390, 52, 465, 96, "NO (Means)", 452, 74),
        node(30, 98, 210, 54, "Chi-Square (χ²) Test", "Indep df=(r−1)(c−1) · GoF k−1−p", "ans"),
        node(345, 98, 240, 42, "Is population σ KNOWN?", "(Or n ≥ 30 CLT large sample?)"),
        edge(405, 140, 345, 186, "YES", 356, 164),
        edge(525, 140, 555, 186, "NO (small n, s)", 572, 164),
        node(245, 188, 195, 50, "One-Sample z-Test", "z = (x̄−μ₀)/(σ/√n)", "ans"),
        node(460, 188, 205, 50, "Student t-Test", "1-samp df=n−1 · 2-samp n₁+n₂−2", "ans"),
        node(30, 188, 195, 50, "Always Check Tails!", "2-tail splits α/2 each side!", "warn"),
      ].join("")),
    },
    nf: {
      id: "nf", sec: "DBMS", title: "Normal Form Ladder (1NF → BCNF)",
      sub: "Test every non-trivial FD X → A top-down — stop at the first failure!",
      svg: wrap(680, 250, [
        node(14, 18, 140, 52, "1NF Check", "All attrs atomic?", "q"),
        edge(154, 44, 182, 44, "OK"),
        node(184, 18, 148, 52, "2NF Check", "No partial dep on CK?", "q"),
        edge(332, 44, 360, 44, "OK"),
        node(362, 18, 148, 52, "3NF Check", "X=SK OR A=prime?", "q"),
        edge(510, 44, 538, 44, "OK"),
        node(540, 18, 126, 52, "BCNF!", "Every X is SK!", "ans"),
        edge(84, 70, 84, 118, "Fail"),
        edge(258, 70, 258, 118, "Fail"),
        edge(436, 70, 436, 118, "Fail"),
        node(14, 120, 140, 46, "Unnormalized", "Flatten repeating grps", "warn"),
        node(184, 120, 148, 46, "Stuck at 1NF", "Single-attr CK ⇒ auto 2NF", "warn"),
        node(362, 120, 148, 46, "Stuck at 2NF", "Non-prime → non-prime", "warn"),
        node(540, 120, 126, 46, "Stuck at 3NF", "X not SK, A is prime", "warn"),
        node(12, 186, 656, 46, "Rule: 3NF = Always Lossless + Dependency-Preserving", "BCNF = Always Lossless (Dependency-Preserving? Maybe NOT!)", "ans"),
      ].join("")),
    },
    graph: {
      id: "graph", sec: "PDSA", title: "Which Graph / Shortest-Path Algorithm?",
      sub: "Check weights, goal, and negative cycles before picking BFS, Dijkstra, BF, FW, or A*.",
      svg: wrap(680, 276, [
        node(230, 10, 220, 42, "Need ALL pairs or SSSP?", "V² pairs vs 1 source"),
        edge(280, 52, 110, 96, "ALL pairs", 162, 74),
        edge(400, 52, 430, 96, "1 source (SSSP)", 458, 74),
        node(14, 98, 192, 54, "Floyd-Warshall O(V³)", "DP k-loop · checks neg diag!", "ans"),
        node(315, 98, 250, 42, "Any negative edge (w &lt; 0)?", "(Zero weights w=0 are OK!)"),
        edge(375, 140, 275, 186, "YES (w&lt;0)", 294, 162),
        edge(495, 140, 535, 186, "NO (w≥0)", 548, 162),
        node(160, 188, 215, 52, "Bellman-Ford O(VE)", "V−1 passes · pass V flags neg cycle", "ans"),
        node(410, 188, 125, 52, "Unit w?", "BFS O(V+E)", "ans"),
        node(545, 188, 125, 52, "Weighted?", "Dijkstra / A*", "ans"),
        node(14, 188, 134, 52, "MST Only?", "Prim / Kruskal", "warn"),
      ].join("")),
    },
    ml: {
      id: "ml", sec: "ML", title: "Which ML Model / Regularizer?",
      sub: "Choose linear vs kernel vs tree and L₁ vs L₂ based on signal, sparsity & outliers.",
      svg: wrap(680, 296, [
        node(230, 10, 220, 42, "Linear or Non-Linear boundary?", "Check feature count &amp; shape"),
        edge(280, 52, 165, 96, "Linear", 198, 70),
        edge(400, 52, 515, 96, "Non-Linear", 482, 70),
        node(60, 98, 210, 42, "Need exact feature selection?", "(Sparse weights wᵢ = 0?)"),
        node(410, 98, 210, 42, "Small data or tabular?", "Or huge high-dim margin?"),
        edge(115, 140, 82, 186, "YES", 74, 158),
        edge(215, 140, 248, 186, "NO", 258, 158),
        edge(465, 140, 425, 186, "Tabular", 412, 158),
        edge(565, 140, 598, 186, "Margins", 608, 158),
        node(14, 188, 138, 52, "Lasso (L₁)", "Soft-thresh, sparse", "ans"),
        node(164, 188, 168, 52, "Ridge / LogReg", "L₂ smooth, convex", "ans"),
        node(344, 188, 168, 52, "Trees / RF / k-NN", "Prune depth / tune k", "ans"),
        node(524, 188, 142, 52, "RBF SVM / MLP", "Margin = 2/||w||", "ans"),
        node(12, 248, 656, 40, "High Variance? → Bagging / λ↑ / Prune", "High Bias? → Depth↑ / Kernel / Features↑", "warn"),
      ].join("")),
    },
  };

  window.GATE_FLOWCHARTS = {
    list: Object.values(CHARTS),
    byId: CHARTS,
    renderCard(id) {
      const fc = CHARTS[id];
      if (!fc) return "";
      return `<section class="fc-card" id="fc-${fc.id}">
        <div class="fc-head">
          <div>
            <strong>When-To-Use Flowchart: ${fc.title}</strong>
            <div class="fc-sub">${fc.sub}</div>
          </div>
          <span class="chip chip-primary chip-mono">${fc.sec}</span>
        </div>
        <div class="fc-wrap">${fc.svg}</div>
      </section>`;
    },
  };
})();
