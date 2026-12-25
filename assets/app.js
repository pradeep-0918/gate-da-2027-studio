/* ==========================================================================
   GATE DA 2027 Studio v2 — AIR-1 Edition (Offline-Ready)
   6 Views: Dashboard · Notes & Playbook (22) · Practice Arena (10,000 Qs,
            lazy-loaded per section) · Predicted 2027 Paper (65Q / 100M
            TCS-iON-style exam + Feb 14 Match Tracker) · Mock & Analytics ·
            AIR-1 Roadmap & Resource Vault (40+ links, 51-day sprint, NCERT)
   ========================================================================== */
(function () {
  "use strict";

  const EDITORIAL_QS = (window.GATE_QUESTIONS || []).map((q) => Object.assign({ isEditorial: true, ref: "Curated Editorial Bank" }, q));
  const NOTES = window.GATE_NOTES || [];
  const PREDICTED_QS = window.GATE_PREDICTED_2027 || [];
  const RESOURCES = window.GATE_RESOURCES || { examMeta: {}, historicalBenchmarks: [], rankCurve: [], categories: ["All"], links: [], ncertChecklist: [], sprintPlan: [] };
  const CONCEPT_QS = window.GATE_CONCEPT_QS || {};
  const ATLAS_PARTS = window.GATE_ATLAS_PARTS || {};
  const ATLAS_DEEP = window.GATE_ATLAS_DEEP || {};
  const GA_MASTER = window.GATE_GA_MASTER || { formulaSheet: [], patterns: [], extraQuestions: [] };
  const ATLAS_ORDER = ["PS", "LA", "CO", "PDSA", "DBMS", "ML", "AI", "GA"];
  const ATLAS_TOPICS = ATLAS_ORDER.flatMap((c) => ATLAS_PARTS[c] || []);
  const ATLAS_BY_ID = new Map(ATLAS_TOPICS.map((t) => [t.id, t]));

  const SECTION_META = [
    { name: "Probability and Statistics", short: "Prob & Stats", code: "PS", weight: "21.6%", trend: "15 → 19 → 21M", targetTotal: 1250 },
    { name: "Linear Algebra", short: "Linear Algebra", code: "LA", weight: "11.8%", trend: "10 → 12 → 8M", targetTotal: 1250 },
    { name: "Calculus and Optimization", short: "Calculus & Opt", code: "CO", weight: "7.5%", trend: "8 → 9 → 2M (+6M emb.)", targetTotal: 1250 },
    { name: "Programming, Data Structures and Algorithms", short: "Prog, DS & Algo", code: "PDSA", weight: "18.8%", trend: "20 → 14 → 14M", targetTotal: 1250 },
    { name: "Database Management and Warehousing", short: "DBMS & DW", code: "DBMS", weight: "14.1%", trend: "7 → 11 → 18M ↑", targetTotal: 1250 },
    { name: "Machine Learning", short: "Machine Learning", code: "ML", weight: "16.9%", trend: "15 → 14 → 14M", targetTotal: 1250 },
    { name: "Artificial Intelligence", short: "Artificial Intel", code: "AI", weight: "9.4%", trend: "10 → 6 → 8M", targetTotal: 1250 },
    { name: "General Aptitude", short: "General Aptitude", code: "GA", weight: "15M Fixed", trend: "15 → 15 → 15M", targetTotal: 1250 },
  ];
  const CODE_TO_META = Object.fromEntries(SECTION_META.map((m) => [m.code, m]));
  const NAME_TO_META = Object.fromEntries(SECTION_META.map((m) => [m.name, m]));

  const DIFF_MAP = { F: "Foundation", G: "GATE Level", C: "Challenge" };

  const OVERDUE_FOCUS = [
    { title: "MLE, CIs & Hypothesis Testing (z, t, χ²)", sec: "Probability and Statistics", noteId: "ps-inference", tag: "P&S" },
    { title: "SVD Low-Rank Approx (Eckart–Young)", sec: "Linear Algebra", noteId: "la-lu-svd", tag: "LA" },
    { title: "Binary Heaps & Dijkstra Negative-Edge", sec: "Programming, Data Structures and Algorithms", noteId: "pdsa-ds", tag: "PDSA" },
    { title: "SQL 3-Valued NULL & Partial ROLLUP", sec: "Database Management and Warehousing", noteId: "dbms-sql-ra", tag: "DBMS" },
    { title: "Lasso Soft-Thresholding & Gini Gain", sec: "Machine Learning", noteId: "ml-reg-logreg", tag: "ML" },
    { title: "Consistent A*, Markov Blanket & 3-Ply α-β", sec: "Artificial Intelligence", noteId: "ai-search-ab", tag: "AI" },
  ];

  // ========================================================================
  // Dynamic 10,000-Question Bank Pool (Lazy-loaded per section!)
  // ========================================================================
  const bankByCode = {};
  const loadedCodes = new Set();
  const loadingPromises = {};
  let QUESTIONS = [...EDITORIAL_QS];
  let qById = new Map(QUESTIONS.map((q) => [q.id, q]));

  function normalizeCompact(raw) {
    const meta = CODE_TO_META[raw.s] || { name: raw.s, code: raw.s };
    const isEd = /-\d{3}$/.test(raw.id);
    return {
      id: raw.id,
      code: raw.s,
      section: meta.name,
      subtopic: raw.st,
      difficulty: DIFF_MAP[raw.d] || raw.d || "GATE Level",
      type: raw.t,
      marks: raw.m,
      prompt: raw.q,
      options: raw.o || [],
      answer: raw.a,
      solution: raw.sol,
      pattern_angle: raw.ang,
      hidden_trick: raw.tr,
      ref: raw.ref || "",
      isEditorial: isEd,
    };
  }

  function rebuildQuestionPool() {
    const next = [];
    for (const m of SECTION_META) {
      if (loadedCodes.has(m.code) && bankByCode[m.code]) {
        for (const q of bankByCode[m.code]) next.push(q);
      } else {
        for (const q of EDITORIAL_QS) {
          if (q.section === m.name) next.push(q);
        }
      }
    }
    QUESTIONS = next;
    qById = new Map(QUESTIONS.map((q) => [q.id, q]));
    updateRailStats();
  }

  function loadBankSection(code) {
    if (!code || !CODE_TO_META[code]) return Promise.resolve(false);
    if (loadedCodes.has(code)) return Promise.resolve(true);
    if (loadingPromises[code]) return loadingPromises[code];

    loadingPromises[code] = new Promise((resolve) => {
      const ingest = () => {
        const part = window.GATE_BANK_PARTS && window.GATE_BANK_PARTS[code];
        if (Array.isArray(part) && part.length) {
          bankByCode[code] = part.map(normalizeCompact);
          loadedCodes.add(code);
          rebuildQuestionPool();
          resolve(true);
        } else {
          resolve(false);
        }
      };
      if (window.GATE_BANK_PARTS && window.GATE_BANK_PARTS[code]) {
        ingest();
        return;
      }
      const sc = document.createElement("script");
      sc.src = `data/bank/${code.toLowerCase()}.js`;
      sc.async = true;
      sc.onload = ingest;
      sc.onerror = () => {
        delete loadingPromises[code];
        resolve(false);
      };
      document.head.appendChild(sc);
    });
    return loadingPromises[code];
  }

  let bulkLoading = false;
  async function loadAllBankSections(onDone) {
    if (loadedCodes.size === SECTION_META.length) { if (onDone) onDone(); return; }
    bulkLoading = true;
    render();
    await Promise.all(SECTION_META.map((m) => loadBankSection(m.code)));
    bulkLoading = false;
    if (currentView === "practice") applyFilters();
    render();
    if (onDone) onDone();
  }

  // ========================================================================
  // Persistent State (localStorage — seamlessly migrates v1!)
  // ========================================================================
  const STORE_KEY = "gate_da_2027_studio_v1";
  const defaultState = () => ({
    theme: "light",
    attempts: {},          // qid -> { userAns, correct, checked, ts }
    bookmarks: {},
    flags: {},
    noteBookmarks: {},
    noteMastered: {},
    lastNoteId: "ps-bayes",
    lastQid: "PS-001",
    studyDays: {},
    mockHistory: [],
    filters: {
      section: "ALL", subtopic: "ALL", type: "ALL", marks: "ALL",
      difficulty: "ALL", status: "ALL", origin: "ALL", search: ""
    },
    // v2 AIR-1 additions
    pred: {
      started: false,
      submitted: false,
      idx: 0,
      sectionTab: "GA",    // "GA" | "CORE"
      responses: {},       // qid -> resp
      review: {},          // qid -> true
      visited: {},         // qid -> true
      remainingSec: 180 * 60,
      result: null,
      actualMatch: {}      // qid -> "exact" | "partial" | "miss"
    },
    ncertDone: {},
    sprintDone: {},
    targetScore: 88,
    // v3 Concept Atlas & Quiz state
    atlasMastered: {},
    atlasBookmarks: {},
    lastAtlasId: "ps-bayes",
    cqAttempts: {},
    // v4 Deep Notes, Tanglish & GA Master Lab state
    langMode: "both",
    gaxAttempts: {}
  });

  function loadState() {
    try {
      const raw = localStorage.getItem(STORE_KEY);
      if (!raw) return defaultState();
      const parsed = JSON.parse(raw);
      const base = defaultState();
      return Object.assign(base, parsed, {
        filters: Object.assign(base.filters, parsed.filters || {}),
        pred: Object.assign(base.pred, parsed.pred || {})
      });
    } catch { return defaultState(); }
  }
  let state = loadState();

  function saveState() {
    try {
      const today = new Date().toISOString().slice(0, 10);
      state.studyDays[today] = true;
      localStorage.setItem(STORE_KEY, JSON.stringify(state));
    } catch {}
    updateRailStats();
  }

  // Runtime UI state
  let currentView = "dashboard";
  let filteredQs = [];
  let currentIdx = 0;
  let palPage = 0;
  const PAL_SIZE = 50;
  let showHint = false;
  let draftAns = null;
  let noteSearch = "";
  let resCat = "All";
  let resSearch = "";
  let sessionSec = 0;
  let sessionPaused = false;
  let activeMock = null;
  let predTimerId = null;
  let predReviewFilter = "ALL"; // ALL | WRONG | HIGH | MATCH
  let searchDebounce = null;
  let atlasSearch = "";
  let atlasTab = "tutor"; // tutor | examples | angles | quiz
  let revCat = "ALL";
  let revSearch = "";
  let revOnlyPending = false;
  let cqDraft = {}; // qid -> selection/value
  let gaLabTab = "formulas"; // formulas | patterns | drill
  let gaPatCat = "ALL";
  let gaPatSearch = "";
  let gaOpenViz = { p05: true, p21: true };
  let gaDrillCat = "ALL";
  let gaDrillType = "ALL";
  let gaDrillSearch = "";
  let gaDrillDraft = {};
  let gaFsSearch = "";
  let fsCat = "ALL";
  let fsSearch = "";

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  // ========================================================================
  // Rich Text / Markdown / Code / Math Formatter (XSS-safe + KaTeX-safe)
  // ========================================================================
  function escHtml(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function renderRich(text) {
    if (!text) return "";
    const placeholders = [];
    const stash = (html) => {
      const key = `@@PH${placeholders.length}@@`;
      placeholders.push(html);
      return key;
    };
    let s = String(text);
    s = s.replace(/```(\w*)\n([\s\S]*?)```/g, (_, _lang, code) =>
      stash(`<pre class="code-block"><code>${escHtml(code.replace(/\n$/, ""))}</code></pre>`)
    );
    s = s.replace(/\$\$([\s\S]*?)\$\$/g, (_, tex) =>
      stash(`<span class="math-display">$$${escHtml(tex)}$$</span>`)
    );
    s = s.replace(/\$([^\$\n]+?)\$/g, (_, tex) =>
      stash(`<span class="math-inline">$${escHtml(tex)}$</span>`)
    );
    s = s.replace(/`([^`\n]+?)`/g, (_, c) =>
      stash(`<code class="inline-code">${escHtml(c)}</code>`)
    );
    s = escHtml(s);
    s = s.replace(/\*\*([^*]+?)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/\*([^*]+?)\*/g, "<em>$1</em>");
    const lines = s.split("\n");
    let out = "", inList = false;
    for (const ln of lines) {
      const t = ln.trim();
      if (/^-\s+/.test(t)) {
        if (!inList) { out += "<ul>"; inList = true; }
        out += `<li>${t.replace(/^-\s+/, "")}</li>`;
      } else {
        if (inList) { out += "</ul>"; inList = false; }
        if (t !== "") out += `<p>${t}</p>`;
      }
    }
    if (inList) out += "</ul>";
    for (let k = 0; k < 2; k++) {
      out = out.replace(/@@PH(\d+)@@/g, (_, i) => placeholders[Number(i)]);
    }
    return out;
  }

  function renderInline(text) {
    if (!text) return "";
    const ph = [];
    const stash = (h) => { const k = `@@IH${ph.length}@@`; ph.push(h); return k; };
    let s = String(text);
    s = s.replace(/\$([^\$\n]+?)\$/g, (_, tex) => stash(`$${escHtml(tex)}$`));
    s = s.replace(/`([^`\n]+?)`/g, (_, c) => stash(`<code class="inline-code">${escHtml(c)}</code>`));
    s = escHtml(s);
    s = s.replace(/\*\*([^*]+?)\*\*/g, "<strong>$1</strong>");
    s = s.replace(/\*([^*]+?)\*/g, "<em>$1</em>");
    return s.replace(/@@IH(\d+)@@/g, (_, i) => ph[Number(i)]);
  }

  function typesetMath(el) {
    if (!el || typeof window.renderMathInElement !== "function") return;
    try {
      window.renderMathInElement(el, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "$", right: "$", display: false }
        ],
        ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"],
        throwOnError: false,
        strict: false
      });
    } catch {}
  }

  // ========================================================================
  // Grading Helpers (Authentic GATE Scoring Rules)
  // ========================================================================
  function hasResp(r) {
    return r !== undefined && r !== null && String(r).trim() !== "" && !(Array.isArray(r) && r.length === 0);
  }

  function gradeQuestion(q, resp) {
    if (!hasResp(resp)) return { attempted: false, correct: false, score: 0 };
    const qType = q.type || q.t;
    const qMarks = q.marks || q.m;
    const qAns = q.answer !== undefined ? q.answer : q.a;
    if (qType === "MCQ") {
      const ok = resp === qAns;
      const neg = qMarks === 1 ? -(1 / 3) : -(2 / 3);
      return { attempted: true, correct: ok, score: ok ? qMarks : neg };
    }
    if (qType === "MSQ") {
      const userSet = Array.from(new Set(resp)).sort().join(",");
      const keySet = Array.from(new Set(qAns)).sort().join(",");
      const ok = userSet === keySet;
      return { attempted: true, correct: ok, score: ok ? qMarks : 0 };
    }
    const uStr = String(resp).trim();
    const kStr = String(qAns).trim();
    const uNum = Number(uStr);
    const kNum = Number(kStr);
    let ok = false;
    if (Number.isFinite(uNum) && Number.isFinite(kNum)) {
      const isInt = /^-?\d+$/.test(kStr);
      const tol = isInt ? 1e-6 : Math.max(0.015, Math.abs(kNum) * 0.006);
      ok = Math.abs(uNum - kNum) <= tol;
    } else {
      ok = uStr.toLowerCase() === kStr.toLowerCase();
    }
    return { attempted: true, correct: ok, score: ok ? qMarks : 0 };
  }

  function estimateRankBand(score) {
    const curve = RESOURCES.rankCurve || [];
    for (const row of curve) {
      if (score >= row.minScore) return row;
    }
    return { label: "Foundation Build Zone", band: "Keep Drilling", note: "" };
  }

  function fmtAnswerKey(q) {
    const t = q.type || q.t;
    const a = q.answer !== undefined ? q.answer : q.a;
    return t === "MSQ" ? a.join(", ") : String(a);
  }

  function fmtTime(sec) {
    const s = Math.max(0, Math.floor(sec));
    const h = Math.floor(s / 3600);
    const m = Math.floor((s % 3600) / 60);
    const r = s % 60;
    const p = (n) => String(n).padStart(2, "0");
    return h > 0 ? `${p(h)}:${p(m)}:${p(r)}` : `${p(m)}:${p(r)}`;
  }

  function computeStreak() {
    const days = Object.keys(state.studyDays).sort();
    if (!days.length) return 0;
    let streak = 0;
    const d = new Date();
    for (let i = 0; i < 365; i++) {
      const k = d.toISOString().slice(0, 10);
      if (state.studyDays[k]) { streak++; d.setDate(d.getDate() - 1); }
      else if (i === 0) { d.setDate(d.getDate() - 1); }
      else break;
    }
    return streak;
  }

  function getAllNoteConcepts() {
    const list = [];
    for (const sec of NOTES) {
      for (const c of sec.concepts) {
        list.push(Object.assign({ section: sec.section, code: sec.code, weightage: sec.weightage }, c));
      }
    }
    return list;
  }

  function computeGlobalStats() {
    const attEntries = Object.values(state.attempts).filter((a) => a.checked);
    const solved = attEntries.length;
    const correct = attEntries.filter((a) => a.correct).length;
    const acc = solved ? (correct / solved) * 100 : 0;
    const totalNotes = getAllNoteConcepts().length;
    const masteredNotes = Object.values(state.noteMastered).filter(Boolean).length;
    const bmCount = Object.values(state.bookmarks).filter(Boolean).length;
    return { solved, correct, acc, totalNotes, masteredNotes, bmCount, streak: computeStreak() };
  }

  function updateRailStats() {
    const st = computeGlobalStats();
    const mini = $("#railSolvedMini");
    if (mini) mini.textContent = `${st.solved.toLocaleString()} / 10,000 solved · ${st.acc.toFixed(0)}% acc`;
    const lm = $("#railLoadedMini");
    if (lm) lm.textContent = `${QUESTIONS.length.toLocaleString()} / 10,000 Qs loaded`;
    const nb = $("#navNotesBadge");
    if (nb) nb.textContent = `${st.masteredNotes}/${st.totalNotes}`;
    const ab = $("#navAtlasBadge");
    if (ab) ab.textContent = `${Object.values(state.atlasMastered || {}).filter(Boolean).length}/${ATLAS_TOPICS.length}`;
    const rvb = $("#navRevBadge");
    if (rvb) rvb.textContent = `${ATLAS_TOPICS.length}`;
    const gab = $("#navGaBadge");
    if (gab) {
      const doneGx = Object.keys(state.gaxAttempts || {}).length;
      gab.textContent = doneGx ? `${doneGx}/${(GA_MASTER.extraQuestions || []).length}` : `${(GA_MASTER.patterns || []).length}P+`;
    }
    const fmb = $("#navFormulasBadge");
    if (fmb) fmb.textContent = `${ATLAS_TOPICS.length}`;
    const qb = $("#navQsBadge");
    if (qb) qb.textContent = loadedCodes.size === 8 ? "10K" : `${QUESTIONS.length}`;
    const rb = $("#navResBadge");
    if (rb) rb.textContent = `${(RESOURCES.links || []).length}`;
    const cd = $("#examCountdown");
    if (cd) {
      const targetIso = (RESOURCES.examMeta && RESOURCES.examMeta.examDateIso) || "2027-02-14T09:30:00+05:30";
      const days = Math.max(0, Math.ceil((new Date(targetIso).getTime() - Date.now()) / 86400000));
      cd.textContent = `${days} days left`;
    }
  }

  // ========================================================================
  // Navigation
  // ========================================================================
  function navigate(view, opts = {}) {
    if (activeMock && !activeMock.submitted && view !== "mock") {
      if (!confirm("Leave the active custom mock test? Its timer will keep running.")) return;
    }
    if (state.pred.started && !state.pred.submitted && view !== "predicted") {
      // Allow switching peacefully — timer pauses cleanly when leaving predicted view!
      stopPredTimer();
    }
    currentView = view;
    $$("#mainNav .nav-btn").forEach((b) => b.classList.toggle("active", b.dataset.view === view));
    $("#navRail").classList.remove("open");

    if (view === "notes" && opts.noteId) {
      state.lastNoteId = opts.noteId;
      saveState();
    }
    if (view === "atlas" && opts.topicId) {
      state.lastAtlasId = opts.topicId;
      if (opts.tab) atlasTab = opts.tab;
      saveState();
    }
    if (view === "practice") {
      if (opts.filter) {
        state.filters = Object.assign({
          section: "ALL", subtopic: "ALL", type: "ALL", marks: "ALL",
          difficulty: "ALL", status: "ALL", origin: "ALL", search: ""
        }, opts.filter);
        currentIdx = 0; palPage = 0; draftAns = null; showHint = false;
      }
      const secMeta = NAME_TO_META[state.filters.section];
      if (secMeta && !loadedCodes.has(secMeta.code)) {
        renderPracticeLoading(secMeta.short);
        loadBankSection(secMeta.code).then(() => {
          applyFilters();
          if (opts.qid) {
            const fi = filteredQs.findIndex((q) => q.id === opts.qid);
            if (fi >= 0) { currentIdx = fi; palPage = Math.floor(fi / PAL_SIZE); }
          }
          render();
          window.scrollTo({ top: 0, behavior: "instant" });
        });
        return;
      }
      applyFilters();
      if (opts.qid) {
        const fi = filteredQs.findIndex((q) => q.id === opts.qid);
        if (fi >= 0) { currentIdx = fi; palPage = Math.floor(fi / PAL_SIZE); }
      }
    }
    if (view === "predicted" && state.pred.started && !state.pred.submitted) {
      startPredTimer();
    }
    render();
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  function renderPracticeLoading(label) {
    $("#mainView").innerHTML = `
      <div class="card empty-state" style="margin-top:40px;">
        <h3>Loading ${escHtml(label)} (1,250 verified questions)...</h3>
        <p style="margin-top:6px;">Lazy-loading section bundle from <code class="inline-code">data/bank/</code> — usually under 50 ms.</p>
      </div>`;
  }

  function applyFilters() {
    const f = state.filters;
    const s = (f.search || "").trim().toLowerCase();
    filteredQs = QUESTIONS.filter((q) => {
      if (f.section !== "ALL" && q.section !== f.section) return false;
      if (f.subtopic !== "ALL" && q.subtopic !== f.subtopic) return false;
      if (f.type !== "ALL" && q.type !== f.type) return false;
      if (f.marks !== "ALL" && String(q.marks) !== f.marks) return false;
      if (f.difficulty !== "ALL" && q.difficulty !== f.difficulty) return false;
      if (f.origin === "EDITORIAL" && !q.isEditorial) return false;
      if (f.origin === "PARAMETRIC" && q.isEditorial) return false;
      const att = state.attempts[q.id];
      if (f.status === "UNSOLVED" && att && att.checked) return false;
      if (f.status === "CORRECT" && !(att && att.checked && att.correct)) return false;
      if (f.status === "INCORRECT" && !(att && att.checked && !att.correct)) return false;
      if (f.status === "BOOKMARKED" && !state.bookmarks[q.id]) return false;
      if (f.status === "FLAGGED" && !state.flags[q.id]) return false;
      if (s) {
        const hay = `${q.id} ${q.subtopic} ${q.prompt} ${q.pattern_angle} ${q.hidden_trick} ${q.ref}`.toLowerCase();
        if (!hay.includes(s)) return false;
      }
      return true;
    });
    if (currentIdx >= filteredQs.length) currentIdx = 0;
  }

  function render() {
    const main = $("#mainView");
    if (currentView === "dashboard") renderDashboard(main);
    else if (currentView === "atlas") renderAtlas(main);
    else if (currentView === "revision") renderRevision(main);
    else if (currentView === "ga_lab") renderGaLab(main);
    else if (currentView === "formulas") renderFormulas(main);
    else if (currentView === "notes") renderNotes(main);
    else if (currentView === "practice") renderPractice(main);
    else if (currentView === "predicted") renderPredicted(main);
    else if (currentView === "mock") renderMock(main);
    else if (currentView === "roadmap") renderRoadmap(main);
    typesetMath(main);
  }

  // ========================================================================
  // VIEW 1: STUDY DASHBOARD
  // ========================================================================
  function renderDashboard(root) {
    const st = computeGlobalStats();
    const lastNote = getAllNoteConcepts().find((c) => c.id === state.lastNoteId) || getAllNoteConcepts()[0];
    const incorrectCnt = Object.values(state.attempts).filter((a) => a.checked && !a.correct).length;
    const totalSprint = (RESOURCES.sprintPlan || []).reduce((acc, w) => acc + w.tasks.length, 0);
    const doneSprint = Object.values(state.sprintDone || {}).filter(Boolean).length;

    const secCards = SECTION_META.map((m) => {
      const prefix = m.code + "-";
      const solved = Object.entries(state.attempts).filter(([qid, a]) => qid.startsWith(prefix) && a.checked);
      const ok = solved.filter(([, a]) => a.correct);
      const pct = (solved.length / m.targetTotal) * 100;
      const acc = solved.length ? (ok.length / solved.length) * 100 : 0;
      const noteObj = NOTES.find((n) => n.section === m.name);
      const firstNoteId = noteObj ? noteObj.concepts[0].id : "";
      const isLoaded = loadedCodes.has(m.code);
      return `
        <div class="sec-card">
          <div class="sec-card-top">
            <span class="sec-code">${m.code} ${isLoaded ? '<span style="color:var(--success);">●</span>' : ""}</span>
            <span class="chip chip-secondary chip-mono">${m.weight}</span>
          </div>
          <div class="sec-name">${escHtml(m.name)}</div>
          <div class="progress-track"><div class="progress-fill ${acc >= 75 && solved.length >= 5 ? "good" : ""}" style="width:${Math.min(100, pct).toFixed(1)}%"></div></div>
          <div class="sec-meta">
            <span>${solved.length} / ${m.targetTotal.toLocaleString()} solved</span>
            <span>${solved.length ? acc.toFixed(0) + "% acc" : m.trend}</span>
          </div>
          <div class="sec-actions">
            <button class="btn btn-sm btn-primary" data-jump-practice="${escHtml(m.name)}">Drill 1,250</button>
            <button class="btn btn-sm" data-jump-note="${firstNoteId}">Notes</button>
          </div>
        </div>
      `;
    }).join("");

    const focusHtml = OVERDUE_FOCUS.map((item) => `
      <div class="focus-item" data-focus-note="${item.noteId}">
        <div>
          <div class="focus-item-title">${escHtml(item.title)}</div>
          <div class="focus-item-sub">${escHtml(item.sec)}</div>
        </div>
        <span class="chip chip-secondary chip-mono">${item.tag}</span>
      </div>
    `).join("");

    const predStatus = state.pred.submitted && state.pred.result
      ? `Last Score: ${state.pred.result.score} / 100`
      : (state.pred.started ? "Exam in progress — Resume!" : "Not attempted yet (180 min)");

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>GATE DA 2027 Studio — AIR-1 Edition (v4)</h1>
          <div class="page-sub">Sun, Feb 14, 2027 (IITM) · <strong>10,000</strong> verified Qs · <strong>103</strong> Deep + Tanglish Topics · <strong>GA Master Lab</strong> (32 patterns + 135 Qs) · Printable Formula Sheet</div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button class="btn btn-sm" id="exportProgressBtn">Export Progress</button>
          <label class="btn btn-sm" style="cursor:pointer;">Import Progress<input type="file" id="importProgressInput" accept=".json" hidden /></label>
          ${incorrectCnt ? `<button class="btn btn-sm btn-secondary" id="retryWrongDash">Retry ${incorrectCnt} Wrong</button>` : ""}
        </div>
      </div>

      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-label">Verified Bank</div>
          <div class="kpi-val">10,000</div>
          <div class="kpi-note">${QUESTIONS.length.toLocaleString()} loaded · 1,250 × 8</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Questions Solved</div>
          <div class="kpi-val">${st.solved.toLocaleString()}</div>
          <div class="kpi-note">${((st.solved / 10000) * 100).toFixed(1)}% of 10K bank</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Accuracy</div>
          <div class="kpi-val">${st.solved ? st.acc.toFixed(1) + "%" : "—"}</div>
          <div class="kpi-note">${st.correct} correct of ${st.solved}</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Concept Atlas</div>
          <div class="kpi-val">${Object.values(state.atlasMastered || {}).filter(Boolean).length}/${ATLAS_TOPICS.length}</div>
          <div class="kpi-note">Visual tutors + 1,030 topic Qs</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Sprint Tasks</div>
          <div class="kpi-val">${doneSprint}/${totalSprint}</div>
          <div class="kpi-note">Streak: ${st.streak}d · ${st.bmCount} ★</div>
        </div>
      </div>

      <div class="dash-top">
        <div class="hero-card">
          <div>
            <div class="hero-eyebrow">Official Target: Sunday, Feb 14, 2027 · AIR-1 Benchmark: 90.0–96.3/100</div>
            <h2 style="margin-top:6px;">Predicted GATE DA 2027 Full Mock (65 Qs · 100 Marks)</h2>
            <p class="hero-desc" style="margin-top:8px;">Exact IIT Madras layout (<code style="background:rgba(255,255,255,.15);padding:1px 5px;border-radius:4px;">Q.1–10 GA</code>, <code style="background:rgba(255,255,255,.15);padding:1px 5px;border-radius:4px;">Q.11–35 1M</code>, <code style="background:rgba(255,255,255,.15);padding:1px 5px;border-radius:4px;">Q.36–65 2M</code>), TCS-iON 5-state palette, real negative marking, trend rationales, and a post-exam <strong>Feb 14 Actual Match Tracker</strong>. Current status: <strong>${escHtml(predStatus)}</strong></p>
          </div>
          <div class="hero-actions">
            <button class="btn hero-btn-light" id="openAtlasHeroBtn">Visual Atlas + Tanglish (103) →</button>
            <button class="btn hero-btn-outline" id="openGaHeroBtn">GA Master Lab (32P+)</button>
            <button class="btn hero-btn-outline" id="openFormulasHeroBtn">Master Formula Sheet</button>
            <button class="btn hero-btn-outline" id="openPredBtn">Predicted 2027 (65Q)</button>
            <button class="btn hero-btn-outline" id="openRevHeroBtn">Revision Cards</button>
            <button class="btn hero-btn-outline" id="openRoadmapBtn">51-Day Roadmap</button>
          </div>
        </div>

        <div class="card">
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <h3 style="font-size:16.5px;">Overdue 2027 High-Yield Topics</h3>
            <span class="chip chip-secondary">2024–26 Gap</span>
          </div>
          <div class="page-sub" style="margin-top:3px;font-size:12px;">Under-tested in 2024–2026 — prime targets for IIT Madras 2027:</div>
          <div class="focus-list">${focusHtml}</div>
        </div>
      </div>

      <div class="bench-grid">
        ${(RESOURCES.historicalBenchmarks || []).map((b) => `
          <div class="bench-card">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <strong style="font-family:var(--font-display);font-size:15px;">GATE DA ${b.year}</strong>
              <span class="chip chip-primary chip-mono">${escHtml(b.institute)}</span>
            </div>
            <div style="font-size:12.5px;color:var(--text-muted);margin-top:6px;">
              AIR 1: <strong style="color:var(--primary);" class="tabular">${b.air1.toFixed(2)}/100</strong> · UR Cutoff: <strong class="tabular">${b.urCutoff}</strong> · Appeared: <span class="tabular">${b.appeared.toLocaleString()}</span>
            </div>
          </div>
        `).join("")}
      </div>

      <div style="display:flex;align-items:center;justify-content:space-between;margin:20px 0 12px;flex-wrap:wrap;gap:8px;">
        <h2 style="font-size:19px;">Syllabus Mastery — 1,250 Verified Questions per Section</h2>
        <button class="btn btn-sm" id="preloadAllBtn" ${loadedCodes.size === 8 ? "disabled" : ""}>
          ${loadedCodes.size === 8 ? "✓ All 10,000 Qs Loaded" : (bulkLoading ? "Loading..." : "Preload All 10,000 Qs (~4.5 MB)")}
        </button>
      </div>
      <div class="section-grid">${secCards}</div>

      <div class="card-low" style="margin-top:20px;display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;">
        <div style="font-size:12.5px;color:var(--text-muted);">
          <strong style="color:var(--text);">Honesty &amp; Trend Note:</strong> 800 curated editorial questions + 9,200 solver-verified parametric drill problems (Python <code class="inline-code">exec()</code>, SQLite, <code class="inline-code">numpy.linalg</code>, exact A*, α-β, Bayes-Ball, exhaustive FD closures). Predicted 2027 Paper &amp; rank bands are illustrative trend benchmarks, not official forecasts.
        </div>
        <button class="btn btn-sm" id="resetProgressBtn" style="color:var(--error);border-color:var(--error-container);">Reset Progress</button>
      </div>
    `;

    $$("[data-jump-practice]", root).forEach((b) =>
      b.addEventListener("click", () => navigate("practice", { filter: { section: b.dataset.jumpPractice } }))
    );
    $$("[data-jump-note]", root).forEach((b) =>
      b.addEventListener("click", () => navigate("notes", { noteId: b.dataset.jumpNote }))
    );
    $$("[data-focus-note]", root).forEach((el) =>
      el.addEventListener("click", () => navigate("notes", { noteId: el.dataset.focusNote }))
    );
    $("#openAtlasHeroBtn").addEventListener("click", () => navigate("atlas"));
    $("#openGaHeroBtn").addEventListener("click", () => navigate("ga_lab"));
    $("#openFormulasHeroBtn").addEventListener("click", () => navigate("formulas"));
    $("#openRevHeroBtn").addEventListener("click", () => navigate("revision"));
    $("#openPredBtn").addEventListener("click", () => navigate("predicted"));
    $("#openRoadmapBtn").addEventListener("click", () => navigate("roadmap"));
    const pb = $("#preloadAllBtn");
    if (pb && loadedCodes.size < 8) pb.addEventListener("click", () => loadAllBankSections());
    const retryBtn = $("#retryWrongDash");
    if (retryBtn) retryBtn.addEventListener("click", () => navigate("practice", { filter: { status: "INCORRECT" } }));

    $("#exportProgressBtn").addEventListener("click", () => {
      const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob);
      a.download = `gate_da_2027_progress_${new Date().toISOString().slice(0, 10)}.json`;
      a.click();
    });
    $("#importProgressInput").addEventListener("change", (ev) => {
      const file = ev.target.files[0];
      if (!file) return;
      const fr = new FileReader();
      fr.onload = () => {
        try {
          state = Object.assign(defaultState(), JSON.parse(fr.result));
          saveState(); applyTheme(); render();
        } catch { alert("Invalid progress JSON file."); }
      };
      fr.readAsText(file);
    });
    $("#resetProgressBtn").addEventListener("click", () => {
      if (confirm("Reset all solved answers, bookmarks, flags, mastered notes, predicted exam attempt, sprint tasks, and mock history?")) {
        state = defaultState();
        saveState(); applyTheme(); render();
      }
    });
  }

  // ========================================================================
  // VIEW 1B: VISUAL CONCEPT ATLAS (103 OFFICIAL SYLLABUS TOPICS + 1,030 CQs)
  // ========================================================================
  function renderAtlas(root) {
    if (!ATLAS_TOPICS.length) {
      root.innerHTML = `<div class="card empty-state"><h3>Concept Atlas data did not load.</h3></div>`;
      return;
    }
    const active = ATLAS_BY_ID.get(state.lastAtlasId) || ATLAS_TOPICS[0];
    const query = atlasSearch.trim().toLowerCase();

    const outlineHtml = ATLAS_ORDER.map((code) => {
      const list = (ATLAS_PARTS[code] || []).filter((t) => {
        if (!query) return true;
        return `${t.title} ${t.tagline} ${t.syllabusQuote} ${t.purpose} ${t.usage}`.toLowerCase().includes(query);
      });
      if (!list.length) return "";
      const m = CODE_TO_META[code];
      const doneCnt = (ATLAS_PARTS[code] || []).filter((t) => state.atlasMastered && state.atlasMastered[t.id]).length;
      return `
        <div class="outline-sec">
          <div class="outline-sec-hdr">${code} · ${escHtml(m ? m.short : code)} (${doneCnt}/${(ATLAS_PARTS[code] || []).length})</div>
          ${list.map((t) => `
            <button class="outline-item ${t.id === active.id ? "active" : ""}" data-tid="${t.id}">
              <span>${escHtml(t.title)}</span>
              <span class="outline-dot ${state.atlasMastered && state.atlasMastered[t.id] ? "done" : ""}"></span>
            </button>
          `).join("")}
        </div>`;
    }).join("") || `<div class="empty-state" style="padding:18px 8px;font-size:12px;">No syllabus topics match "${escHtml(query)}".</div>`;

    const curPos = ATLAS_TOPICS.findIndex((t) => t.id === active.id);
    const prevT = curPos > 0 ? ATLAS_TOPICS[curPos - 1] : null;
    const nextT = curPos < ATLAS_TOPICS.length - 1 ? ATLAS_TOPICS[curPos + 1] : null;
    const isMastered = !!(state.atlasMastered && state.atlasMastered[active.id]);
    const isBm = !!(state.atlasBookmarks && state.atlasBookmarks[active.id]);
    const cqs = CONCEPT_QS[active.id] || [];
    const cqDone = cqs.filter((q) => state.cqAttempts && state.cqAttempts[q.id]);
    const cqRight = cqDone.filter((q) => state.cqAttempts[q.id].correct);
    const deep = ATLAS_DEEP[active.id] || {};
    const lm = state.langMode || "both";
    const rtList = deep.realTime || [];
    const varList = deep.variations || [];
    const totalExCnt = (active.examples || []).length + rtList.length;

    let tabBody = "";
    if (atlasTab === "tutor") {
      tabBody = `
        ${lm !== "en" && deep.tanglish ? `
          <section class="tanglish-box">
            <div class="block-hdr"><span>Tanglish Intuition (Simple Explanation)</span><span class="chip chip-tertiary" style="font-size:10px;">EN | Tanglish | Both</span></div>
            <p>${renderInline(deep.tanglish)}</p>
          </section>` : ""}
        <div class="purpose-grid">
          <div class="purpose-card p-why">
            <h4>Why Does This Exist? (Purpose)</h4>
            <p>${renderInline(active.purpose)}</p>
          </div>
          <div class="purpose-card p-use">
            <h4>Where Is It Used? (Real-World &amp; GATE)</h4>
            <p>${renderInline(active.usage)}</p>
          </div>
        </div>
        ${deep.career ? `
          <div class="career-box">
            <h4>Career, Production &amp; Interview Impact</h4>
            <p>${renderInline(deep.career)}</p>
          </div>` : ""}
        ${lm !== "tanglish" ? `
          <section class="playbook-block b-examples">
            <div class="block-hdr">Visual Intuition (Plain English First)</div>
            <p>${renderInline(active.intuition)}</p>
          </section>` : ""}
        <div class="viz-box">
          <div class="viz-hdr">
            <span>Interactive Concept Visualizer</span>
            <span class="chip chip-primary chip-mono">${escHtml(active.code)}</span>
          </div>
          <div id="atlasVizMount"></div>
        </div>
        ${(deep.deepPoints || []).length ? `
          <section class="playbook-block b-terms">
            <div class="block-hdr">Deep Key Points, Proofs &amp; Subtle Distinctions</div>
            <ul class="deep-list">${deep.deepPoints.map((dp) => `<li>${renderInline(dp)}</li>`).join("")}</ul>
          </section>` : ""}
        <section class="playbook-block b-theory">
          <div class="block-hdr">Complete Revision Theory &amp; Formulas</div>
          ${renderRich(active.theory)}
        </section>
        ${deep.formulaCard ? `
          <div class="formula-card-box">
            <div class="formula-card-lbl">One-Line Exam Formula Card</div>
            <div>${escHtml(deep.formulaCard)}</div>
          </div>` : ""}
        <section class="playbook-block b-tricks">
          <div class="block-hdr">1-Minute Quick Revision Card</div>
          <ul>${(active.quickRev || []).map((r) => `<li>${renderInline(r)}</li>`).join("")}</ul>
        </section>
      `;
    } else if (atlasTab === "examples") {
      tabBody = `
        <div style="font-size:13px;color:var(--text-muted);margin-bottom:12px;">Work through <strong>${(active.examples || []).length} graded exam steps</strong> (Foundation → Standard → GATE Twist → Edge Case) plus <strong>${rtList.length} real-time industry examples</strong>:</div>
        ${active.examples.map((ex, i) => `
          <div class="ex-card ${i === 2 ? "ex-twist" : (i === 3 ? "ex-edge" : "")}">
            ${renderRich(ex)}
          </div>
        `).join("")}
        ${rtList.length ? `
          <h3 style="font-size:16.5px;margin:20px 0 8px;">Real-Time Industry &amp; Everyday Applications</h3>
          <div class="rt-grid">
            ${rtList.map((rt) => `<div class="rt-card">${renderInline(rt)}</div>`).join("")}
          </div>` : ""}
      `;
    } else if (atlasTab === "angles") {
      tabBody = `
        ${varList.length ? `
          <section class="playbook-block b-terms">
            <div class="block-hdr">Question Types &amp; Variations Matrix</div>
            <table class="data-table">
              <thead><tr><th style="width:32%;">Question Type / Archetype</th><th>How IITs Phrase, Twist &amp; Vary It</th></tr></thead>
              <tbody>
                ${varList.map(([tp, tw]) => `<tr><td><strong>${renderInline(tp)}</strong></td><td>${renderInline(tw)}</td></tr>`).join("")}
              </tbody>
            </table>
          </section>` : ""}
        <section class="playbook-block b-angles">
          <div class="block-hdr">How IITs Twist This Concept (Exam Angles)</div>
          <ul>${(active.angles || []).map((a) => `<li>${renderInline(a)}</li>`).join("")}</ul>
        </section>
        <section class="playbook-block b-tricks">
          <div class="block-hdr">Hidden Techniques &amp; Speed Shortcuts</div>
          <ul>${(active.tricks || []).map((tr) => `<li>${renderInline(tr)}</li>`).join("")}</ul>
        </section>
        <section class="playbook-block" style="border-left:4px solid var(--error);background:var(--error-container);color:var(--on-error-container);">
          <div class="block-hdr" style="color:var(--on-error-container);">Classic Traps &amp; Common Mistakes</div>
          <ul>${(active.traps || []).map((tp) => `<li>${renderInline(tp)}</li>`).join("")}</ul>
        </section>
      `;
    } else {
      tabBody = `
        <div class="bank-banner" style="margin-bottom:14px;">
          <span><strong>${active.title} — Dedicated 10-Question Concept Quiz</strong> · Scored: <strong>${cqDone.length}/${cqs.length}</strong> (${cqRight.length} correct)</span>
          <div style="display:flex;gap:6px;">
            ${cqDone.length ? `<button class="btn btn-sm" id="resetCqBtn">Reset Quiz</button>` : ""}
            <button class="btn btn-sm btn-primary" id="jump10kFromCq">Open Full ${active.code} Bank (1,250 Qs)</button>
          </div>
        </div>
        ${cqs.map((q, qi) => {
          const att = state.cqAttempts && state.cqAttempts[q.id];
          const val = att ? att.userAns : (cqDraft[q.id] !== undefined ? cqDraft[q.id] : (q.t === "MSQ" ? [] : ""));
          const ansHtml = (q.t === "MCQ" || q.t === "MSQ")
            ? `<div class="opt-list" style="margin:10px 0;">
                ${q.o.map((opt, oi) => {
                  const L = ["A","B","C","D"][oi];
                  const isSel = q.t === "MCQ" ? val === L : Array.isArray(val) && val.includes(L);
                  const isKey = q.t === "MCQ" ? q.a === L : q.a.includes(L);
                  let cls = "";
                  if (att) { if (isKey) cls = "correct"; else if (isSel && !isKey) cls = "wrong"; }
                  else if (isSel) cls = "selected";
                  return `<button class="opt-item ${cls}" style="padding:8px 11px;" data-cqopt="${q.id}|${L}|${q.t}" ${att ? "disabled" : ""}>
                    <span class="opt-key" style="width:22px;height:22px;font-size:11px;">${L}</span>
                    <span class="opt-body" style="font-size:13px;">${renderInline(opt)}</span>
                  </button>`;
                }).join("")}
               </div>`
            : `<div class="nat-box" style="margin:10px 0;padding:10px 12px;">
                 <input type="text" class="nat-input tabular" style="margin-top:0;font-size:15px;width:220px;" data-cqnat="${q.id}" value="${escHtml(val)}" placeholder="Enter numeric value..." ${att ? "disabled" : ""} />
               </div>`;
          return `
            <div class="cq-item">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
                <div class="q-chips">
                  <span class="chip chip-primary chip-mono">Q.${qi + 1}</span>
                  <span class="chip ${q.t==="MSQ"?"chip-warning":q.t==="NAT"?"chip-primary":"chip-neutral"}">${q.t}</span>
                  <span class="chip chip-tertiary chip-mono">${q.m}M</span>
                  <span class="chip chip-neutral">${escHtml(q.ang)}</span>
                </div>
                ${att ? `<span class="chip ${att.correct?"chip-success":"chip-error"}">${att.correct?"✓ Correct":"✗ Wrong"}</span>` : `<button class="btn btn-sm btn-primary" data-cqchk="${q.id}">Check</button>`}
              </div>
              <div class="q-prompt" style="margin-bottom:8px;font-size:14px;">${renderRich(q.q)}</div>
              ${ansHtml}
              ${att ? `<div class="sol-drawer" style="margin-top:8px;padding:10px 12px;">
                <div><strong>Key:</strong> <code class="inline-code">${escHtml(fmtAnswerKey(q))}</code> &nbsp;|&nbsp; ${renderRich(q.sol)}</div>
                ${q.tr ? `<div class="sol-trick" style="margin-top:6px;"><strong>Trick:</strong> ${renderInline(q.tr)}</div>` : ""}
              </div>` : ""}
            </div>`;
        }).join("")}
      `;
    }

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>Visual Concept Atlas (103 Syllabus Topics)</h1>
          <div class="page-sub">1-to-1 coverage of the official GATE 2027 DA &amp; GA IIT Madras PDFs · Interactive Visuals · 412 Examples · 1,030 Topic Qs</div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button class="btn btn-sm" id="jumpRevModeBtn">1-Min Revision Grid</button>
          <button class="btn btn-sm" id="printAtlasBtn">Print Topic</button>
        </div>
      </div>

      <div class="notes-layout">
        <aside class="outline-panel">
          <input type="search" class="input" id="atlasSearchInp" placeholder="Search 103 syllabus topics..." value="${escHtml(atlasSearch)}" />
          <div style="margin-top:6px;font-size:11px;color:var(--text-faint);">
            ${Object.values(state.atlasMastered || {}).filter(Boolean).length} / ${ATLAS_TOPICS.length} mastered
          </div>
          ${outlineHtml}
        </aside>

        <article class="reader-card">
          <div class="reader-inner" style="max-width:78ch;">
            <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
              <span class="chip chip-primary chip-mono">${active.code}</span>
              <span class="chip chip-neutral">${escHtml(active.section)}</span>
              <span class="chip chip-success chip-mono">${cqRight.length}/${cqs.length} quiz</span>
            </div>
            <div class="atlas-syllabus-pill"><strong>Official Syllabus:</strong> "${escHtml(active.syllabusQuote)}"</div>
            <h2 class="reader-title" style="margin-top:10px;">${escHtml(active.title)}</h2>
            <p style="color:var(--text-muted);font-size:14.5px;margin:0 0 12px;">${renderInline(active.tagline)}</p>

            <div class="reader-toolbar" style="margin-bottom:14px;">
              <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
                <label class="btn btn-sm ${isMastered ? "chip-success" : ""}" style="cursor:pointer;">
                  <input type="checkbox" id="atlasMasterChk" ${isMastered ? "checked" : ""} style="accent-color:var(--success);" />
                  <span>${isMastered ? "Mastered" : "Mark Mastered"}</span>
                </label>
                <button class="btn btn-sm ${isBm ? "active-toggle" : ""}" id="atlasBmBtn">${isBm ? "★ Saved" : "☆ Save"}</button>
              </div>
              <div style="display:flex;gap:6px;flex-wrap:wrap;">
                ${(active.videos || []).map((v) => `<a class="res-pill" href="${escHtml(v.url)}" target="_blank" rel="noopener noreferrer">${escHtml(v.label)} ↗</a>`).join("")}
              </div>
            </div>

            <div class="atlas-tabs">
              ${[
                ["tutor", "1. Tutor & Interactive Visual"],
                ["examples", `2. Examples (${totalExCnt})`],
                ["angles", "3. Types & Variations"],
                ["quiz", `4. Test Concept (${cqs.length} Qs)`]
              ].map(([k, lbl]) => `<button class="atlas-tab ${atlasTab === k ? "active" : ""}" data-atab="${k}">${lbl}</button>`).join("")}
            </div>

            ${tabBody}

            <div style="display:flex;justify-content:space-between;gap:10px;margin-top:22px;padding-top:16px;border-top:1px solid var(--border-subtle);">
              <button class="btn btn-sm" id="prevAtlasBtn" ${prevT ? "" : "disabled"}>← ${prevT ? escHtml(prevT.title.slice(0, 26)) : "Start"}</button>
              <button class="btn btn-sm btn-primary" id="nextAtlasBtn" ${nextT ? "" : "disabled"}>${nextT ? escHtml(nextT.title.slice(0, 26)) : "End"} →</button>
            </div>
          </div>
        </article>
      </div>
    `;

    // Mount live interactive visualizer!
    if (atlasTab === "tutor" && window.GATE_VISUALS) {
      window.GATE_VISUALS.mount($("#atlasVizMount"), active.visual);
    }

    $$("[data-tid]", root).forEach((b) => b.addEventListener("click", () => {
      state.lastAtlasId = b.dataset.tid; atlasTab = "tutor"; saveState(); render(); window.scrollTo(0, 0);
    }));
    $("#atlasSearchInp").addEventListener("input", (e) => {
      atlasSearch = e.target.value;
      const pos = e.target.selectionStart;
      render();
      const inp = $("#atlasSearchInp");
      if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
    });
    $$("[data-atab]", root).forEach((b) => b.addEventListener("click", () => { atlasTab = b.dataset.atab; render(); }));
    $("#atlasMasterChk").addEventListener("change", (e) => {
      if (!state.atlasMastered) state.atlasMastered = {};
      state.atlasMastered[active.id] = e.target.checked;
      saveState(); render();
    });
    $("#atlasBmBtn").addEventListener("click", () => {
      if (!state.atlasBookmarks) state.atlasBookmarks = {};
      state.atlasBookmarks[active.id] = !state.atlasBookmarks[active.id];
      saveState(); render();
    });
    $("#printAtlasBtn").addEventListener("click", () => window.print());
    $("#jumpRevModeBtn").addEventListener("click", () => navigate("revision"));
    if (prevT) $("#prevAtlasBtn").addEventListener("click", () => { state.lastAtlasId = prevT.id; atlasTab = "tutor"; saveState(); render(); window.scrollTo(0, 0); });
    if (nextT) $("#nextAtlasBtn").addEventListener("click", () => { state.lastAtlasId = nextT.id; atlasTab = "tutor"; saveState(); render(); window.scrollTo(0, 0); });

    // Concept Quiz handlers
    const jc = $("#jump10kFromCq");
    if (jc) jc.addEventListener("click", () => navigate("practice", { filter: { section: active.section } }));
    const rc = $("#resetCqBtn");
    if (rc) rc.addEventListener("click", () => {
      for (const q of cqs) { delete state.cqAttempts[q.id]; delete cqDraft[q.id]; }
      saveState(); render();
    });
    $$("[data-cqopt]", root).forEach((b) => b.addEventListener("click", () => {
      const [qid, L, tp] = b.dataset.cqopt.split("|");
      if (tp === "MCQ") cqDraft[qid] = L;
      else {
        const cur = Array.isArray(cqDraft[qid]) ? [...cqDraft[qid]] : [];
        const i = cur.indexOf(L);
        if (i >= 0) cur.splice(i, 1); else cur.push(L);
        cqDraft[qid] = cur.sort();
      }
      render();
    }));
    $$("[data-cqnat]", root).forEach((inp) => inp.addEventListener("input", (e) => {
      cqDraft[inp.dataset.cqnat] = e.target.value;
    }));
    $$("[data-cqchk]", root).forEach((b) => b.addEventListener("click", () => {
      const qid = b.dataset.cqchk;
      const qObj = cqs.find((x) => x.id === qid);
      if (!qObj) return;
      const val = qObj.t === "NAT" ? (cqDraft[qid] || "") : cqDraft[qid];
      const res = gradeQuestion(qObj, val);
      if (!res.attempted) { alert("Select an option or enter a numeric value first."); return; }
      if (!state.cqAttempts) state.cqAttempts = {};
      state.cqAttempts[qid] = { userAns: val, correct: res.correct, ts: Date.now() };
      saveState(); render();
    }));
  }

  // ========================================================================
  // VIEW 1C: 1-MINUTE REVISION CARDS (ALL 103 TOPICS, PRINTABLE!)
  // ========================================================================
  function renderRevision(root) {
    const q = revSearch.trim().toLowerCase();
    const list = ATLAS_TOPICS.filter((t) => {
      if (revCat !== "ALL" && t.code !== revCat) return false;
      if (revOnlyPending && state.atlasMastered && state.atlasMastered[t.id]) return false;
      if (q && !`${t.title} ${t.tagline} ${(t.quickRev || []).join(" ")} ${t.syllabusQuote}`.toLowerCase().includes(q)) return false;
      return true;
    });
    const masteredCnt = Object.values(state.atlasMastered || {}).filter(Boolean).length;

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>1-Minute Revision Cards (${list.length} / ${ATLAS_TOPICS.length})</h1>
          <div class="page-sub">Rapid exam-week formula &amp; trap recall across every single GATE 2027 syllabus topic · ${masteredCnt}/${ATLAS_TOPICS.length} mastered</div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
          <input type="search" class="input" id="revSearchInp" placeholder="Filter formulas..." value="${escHtml(revSearch)}" style="width:200px;" />
          <label class="btn btn-sm" style="cursor:pointer;">
            <input type="checkbox" id="revPendChk" ${revOnlyPending ? "checked" : ""} style="accent-color:var(--primary);" />
            <span>Unmastered Only</span>
          </label>
          <button class="btn btn-sm" id="printRevBtn">Print Cheat-Sheet</button>
        </div>
      </div>

      <div class="cat-pills">
        ${["ALL", ...ATLAS_ORDER].map((c) => `<button class="cat-pill ${revCat === c ? "active" : ""}" data-revcat="${c}">${c}</button>`).join("")}
      </div>

      <div class="rev-grid">
        ${list.map((t) => {
          const done = !!(state.atlasMastered && state.atlasMastered[t.id]);
          const deep = ATLAS_DEEP[t.id] || {};
          const lm = state.langMode || "both";
          return `
            <div class="rev-card ${done ? "done" : ""}">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
                <span class="chip chip-primary chip-mono">${t.code}</span>
                <label style="font-size:11.5px;display:flex;align-items:center;gap:4px;cursor:pointer;color:var(--text-muted);">
                  <input type="checkbox" data-rmst="${t.id}" ${done ? "checked" : ""} style="accent-color:var(--success);" />
                  <span>${done ? "Done" : "Mark"}</span>
                </label>
              </div>
              <h3>${escHtml(t.title)}</h3>
              ${deep.formulaCard ? `<div class="rev-formula-mini">${escHtml(deep.formulaCard)}</div>` : ""}
              ${lm !== "en" && deep.tanglish ? `<div class="rev-tanglish-mini">${renderInline(deep.tanglish)}</div>` : ""}
              <ul class="rev-bullets">${(t.quickRev || []).map((b) => `<li>${renderInline(b)}</li>`).join("")}</ul>
              <div style="display:flex;gap:6px;margin-top:auto;padding-top:6px;">
                <button class="btn btn-sm btn-primary" style="flex:1;" data-ropen="${t.id}" data-rtab="tutor">Open Tutor &amp; Visual</button>
                <button class="btn btn-sm" data-ropen="${t.id}" data-rtab="quiz">10 Qs</button>
              </div>
            </div>`;
        }).join("")}
      </div>
    `;

    $$("[data-revcat]", root).forEach((b) => b.addEventListener("click", () => { revCat = b.dataset.revcat; render(); }));
    $("#revPendChk").addEventListener("change", (e) => { revOnlyPending = e.target.checked; render(); });
    $("#printRevBtn").addEventListener("click", () => window.print());
    $("#revSearchInp").addEventListener("input", (e) => {
      revSearch = e.target.value;
      const pos = e.target.selectionStart;
      render();
      const inp = $("#revSearchInp");
      if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
    });
    $$("[data-rmst]", root).forEach((el) => el.addEventListener("change", (e) => {
      if (!state.atlasMastered) state.atlasMastered = {};
      state.atlasMastered[el.dataset.rmst] = e.target.checked;
      saveState(); render();
    }));
    $$("[data-ropen]", root).forEach((b) => b.addEventListener("click", () => navigate("atlas", { topicId: b.dataset.ropen, tab: b.dataset.rtab })));
  }

  // ========================================================================
  // VIEW 1D: GENERAL APTITUDE MASTER LAB (Formulas · 32 Patterns · 135 Qs)
  // ========================================================================
  function renderGaLab(root) {
    const fsCats = GA_MASTER.formulaSheet || [];
    const pats = GA_MASTER.patterns || [];
    const eqs = GA_MASTER.extraQuestions || [];
    const lm = state.langMode || "both";
    const doneAll = eqs.filter((q) => state.gaxAttempts && state.gaxAttempts[q.id]);
    const okAll = doneAll.filter((q) => state.gaxAttempts[q.id].correct);

    let tabHtml = "";
    if (gaLabTab === "formulas") {
      const fq = gaFsSearch.trim().toLowerCase();
      const shownCats = fsCats.filter((c) => {
        if (!fq) return true;
        return `${c.cat} ${c.items.map((x) => x.join(" ")).join(" ")}`.toLowerCase().includes(fq);
      });
      tabHtml = `
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:14px;">
          <input type="search" class="input" id="gaFsSearchInp" placeholder="Search GA formulas (e.g., alligation, clock, cube)..." value="${escHtml(gaFsSearch)}" style="max-width:360px;" />
          <div style="display:flex;gap:8px;">
            <button class="btn btn-sm" id="printGaFsBtn">Print / Save PDF</button>
            <button class="btn btn-sm btn-primary" id="goMasterFsFromGa">All 8-Section Formula Sheet →</button>
          </div>
        </div>
        <div class="formula-sheet-grid">
          ${shownCats.map((c) => `
            <div class="fs-card">
              <h3><span>${escHtml(c.cat)}</span><span class="chip chip-primary chip-mono">${c.items.length}</span></h3>
              <table class="fs-table">
                <tbody>
                  ${c.items.map(([k, v]) => `<tr><td>${renderInline(k)}</td><td>${renderInline(v)}</td></tr>`).join("")}
                </tbody>
              </table>
            </div>
          `).join("")}
        </div>
      `;
    } else if (gaLabTab === "patterns") {
      const pq = gaPatSearch.trim().toLowerCase();
      const shownPats = pats.filter((p) => {
        if (gaPatCat !== "ALL" && p.cat !== gaPatCat) return false;
        if (pq && !`${p.title} ${p.formula} ${p.variations} ${p.tip} ${p.tanglish} ${p.example}`.toLowerCase().includes(pq)) return false;
        return true;
      });
      tabHtml = `
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:10px;">
          <div class="cat-pills" style="margin:0;">
            ${["ALL", "Quant", "Analytical", "Spatial", "Verbal"].map((c) => `<button class="cat-pill ${gaPatCat === c ? "active" : ""}" data-gpcat="${c}">${c}</button>`).join("")}
          </div>
          <input type="search" class="input" id="gaPatSearchInp" placeholder="Search 32 patterns..." value="${escHtml(gaPatSearch)}" style="width:240px;" />
        </div>
        <div style="font-size:12.5px;color:var(--text-muted);margin-bottom:12px;">Showing <strong>${shownPats.length} / ${pats.length}</strong> recurring GATE GA patterns with variations, Tanglish hooks &amp; live visualizers (Trains, Venn, Pie, Calendar, Cubes, Clocks!):</div>
        <div class="ga-pat-grid">
          ${shownPats.map((p) => {
            const open = !!gaOpenViz[p.id];
            return `
              <div class="ga-pat-card">
                <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
                  <span class="chip chip-secondary chip-mono">${escHtml(p.cat)} · ${escHtml(p.id.toUpperCase())}</span>
                  <button class="btn btn-sm ga-viz-btn ${open ? "btn-primary" : ""}" data-gpviz="${p.id}">${open ? "Hide Visual" : "Show Visual"}</button>
                </div>
                <h3>${escHtml(p.title)}</h3>
                <div class="ga-pat-formula">${escHtml(p.formula)}</div>
                <div style="font-size:13px;line-height:1.55;"><strong>Variations:</strong> ${renderInline(p.variations)}</div>
                <div style="font-size:12.8px;line-height:1.5;color:var(--secondary);"><strong>Speed Tip:</strong> ${renderInline(p.tip)}</div>
                ${lm !== "en" && p.tanglish ? `<div class="rev-tanglish-mini"><strong>Tanglish:</strong> ${renderInline(p.tanglish)}</div>` : ""}
                <div class="ex-card" style="margin:0;padding:9px 12px;font-size:12.8px;"><strong>Example:</strong> ${renderInline(p.example)}</div>
                ${open && p.viz ? `<div class="ga-pat-viz-slot" id="gaviz-${p.id}"></div>` : ""}
              </div>`;
          }).join("")}
        </div>
      `;
    } else {
      const dq = gaDrillSearch.trim().toLowerCase();
      const cats = ["ALL", ...Array.from(new Set(eqs.map((q) => q.cat)))];
      const shownQs = eqs.filter((q) => {
        if (gaDrillCat !== "ALL" && q.cat !== gaDrillCat) return false;
        if (gaDrillType !== "ALL" && q.t !== gaDrillType) return false;
        if (dq && !`${q.id} ${q.q} ${q.ang} ${q.tr} ${q.sol}`.toLowerCase().includes(dq)) return false;
        return true;
      });
      tabHtml = `
        <div class="bank-banner">
          <span><strong>Extra GA Drill (${eqs.length} Qs)</strong> · Solved: <strong>${doneAll.length}/${eqs.length}</strong> (${okAll.length} correct) · Showing <strong>${shownQs.length}</strong></span>
          <div style="display:flex;gap:6px;flex-wrap:wrap;">
            ${doneAll.length ? `<button class="btn btn-sm" id="resetGaxBtn">Reset Drill</button>` : ""}
            <button class="btn btn-sm btn-primary" id="jumpGa1250Btn">Open Full GA Bank (1,250 Qs) →</button>
          </div>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:12px;">
          <div class="cat-pills" style="margin:0;">
            ${cats.map((c) => `<button class="cat-pill ${gaDrillCat === c ? "active" : ""}" data-gdcat="${escHtml(c)}">${escHtml(c)}</button>`).join("")}
          </div>
          <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;">
            <select class="select" id="gaDrillTypeSel" style="width:120px;">
              ${["ALL", "MCQ", "MSQ", "NAT"].map((t) => `<option value="${t}" ${gaDrillType === t ? "selected" : ""}>${t === "ALL" ? "All Types" : t}</option>`).join("")}
            </select>
            <input type="search" class="input" id="gaDrillSearchInp" placeholder="Search GA Qs..." value="${escHtml(gaDrillSearch)}" style="width:200px;" />
          </div>
        </div>
        ${shownQs.map((q) => {
          const att = state.gaxAttempts && state.gaxAttempts[q.id];
          const val = att ? att.userAns : (gaDrillDraft[q.id] !== undefined ? gaDrillDraft[q.id] : (q.t === "MSQ" ? [] : ""));
          const ansUi = (q.t === "MCQ" || q.t === "MSQ")
            ? `<div class="opt-list" style="margin:10px 0;">
                ${q.o.map((opt, oi) => {
                  const L = ["A","B","C","D"][oi];
                  const isSel = q.t === "MCQ" ? val === L : Array.isArray(val) && val.includes(L);
                  const isKey = q.t === "MCQ" ? q.a === L : q.a.includes(L);
                  let cls = "";
                  if (att) { if (isKey) cls = "correct"; else if (isSel && !isKey) cls = "wrong"; }
                  else if (isSel) cls = "selected";
                  return `<button class="opt-item ${cls}" style="padding:8px 11px;" data-gxopt="${q.id}|${L}|${q.t}" ${att ? "disabled" : ""}>
                    <span class="opt-key" style="width:22px;height:22px;font-size:11px;">${L}</span>
                    <span class="opt-body" style="font-size:13px;">${renderInline(opt)}</span>
                  </button>`;
                }).join("")}
               </div>`
            : `<div class="nat-box" style="margin:10px 0;padding:10px 12px;">
                 <input type="text" class="nat-input tabular" style="margin-top:0;font-size:15px;width:220px;" data-gxnat="${q.id}" value="${escHtml(val)}" placeholder="Enter numeric value..." ${att ? "disabled" : ""} />
               </div>`;
          return `
            <div class="cq-item">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
                <div class="q-chips">
                  <span class="chip chip-primary chip-mono">${q.id}</span>
                  <span class="chip chip-neutral">${escHtml(q.cat)}</span>
                  <span class="chip ${q.t==="MSQ"?"chip-warning":q.t==="NAT"?"chip-primary":"chip-neutral"}">${q.t}</span>
                  <span class="chip chip-tertiary chip-mono">${q.m}M</span>
                  <span class="chip chip-neutral">${escHtml(q.ang)}</span>
                </div>
                ${att ? `<span class="chip ${att.correct?"chip-success":"chip-error"}">${att.correct?"✓ Correct":"✗ Wrong"}</span>` : `<button class="btn btn-sm btn-primary" data-gxchk="${q.id}">Check</button>`}
              </div>
              <div class="q-prompt" style="margin-bottom:8px;font-size:14px;">${renderRich(q.q)}</div>
              ${ansUi}
              ${att ? `<div class="sol-drawer" style="margin-top:8px;padding:10px 12px;">
                <div><strong>Key:</strong> <code class="inline-code">${escHtml(fmtAnswerKey(q))}</code> &nbsp;|&nbsp; ${renderRich(q.sol)}</div>
                ${q.tr ? `<div class="sol-trick" style="margin-top:6px;"><strong>Trick:</strong> ${renderInline(q.tr)}</div>` : ""}
              </div>` : ""}
            </div>`;
        }).join("")}
      `;
    }

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>General Aptitude Master Lab (15 Marks Fixed!)</h1>
          <div class="page-sub">${fsCats.length} Formula Sheet Sections · ${pats.length} Patterns &amp; Variations (with Tanglish + Visuals) · ${eqs.length} Extra MCQ/MSQ/NAT Questions</div>
        </div>
        <button class="btn btn-sm btn-secondary" id="gaHeadBankBtn">Practice 1,250 GA Qs</button>
      </div>
      <div class="atlas-tabs">
        <button class="atlas-tab ${gaLabTab === "formulas" ? "active" : ""}" data-gltab="formulas">1. GA Formula Sheet (${fsCats.length})</button>
        <button class="atlas-tab ${gaLabTab === "patterns" ? "active" : ""}" data-gltab="patterns">2. Patterns &amp; Variations (${pats.length})</button>
        <button class="atlas-tab ${gaLabTab === "drill" ? "active" : ""}" data-gltab="drill">3. Extra GA Drill (${eqs.length} Qs)</button>
      </div>
      ${tabHtml}
    `;

    // Mount inline visualizers for expanded GA pattern cards
    if (gaLabTab === "patterns" && window.GATE_VISUALS) {
      for (const p of pats) {
        if (gaOpenViz[p.id] && p.viz) {
          const el = $(`#gaviz-${p.id}`, root);
          if (el) window.GATE_VISUALS.mount(el, { kind: p.viz });
        }
      }
    }

    $("#gaHeadBankBtn").addEventListener("click", () => navigate("practice", { filter: { section: "General Aptitude" } }));
    $$("[data-gltab]", root).forEach((b) => b.addEventListener("click", () => { gaLabTab = b.dataset.gltab; render(); }));

    if (gaLabTab === "formulas") {
      $("#gaFsSearchInp").addEventListener("input", (e) => {
        gaFsSearch = e.target.value; const pos = e.target.selectionStart; render();
        const inp = $("#gaFsSearchInp"); if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
      });
      $("#printGaFsBtn").addEventListener("click", () => window.print());
      $("#goMasterFsFromGa").addEventListener("click", () => navigate("formulas"));
    } else if (gaLabTab === "patterns") {
      $$("[data-gpcat]", root).forEach((b) => b.addEventListener("click", () => { gaPatCat = b.dataset.gpcat; render(); }));
      $("#gaPatSearchInp").addEventListener("input", (e) => {
        gaPatSearch = e.target.value; const pos = e.target.selectionStart; render();
        const inp = $("#gaPatSearchInp"); if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
      });
      $$("[data-gpviz]", root).forEach((b) => b.addEventListener("click", () => {
        const pid = b.dataset.gpviz; gaOpenViz[pid] = !gaOpenViz[pid]; render();
      }));
    } else {
      $$("[data-gdcat]", root).forEach((b) => b.addEventListener("click", () => { gaDrillCat = b.dataset.gdcat; render(); }));
      $("#gaDrillTypeSel").addEventListener("change", (e) => { gaDrillType = e.target.value; render(); });
      $("#gaDrillSearchInp").addEventListener("input", (e) => {
        gaDrillSearch = e.target.value; const pos = e.target.selectionStart; render();
        const inp = $("#gaDrillSearchInp"); if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
      });
      $("#jumpGa1250Btn").addEventListener("click", () => navigate("practice", { filter: { section: "General Aptitude" } }));
      const rb = $("#resetGaxBtn");
      if (rb) rb.addEventListener("click", () => { state.gaxAttempts = {}; gaDrillDraft = {}; saveState(); render(); });
      $$("[data-gxopt]", root).forEach((b) => b.addEventListener("click", () => {
        const [qid, L, tp] = b.dataset.gxopt.split("|");
        if (tp === "MCQ") gaDrillDraft[qid] = L;
        else {
          const cur = Array.isArray(gaDrillDraft[qid]) ? [...gaDrillDraft[qid]] : [];
          const i = cur.indexOf(L);
          if (i >= 0) cur.splice(i, 1); else cur.push(L);
          gaDrillDraft[qid] = cur.sort();
        }
        render();
      }));
      $$("[data-gxnat]", root).forEach((inp) => inp.addEventListener("input", (e) => {
        gaDrillDraft[inp.dataset.gxnat] = e.target.value;
      }));
      $$("[data-gxchk]", root).forEach((b) => b.addEventListener("click", () => {
        const qid = b.dataset.gxchk;
        const qObj = eqs.find((x) => x.id === qid);
        if (!qObj) return;
        const val = qObj.t === "NAT" ? (gaDrillDraft[qid] || "") : gaDrillDraft[qid];
        const res = gradeQuestion(qObj, val);
        if (!res.attempted) { alert("Select an option or enter a numeric value first."); return; }
        if (!state.gaxAttempts) state.gaxAttempts = {};
        state.gaxAttempts[qid] = { userAns: val, correct: res.correct, ts: Date.now() };
        saveState(); render();
      }));
    }
  }

  // ========================================================================
  // VIEW 1E: PRINTABLE MASTER FORMULA SHEET (ALL 8 SECTIONS + 103 CARDS)
  // ========================================================================
  function renderFormulas(root) {
    const q = fsSearch.trim().toLowerCase();
    const sections = ATLAS_ORDER.filter((c) => fsCat === "ALL" || fsCat === c);
    const gaFsCats = GA_MASTER.formulaSheet || [];

    const cardsHtml = sections.map((code) => {
      const m = CODE_TO_META[code];
      const topics = (ATLAS_PARTS[code] || []).filter((t) => {
        const d = ATLAS_DEEP[t.id] || {};
        if (!q) return true;
        return `${t.title} ${d.formulaCard || ""} ${t.tagline}`.toLowerCase().includes(q);
      });
      if (!topics.length) return "";
      return `
        <div class="fs-card fs-card-wide">
          <h3><span>${code} · ${escHtml(m ? m.name : code)}</span><span class="chip chip-primary chip-mono">${topics.length} formulas</span></h3>
          <table class="fs-table">
            <tbody>
              ${topics.map((t) => {
                const d = ATLAS_DEEP[t.id] || {};
                return `<tr>
                  <td><button class="btn btn-ghost btn-sm" style="padding:1px 4px;text-align:left;color:var(--primary);white-space:normal;" data-fsopen="${t.id}">${escHtml(t.title)} ↗</button></td>
                  <td style="font-family:var(--font-mono);font-size:12px;">${escHtml(d.formulaCard || t.tagline)}</td>
                </tr>`;
              }).join("")}
            </tbody>
          </table>
        </div>
      `;
    }).join("");

    const showGaExtras = (fsCat === "ALL" || fsCat === "GA");
    const gaTablesHtml = showGaExtras ? gaFsCats.filter((c) => {
      if (!q) return true;
      return `${c.cat} ${c.items.map((x) => x.join(" ")).join(" ")}`.toLowerCase().includes(q);
    }).map((c) => `
      <div class="fs-card">
        <h3><span>GA · ${escHtml(c.cat)}</span><span class="chip chip-secondary chip-mono">${c.items.length}</span></h3>
        <table class="fs-table">
          <tbody>${c.items.map(([k, v]) => `<tr><td>${renderInline(k)}</td><td>${renderInline(v)}</td></tr>`).join("")}</tbody>
        </table>
      </div>
    `).join("") : "";

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>Master Formula Sheet (All 8 Sections · 103 Topics + 11 GA Packs)</h1>
          <div class="page-sub">One-stop printable exam-eve desk reference covering every core concept and General Aptitude shortcut</div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
          <input type="search" class="input" id="fsSearchInp" placeholder="Search any formula..." value="${escHtml(fsSearch)}" style="width:220px;" />
          <button class="btn btn-sm btn-primary" id="printMasterFsBtn">Print / Save PDF</button>
        </div>
      </div>
      <div class="cat-pills">
        ${["ALL", ...ATLAS_ORDER].map((c) => `<button class="cat-pill ${fsCat === c ? "active" : ""}" data-fscat="${c}">${c}</button>`).join("")}
      </div>
      <div class="formula-sheet-grid">
        ${gaTablesHtml}
        ${cardsHtml}
      </div>
    `;

    $$("[data-fscat]", root).forEach((b) => b.addEventListener("click", () => { fsCat = b.dataset.fscat; render(); }));
    $("#printMasterFsBtn").addEventListener("click", () => window.print());
    $("#fsSearchInp").addEventListener("input", (e) => {
      fsSearch = e.target.value; const pos = e.target.selectionStart; render();
      const inp = $("#fsSearchInp"); if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
    });
    $$("[data-fsopen]", root).forEach((b) => b.addEventListener("click", () => navigate("atlas", { topicId: b.dataset.fsopen, tab: "tutor" })));
  }

  // ========================================================================
  // VIEW 2: THEORY NOTES & PATTERN PLAYBOOK READER (+ Inline Resource Links)
  // ========================================================================
  function renderNotes(root) {
    const allConcepts = getAllNoteConcepts();
    let active = allConcepts.find((c) => c.id === state.lastNoteId) || allConcepts[0];
    const query = noteSearch.trim().toLowerCase();

    const outlineHtml = NOTES.map((sec) => {
      const matching = sec.concepts.filter((c) => {
        if (!query) return true;
        const hay = `${sec.section} ${c.title} ${c.theory} ${c.examples.join(" ")} ${c.angles.join(" ")} ${c.tricks.join(" ")} ${c.terms.flat().join(" ")}`.toLowerCase();
        return hay.includes(query);
      });
      if (!matching.length) return "";
      return `
        <div class="outline-sec">
          <div class="outline-sec-hdr">${sec.code} · ${escHtml(sec.section)}</div>
          ${matching.map((c) => `
            <button class="outline-item ${c.id === active.id ? "active" : ""}" data-nid="${c.id}">
              <span>${escHtml(c.title)}</span>
              <span class="outline-dot ${state.noteMastered[c.id] ? "done" : ""}"></span>
            </button>
          `).join("")}
        </div>
      `;
    }).join("") || `<div class="empty-state" style="padding:18px 8px;font-size:12.5px;">No concepts match "${escHtml(query)}".</div>`;

    const curPos = allConcepts.findIndex((c) => c.id === active.id);
    const prevC = curPos > 0 ? allConcepts[curPos - 1] : null;
    const nextC = curPos < allConcepts.length - 1 ? allConcepts[curPos + 1] : null;
    const secObj = NOTES.find((n) => n.section === active.section);
    const matchingLinks = (RESOURCES.links || []).filter((r) => r.cat === active.code || (active.code === "GA" && r.id === "r-ibix"));
    const isBm = !!state.noteBookmarks[active.id];
    const isMastered = !!state.noteMastered[active.id];

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>Theory Notes &amp; Pattern Playbook</h1>
          <div class="page-sub">5-block mastery: Core Theory · Worked Examples · All Exam Angles · Hidden Tricks · Look-Alike Terms + matched MIT/IIT lectures</div>
        </div>
        <div style="display:flex;gap:8px;">
          <button class="btn btn-sm" id="printNoteBtn">Print / Save PDF</button>
        </div>
      </div>

      <div class="notes-layout">
        <aside class="outline-panel">
          <input type="search" class="input" id="noteSearchInput" placeholder="Search concepts, tricks, terms..." value="${escHtml(noteSearch)}" />
          <div style="margin-top:6px;font-size:11px;color:var(--text-faint);">
            Standalone markdown also saved in <code class="inline-code">notes/01–08*.md</code>
          </div>
          ${outlineHtml}
        </aside>

        <article class="reader-card">
          <div class="reader-inner">
            <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
              <span class="chip chip-primary chip-mono">${active.code}</span>
              <span class="chip chip-neutral">${escHtml(active.section)}</span>
              <span class="chip chip-secondary chip-mono">${escHtml(secObj.weightage)}</span>
            </div>
            <h2 class="reader-title">${escHtml(active.title)}</h2>
            <div style="display:flex;gap:6px;flex-wrap:wrap;">
              ${active.tags.map((t) => `<span class="chip chip-tertiary">${escHtml(t)}</span>`).join("")}
            </div>

            <div class="reader-toolbar">
              <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
                <label class="btn btn-sm ${isMastered ? "chip-success" : ""}" style="cursor:pointer;">
                  <input type="checkbox" id="masteredChk" ${isMastered ? "checked" : ""} style="accent-color:var(--success);" />
                  <span>${isMastered ? "Mastered" : "Mark Mastered"}</span>
                </label>
                <button class="btn btn-sm ${isBm ? "active-toggle" : ""}" id="noteBmBtn">${isBm ? "★ Bookmarked" : "☆ Bookmark"}</button>
              </div>
              <button class="btn btn-sm btn-primary" id="practiceConceptBtn">Drill ${active.code} (1,250 Qs) →</button>
            </div>

            <section class="playbook-block b-theory">
              <div class="block-hdr">1. Core Theory &amp; Formulas</div>
              ${renderRich(active.theory)}
            </section>
            <section class="playbook-block b-examples">
              <div class="block-hdr">2. Worked Examples (Step-by-Step)</div>
              <ul>${active.examples.map((ex) => `<li>${renderInline(ex)}</li>`).join("")}</ul>
            </section>
            <section class="playbook-block b-angles">
              <div class="block-hdr">3. All Exam Angles (How IITs Twist This)</div>
              <ul>${active.angles.map((ag) => `<li>${renderInline(ag)}</li>`).join("")}</ul>
            </section>
            <section class="playbook-block b-tricks">
              <div class="block-hdr">4. Hidden Techniques &amp; Speed Shortcuts</div>
              <ul>${active.tricks.map((tr) => `<li>${renderInline(tr)}</li>`).join("")}</ul>
            </section>
            <section class="playbook-block b-terms">
              <div class="block-hdr">5. Look-Alike Terms Decoder</div>
              <table class="data-table">
                <thead><tr><th>Term A</th><th>Term B</th><th>Exact Difference / Trap</th></tr></thead>
                <tbody>
                  ${active.terms.map((row) => `
                    <tr>
                      <td><strong>${renderInline(row[0])}</strong></td>
                      <td><strong>${renderInline(row[1])}</strong></td>
                      <td>${renderInline(row[2])}</td>
                    </tr>
                  `).join("")}
                </tbody>
              </table>
            </section>

            ${matchingLinks.length ? `
              <div class="inline-res-strip">
                <strong style="font-size:12.5px;">Recommended MIT / IIT / Book Resources for ${active.code}</strong>
                <div class="inline-res-list">
                  ${matchingLinks.map((r) => `<a class="res-pill" href="${escHtml(r.url)}" target="_blank" rel="noopener noreferrer">${escHtml(r.title)} <span style="opacity:.65;">(${escHtml(r.hours)}) ↗</span></a>`).join("")}
                </div>
              </div>
            ` : ""}

            <div style="display:flex;justify-content:space-between;gap:10px;margin-top:20px;padding-top:16px;border-top:1px solid var(--border-subtle);">
              <button class="btn btn-sm" id="prevNoteBtn" ${prevC ? "" : "disabled"}>← ${prevC ? escHtml(prevC.title.slice(0, 28)) : "Start"}</button>
              <button class="btn btn-sm btn-primary" id="nextNoteBtn" ${nextC ? "" : "disabled"}>${nextC ? escHtml(nextC.title.slice(0, 28)) : "End"} →</button>
            </div>
          </div>
        </article>
      </div>
    `;

    $$("[data-nid]", root).forEach((b) =>
      b.addEventListener("click", () => { state.lastNoteId = b.dataset.nid; saveState(); render(); window.scrollTo(0, 0); })
    );
    $("#noteSearchInput").addEventListener("input", (e) => {
      noteSearch = e.target.value;
      const pos = e.target.selectionStart;
      render();
      const inp = $("#noteSearchInput");
      if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
    });
    $("#masteredChk").addEventListener("change", (e) => { state.noteMastered[active.id] = e.target.checked; saveState(); render(); });
    $("#noteBmBtn").addEventListener("click", () => { state.noteBookmarks[active.id] = !state.noteBookmarks[active.id]; saveState(); render(); });
    $("#printNoteBtn").addEventListener("click", () => window.print());
    $("#practiceConceptBtn").addEventListener("click", () =>
      navigate("practice", { filter: { section: active.section, subtopic: active.subtopic_link || "ALL" } })
    );
    if (prevC) $("#prevNoteBtn").addEventListener("click", () => { state.lastNoteId = prevC.id; saveState(); render(); window.scrollTo(0, 0); });
    if (nextC) $("#nextNoteBtn").addEventListener("click", () => { state.lastNoteId = nextC.id; saveState(); render(); window.scrollTo(0, 0); });
  }

  // ========================================================================
  // VIEW 3: PRACTICE ARENA (10,000 VERIFIED QUESTIONS — LAZY LOADED)
  // ========================================================================
  function getSubtopicsFor(secName) {
    const src = secName === "ALL" ? QUESTIONS : QUESTIONS.filter((q) => q.section === secName);
    return Array.from(new Set(src.map((q) => q.subtopic))).sort();
  }

  function renderPractice(root) {
    const f = state.filters;
    const subtopics = getSubtopicsFor(f.section);
    const q = filteredQs[currentIdx] || null;
    const secMeta = NAME_TO_META[f.section];
    const needLoadAll = f.section === "ALL" && loadedCodes.size < 8;
    const needLoadSec = secMeta && !loadedCodes.has(secMeta.code);

    const bankBanner = needLoadAll
      ? `<div class="bank-banner">
           <span>Currently browsing <strong>${QUESTIONS.length.toLocaleString()}</strong> / <strong>10,000</strong> questions (${loadedCodes.size}/8 full section packs loaded). Load all 10,000 questions once (~4.5 MB total, instant locally).</span>
           <button class="btn btn-sm btn-primary" id="loadAllBankBtn">${bulkLoading ? "Loading..." : "Load All 10,000 Qs"}</button>
         </div>`
      : (needLoadSec
        ? `<div class="bank-banner">
             <span>Showing 100 editorial ${secMeta.code} Qs — click to load all 1,250 verified ${secMeta.code} Qs.</span>
             <button class="btn btn-sm btn-primary" id="loadOneSecBtn">Load 1,250 ${secMeta.code} Qs</button>
           </div>`
        : "");

    const filterHtml = `
      <div class="filter-bar filter-bar-v2">
        <div class="field-wrap">
          <label class="field-lbl">Section</label>
          <select class="select" id="fSection">
            <option value="ALL">All 8 (${loadedCodes.size === 8 ? "10,000" : QUESTIONS.length})</option>
            ${SECTION_META.map((m) => `<option value="${escHtml(m.name)}" ${f.section === m.name ? "selected" : ""}>${m.code}: ${escHtml(m.short)} (${loadedCodes.has(m.code) ? "1,250" : "100+"})</option>`).join("")}
          </select>
        </div>
        <div class="field-wrap">
          <label class="field-lbl">Subtopic</label>
          <select class="select" id="fSubtopic">
            <option value="ALL">All Subtopics</option>
            ${subtopics.map((st) => `<option value="${escHtml(st)}" ${f.subtopic === st ? "selected" : ""}>${escHtml(st)}</option>`).join("")}
          </select>
        </div>
        <div class="field-wrap">
          <label class="field-lbl">Type</label>
          <select class="select" id="fType">
            ${["ALL", "MCQ", "MSQ", "NAT"].map((t) => `<option value="${t}" ${f.type === t ? "selected" : ""}>${t === "ALL" ? "All Types" : t}</option>`).join("")}
          </select>
        </div>
        <div class="field-wrap">
          <label class="field-lbl">Marks</label>
          <select class="select" id="fMarks">
            <option value="ALL" ${f.marks === "ALL" ? "selected" : ""}>1M &amp; 2M</option>
            <option value="1" ${f.marks === "1" ? "selected" : ""}>1 Mark</option>
            <option value="2" ${f.marks === "2" ? "selected" : ""}>2 Marks</option>
          </select>
        </div>
        <div class="field-wrap">
          <label class="field-lbl">Difficulty</label>
          <select class="select" id="fDiff">
            ${["ALL", "Foundation", "GATE Level", "Challenge"].map((d) => `<option value="${d}" ${f.difficulty === d ? "selected" : ""}>${d === "ALL" ? "All Levels" : d}</option>`).join("")}
          </select>
        </div>
        <div class="field-wrap">
          <label class="field-lbl">Origin</label>
          <select class="select" id="fOrigin">
            <option value="ALL" ${f.origin === "ALL" ? "selected" : ""}>All Qs</option>
            <option value="EDITORIAL" ${f.origin === "EDITORIAL" ? "selected" : ""}>Editorial (800)</option>
            <option value="PARAMETRIC" ${f.origin === "PARAMETRIC" ? "selected" : ""}>Solver Drills (9,200)</option>
          </select>
        </div>
        <div class="field-wrap">
          <label class="field-lbl">Status</label>
          <select class="select" id="fStatus">
            <option value="ALL" ${f.status === "ALL" ? "selected" : ""}>All</option>
            <option value="UNSOLVED" ${f.status === "UNSOLVED" ? "selected" : ""}>Unsolved</option>
            <option value="CORRECT" ${f.status === "CORRECT" ? "selected" : ""}>Correct</option>
            <option value="INCORRECT" ${f.status === "INCORRECT" ? "selected" : ""}>Incorrect</option>
            <option value="BOOKMARKED" ${f.status === "BOOKMARKED" ? "selected" : ""}>Bookmarked</option>
            <option value="FLAGGED" ${f.status === "FLAGGED" ? "selected" : ""}>Flagged</option>
          </select>
        </div>
        <div class="field-wrap">
          <label class="field-lbl">Search (${filteredQs.length.toLocaleString()} shown)</label>
          <input type="search" class="input" id="fSearch" placeholder="Keyword, ID, trick, ref..." value="${escHtml(f.search)}" />
        </div>
      </div>
    `;

    if (!q) {
      root.innerHTML = `
        <div class="page-head"><div><h1>Practice Arena</h1><div class="page-sub">10,000 mathematically verified GATE DA 2027 questions</div></div></div>
        ${bankBanner}${filterHtml}
        <div class="card empty-state">
          <h3>No questions match your current filters</h3>
          <p style="margin:8px 0 14px;">Reset filters or load all 10,000 questions to search the full bank.</p>
          <button class="btn btn-primary" id="clearFiltersBtn">Reset Filters</button>
        </div>`;
      bindFilterEvents();
      bindBankBannerBtns(secMeta);
      $("#clearFiltersBtn").addEventListener("click", () => {
        state.filters = defaultState().filters;
        applyFilters(); render();
      });
      return;
    }

    const att = state.attempts[q.id];
    const checked = !!(att && att.checked);
    const activeVal = checked ? att.userAns : (draftAns !== null ? draftAns : (q.type === "MSQ" ? [] : ""));
    const negTxt = q.type === "MCQ" ? (q.marks === 1 ? "−0.33" : "−0.67") : "0 neg";
    const isBm = !!state.bookmarks[q.id];
    const isFlag = !!state.flags[q.id];

    let answerUI = "";
    if (q.type === "MCQ" || q.type === "MSQ") {
      const letters = ["A", "B", "C", "D"];
      answerUI = `<div class="opt-list">
        ${q.options.map((opt, idx) => {
          const L = letters[idx];
          const isSel = q.type === "MCQ" ? activeVal === L : Array.isArray(activeVal) && activeVal.includes(L);
          const isKey = q.type === "MCQ" ? q.answer === L : q.answer.includes(L);
          let cls = "";
          if (checked) {
            if (isKey) cls = "correct";
            else if (isSel && !isKey) cls = "wrong";
          } else if (isSel) cls = "selected";
          return `
            <button class="opt-item ${cls}" data-opt="${L}" ${checked ? "disabled" : ""}>
              <span class="opt-key">${L}</span>
              <span class="opt-body">${renderInline(opt)}</span>
            </button>`;
        }).join("")}
      </div>`;
    } else {
      answerUI = `
        <div class="nat-box">
          <div style="font-size:12px;color:var(--text-muted);font-weight:600;">Numerical Answer Type (NAT) — zero negative marking</div>
          <input type="text" class="nat-input tabular" id="natInput" placeholder="Enter numeric answer..." value="${escHtml(activeVal)}" ${checked ? "disabled" : ""} />
          <div style="font-size:11.5px;color:var(--text-faint);margin-top:6px;">Decimals accept ±0.015 (or 0.6%) tolerance; integers match exactly.</div>
        </div>`;
    }

    const totalPages = Math.max(1, Math.ceil(filteredQs.length / PAL_SIZE));
    if (palPage >= totalPages) palPage = totalPages - 1;
    const pStart = palPage * PAL_SIZE;
    const pSlice = filteredQs.slice(pStart, pStart + PAL_SIZE);
    const palHtml = pSlice.map((item, k) => {
      const gi = pStart + k;
      const a = state.attempts[item.id];
      const cls = [
        "pal-cell",
        gi === currentIdx ? "current" : "",
        a && a.checked ? (a.correct ? "ok" : "bad") : "",
        state.flags[item.id] ? "flag" : "",
        state.bookmarks[item.id] ? "bm" : ""
      ].filter(Boolean).join(" ");
      return `<button class="${cls}" data-pidx="${gi}" title="${item.id} · ${item.subtopic}">${gi + 1}</button>`;
    }).join("");

    const noteMatch = getAllNoteConcepts().find((c) => c.section === q.section && c.subtopic_link === q.subtopic) ||
      getAllNoteConcepts().find((c) => c.section === q.section);

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>Practice Arena</h1>
          <div class="page-sub">Showing <strong>${(currentIdx + 1).toLocaleString()}</strong> of <strong>${filteredQs.length.toLocaleString()}</strong> filtered questions · Authentic GATE grading</div>
        </div>
        <button class="btn btn-sm" id="resetFiltersTop">Reset Filters</button>
      </div>
      ${bankBanner}${filterHtml}

      <div class="arena-layout">
        <div class="q-card">
          <div class="q-head">
            <div class="q-chips">
              <span class="chip chip-primary chip-mono">${q.id}</span>
              <span class="chip chip-neutral">${escHtml(q.subtopic)}</span>
              <span class="chip ${q.type === "MSQ" ? "chip-warning" : q.type === "NAT" ? "chip-primary" : "chip-neutral"}">${q.type}</span>
              <span class="chip chip-tertiary chip-mono">${q.marks}M · ${negTxt}</span>
              <span class="chip ${q.difficulty === "Challenge" ? "chip-secondary" : q.difficulty === "GATE Level" ? "chip-primary" : "chip-success"}">${q.difficulty}</span>
              <span class="chip chip-neutral">${q.isEditorial ? "Editorial" : "Solver Drill"}</span>
              ${q.ref ? `<span class="chip chip-neutral" title="Matched textbook/lecture">${escHtml(q.ref)}</span>` : ""}
            </div>
            <div style="display:flex;gap:5px;">
              <button class="btn btn-sm ${isBm ? "active-toggle" : ""}" id="qBmBtn" title="Bookmark (B)">${isBm ? "★" : "☆"}</button>
              <button class="btn btn-sm ${isFlag ? "btn-secondary" : ""}" id="qFlagBtn" title="Flag for revision">${isFlag ? "Flagged" : "Flag"}</button>
            </div>
          </div>

          <div class="q-prompt">${renderRich(q.prompt)}</div>
          ${q.type === "MSQ" ? `<div style="font-size:12px;color:var(--warning);margin:-10px 0 10px;font-weight:600;">MSQ: Select ALL correct options (no partial credit, zero negative marking).</div>` : ""}
          ${answerUI}

          <div class="q-actions">
            <div class="q-actions-group">
              ${checked
                ? `<button class="btn" id="retryOneBtn">Try Again</button>`
                : `<button class="btn btn-primary" id="checkBtn">Check Answer</button><button class="btn" id="clearAnsBtn">Clear</button>`}
              <button class="btn btn-sm ${showHint ? "active-toggle" : ""}" id="hintBtn">${showHint ? "Hide Hint" : "Pattern Angle Hint"}</button>
              ${noteMatch ? `<button class="btn btn-sm btn-ghost" id="jumpNoteFromQ">Concept Notes ↗</button>` : ""}
            </div>
            <div class="q-actions-group">
              <button class="btn btn-sm" id="prevQBtn" ${currentIdx === 0 ? "disabled" : ""}>← Prev</button>
              <button class="btn btn-sm btn-primary" id="nextQBtn" ${currentIdx >= filteredQs.length - 1 ? "disabled" : ""}>Next →</button>
            </div>
          </div>

          ${showHint ? `<div class="hint-drawer"><strong>Exam Pattern Angle:</strong> ${renderInline(q.pattern_angle)}</div>` : ""}

          ${checked ? `
            <div class="sol-drawer">
              <div class="sol-banner ${att.correct ? "ok" : "bad"}">
                <span>${att.correct ? "✓ Correct!" : "✗ Incorrect"} · Answer Key: <strong>${escHtml(fmtAnswerKey(q))}</strong></span>
                <span class="chip-mono">${att.correct ? `+${q.marks}` : (q.type === "MCQ" ? negTxt : "0")} marks</span>
              </div>
              <div><strong>Step-by-Step Solution:</strong> ${renderRich(q.solution)}</div>
              <div style="margin-top:8px;font-size:13px;color:var(--text-muted);"><strong>Pattern Angle:</strong> ${renderInline(q.pattern_angle)}</div>
              <div class="sol-trick"><strong>Hidden Technique / Shortcut:</strong> ${renderInline(q.hidden_trick)}</div>
            </div>
          ` : ""}

          <div class="shortcuts-bar">
            <span><span class="kbd">1–4</span> Select A–D</span>
            <span><span class="kbd">Enter</span> Check</span>
            <span><span class="kbd">←</span> <span class="kbd">→</span> Prev/Next</span>
            <span><span class="kbd">H</span> Hint</span>
            <span><span class="kbd">B</span> Bookmark</span>
          </div>
        </div>

        <aside class="palette-panel">
          <div class="timer-row">
            <div>
              <div style="font-size:10.5px;text-transform:uppercase;color:var(--text-faint);font-weight:600;">Session Timer</div>
              <div class="timer-val" id="sessionTimerDisplay">${fmtTime(sessionSec)}</div>
            </div>
            <div style="display:flex;gap:4px;">
              <button class="btn btn-sm" id="timerToggleBtn">${sessionPaused ? "▶" : "❚❚"}</button>
              <button class="btn btn-sm" id="timerResetBtn">↺</button>
            </div>
          </div>
          <div style="font-size:12px;font-weight:600;margin-bottom:8px;">Question Palette (${filteredQs.length.toLocaleString()})</div>
          <div class="palette-grid">${palHtml}</div>
          ${totalPages > 1 ? `
            <div class="pal-pager">
              <button class="btn btn-sm" id="palPrev" ${palPage === 0 ? "disabled" : ""}>‹</button>
              <span class="tabular">Page ${palPage + 1}/${totalPages}</span>
              <button class="btn btn-sm" id="palNext" ${palPage >= totalPages - 1 ? "disabled" : ""}>›</button>
            </div>
          ` : ""}
          <div class="pal-legend">
            <span><span class="leg-dot" style="background:var(--success-container);border:1px solid var(--success);"></span>Correct</span>
            <span><span class="leg-dot" style="background:var(--error-container);border:1px solid var(--error);"></span>Incorrect</span>
            <span><span class="leg-dot" style="background:var(--secondary);border-radius:50%;"></span>Flagged</span>
            <span><span class="leg-dot" style="background:var(--warning);"></span>Bookmarked</span>
          </div>
        </aside>
      </div>
    `;

    bindFilterEvents();
    bindBankBannerBtns(secMeta);
    $("#resetFiltersTop").addEventListener("click", () => {
      state.filters = defaultState().filters;
      currentIdx = 0; palPage = 0; draftAns = null; showHint = false;
      applyFilters(); render();
    });

    $$("[data-opt]", root).forEach((b) =>
      b.addEventListener("click", () => {
        if (checked) return;
        const L = b.dataset.opt;
        if (q.type === "MCQ") draftAns = L;
        else {
          const cur = Array.isArray(draftAns) ? [...draftAns] : [];
          const i = cur.indexOf(L);
          if (i >= 0) cur.splice(i, 1); else cur.push(L);
          draftAns = cur.sort();
        }
        render();
      })
    );
    const natEl = $("#natInput");
    if (natEl) {
      natEl.addEventListener("input", (e) => { draftAns = e.target.value; });
      natEl.addEventListener("keydown", (e) => { if (e.key === "Enter") checkCurrent(q); });
    }
    const chkBtn = $("#checkBtn");
    if (chkBtn) chkBtn.addEventListener("click", () => checkCurrent(q));
    const clrBtn = $("#clearAnsBtn");
    if (clrBtn) clrBtn.addEventListener("click", () => { draftAns = q.type === "MSQ" ? [] : ""; render(); });
    const retryOne = $("#retryOneBtn");
    if (retryOne) retryOne.addEventListener("click", () => { delete state.attempts[q.id]; draftAns = null; saveState(); render(); });

    $("#hintBtn").addEventListener("click", () => { showHint = !showHint; render(); });
    $("#qBmBtn").addEventListener("click", () => { state.bookmarks[q.id] = !state.bookmarks[q.id]; saveState(); render(); });
    $("#qFlagBtn").addEventListener("click", () => { state.flags[q.id] = !state.flags[q.id]; saveState(); render(); });
    if (noteMatch) $("#jumpNoteFromQ").addEventListener("click", () => navigate("notes", { noteId: noteMatch.id }));

    $("#prevQBtn").addEventListener("click", () => goQ(currentIdx - 1));
    $("#nextQBtn").addEventListener("click", () => goQ(currentIdx + 1));
    $$("[data-pidx]", root).forEach((b) => b.addEventListener("click", () => goQ(Number(b.dataset.pidx))));
    const pp = $("#palPrev"), pn = $("#palNext");
    if (pp) pp.addEventListener("click", () => { palPage--; render(); });
    if (pn) pn.addEventListener("click", () => { palPage++; render(); });

    $("#timerToggleBtn").addEventListener("click", () => { sessionPaused = !sessionPaused; render(); });
    $("#timerResetBtn").addEventListener("click", () => { sessionSec = 0; render(); });
  }

  function bindBankBannerBtns(secMeta) {
    const la = $("#loadAllBankBtn");
    if (la) la.addEventListener("click", () => loadAllBankSections());
    const lo = $("#loadOneSecBtn");
    if (lo && secMeta) lo.addEventListener("click", async () => {
      await loadBankSection(secMeta.code);
      applyFilters(); render();
    });
  }

  function bindFilterEvents() {
    const bind = (id, key, resetSub = false) => {
      const el = $(id);
      if (!el) return;
      if (key === "search") {
        el.addEventListener("input", (e) => {
          state.filters[key] = e.target.value;
          clearTimeout(searchDebounce);
          searchDebounce = setTimeout(() => {
            currentIdx = 0; palPage = 0; draftAns = null; showHint = false;
            applyFilters(); saveState(); render();
            const inp = $("#fSearch");
            if (inp) { inp.focus(); inp.setSelectionRange(inp.value.length, inp.value.length); }
          }, 120);
        });
        return;
      }
      el.addEventListener("change", async (e) => {
        state.filters[key] = e.target.value;
        if (resetSub) state.filters.subtopic = "ALL";
        currentIdx = 0; palPage = 0; draftAns = null; showHint = false;
        if (key === "section" && e.target.value !== "ALL") {
          const meta = NAME_TO_META[e.target.value];
          if (meta && !loadedCodes.has(meta.code)) {
            renderPracticeLoading(meta.short);
            await loadBankSection(meta.code);
          }
        }
        if (key === "origin" && e.target.value === "PARAMETRIC" && loadedCodes.size === 0) {
          await loadAllBankSections();
        }
        applyFilters(); saveState(); render();
      });
    };
    bind("#fSection", "section", true);
    bind("#fSubtopic", "subtopic");
    bind("#fType", "type");
    bind("#fMarks", "marks");
    bind("#fDiff", "difficulty");
    bind("#fOrigin", "origin");
    bind("#fStatus", "status");
    bind("#fSearch", "search");
  }

  function goQ(idx) {
    if (idx < 0 || idx >= filteredQs.length) return;
    currentIdx = idx;
    palPage = Math.floor(idx / PAL_SIZE);
    draftAns = null; showHint = false;
    state.lastQid = filteredQs[idx].id;
    saveState(); render();
  }

  function checkCurrent(q) {
    const val = q.type === "NAT" && $("#natInput") ? $("#natInput").value : draftAns;
    const res = gradeQuestion(q, val);
    if (!res.attempted) { alert(q.type === "NAT" ? "Enter a numeric answer first." : "Select an option first."); return; }
    state.attempts[q.id] = { userAns: val, correct: res.correct, checked: true, ts: Date.now() };
    draftAns = null;
    saveState(); render();
  }

  // ========================================================================
  // VIEW 4: PREDICTED GATE DA 2027 PAPER (65Q / 100M, TCS-iON-Style Exam UI)
  // ========================================================================
  function stopPredTimer() {
    if (predTimerId) { clearInterval(predTimerId); predTimerId = null; }
  }
  function startPredTimer() {
    stopPredTimer();
    predTimerId = setInterval(() => {
      if (!state.pred.started || state.pred.submitted) { stopPredTimer(); return; }
      state.pred.remainingSec = Math.max(0, state.pred.remainingSec - 1);
      const el = $("#predTimerDisplay");
      if (el) el.textContent = fmtTime(state.pred.remainingSec);
      if (state.pred.remainingSec % 15 === 0) saveState();
      if (state.pred.remainingSec <= 0) submitPredicted();
    }, 1000);
  }

  function submitPredicted() {
    stopPredTimer();
    let score = 0, correct = 0, wrong = 0, skipped = 0;
    const bySec = {};
    const byType = { MCQ: [0, 0, 0], MSQ: [0, 0, 0], NAT: [0, 0, 0] };
    for (const q of PREDICTED_QS) {
      const r = state.pred.responses[q.id];
      const g = gradeQuestion(q, r);
      score += g.score;
      if (!bySec[q.s]) bySec[q.s] = { marks: 0, got: 0, ok: 0, wr: 0, sk: 0 };
      bySec[q.s].marks += q.m;
      bySec[q.s].got += g.score;
      if (!g.attempted) { skipped++; bySec[q.s].sk++; byType[q.t][2]++; }
      else if (g.correct) { correct++; bySec[q.s].ok++; byType[q.t][0]++; }
      else { wrong++; bySec[q.s].wr++; byType[q.t][1]++; }
    }
    state.pred.submitted = true;
    state.pred.result = {
      ts: Date.now(),
      score: Number(score.toFixed(2)),
      correct, wrong, skipped,
      acc: (correct + wrong) ? (correct / (correct + wrong)) * 100 : 0,
      bySec, byType
    };
    saveState();
    render();
  }

  function tcsStateClass(q) {
    const vis = !!state.pred.visited[q.id];
    const ans = hasResp(state.pred.responses[q.id]);
    const rev = !!state.pred.review[q.id];
    if (!vis) return "tcs-nv";
    if (ans && rev) return "tcs-ansrev";
    if (rev) return "tcs-rev";
    if (ans) return "tcs-ans";
    return "tcs-na";
  }

  function renderPredicted(root) {
    const p = state.pred;

    // 1. Pre-Exam Briefing
    if (!p.started && !p.submitted) {
      root.innerHTML = `
        <div class="page-head">
          <div>
            <h1>Predicted GATE DA 2027 Question Paper</h1>
            <div class="page-sub">65 hand-crafted, solver-verified questions · 100 marks · 180 minutes · Exact IIT Madras layout</div>
          </div>
        </div>
        <div class="hero-card" style="margin-bottom:18px;">
          <div>
            <div class="hero-eyebrow">Full-Length Simulation · Zero Hints During Exam</div>
            <h2 style="margin-top:6px;">Simulate Sunday, February 14, 2027</h2>
            <p class="hero-desc" style="margin-top:8px;">Includes <strong>GA (Q.1–10: 15M)</strong>, <strong>1M Core (Q.11–35: 25M)</strong>, and <strong>2M Core (Q.36–65: 60M)</strong> with TCS-iON 5-state palette, live negative marking, post-submission confidence rationales (<code style="background:rgba(255,255,255,.15);padding:1px 5px;border-radius:4px;">High / Medium / Wildcard</code>), and a <strong>Feb 14 Actual Match Checker</strong> to score how closely our predictions matched the real exam.</p>
          </div>
          <div class="hero-actions">
            <button class="btn hero-btn-light" id="startPredBtn">Start 180-Min Live Exam →</button>
            <button class="btn hero-btn-outline" id="previewPredBtn">Skip Straight to Solutions &amp; Rationales</button>
          </div>
        </div>
        <div class="mock-grid">
          <div class="card">
            <h3 style="font-size:17px;margin-bottom:10px;">Exact Paper Blueprint (65 Qs · 100M)</h3>
            <table class="data-table">
              <thead><tr><th>Block</th><th>Questions</th><th>Type &amp; Marking</th><th>Marks</th></tr></thead>
              <tbody>
                <tr><td>General Aptitude</td><td class="tabular">Q.1–Q.5</td><td>1M MCQ (−1/3)</td><td class="tabular">5M</td></tr>
                <tr><td>General Aptitude</td><td class="tabular">Q.6–Q.10</td><td>2M MCQ (−2/3)</td><td class="tabular">10M</td></tr>
                <tr><td>Core Technical</td><td class="tabular">Q.11–Q.22</td><td>1M MCQ (−1/3)</td><td class="tabular">12M</td></tr>
                <tr><td>Core Technical</td><td class="tabular">Q.23–Q.28</td><td>1M MSQ (0 neg)</td><td class="tabular">6M</td></tr>
                <tr><td>Core Technical</td><td class="tabular">Q.29–Q.35</td><td>1M NAT (0 neg)</td><td class="tabular">7M</td></tr>
                <tr><td>Core Technical</td><td class="tabular">Q.36–Q.46</td><td>2M MCQ (−2/3)</td><td class="tabular">22M</td></tr>
                <tr><td>Core Technical</td><td class="tabular">Q.47–Q.54</td><td>2M MSQ (0 neg)</td><td class="tabular">16M</td></tr>
                <tr><td>Core Technical</td><td class="tabular">Q.55–Q.65</td><td>2M NAT (0 neg)</td><td class="tabular">22M</td></tr>
              </tbody>
            </table>
          </div>
          <div class="card">
            <h3 style="font-size:17px;margin-bottom:10px;">Predicted Core Marks Allocation (85M)</h3>
            ${[["PS","Prob & Stats",19],["PDSA","Prog, DS & Algo",15],["ML","Machine Learning",15],["DBMS","DBMS & DW",14],["LA","Linear Algebra",10],["AI","Artificial Intel",7],["CO","Calculus & Opt",5]].map(([c,n,mk]) => `
              <div class="bar-row">
                <span><strong>${c}</strong> · ${n}</span>
                <div class="progress-track"><div class="progress-fill" style="width:${(mk/20*100).toFixed(0)}%"></div></div>
                <span class="bar-val">${mk}M (${(mk/85*100).toFixed(1)}%)</span>
              </div>
            `).join("")}
            <div class="disclaimer-note">${escHtml(RESOURCES.examMeta.disclaimer || "")}</div>
          </div>
        </div>
      `;
      $("#startPredBtn").addEventListener("click", () => {
        state.pred.started = true;
        state.pred.submitted = false;
        state.pred.idx = 0;
        state.pred.sectionTab = "GA";
        state.pred.responses = {};
        state.pred.review = {};
        state.pred.visited = { [PREDICTED_QS[0].id]: true };
        state.pred.remainingSec = 180 * 60;
        state.pred.result = null;
        saveState(); startPredTimer(); render();
      });
      $("#previewPredBtn").addEventListener("click", () => {
        if (confirm("Reveal all 65 predicted questions, rationales, and answer keys immediately without taking the timed exam?")) {
          state.pred.started = true;
          submitPredicted();
        }
      });
      return;
    }

    // 2. Active TCS-iON-Style Exam Mode
    if (p.started && !p.submitted) {
      const q = PREDICTED_QS[p.idx];
      p.visited[q.id] = true;
      const tabQs = p.sectionTab === "GA" ? PREDICTED_QS.slice(0, 10) : PREDICTED_QS.slice(10);
      const resp = p.responses[q.id];
      const negTxt = q.t === "MCQ" ? (q.m === 1 ? "−0.33" : "−0.67") : "0 neg";

      let ansUI = "";
      if (q.t === "MCQ" || q.t === "MSQ") {
        ansUI = `<div class="opt-list">
          ${q.o.map((opt, i) => {
            const L = ["A","B","C","D"][i];
            const isSel = q.t === "MCQ" ? resp === L : Array.isArray(resp) && resp.includes(L);
            return `<button class="opt-item ${isSel ? "selected" : ""}" data-popt="${L}">
              <span class="opt-key">${L}</span>
              <span class="opt-body">${renderInline(opt)}</span>
            </button>`;
          }).join("")}
        </div>`;
      } else {
        ansUI = `<div class="nat-box">
          <div style="font-size:12px;color:var(--text-muted);font-weight:600;">NAT Response (zero negative marking)</div>
          <input type="text" class="nat-input tabular" id="predNatInput" value="${escHtml(resp || "")}" placeholder="Enter numeric answer..." />
        </div>`;
      }

      const nvCnt = PREDICTED_QS.filter((it) => !p.visited[it.id]).length;
      const naCnt = PREDICTED_QS.filter((it) => p.visited[it.id] && !hasResp(p.responses[it.id]) && !p.review[it.id]).length;
      const anCnt = PREDICTED_QS.filter((it) => hasResp(p.responses[it.id]) && !p.review[it.id]).length;
      const rvCnt = PREDICTED_QS.filter((it) => !hasResp(p.responses[it.id]) && p.review[it.id]).length;
      const arCnt = PREDICTED_QS.filter((it) => hasResp(p.responses[it.id]) && p.review[it.id]).length;

      root.innerHTML = `
        <div class="page-head">
          <div>
            <h1>Predicted GATE DA 2027 — Live Exam</h1>
            <div class="page-sub">Official Scoring: +1/−0.33, +2/−0.67 MCQ · 0 neg MSQ/NAT · Calculator top-right / left rail</div>
          </div>
          <div style="display:flex;gap:8px;align-items:center;">
            <span class="chip chip-secondary chip-mono" style="font-size:16px;padding:6px 12px;" id="predTimerDisplay">${fmtTime(p.remainingSec)}</span>
            <button class="btn btn-primary" id="submitPredBtn">Submit Exam</button>
          </div>
        </div>

        <div class="tcs-tabs">
          <button class="tcs-tab ${p.sectionTab === "GA" ? "active" : ""}" data-ptab="GA">General Aptitude (Q.1–Q.10 · 15M)</button>
          <button class="tcs-tab ${p.sectionTab === "CORE" ? "active" : ""}" data-ptab="CORE">Core Technical (Q.11–Q.65 · 85M)</button>
        </div>

        <div class="arena-layout">
          <div class="q-card">
            <div class="q-head">
              <div class="q-chips">
                <span class="chip chip-primary chip-mono">Question No. ${q.qno} / 65</span>
                <span class="chip ${q.t === "MSQ" ? "chip-warning" : q.t === "NAT" ? "chip-primary" : "chip-neutral"}">${q.t}</span>
                <span class="chip chip-tertiary chip-mono">${q.m}M · ${negTxt}</span>
              </div>
              <span class="chip chip-neutral">${q.s === "GA" ? "General Aptitude" : "Core Technical"}</span>
            </div>
            <div class="q-prompt">${renderRich(q.q)}</div>
            ${q.t === "MSQ" ? `<div style="font-size:12px;color:var(--warning);margin:-10px 0 10px;font-weight:600;">MSQ: Select ALL correct options.</div>` : ""}
            ${ansUI}
            <div class="q-actions">
              <div class="q-actions-group">
                <button class="btn btn-sm" id="predMarkNextBtn">Mark for Review &amp; Next</button>
                <button class="btn btn-sm" id="predClearBtn">Clear Response</button>
              </div>
              <div class="q-actions-group">
                <button class="btn btn-sm" id="predPrevBtn" ${p.idx === 0 ? "disabled" : ""}>← Prev</button>
                <button class="btn btn-sm btn-primary" id="predSaveNextBtn">Save &amp; Next →</button>
              </div>
            </div>
          </div>

          <aside class="palette-panel">
            <div style="font-size:12px;font-weight:600;margin-bottom:8px;">${p.sectionTab === "GA" ? "GA Palette (Q.1–10)" : "Core Palette (Q.11–65)"}</div>
            <div class="palette-grid" style="max-height:380px;">
              ${tabQs.map((it) => {
                const gi = it.qno - 1;
                return `<button class="pal-cell ${gi === p.idx ? "current" : ""} ${tcsStateClass(it)}" data-pgo="${gi}">${it.qno}</button>`;
              }).join("")}
            </div>
            <div class="pal-legend" style="grid-template-columns:1fr;gap:4px;">
              <span><span class="leg-dot" style="background:var(--success-container);border:1px solid var(--success);"></span>Answered (${anCnt})</span>
              <span><span class="leg-dot" style="background:var(--secondary-tint);border:1px solid var(--secondary);"></span>Not Answered (${naCnt})</span>
              <span><span class="leg-dot" style="background:var(--surface-low);border:1px solid var(--border);"></span>Not Visited (${nvCnt})</span>
              <span><span class="leg-dot" style="background:#EFE7FF;border:1px solid #7C3AED;border-radius:50%;"></span>Marked for Review (${rvCnt})</span>
              <span><span class="leg-dot" style="background:#EFE7FF;border:1px solid var(--success);border-radius:50%;"></span>Answered &amp; Marked (${arCnt})</span>
            </div>
          </aside>
        </div>
      `;

      $$("[data-ptab]", root).forEach((b) => b.addEventListener("click", () => {
        p.sectionTab = b.dataset.ptab;
        p.idx = p.sectionTab === "GA" ? 0 : 10;
        p.visited[PREDICTED_QS[p.idx].id] = true;
        saveState(); render();
      }));
      $$("[data-popt]", root).forEach((b) => b.addEventListener("click", () => {
        const L = b.dataset.popt;
        if (q.t === "MCQ") p.responses[q.id] = L;
        else {
          const cur = Array.isArray(p.responses[q.id]) ? [...p.responses[q.id]] : [];
          const i = cur.indexOf(L);
          if (i >= 0) cur.splice(i, 1); else cur.push(L);
          p.responses[q.id] = cur.sort();
        }
        saveState(); render();
      }));
      const pnat = $("#predNatInput");
      if (pnat) pnat.addEventListener("input", (e) => { p.responses[q.id] = e.target.value; });
      const goP = (nextI) => {
        const cl = Math.max(0, Math.min(64, nextI));
        p.idx = cl;
        p.sectionTab = cl < 10 ? "GA" : "CORE";
        p.visited[PREDICTED_QS[cl].id] = true;
        saveState(); render();
      };
      $("#predClearBtn").addEventListener("click", () => { delete p.responses[q.id]; delete p.review[q.id]; saveState(); render(); });
      $("#predPrevBtn").addEventListener("click", () => goP(p.idx - 1));
      $("#predSaveNextBtn").addEventListener("click", () => { delete p.review[q.id]; goP(p.idx < 64 ? p.idx + 1 : p.idx); });
      $("#predMarkNextBtn").addEventListener("click", () => { p.review[q.id] = true; goP(p.idx < 64 ? p.idx + 1 : p.idx); });
      $$("[data-pgo]", root).forEach((b) => b.addEventListener("click", () => goP(Number(b.dataset.pgo))));
      $("#submitPredBtn").addEventListener("click", () => {
        if (confirm("Submit your Predicted GATE DA 2027 Paper and reveal scorecard + trend rationales?")) submitPredicted();
      });
      return;
    }

    // 3. Post-Submission Scorecard, Prediction Rationales & Feb 14 Actual Match Tracker
    const res = p.result;
    const est = estimateRankBand(res.score);
    const matchVals = Object.values(p.actualMatch || {});
    const mExact = matchVals.filter((v) => v === "exact").length;
    const mPart = matchVals.filter((v) => v === "partial").length;
    const mMiss = matchVals.filter((v) => v === "miss").length;
    const mTotal = mExact + mPart + mMiss;
    const mRate = mTotal ? ((mExact + 0.5 * mPart) / mTotal) * 100 : null;

    const filteredReview = PREDICTED_QS.filter((q) => {
      if (predReviewFilter === "WRONG") {
        const g = gradeQuestion(q, p.responses[q.id]);
        return g.attempted && !g.correct;
      }
      if (predReviewFilter === "HIGH") return q.pred_conf === "High";
      if (predReviewFilter === "MATCH") return !!(p.actualMatch && p.actualMatch[q.id]);
      return true;
    });

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>Predicted 2027 Paper — Scorecard &amp; Match Tracker</h1>
          <div class="page-sub">Compare your raw score against 2024–2026 AIR-1 benchmarks &amp; track real Feb 14, 2027 overlap!</div>
        </div>
        <button class="btn btn-sm btn-secondary" id="retakePredBtn">Retake Exam Fresh</button>
      </div>

      <div class="kpi-grid">
        <div class="kpi-card">
          <div class="kpi-label">Raw Score</div>
          <div class="kpi-val">${res.score} / 100</div>
          <div class="kpi-note">Real GATE negative marking</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Illustrative Band</div>
          <div class="kpi-val" style="font-size:15px;">${escHtml(est.label)}</div>
          <div class="kpi-note">${escHtml(est.band)} (trend est.)</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Correct / Wrong / Skip</div>
          <div class="kpi-val" style="font-size:18px;">${res.correct} / ${res.wrong} / ${res.skipped}</div>
          <div class="kpi-note">Attempted acc: ${res.acc.toFixed(1)}%</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">AIR-1 Avg Gap</div>
          <div class="kpi-val">${(92.11 - res.score) > 0 ? "−" + (92.11 - res.score).toFixed(1) : "+" + (res.score - 92.11).toFixed(1)}</div>
          <div class="kpi-note">vs 2024–26 avg (92.11)</div>
        </div>
        <div class="kpi-card">
          <div class="kpi-label">Feb 14 Match Rate</div>
          <div class="kpi-val">${mRate === null ? "—" : mRate.toFixed(0) + "%"}</div>
          <div class="kpi-note">${mExact} Exact · ${mPart} Part · ${mMiss} Miss</div>
        </div>
      </div>

      <div class="card" style="margin-bottom:16px;">
        <h3 style="font-size:16.5px;margin-bottom:10px;">Section-Wise Score Breakdown</h3>
        <div class="section-grid">
          ${Object.entries(res.bySec).map(([s, d]) => `
            <div class="card-low" style="padding:10px 12px;">
              <div style="display:flex;justify-content:space-between;font-weight:600;font-size:13px;">
                <span>${s}</span>
                <span class="tabular" style="color:var(--primary);">${d.got.toFixed(2)} / ${d.marks}M</span>
              </div>
              <div style="font-size:11.5px;color:var(--text-muted);margin-top:3px;">C:${d.ok} · W:${d.wr} · S:${d.sk}</div>
            </div>
          `).join("")}
        </div>
        <div class="disclaimer-note">${escHtml(RESOURCES.examMeta.disclaimer || "")}</div>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:12px;">
        <div class="cat-pills" style="margin:0;">
          ${[["ALL","All 65 Qs"],["WRONG","My Mistakes"],["HIGH","High Confidence"],["MATCH","Tagged Feb 14"]].map(([k,lbl]) =>
            `<button class="cat-pill ${predReviewFilter===k?"active":""}" data-pfilt="${k}">${lbl}</button>`
          ).join("")}
        </div>
        <span style="font-size:12px;color:var(--text-muted);">After Feb 14, 2027: tag each question Exact / Partial / Miss to verify prediction accuracy!</span>
      </div>

      ${filteredReview.map((q) => {
        const g = gradeQuestion(q, p.responses[q.id]);
        const cCls = q.pred_conf === "High" ? "pred-badge-high" : q.pred_conf === "Medium" ? "pred-badge-med" : "pred-badge-wild";
        const mv = (p.actualMatch || {})[q.id] || "";
        return `
          <div class="pred-review-card">
            <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:8px;">
              <div class="q-chips">
                <span class="chip chip-primary chip-mono">Q.${q.qno}</span>
                <span class="chip chip-neutral">${q.s} · ${escHtml(q.st)}</span>
                <span class="chip chip-tertiary chip-mono">${q.t} · ${q.m}M</span>
                <span class="chip ${cCls}">${q.pred_conf} Confidence</span>
                <span class="chip ${!g.attempted ? "chip-neutral" : (g.correct ? "chip-success" : "chip-error")}">
                  ${!g.attempted ? "Skipped" : (g.correct ? `Correct (+${q.m})` : `Wrong (${g.score.toFixed(2)})`)}
                </span>
              </div>
              <div class="match-btn-grp">
                <span style="font-size:11px;color:var(--text-faint);">Feb 14 Actual:</span>
                <button class="match-btn m-exact ${mv==="exact"?"active":""}" data-mq="${q.id}" data-mv="exact">Exact</button>
                <button class="match-btn m-partial ${mv==="partial"?"active":""}" data-mq="${q.id}" data-mv="partial">Partial</button>
                <button class="match-btn m-miss ${mv==="miss"?"active":""}" data-mq="${q.id}" data-mv="miss">Miss</button>
              </div>
            </div>
            <div class="q-prompt" style="margin-bottom:10px;font-size:14px;">${renderRich(q.q)}</div>
            <div style="font-size:12.5px;margin-bottom:6px;"><strong>Key:</strong> <code class="inline-code">${escHtml(fmtAnswerKey(q))}</code> ${q.o.length ? `· Options: ${q.o.map((x,i)=>`<b>${"ABCD"[i]}</b>: ${renderInline(x)}`).join(" | ")}` : ""}</div>
            <div style="font-size:13px;margin-bottom:6px;"><strong>Solution:</strong> ${renderRich(q.sol)}</div>
            <div class="sol-trick" style="margin-top:6px;"><strong>Why predicted (${q.pred_conf}):</strong> ${renderInline(q.pred_why)} &nbsp;|&nbsp; <strong>Trick:</strong> ${renderInline(q.tr)}</div>
          </div>
        `;
      }).join("")}
    `;

    $("#retakePredBtn").addEventListener("click", () => {
      if (confirm("Clear your Predicted 2027 attempt (preserving your Feb 14 Match tags) and retake fresh?")) {
        const keepMatch = state.pred.actualMatch || {};
        state.pred = Object.assign(defaultState().pred, { actualMatch: keepMatch });
        saveState(); render();
      }
    });
    $$("[data-pfilt]", root).forEach((b) => b.addEventListener("click", () => { predReviewFilter = b.dataset.pfilt; render(); }));
    $$("[data-mq]", root).forEach((b) => b.addEventListener("click", () => {
      const qid = b.dataset.mq, val = b.dataset.mv;
      if (!state.pred.actualMatch) state.pred.actualMatch = {};
      if (state.pred.actualMatch[qid] === val) delete state.pred.actualMatch[qid];
      else state.pred.actualMatch[qid] = val;
      saveState(); render();
    }));
  }

  // ========================================================================
  // VIEW 5: CUSTOM TIMED MOCK TEST & ANALYTICS
  // ========================================================================
  function sampleBalanced(pool, n) {
    const arr = [...pool];
    for (let i = arr.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [arr[i], arr[j]] = [arr[j], arr[i]];
    }
    return arr.slice(0, Math.min(n, arr.length));
  }

  async function startMock({ sections, count, minutes, mode, label, useFull10k }) {
    if (useFull10k && loadedCodes.size < 8) {
      await loadAllBankSections();
    }
    let pool = QUESTIONS.filter((q) => sections.includes(q.section));
    if (mode === "challenge") pool = pool.filter((q) => q.difficulty === "Challenge" || q.difficulty === "GATE Level");
    if (mode === "wrong") pool = QUESTIONS.filter((q) => state.attempts[q.id] && state.attempts[q.id].checked && !state.attempts[q.id].correct);
    if (!pool.length) { alert("No questions available for that mock configuration."); return; }

    const picked = sampleBalanced(pool, count);
    if (activeMock && activeMock.timerId) clearInterval(activeMock.timerId);
    activeMock = {
      qs: picked, idx: 0, responses: {}, review: {},
      remainingSec: minutes * 60,
      label: label || `${picked.length}-Q Timed Mock`,
      submitted: false, result: null, timerId: null
    };
    activeMock.timerId = setInterval(() => {
      if (!activeMock || activeMock.submitted) return;
      activeMock.remainingSec--;
      const el = $("#mockTimerDisplay");
      if (el) el.textContent = fmtTime(activeMock.remainingSec);
      if (activeMock.remainingSec <= 0) submitMock();
    }, 1000);
    navigate("mock");
  }

  function submitMock() {
    if (!activeMock || activeMock.submitted) return;
    clearInterval(activeMock.timerId);
    activeMock.submitted = true;
    let score = 0, maxScore = 0, correct = 0, wrong = 0, skipped = 0;
    for (const q of activeMock.qs) {
      maxScore += q.marks;
      const resp = activeMock.responses[q.id];
      const g = gradeQuestion(q, resp);
      score += g.score;
      if (!g.attempted) skipped++;
      else if (g.correct) correct++;
      else wrong++;
      if (g.attempted) {
        state.attempts[q.id] = { userAns: resp, correct: g.correct, checked: true, ts: Date.now() };
      }
    }
    const res = {
      ts: Date.now(), label: activeMock.label,
      score: Number(score.toFixed(2)), maxScore, correct, wrong, skipped,
      acc: (correct + wrong) ? (correct / (correct + wrong)) * 100 : 0
    };
    activeMock.result = res;
    state.mockHistory.unshift(res);
    state.mockHistory = state.mockHistory.slice(0, 15);
    saveState(); render();
  }

  function renderMock(root) {
    if (activeMock && !activeMock.submitted) {
      const m = activeMock;
      const q = m.qs[m.idx];
      const resp = m.responses[q.id];
      const negTxt = q.type === "MCQ" ? (q.marks === 1 ? "−0.33" : "−0.67") : "0 neg";
      let ansUI = "";
      if (q.type === "MCQ" || q.type === "MSQ") {
        ansUI = `<div class="opt-list">
          ${q.options.map((opt, idx) => {
            const L = ["A","B","C","D"][idx];
            const isSel = q.type === "MCQ" ? resp === L : Array.isArray(resp) && resp.includes(L);
            return `<button class="opt-item ${isSel ? "selected" : ""}" data-mopt="${L}">
              <span class="opt-key">${L}</span>
              <span class="opt-body">${renderInline(opt)}</span>
            </button>`;
          }).join("")}
        </div>`;
      } else {
        ansUI = `<div class="nat-box">
          <div style="font-size:12px;color:var(--text-muted);font-weight:600;">NAT Response</div>
          <input type="text" class="nat-input tabular" id="mockNatInput" value="${escHtml(resp || "")}" placeholder="Enter numeric value..." />
        </div>`;
      }
      root.innerHTML = `
        <div class="page-head">
          <div>
            <h1>${escHtml(m.label)}</h1>
            <div class="page-sub">Live Exam Mode · Official GATE scoring (+1/−0.33, +2/−0.67 MCQ; 0 neg MSQ/NAT)</div>
          </div>
          <div style="display:flex;gap:8px;align-items:center;">
            <span class="chip chip-secondary chip-mono" style="font-size:15px;padding:6px 12px;" id="mockTimerDisplay">${fmtTime(m.remainingSec)}</span>
            <button class="btn btn-primary" id="submitMockBtn">Submit Test</button>
          </div>
        </div>
        <div class="arena-layout">
          <div class="q-card">
            <div class="q-head">
              <div class="q-chips">
                <span class="chip chip-primary chip-mono">Q${m.idx + 1} / ${m.qs.length}</span>
                <span class="chip chip-neutral">${escHtml(q.section)}</span>
                <span class="chip chip-tertiary chip-mono">${q.type} · ${q.marks}M · ${negTxt}</span>
              </div>
              <button class="btn btn-sm ${m.review[q.id] ? "btn-secondary" : ""}" id="mockReviewBtn">${m.review[q.id] ? "Marked for Review" : "Mark for Review"}</button>
            </div>
            <div class="q-prompt">${renderRich(q.prompt)}</div>
            ${ansUI}
            <div class="q-actions">
              <button class="btn btn-sm" id="mockClearBtn">Clear Response</button>
              <div class="q-actions-group">
                <button class="btn btn-sm" id="mockPrevBtn" ${m.idx === 0 ? "disabled" : ""}>← Prev</button>
                <button class="btn btn-sm btn-primary" id="mockNextBtn" ${m.idx >= m.qs.length - 1 ? "disabled" : ""}>Save &amp; Next →</button>
              </div>
            </div>
          </div>
          <aside class="palette-panel">
            <div style="font-size:12px;font-weight:600;margin-bottom:8px;">Exam Palette</div>
            <div class="palette-grid">
              ${m.qs.map((it, i) => `<button class="pal-cell ${i === m.idx ? "current" : ""} ${hasResp(m.responses[it.id]) ? "ans" : ""} ${m.review[it.id] ? "flag" : ""}" data-midx="${i}">${i + 1}</button>`).join("")}
            </div>
          </aside>
        </div>
      `;
      $$("[data-mopt]", root).forEach((b) => b.addEventListener("click", () => {
        const L = b.dataset.mopt;
        if (q.type === "MCQ") m.responses[q.id] = L;
        else {
          const cur = Array.isArray(m.responses[q.id]) ? [...m.responses[q.id]] : [];
          const i = cur.indexOf(L);
          if (i >= 0) cur.splice(i, 1); else cur.push(L);
          m.responses[q.id] = cur.sort();
        }
        render();
      }));
      const mn = $("#mockNatInput");
      if (mn) mn.addEventListener("input", (e) => { m.responses[q.id] = e.target.value; });
      $("#mockClearBtn").addEventListener("click", () => { delete m.responses[q.id]; render(); });
      $("#mockReviewBtn").addEventListener("click", () => { m.review[q.id] = !m.review[q.id]; render(); });
      $("#mockPrevBtn").addEventListener("click", () => { m.idx--; render(); });
      $("#mockNextBtn").addEventListener("click", () => { if (m.idx < m.qs.length - 1) m.idx++; render(); });
      $$("[data-midx]", root).forEach((b) => b.addEventListener("click", () => { m.idx = Number(b.dataset.midx); render(); }));
      $("#submitMockBtn").addEventListener("click", () => { if (confirm("Submit mock test and view scorecard?")) submitMock(); });
      return;
    }

    const scorecardHtml = activeMock && activeMock.submitted && activeMock.result ? (() => {
      const r = activeMock.result;
      return `
        <div class="card" style="margin-bottom:18px;border-color:var(--primary);">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;">
            <div>
              <span class="chip chip-primary">Mock Submitted</span>
              <h2 style="margin-top:6px;">${escHtml(r.label)} — Score: <span class="tabular" style="color:var(--primary);">${r.score} / ${r.maxScore}</span></h2>
              <div class="page-sub">Correct: ${r.correct} · Incorrect: ${r.wrong} · Unattempted: ${r.skipped} · Attempted Accuracy: ${r.acc.toFixed(1)}%</div>
            </div>
            <div style="display:flex;gap:8px;">
              <button class="btn btn-sm btn-secondary" id="reviewMistakesFromMock">Retry Incorrect</button>
              <button class="btn btn-sm" id="dismissScorecardBtn">Close</button>
            </div>
          </div>
        </div>`;
    })() : "";

    const secRows = SECTION_META.map((m) => {
      const prefix = m.code + "-";
      const att = Object.entries(state.attempts).filter(([qid, a]) => qid.startsWith(prefix) && a.checked);
      const ok = att.filter(([, a]) => a.correct);
      const acc = att.length ? (ok.length / att.length) * 100 : 0;
      return `<div class="bar-row">
        <span style="font-weight:500;">${m.code} · ${escHtml(m.short)}</span>
        <div class="progress-track"><div class="progress-fill ${acc >= 75 ? "good" : ""}" style="width:${acc.toFixed(1)}%"></div></div>
        <span class="bar-val">${att.length ? `${acc.toFixed(0)}% (${ok.length}/${att.length})` : "—"}</span>
      </div>`;
    }).join("");

    const typeRows = ["MCQ", "MSQ", "NAT"].map((t) => {
      const qs = QUESTIONS.filter((q) => q.type === t);
      const att = qs.filter((q) => state.attempts[q.id] && state.attempts[q.id].checked);
      const ok = att.filter((q) => state.attempts[q.id].correct);
      const acc = att.length ? (ok.length / att.length) * 100 : 0;
      return `<div class="bar-row">
        <span style="font-weight:600;">${t} (${qs.length.toLocaleString()} loaded)</span>
        <div class="progress-track"><div class="progress-fill ${acc >= 75 ? "good" : ""}" style="width:${acc.toFixed(1)}%"></div></div>
        <span class="bar-val">${att.length ? `${acc.toFixed(0)}% (${ok.length}/${att.length})` : "—"}</span>
      </div>`;
    }).join("");

    const subPairs = [];
    for (const m of SECTION_META) {
      const subs = Array.from(new Set(QUESTIONS.filter((q) => q.section === m.name).map((q) => q.subtopic)));
      for (const s of subs) {
        const qs = QUESTIONS.filter((q) => q.section === m.name && q.subtopic === s);
        const att = qs.filter((q) => state.attempts[q.id] && state.attempts[q.id].checked);
        const ok = att.filter((q) => state.attempts[q.id].correct);
        subPairs.push({ sec: m.name, code: m.code, sub: s, acc: att.length ? (ok.length / att.length) * 100 : null, att: att.length, tot: qs.length });
      }
    }
    const heatHtml = subPairs.map((p) => {
      const cls = p.acc === null ? "heat-none" : (p.acc < 50 ? "heat-low" : p.acc < 80 ? "heat-mid" : "heat-high");
      return `<div class="heat-cell ${cls}" data-hsec="${escHtml(p.sec)}" data-hsub="${escHtml(p.sub)}">
        <strong>${p.code}: ${escHtml(p.sub)}</strong>
        <span class="tabular">${p.acc === null ? `0/${p.tot} tried` : `${p.acc.toFixed(0)}% (${p.att}/${p.tot})`}</span>
      </div>`;
    }).join("");

    const mistakes = Object.entries(state.attempts)
      .filter(([, a]) => a.checked && !a.correct)
      .sort((a, b) => b[1].ts - a[1].ts)
      .slice(0, 12)
      .map(([qid]) => qById.get(qid))
      .filter(Boolean);

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>Custom Mock Builder &amp; Analytics</h1>
          <div class="page-sub">Sample custom mocks across ${QUESTIONS.length.toLocaleString()} loaded Qs (or expand to all 10,000!) · Real negative marking</div>
        </div>
        <button class="btn btn-sm btn-secondary" id="jumpPredFromMock">Open Predicted 2027 (65Q) →</button>
      </div>
      ${scorecardHtml}
      <div class="mock-grid">
        <div class="card">
          <h3 style="font-size:18px;margin-bottom:4px;">Build a Custom Timed Mock</h3>
          <div class="chk-grid">
            ${SECTION_META.map((m) => `
              <label class="chk-card">
                <input type="checkbox" class="mock-sec-chk" value="${escHtml(m.name)}" checked />
                <span><strong>${m.code}</strong> · ${escHtml(m.short)}</span>
              </label>`).join("")}
          </div>
          <label class="sprint-task" style="margin-bottom:10px;background:var(--surface-low);border-radius:var(--radius-sm);">
            <input type="checkbox" id="useFull10kChk" ${loadedCodes.size === 8 ? "checked disabled" : ""} />
            <span>Draw from full <strong>10,000-question</strong> bank ${loadedCodes.size === 8 ? "(already loaded!)" : "(auto-loads ~4.5 MB once)"}</span>
          </label>
          <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px;margin-bottom:14px;">
            <div class="field-wrap">
              <label class="field-lbl">Questions</label>
              <select class="select" id="mockCount">
                <option value="10">10 Qs</option><option value="20" selected>20 Qs</option>
                <option value="30">30 Qs</option><option value="65">65 Qs (Full)</option>
              </select>
            </div>
            <div class="field-wrap">
              <label class="field-lbl">Duration</label>
              <select class="select" id="mockMins">
                <option value="15">15 min</option><option value="40" selected>40 min</option>
                <option value="60">60 min</option><option value="180">180 min</option>
              </select>
            </div>
            <div class="field-wrap">
              <label class="field-lbl">Mode</label>
              <select class="select" id="mockMode">
                <option value="balanced">Balanced Mix</option>
                <option value="challenge">GATE &amp; Challenge</option>
                <option value="wrong">Retry Mistakes Only</option>
              </select>
            </div>
          </div>
          <button class="btn btn-primary" id="startMockBtn" style="width:100%;">Start Timed Mock Exam →</button>
          ${state.mockHistory.length ? `
            <div style="margin-top:18px;padding-top:14px;border-top:1px solid var(--border-subtle);">
              <strong style="font-size:13px;">Recent Mock History</strong>
              <table class="data-table" style="margin-top:8px;">
                <thead><tr><th>Test</th><th>Score</th><th>Acc</th><th>C / W / S</th></tr></thead>
                <tbody>
                  ${state.mockHistory.slice(0, 5).map((h) => `
                    <tr>
                      <td>${escHtml(h.label)}</td>
                      <td class="tabular"><strong>${h.score}/${h.maxScore}</strong></td>
                      <td class="tabular">${h.acc.toFixed(0)}%</td>
                      <td class="tabular">${h.correct}/${h.wrong}/${h.skipped}</td>
                    </tr>`).join("")}
                </tbody>
              </table>
            </div>` : ""}
        </div>

        <div class="card">
          <h3 style="font-size:18px;margin-bottom:12px;">Accuracy Breakdown</h3>
          <div style="font-size:12px;font-weight:600;color:var(--text-muted);margin-bottom:8px;">By Syllabus Section</div>
          ${secRows}
          <div style="font-size:12px;font-weight:600;color:var(--text-muted);margin:16px 0 8px;">By Question Type</div>
          ${typeRows}
        </div>
      </div>

      <div class="card" style="margin-top:18px;">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
          <h3 style="font-size:18px;">Subtopic Mastery Heatmap (Click any tile to drill)</h3>
          <div style="display:flex;gap:6px;font-size:11px;">
            <span class="chip heat-low">&lt;50%</span><span class="chip heat-mid">50–79%</span><span class="chip heat-high">≥80%</span><span class="chip heat-none">Untried</span>
          </div>
        </div>
        <div class="heat-grid">${heatHtml}</div>
      </div>

      <div class="card" style="margin-top:18px;">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <h3 style="font-size:18px;">Recent Mistake Log (${mistakes.length})</h3>
          ${mistakes.length ? `<button class="btn btn-sm btn-secondary" id="retryAllMistakes">Practice All Mistakes</button>` : ""}
        </div>
        ${mistakes.length ? `
          <table class="data-table" style="margin-top:10px;">
            <thead><tr><th>ID</th><th>Subtopic</th><th>Type</th><th>Pattern Angle</th><th></th></tr></thead>
            <tbody>
              ${mistakes.map((q) => `
                <tr>
                  <td class="chip-mono">${q.id}</td><td>${escHtml(q.subtopic)}</td>
                  <td><span class="chip chip-neutral">${q.type}</span></td>
                  <td>${renderInline(q.pattern_angle)}</td>
                  <td><button class="btn btn-sm" data-retry-qid="${q.id}">Retry</button></td>
                </tr>`).join("")}
            </tbody>
          </table>` : `<div class="empty-state" style="padding:20px;">No mistakes logged yet — start drilling or sit a mock test!</div>`}
      </div>
    `;

    $("#jumpPredFromMock").addEventListener("click", () => navigate("predicted"));
    $("#startMockBtn").addEventListener("click", () => {
      const secs = $$(".mock-sec-chk:checked", root).map((c) => c.value);
      if (!secs.length) { alert("Pick at least one section."); return; }
      const count = Number($("#mockCount").value);
      const mins = Number($("#mockMins").value);
      const mode = $("#mockMode").value;
      const useFull10k = $("#useFull10kChk").checked;
      startMock({ sections: secs, count, minutes: mins, mode, useFull10k, label: `${count}-Q ${mode === "wrong" ? "Mistake Retry" : mode === "challenge" ? "Challenge" : "Mixed"} Mock` });
    });
    const dBtn = $("#dismissScorecardBtn");
    if (dBtn) dBtn.addEventListener("click", () => { activeMock = null; render(); });
    const rmBtn = $("#reviewMistakesFromMock");
    if (rmBtn) rmBtn.addEventListener("click", () => { activeMock = null; navigate("practice", { filter: { status: "INCORRECT" } }); });
    const raBtn = $("#retryAllMistakes");
    if (raBtn) raBtn.addEventListener("click", () => navigate("practice", { filter: { status: "INCORRECT" } }));
    $$("[data-hsec]", root).forEach((el) =>
      el.addEventListener("click", () => navigate("practice", { filter: { section: el.dataset.hsec, subtopic: el.dataset.hsub } }))
    );
    $$("[data-retry-qid]", root).forEach((b) =>
      b.addEventListener("click", () => navigate("practice", { filter: { section: "ALL", status: "ALL" }, qid: b.dataset.retryQid }))
    );
  }

  // ========================================================================
  // VIEW 6: AIR-1 ROADMAP, 51-DAY SPRINT, NCERT CHECKLIST & RESOURCE VAULT
  // ========================================================================
  function renderRoadmap(root) {
    const meta = RESOURCES.examMeta || {};
    const links = RESOURCES.links || [];
    const ncert = RESOURCES.ncertChecklist || [];
    const sprint = RESOURCES.sprintPlan || [];
    const q = resSearch.trim().toLowerCase();

    const filteredLinks = links.filter((r) => {
      if (resCat !== "All" && r.cat !== resCat) return false;
      if (q && !`${r.title} ${r.type} ${r.note} ${r.cat}`.toLowerCase().includes(q)) return false;
      return true;
    });

    const totalTasks = sprint.reduce((a, w) => a + w.tasks.length, 0);
    const doneTasks = Object.values(state.sprintDone || {}).filter(Boolean).length;
    const doneNcert = Object.values(state.ncertDone || {}).filter(Boolean).length;
    const est = estimateRankBand(Number(state.targetScore || 88));

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>AIR-1 Roadmap &amp; Curated Resource Vault</h1>
          <div class="page-sub">${escHtml(meta.examDateLabel || "Sunday, Feb 14, 2027")} · 51-Day Sprint · 19 NCERT Chapters · ${links.length} Verified External Links</div>
        </div>
      </div>

      <div class="rank-sim-box" style="margin-bottom:18px;">
        <div style="flex:1;min-width:220px;">
          <strong style="font-size:13.5px;">Target Score Calibrator (Illustrative 2024–2026 Curve)</strong>
          <div style="font-size:12px;color:var(--text-muted);margin-top:2px;">Slide your target raw score to see the matching historical rank zone:</div>
          <div style="display:flex;align-items:center;gap:12px;margin-top:8px;">
            <input type="range" id="targetSlider" min="20" max="100" value="${state.targetScore || 88}" style="flex:1;accent-color:var(--primary);" />
            <strong class="tabular" id="targetScoreVal" style="font-family:var(--font-mono);font-size:18px;color:var(--primary);min-width:68px;">${state.targetScore || 88}/100</strong>
          </div>
        </div>
        <div style="min-width:240px;">
          <div class="chip chip-primary" id="targetBandLabel">${escHtml(est.label)}</div>
          <div style="font-size:12px;color:var(--text-muted);margin-top:4px;" id="targetBandNote">${escHtml(est.band)} · ${escHtml(est.note)}</div>
        </div>
      </div>

      <div class="bench-grid">
        ${(RESOURCES.historicalBenchmarks || []).map((b) => `
          <div class="bench-card">
            <div style="display:flex;justify-content:space-between;align-items:center;">
              <strong style="font-family:var(--font-display);font-size:15.5px;">GATE DA ${b.year}</strong>
              <span class="chip chip-primary">${escHtml(b.institute)}</span>
            </div>
            <div style="font-size:12.5px;margin-top:6px;">AIR 1: <strong class="tabular">${b.air1.toFixed(2)}</strong> (${escHtml(b.topper)})</div>
            <div style="font-size:11.5px;color:var(--text-muted);margin-top:3px;">Cutoffs — UR: <strong>${b.urCutoff}</strong> · OBC/EWS: <strong>${b.obcCutoff}</strong> · SC/ST/PwD: <strong>${b.scCutoff}</strong></div>
            <div style="font-size:11.5px;color:var(--text-faint);margin-top:2px;">Candidates appeared: ${b.appeared.toLocaleString()}</div>
          </div>
        `).join("")}
      </div>

      <div class="card" style="margin-bottom:18px;">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:10px;">
          <h2 style="font-size:19px;">51-Day AIR-1 Sprint Plan (Dec 25, 2026 → Feb 14, 2027)</h2>
          <span class="chip chip-success chip-mono">${doneTasks} / ${totalTasks} done (${((doneTasks/totalTasks)*100).toFixed(0)}%)</span>
        </div>
        <div class="progress-track" style="margin-bottom:14px;"><div class="progress-fill good" style="width:${((doneTasks/totalTasks)*100).toFixed(1)}%"></div></div>
        <div class="sprint-list">
          ${sprint.map((w) => `
            <div class="sprint-card">
              <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;margin-bottom:6px;">
                <div><strong style="font-family:var(--font-display);font-size:15.5px;">${escHtml(w.phase)}</strong> <span class="chip chip-neutral chip-mono" style="margin-left:6px;">${escHtml(w.dates)}</span></div>
                <span class="chip chip-secondary">${escHtml(w.target)}</span>
              </div>
              ${w.tasks.map((t, ti) => {
                const tk = `${w.id}-${ti}`;
                const chk = !!(state.sprintDone && state.sprintDone[tk]);
                return `<label class="sprint-task ${chk ? "done" : ""}">
                  <input type="checkbox" data-stk="${tk}" ${chk ? "checked" : ""} />
                  <span>${renderInline(t)}</span>
                </label>`;
              }).join("")}
            </div>
          `).join("")}
        </div>
      </div>

      <div class="card" style="margin-bottom:18px;">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;">
          <div>
            <h2 style="font-size:19px;">NCERT Class 11 &amp; 12 Mathematics Checklist</h2>
            <div class="page-sub" style="font-size:12.5px;">Tip: Solve the <strong>miscellaneous problems at the end of every chapter</strong> — direct source of GATE intuition!</div>
          </div>
          <span class="chip chip-success chip-mono">${doneNcert} / ${ncert.length} done</span>
        </div>
        <div class="ncert-grid">
          ${ncert.map((c) => {
            const chk = !!(state.ncertDone && state.ncertDone[c.id]);
            return `<label class="ncert-item ${chk ? "done" : ""}">
              <input type="checkbox" data-nck="${c.id}" ${chk ? "checked" : ""} />
              <div>
                <strong>${escHtml(c.cls)} · ${escHtml(c.title)}</strong> <span class="chip chip-neutral chip-mono" style="margin-left:4px;font-size:10px;">${c.sec}</span>
                <div style="font-size:11.5px;opacity:.85;margin-top:2px;">${escHtml(c.tip)}</div>
              </div>
            </label>`;
          }).join("")}
        </div>
      </div>

      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
          <div>
            <h2 style="font-size:19px;">Curated Resource &amp; Mock Vault (${filteredLinks.length} / ${links.length} links)</h2>
            <div class="page-sub" style="font-size:12.5px;">All recommended mock portals, PYQ PDFs, MIT/IISc/IITM/IITK/3B1B lectures, textbooks &amp; mindset talks.</div>
          </div>
          <input type="search" class="input" id="resSearchInput" placeholder="Filter links..." value="${escHtml(resSearch)}" style="width:220px;" />
        </div>
        <div class="cat-pills">
          ${(RESOURCES.categories || ["All"]).map((c) =>
            `<button class="cat-pill ${resCat === c ? "active" : ""}" data-rcat="${escHtml(c)}">${escHtml(c)}</button>`
          ).join("")}
        </div>
        <div class="res-grid">
          ${filteredLinks.map((r) => `
            <a class="res-card" href="${escHtml(r.url)}" target="_blank" rel="noopener noreferrer">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
                <span class="chip chip-primary chip-mono">${escHtml(r.cat)}</span>
                <span class="chip chip-neutral chip-mono">${escHtml(r.hours)}</span>
              </div>
              <div class="res-card-title">${escHtml(r.title)} ↗</div>
              <div class="res-card-note">${escHtml(r.note)}</div>
            </a>
          `).join("")}
        </div>
        <div class="disclaimer-note">${escHtml(meta.disclaimer || "")}</div>
      </div>
    `;

    $("#targetSlider").addEventListener("input", (e) => {
      const v = Number(e.target.value);
      state.targetScore = v;
      const b = estimateRankBand(v);
      $("#targetScoreVal").textContent = `${v}/100`;
      $("#targetBandLabel").textContent = b.label;
      $("#targetBandNote").textContent = `${b.band} · ${b.note}`;
      saveState();
    });
    $$("[data-stk]", root).forEach((el) => el.addEventListener("change", (e) => {
      if (!state.sprintDone) state.sprintDone = {};
      state.sprintDone[el.dataset.stk] = e.target.checked;
      saveState(); render();
    }));
    $$("[data-nck]", root).forEach((el) => el.addEventListener("change", (e) => {
      if (!state.ncertDone) state.ncertDone = {};
      state.ncertDone[el.dataset.nck] = e.target.checked;
      saveState(); render();
    }));
    $$("[data-rcat]", root).forEach((b) => b.addEventListener("click", () => { resCat = b.dataset.rcat; render(); }));
    $("#resSearchInput").addEventListener("input", (e) => {
      resSearch = e.target.value;
      const pos = e.target.selectionStart;
      render();
      const inp = $("#resSearchInput");
      if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
    });
  }

  // ========================================================================
  // Safe Arithmetic Calculator (Recursive Descent — zero eval()!)
  // ========================================================================
  function safeEvalMath(raw) {
    let s = String(raw).toLowerCase().replace(/\s+/g, "")
      .replace(/pi/g, `(${Math.PI})`).replace(/\be\b/g, `(${Math.E})`);
    let i = 0;
    const peek = () => s[i];
    const eat = () => s[i++];

    function parseExpr() {
      let v = parseTerm();
      while (peek() === "+" || peek() === "-") {
        const op = eat(); v = op === "+" ? v + parseTerm() : v - parseTerm();
      }
      return v;
    }
    function parseTerm() {
      let v = parsePow();
      while (peek() === "*" || peek() === "/") {
        const op = eat(); v = op === "*" ? v * parsePow() : v / parsePow();
      }
      return v;
    }
    function parsePow() {
      let v = parseUnary();
      if (peek() === "^") { eat(); return Math.pow(v, parsePow()); }
      return v;
    }
    function parseUnary() {
      if (peek() === "-") { eat(); return -parseUnary(); }
      if (peek() === "+") { eat(); return parseUnary(); }
      return parsePrimary();
    }
    function parsePrimary() {
      if (peek() === "(") {
        eat(); const v = parseExpr();
        if (eat() !== ")") throw new Error("Unclosed paren");
        return v;
      }
      const fnMatch = s.slice(i).match(/^(sqrt|log10|log|ln|exp|sin|cos|tan|abs)\(/);
      if (fnMatch) {
        const fn = fnMatch[1]; i += fn.length + 1;
        const arg = parseExpr();
        if (eat() !== ")") throw new Error("Unclosed fn");
        if (fn === "sqrt") return Math.sqrt(arg);
        if (fn === "log" || fn === "ln") return Math.log(arg);
        if (fn === "log10") return Math.log10(arg);
        if (fn === "exp") return Math.exp(arg);
        if (fn === "sin") return Math.sin(arg);
        if (fn === "cos") return Math.cos(arg);
        if (fn === "tan") return Math.tan(arg);
        if (fn === "abs") return Math.abs(arg);
      }
      const numMatch = s.slice(i).match(/^\d*\.?\d+/);
      if (numMatch) { i += numMatch[0].length; return Number(numMatch[0]); }
      throw new Error("Invalid syntax");
    }
    const res = parseExpr();
    if (i !== s.length || !Number.isFinite(res)) throw new Error("Invalid expr");
    return res;
  }

  // ========================================================================
  // Theme, Events & Init
  // ========================================================================
  function applyTheme() {
    document.documentElement.classList.toggle("dark", state.theme === "dark");
    const btn = $("#themeToggle");
    if (btn) btn.textContent = state.theme === "dark" ? "Light Mode" : "Dark Mode";
  }

  function syncLangButtons() {
    const mode = state.langMode || "both";
    $$("#langToggle .lang-btn").forEach((b) => b.classList.toggle("active", b.dataset.lang === mode));
  }

  function init() {
    applyTheme();
    syncLangButtons();
    updateRailStats();

    $$("#mainNav .nav-btn").forEach((b) => b.addEventListener("click", () => navigate(b.dataset.view)));
    $("#mobileMenuBtn").addEventListener("click", () => $("#navRail").classList.toggle("open"));
    $("#themeToggle").addEventListener("click", () => {
      state.theme = state.theme === "dark" ? "light" : "dark";
      applyTheme(); saveState();
    });
    $$("#langToggle .lang-btn").forEach((b) => b.addEventListener("click", () => {
      state.langMode = b.dataset.lang;
      syncLangButtons();
      saveState();
      render();
    }));

    const cw = $("#calcWidget"), ci = $("#calcInput"), co = $("#calcOut");
    $("#calcToggle").addEventListener("click", () => { cw.hidden = !cw.hidden; if (!cw.hidden) ci.focus(); });
    $("#calcClose").addEventListener("click", () => { cw.hidden = true; });
    const evalCalc = () => {
      if (!ci.value.trim()) { co.textContent = "0"; return; }
      try { co.textContent = Number(safeEvalMath(ci.value).toPrecision(10)).toString(); }
      catch { co.textContent = "Err"; }
    };
    ci.addEventListener("keydown", (e) => { if (e.key === "Enter") evalCalc(); });
    $$(".calc-key").forEach((b) => b.addEventListener("click", () => {
      const k = b.dataset.k;
      if (k === "CLR") { ci.value = ""; co.textContent = "0"; }
      else if (k === "EQ") evalCalc();
      else { ci.value += k; ci.focus(); }
    }));

    setInterval(() => {
      if (currentView === "practice" && !sessionPaused) {
        sessionSec++;
        const el = $("#sessionTimerDisplay");
        if (el) el.textContent = fmtTime(sessionSec);
      }
    }, 1000);

    document.addEventListener("keydown", (e) => {
      if (currentView !== "practice") return;
      const tag = (e.target.tagName || "").toLowerCase();
      if (tag === "input" || tag === "textarea" || tag === "select") return;
      const q = filteredQs[currentIdx];
      if (!q) return;
      const k = e.key.toLowerCase();
      if (k === "arrowright") goQ(currentIdx + 1);
      else if (k === "arrowleft") goQ(currentIdx - 1);
      else if (k === "h") { showHint = !showHint; render(); }
      else if (k === "b") { state.bookmarks[q.id] = !state.bookmarks[q.id]; saveState(); render(); }
      else if (k === "enter") checkCurrent(q);
      else if (["1", "2", "3", "4"].includes(k) && q.type !== "NAT" && !(state.attempts[q.id] && state.attempts[q.id].checked)) {
        const L = ["A", "B", "C", "D"][Number(k) - 1];
        if (q.type === "MCQ") draftAns = L;
        else {
          const cur = Array.isArray(draftAns) ? [...draftAns] : [];
          const i = cur.indexOf(L);
          if (i >= 0) cur.splice(i, 1); else cur.push(L);
          draftAns = cur.sort();
        }
        render();
      }
    });

    window.addEventListener("load", () => typesetMath($("#mainView")));
    render();
  }

  init();
})();
