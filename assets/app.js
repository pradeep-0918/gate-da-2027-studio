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
  const ATLAS_EXTRA = window.GATE_ATLAS_EXTRA || {};
  const ATLAS_V6 = window.GATE_ATLAS_V6 || {};
  const PYQ_REPORT = window.GATE_PYQ_REPORT || { meta: {}, years: [], subjectMatrix: [], crossDisciplinarySummary: [], comparisonMatrix: [] };
  const PLAYLISTS = window.GATE_PLAYLISTS || {};
  const FORMULA_TABLES = window.GATE_FORMULA_TABLES || {};
  const SIM_EXAMPLES = window.GATE_SIM_EXAMPLES || {};
  const TOPIC_SIMS = window.GATE_TOPIC_SIMS || {};
  const GA_MASTER = window.GATE_GA_MASTER || { formulaSheet: [], patterns: [], extraQuestions: [] };
  const V11 = window.GATE_V11_DATA || { comparators: [], derivations: {}, microChecks: {}, solverLinks: {}, roiMeta: {}, flowchartFor: () => "" };
  const FLOWCHARTS = window.GATE_FLOWCHARTS || null;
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
      sc.src = `data/bank/${code.toLowerCase()}.js?v=12.2`;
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
    gaxAttempts: {},
    // v5 Live Exam Center & 1,000 Predictable Qs state
    pr1kAttempts: {},
    liveHistory: [],
    candName: "GATE DA 2027 Aspirant",
    live: null,
    // v7 Formula sheet stars
    formulaStars: {},
    // v10 Concept 100-Q Solved/Quiz progress
    c100Attempts: {},
    // v11 Notes Depth, Cloze Active Recall, Personal Margin Notes & Micro Checks
    noteDepth: "deep",
    clozeMode: false,
    personalNotes: {},
    microAnswers: {},
    // v12 Error-Reason Tags & SM-2 Spaced-Repetition Queue
    errorTags: {},
    srs: {}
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
  let hintStep = 0; // v11 3-step progressive hint ladder (0..3)
  let cqHintStep = {};
  let solverHubTab = "solvers"; // solvers | compare | flowcharts
  let solverCmpSec = "ALL";
  let solverState = {
    kind: "fd",
    fd: { attrs: "A,B,C,D", fds: "A->B, B->C, C->D", closureOf: "A" },
    bplus: { B: 4096, P: 6, K: 9, R: 8, N: 100000, Rec: 128 },
    matrix: { size: 2, vals: "4,1,2,3" },
    bayes: { prev: 0.05, sens: 0.92, spec: 0.90 },
    ml: { tp: 40, fp: 10, fn: 8, tn: 42, w: 3.0, lam: 1.2 },
    stats: { mu: 50, sd: 10, x: 65, n: 25, lam: 2.5, conf: 95 },
  };
  let revTab = "all"; // all | due | errors
  let srsShowAns = false;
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
  // v10 Concept 100-Q extra predictable solved Q&As state
  const c100ByCode = {};
  const c100Loaded = new Set();
  const c100Promises = {};
  let c100Mode = "study"; // study | quiz
  let c100Type = "ALL";   // ALL | MCQ | MSQ | NAT
  let c100Marks = "ALL";  // ALL | 1 | 2
  let c100Search = "";
  let c100Page = 0;
  const C100_PAGE_SIZE = 20;
  let c100Draft = {};
  let c100ShowAll = true;
  let c100LoadingCode = "";
  let c100LoadErr = "";

  function loadC100Section(code) {
    if (!code || !CODE_TO_META[code]) return Promise.resolve(false);
    if (c100Loaded.has(code)) return Promise.resolve(true);
    if (c100Promises[code]) return c100Promises[code];
    c100LoadingCode = code;
    c100LoadErr = "";
    c100Promises[code] = new Promise((resolve) => {
      const ingest = () => {
        const part = window.GATE_C100_PARTS && window.GATE_C100_PARTS[code];
        if (part && typeof part === "object" && Object.keys(part).length) {
          c100ByCode[code] = part;
          c100Loaded.add(code);
          c100LoadingCode = "";
          c100LoadErr = "";
          resolve(true);
        } else {
          c100LoadingCode = "";
          c100LoadErr = `Could not parse data/concept_100/${code.toLowerCase()}.js`;
          delete c100Promises[code];
          resolve(false);
        }
      };
      if (window.GATE_C100_PARTS && window.GATE_C100_PARTS[code]) {
        ingest();
        return;
      }
      const sc = document.createElement("script");
      sc.src = `data/concept_100/${code.toLowerCase()}.js?v=12.2`;
      sc.async = true;
      sc.onload = ingest;
      sc.onerror = () => {
        c100LoadingCode = "";
        c100LoadErr = `Failed to load data/concept_100/${code.toLowerCase()}.js — check connection and retry.`;
        delete c100Promises[code];
        resolve(false);
      };
      document.head.appendChild(sc);
    });
    return c100Promises[code];
  }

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
  let fsShowTraps = true;
  let fsShowAnalogy = true;
  let fsStarOnly = false;
  let fsCopiedId = "";
  // v5 Predictable 1,000 lazy-load & Live Exam Center UI state
  let PRED_1000 = window.GATE_PREDICTED_1000 || [];
  let pred1kPromise = null;
  let liveHubTab = "papers"; // papers | browse1k
  let pr1kSec = "ALL", pr1kType = "ALL", pr1kMarks = "ALL", pr1kSearch = "", pr1kPage = 0, pr1kDraft = {};
  let predNatSaveTimer = null;
  // v6 PYQ Hardness Report, Visual Lab & Command Palette state
  let pyqTab = "overview";
  let vizCat = "ALL", vizSearch = "";
  let vizOpenMap = { sim_bayes_crowd: true, sim_gd_race: true, sim_pipe_realism: true, sim_astar_maze: true };
  let activeTopicSim = {};
  let noteOpenSim = {};
  let cmdActiveIdx = 0, cmdItems = [];

  function loadPred1000() {
    if (PRED_1000.length >= 1000) return Promise.resolve(true);
    if (pred1kPromise) return pred1kPromise;
    pred1kPromise = new Promise((resolve) => {
      const done = () => {
        if (Array.isArray(window.GATE_PREDICTED_1000) && window.GATE_PREDICTED_1000.length) {
          PRED_1000 = window.GATE_PREDICTED_1000;
          resolve(true);
        } else resolve(false);
      };
      if (Array.isArray(window.GATE_PREDICTED_1000) && window.GATE_PREDICTED_1000.length) { done(); return; }
      const sc = document.createElement("script");
      sc.src = "data/predicted_1000.js?v=12.2";
      sc.async = true;
      sc.onload = done;
      sc.onerror = () => { pred1kPromise = null; resolve(false); };
      document.head.appendChild(sc);
    });
    return pred1kPromise;
  }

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
    const vb = $("#navVizBadge");
    if (vb) vb.textContent = `${((window.GATE_VISUALS || {}).catalog || []).length || 70}`;
    const rvb = $("#navRevBadge");
    if (rvb) {
      const dueNow = Object.values(state.srs || {}).filter((c) => c && c.dueTs <= Date.now()).length;
      rvb.textContent = dueNow ? `${dueNow} due` : `${ATLAS_TOPICS.length}`;
    }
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
    if (state.live && state.live.active && !state.live.submitted && view !== "predicted") {
      stopPredTimer();
    }
    if (window.GATE_VISUALS && window.GATE_VISUALS.destroyAll) window.GATE_VISUALS.destroyAll();
    currentView = view;
    $$("#mainNav .nav-btn").forEach((b) => b.classList.toggle("active", b.dataset.view === view));
    $("#navRail").classList.remove("open");
    const nbd = $("#navBackdrop");
    if (nbd) nbd.hidden = true;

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
        currentIdx = 0; palPage = 0; draftAns = null; hintStep = 0;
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
    if (view === "predicted" && state.live && state.live.active && !state.live.submitted && !state.live.paused) {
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

  const VALID_VIEWS = new Set(["dashboard", "pyq_report", "visual_lab", "solvers", "atlas", "revision", "ga_lab", "formulas", "notes", "practice", "predicted", "mock", "roadmap"]);
  let skipHashSync = false;

  function buildCurrentHash() {
    if (currentView === "atlas") return `#atlas/${encodeURIComponent(state.lastAtlasId || "ps-bayes")}/${atlasTab}`;
    if (currentView === "notes") return `#notes/${encodeURIComponent(state.lastNoteId || "ps-bayes")}`;
    if (currentView === "solvers") return solverHubTab === "solvers" ? `#solvers/${solverState.kind}` : `#solvers/${solverHubTab}`;
    if (currentView === "ga_lab") return `#ga_lab/${gaLabTab}`;
    return `#${currentView}`;
  }

  function syncHash() {
    if (skipHashSync) return;
    try {
      const target = buildCurrentHash();
      if (window.location && window.location.hash !== target && window.history && typeof window.history.replaceState === "function") {
        window.history.replaceState(null, "", target);
      }
    } catch {}
  }

  function applyHash(rawHash) {
    const clean = String(rawHash || "").replace(/^#/, "").trim();
    if (!clean) return false;
    const parts = clean.split("/").map((p) => decodeURIComponent(p));
    const v = parts[0];
    if (!VALID_VIEWS.has(v)) return false;
    if (v === "atlas" && parts[1] && ATLAS_BY_ID.has(parts[1])) {
      state.lastAtlasId = parts[1];
      if (parts[2] && ["tutor", "examples", "angles", "quiz"].includes(parts[2])) atlasTab = parts[2];
    } else if (v === "notes" && parts[1]) {
      state.lastNoteId = parts[1];
    } else if (v === "solvers" && parts[1]) {
      if (["fd", "bplus", "matrix", "bayes", "ml", "stats"].includes(parts[1])) { solverHubTab = "solvers"; solverState.kind = parts[1]; }
      else if (["compare", "flowcharts"].includes(parts[1])) { solverHubTab = parts[1]; }
    } else if (v === "visual_lab" && parts[1]) {
      vizCat = "ALL"; vizSearch = ""; vizOpenMap[parts[1]] = true;
    } else if (v === "ga_lab" && parts[1] && ["formulas", "patterns", "drill", "visuals"].includes(parts[1])) {
      gaLabTab = parts[1];
    }
    skipHashSync = true;
    navigate(v);
    skipHashSync = false;
    return true;
  }

  function reportQUrl(q, ctxLabel) {
    const qid = (q && q.id) || "UNKNOWN";
    const promptShort = String((q && (q.prompt || q.q)) || "").replace(/\s+/g, " ").slice(0, 140);
    const title = `[Question Issue] ${qid} (${ctxLabel || currentView})`;
    const body = `**Question ID:** \`${qid}\`\n**Section / View:** ${ctxLabel || currentView}\n**URL:** ${buildCurrentHash()}\n**Prompt excerpt:** ${promptShort}\n\n**What needs fixing?** (typo / wrong key / unclear explanation / formatting)\n- `;
    return `https://github.com/pradeep-0918/gate-da-2027-studio/issues/new?title=${encodeURIComponent(title)}&body=${encodeURIComponent(body)}`;
  }

  function render() {
    const main = $("#mainView");
    if (currentView === "dashboard") renderDashboard(main);
    else if (currentView === "pyq_report") renderPyqReport(main);
    else if (currentView === "visual_lab") renderVisualLab(main);
    else if (currentView === "solvers") renderSolversHub(main);
    else if (currentView === "atlas") renderAtlas(main);
    else if (currentView === "revision") renderRevision(main);
    else if (currentView === "ga_lab") renderGaLab(main);
    else if (currentView === "formulas") renderFormulas(main);
    else if (currentView === "notes") renderNotes(main);
    else if (currentView === "practice") renderPractice(main);
    else if (currentView === "predicted") renderPredicted(main);
    else if (currentView === "mock") renderMock(main);
    else if (currentView === "roadmap") renderRoadmap(main);
    if (main && main.classList) {
      main.classList.remove("view-enter");
      if (typeof main.offsetWidth === "number") void main.offsetWidth;
      main.classList.add("view-enter");
    }
    typesetMath(main);
    updateReadProgress();
    syncHash();
  }

  // ========================================================================
  // v12 ERROR-REASON TAGGING & SM-2 SPACED-REPETITION ENGINE
  // ========================================================================
  const ERR_REASONS = [
    ["concept", "Concept Gap"],
    ["formula", "Formula Forgot"],
    ["silly", "Silly Calc"],
    ["misread", "Misread MSQ/NAT"],
    ["guess", "Guessed"],
  ];

  function enrollSRS(key, label, sub, view, opts) {
    if (!state.srs) state.srs = {};
    if (!state.srs[key]) {
      state.srs[key] = { key, label: String(label).slice(0, 120), sub: String(sub || "").slice(0, 260), interval: 0, ease: 2.5, reps: 0, dueTs: Date.now(), lastTs: 0, view: view || "atlas", opts: opts || {} };
    } else {
      state.srs[key].dueTs = Date.now();
    }
  }

  function reviewSRS(key, q) {
    const c = state.srs && state.srs[key];
    if (!c) return;
    const DAY = 86400000;
    if (q === 1) {
      c.reps = 0; c.interval = 0; c.ease = Math.max(1.3, c.ease - 0.2);
      c.dueTs = Date.now() + 10 * 60000; // 10 min retry
    } else if (q === 2) {
      c.interval = Math.max(1, Math.round((c.interval || 1) * 1.2));
      c.ease = Math.max(1.3, c.ease - 0.14);
      c.dueTs = Date.now() + c.interval * DAY;
    } else if (q === 3) {
      if (c.reps === 0) c.interval = 1;
      else if (c.reps === 1) c.interval = 3;
      else c.interval = Math.max(4, Math.round(c.interval * c.ease));
      c.reps++;
      c.dueTs = Date.now() + c.interval * DAY;
    } else {
      c.interval = c.reps === 0 ? 4 : Math.max(6, Math.round(c.interval * c.ease * 1.3));
      c.reps++; c.ease = Math.min(3.2, c.ease + 0.15);
      c.dueTs = Date.now() + c.interval * DAY;
    }
    c.lastTs = Date.now();
    srsShowAns = false;
    saveState();
  }

  function renderErrorTagRow(qid) {
    const cur = (state.errorTags && state.errorTags[qid]) || "";
    return `<div class="err-tag-row">
      <span class="err-tag-lbl">Why missed?</span>
      ${ERR_REASONS.map(([k, lb]) => `<button type="button" class="err-tag-btn ${cur===k?"active":""}" data-errtag="${escHtml(qid)}|${k}">${lb}</button>`).join("")}
    </div>`;
  }

  function bindErrorTagBtns(root) {
    $$("[data-errtag]", root).forEach((b) => b.addEventListener("click", () => {
      const [qid, reason] = b.dataset.errtag.split("|");
      if (!state.errorTags) state.errorTags = {};
      if (state.errorTags[qid] === reason) delete state.errorTags[qid];
      else state.errorTags[qid] = reason;
      saveState(); render();
    }));
  }

  // ========================================================================
  // v11 SHARED HELPERS: 3-Step Hint Ladder, Cloze Recall, Notes Toolbar & Extras
  // ========================================================================
  function buildHintLadder(q) {
    const ang = q.pattern_angle || q.ang || q.subtopic || "Identify the exact theorem or definition tested.";
    const rawSol = String(q.solution || q.sol || "").replace(/```[\s\S]*?```/g, "").trim();
    const firstPart = rawSol.split(/(?:\.\s+|\n|→|⇒)/)[0] || rawSol;
    const ansTok = String(q.answer !== undefined ? q.answer : (q.a !== undefined ? q.a : "")).trim();
    let setup = firstPart.replace(/\s*=\s*-?\d+(?:\.\d+)?%?\s*$/, " = ___").slice(0, 140);
    if (ansTok && ansTok.length >= 2 && (q.type === "NAT" || q.t === "NAT")) {
      setup = setup.split(ansTok).join("___");
    }
    if (!setup || setup.length < 8) setup = "Write the governing formula first, substitute given values, and check units/bounds.";
    const tr = q.hidden_trick || q.tr || "Double-check signs, edge cases, and whether the prompt asks for 1M/2M exact rounding.";
    return [
      { lbl: "Concept", txt: ang },
      { lbl: "Setup", txt: setup + (firstPart.length > 140 ? "..." : "") },
      { lbl: "Trap / Trick", txt: tr },
    ];
  }

  function clozeHtml(html) {
    if (!state.clozeMode || !html) return html;
    let out = String(html).replace(/<code class="inline-code">([^<]{1,64})<\/code>/g, (_, inner) =>
      `<span class="cloze-pill" role="button" tabindex="0" title="Tap to reveal"><span class="cloze-q">?</span><span class="cloze-a">${inner}</span></span>`
    );
    out = out.replace(/<span class="(math-inline|math-display)">([\s\S]*?)<\/span>/g, (_, cls, inner) =>
      `<span class="cloze-pill cloze-math ${cls === "math-display" ? "cloze-block" : ""}" role="button" tabindex="0" title="Tap to reveal formula"><span class="cloze-q">${cls === "math-display" ? "[ ? Reveal Formula ]" : "?"}</span><span class="cloze-a"><span class="${cls}">${inner}</span></span></span>`
    );
    return out;
  }

  function renderV11Toolbar(id, code, tocItems) {
    const roi = (V11.roiMeta && V11.roiMeta[code]) || { label: "Core ROI", marks: "GATE 2027", mins: 5 };
    const sl = V11.solverLinks && V11.solverLinks[id];
    const cmpMatch = (V11.comparators || []).find((c) => (c.topics || []).includes(id) || c.sec === code);
    const depth = state.noteDepth || "deep";
    return `
      <div class="v11-note-bar">
        <div class="roi-strip">
          <span class="chip chip-primary chip-mono">${escHtml(roi.label)}</span>
          <span class="chip chip-neutral chip-mono">⏱ ~${roi.mins} min</span>
          <span class="chip chip-secondary chip-mono">${escHtml(roi.marks)}</span>
          ${sl ? `<button type="button" class="btn btn-sm btn-secondary" data-opensolver="${id}">🧮 ${escHtml(sl.label)} →</button>` : ""}
          ${cmpMatch ? `<button type="button" class="btn btn-sm" data-opencmp="${cmpMatch.sec}">⚖ Compare: ${escHtml(cmpMatch.title.slice(0, 22))}</button>` : ""}
        </div>
        <div class="v11-ctrl-row">
          <div class="depth-toggle" role="group" aria-label="Note Reading Depth">
            ${[["quick","Quick 30s"],["exam","Exam 5m"],["deep","Deep 15m"]].map(([k, lb]) =>
              `<button type="button" class="depth-btn ${depth===k?"active":""}" data-depth="${k}">${lb}</button>`).join("")}
          </div>
          <div style="display:flex;gap:6px;flex-wrap:wrap;">
            <button type="button" class="btn btn-sm ${state.clozeMode?"btn-primary":""}" id="clozeToggleBtn">${state.clozeMode ? "Recall Mode: ON" : "Active Recall [?]"}</button>
            <button type="button" class="btn btn-sm" id="copyDeepLinkBtn" title="Copy direct share link">Copy Link</button>
            <button type="button" class="btn btn-sm" id="printCramBtn">Print Cram Card</button>
          </div>
        </div>
        ${tocItems.length ? `<div class="mini-toc">${tocItems.map(([tid, lbl]) => `<button type="button" class="mini-toc-btn" data-toc="${tid}">${lbl}</button>`).join("")}</div>` : ""}
      </div>`;
  }

  function renderV11Extras(id, code) {
    const fcId = V11.flowchartFor ? V11.flowchartFor(code, id) : "";
    const fcHtml = (FLOWCHARTS && fcId) ? FLOWCHARTS.renderCard(fcId) : "";
    const drv = V11.derivations && V11.derivations[id];
    const drvHtml = drv ? `
      <details class="proof-acc depth-deep" id="sec-proof">
        <summary>📐 ${renderInline(drv.title)} <span class="chip chip-neutral proof-tog-lbl" style="font-size:10px;">Tap Proof ▾</span></summary>
        <div class="proof-body">
          ${drv.steps.map(([st, tx]) => `<div class="proof-step"><strong>${escHtml(st)}</strong><div>${renderInline(tx)}</div></div>`).join("")}
          <div class="sol-trick" style="margin-top:8px;"><strong>Key Takeaway:</strong> ${renderInline(drv.takeaway)}</div>
        </div>
      </details>` : "";
    const mc = V11.microChecks && V11.microChecks[id];
    const mcAns = state.microAnswers && state.microAnswers[id];
    const mcHtml = mc ? `
      <div class="micro-chk depth-exam" id="sec-micro">
        <div class="micro-hdr"><span>⚡ Stop &amp; Verify (1-Tap Micro Check)</span>${mcAns !== undefined ? `<span class="chip ${mcAns===mc.a?"chip-success":"chip-error"}">${mcAns===mc.a?"✓ Got it":"✗ Trap!"}</span>` : ""}</div>
        <div class="micro-q">${renderInline(mc.q)}</div>
        <div class="micro-opts">
          ${mc.opts.map((op, i) => `<button type="button" class="btn btn-sm ${mcAns===i?(i===mc.a?"chip-success":"chip-error"):""}" data-micro="${id}|${i}">${renderInline(op)}</button>`).join("")}
        </div>
        ${mcAns !== undefined ? `<div class="micro-why">${renderInline(mc.why)}</div>` : ""}
      </div>` : "";
    const savedNote = (state.personalNotes && state.personalNotes[id]) || "";
    const marginHtml = `
      <div class="margin-note-box" id="sec-mynote">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;margin-bottom:5px;">
          <strong style="font-size:12.5px;">📝 My Personal Shortcut / Margin Note</strong>
          <span id="marginSaveStatus" style="font-size:10.5px;color:var(--text-faint);">Auto-saved locally · included in Export &amp; Print</span>
        </div>
        <textarea class="input margin-note-ta" id="marginNoteArea" data-noteid="${escHtml(id)}" rows="2" placeholder="Jot your own memory hook, Tanglish shortcut, or mistake to avoid on exam day...">${escHtml(savedNote)}</textarea>
      </div>`;
    return { fcHtml, drvHtml, mcHtml, marginHtml };
  }

  function bindV11Events(root, id) {
    $$("[data-depth]", root).forEach((b) => b.addEventListener("click", () => {
      state.noteDepth = b.dataset.depth; saveState(); render();
    }));
    const cb = $("#clozeToggleBtn", root);
    if (cb) cb.addEventListener("click", () => { state.clozeMode = !state.clozeMode; saveState(); render(); });
    const pcb = $("#printCramBtn", root);
    if (pcb) pcb.addEventListener("click", () => {
      document.body.classList.add("print-cram");
      const cleanup = () => { document.body.classList.remove("print-cram"); window.removeEventListener("afterprint", cleanup); };
      window.addEventListener("afterprint", cleanup);
      window.print();
      setTimeout(() => document.body.classList.remove("print-cram"), 800);
    });
    const clb = $("#copyDeepLinkBtn", root);
    if (clb) clb.addEventListener("click", () => {
      const url = (window.location && window.location.origin ? window.location.origin + window.location.pathname : "") + buildCurrentHash();
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(() => { clb.textContent = "Copied ✓"; setTimeout(() => { clb.textContent = "Copy Link"; }, 1400); }).catch(() => {});
      }
    });
    $$("[data-toc]", root).forEach((b) => b.addEventListener("click", () => {
      const el = document.getElementById(b.dataset.toc);
      if (el && el.scrollIntoView) el.scrollIntoView({ behavior: "smooth", block: "start" });
    }));
    $$("[data-opensolver]", root).forEach((b) => b.addEventListener("click", () => {
      const sl = V11.solverLinks && V11.solverLinks[b.dataset.opensolver];
      if (!sl) return;
      solverHubTab = "solvers";
      solverState.kind = sl.solver;
      if (sl.preset) solverState[sl.solver] = Object.assign({}, solverState[sl.solver], sl.preset);
      navigate("solvers");
    }));
    $$("[data-opencmp]", root).forEach((b) => b.addEventListener("click", () => {
      solverHubTab = "compare"; solverCmpSec = b.dataset.opencmp || "ALL"; navigate("solvers");
    }));
    $$("[data-micro]", root).forEach((b) => b.addEventListener("click", () => {
      const [mid, idx] = b.dataset.micro.split("|");
      if (!state.microAnswers) state.microAnswers = {};
      state.microAnswers[mid] = Number(idx);
      saveState(); render();
    }));
    const ta = $("#marginNoteArea", root);
    if (ta) ta.addEventListener("input", () => {
      if (!state.personalNotes) state.personalNotes = {};
      state.personalNotes[id] = ta.value;
      saveState();
      const st = $("#marginSaveStatus", root);
      if (st) st.textContent = "Saved ✓";
    });
  }

  // ========================================================================
  // VIEW 2B: GATE MINI-SOLVERS, CONCEPT SHOWDOWNS & DECISION FLOWCHARTS (v11)
  // ========================================================================
  function renderSolversHub(root) {
    const cmps = (V11.comparators || []).filter((c) => solverCmpSec === "ALL" || c.sec === solverCmpSec);
    const fcs = (FLOWCHARTS && FLOWCHARTS.list) || [];
    let body = "";
    if (solverHubTab === "solvers") {
      body = `<div id="solverMountBox"></div>`;
    } else if (solverHubTab === "compare") {
      const secs = ["ALL", "PS", "LA", "PDSA", "DBMS", "ML", "AI"];
      body = `
        <div class="cat-pills">${secs.map((s) => `<button type="button" class="cat-pill ${solverCmpSec===s?"active":""}" data-cmpsec="${s}">${s==="ALL"?"All (10)":s}</button>`).join("")}</div>
        <div class="cmp-grid">
          ${cmps.map((c) => `
            <article class="cmp-card">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
                <h3 style="font-size:16px;">${escHtml(c.title)}</h3>
                <span class="chip chip-primary chip-mono">${c.sec}</span>
              </div>
              <div class="table-wrap">
                <table class="data-table" style="font-size:12.5px;">
                  <thead><tr><th style="width:24%;">Dimension</th><th>${escHtml(c.left)}</th><th>${escHtml(c.right)}</th></tr></thead>
                  <tbody>${c.rows.map((r) => `<tr><td><strong>${renderInline(r[0])}</strong></td><td>${renderInline(r[1])}</td><td>${renderInline(r[2])}</td></tr>`).join("")}</tbody>
                </table>
              </div>
              <div class="sol-trick" style="margin-top:8px;"><strong>Exam Trap:</strong> ${renderInline(c.trap)}</div>
              <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:8px;">
                ${(c.topics || []).map((tid) => `<button type="button" class="btn btn-sm" data-jumptopic="${tid}">Open ${escHtml(tid)} ↗</button>`).join("")}
              </div>
            </article>`).join("")}
        </div>`;
    } else {
      body = fcs.map((fc) => FLOWCHARTS.renderCard(fc.id)).join("");
    }
    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>GATE Mini-Solvers, Showdowns &amp; Flowcharts (v12.2)</h1>
          <div class="page-sub">Plug in your own numbers (FD/BCNF, B+ Tree, 2×2/3×3 Matrix, Bayes Tree, ML Metrics/Ridge/Lasso, Normal/CI/Poisson) · 10 Showdowns · 5 Flowcharts</div>
        </div>
        <button type="button" class="btn btn-sm" id="copySolverLinkBtn" title="Copy direct share link to this tab">Copy Link</button>
      </div>
      <div class="atlas-tabs">
        <button type="button" class="atlas-tab ${solverHubTab==="solvers"?"active":""}" data-shab="solvers">1. Mini-Solvers (6)</button>
        <button type="button" class="atlas-tab ${solverHubTab==="compare"?"active":""}" data-shab="compare">2. Concept Showdowns (10)</button>
        <button type="button" class="atlas-tab ${solverHubTab==="flowcharts"?"active":""}" data-shab="flowcharts">3. Decision Flowcharts (5)</button>
      </div>
      ${body}`;

    $$("[data-shab]", root).forEach((b) => b.addEventListener("click", () => { solverHubTab = b.dataset.shab; render(); }));
    $$("[data-cmpsec]", root).forEach((b) => b.addEventListener("click", () => { solverCmpSec = b.dataset.cmpsec; render(); }));
    $$("[data-jumptopic]", root).forEach((b) => b.addEventListener("click", () => navigate("atlas", { topicId: b.dataset.jumptopic, tab: "tutor" })));
    const csl = $("#copySolverLinkBtn", root);
    if (csl) csl.addEventListener("click", () => {
      const url = (window.location && window.location.origin ? window.location.origin + window.location.pathname : "") + buildCurrentHash();
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(() => { csl.textContent = "Copied ✓"; setTimeout(() => { csl.textContent = "Copy Link"; }, 1400); }).catch(() => {});
      }
    });
    if (solverHubTab === "solvers" && window.GATE_SOLVERS) {
      const mountBox = $("#solverMountBox", root);
      const rerenderSolver = (st, focusId) => {
        solverState = st;
        window.GATE_SOLVERS.mount(mountBox, solverState, rerenderSolver);
        if (focusId) {
          const el = mountBox.querySelector(focusId);
          if (el) {
            el.focus();
            if (el.setSelectionRange && el.type === "text") {
              const len = el.value.length;
              el.setSelectionRange(len, len);
            }
          }
        }
      };
      window.GATE_SOLVERS.mount(mountBox, solverState, rerenderSolver);
    }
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
          <h1>GATE DA 2027 Studio — AIR-1 Edition (v12)</h1>
          <div class="page-sub">Sun, Feb 14, 2027 (IITM) · <strong>6 Mini-Solvers</strong> · <strong>103/103 Micro Checks &amp; 24 Proofs</strong> · <strong>Error Tags &amp; SM-2 Due Queue</strong> · <strong>KaTeX Cloze</strong> · <strong>Offline PWA</strong> · <strong>+10,300 Solved Drills</strong></div>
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
          <div class="kpi-note">1,030 core + 10,300 solved drills</div>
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
            <button class="btn hero-btn-light" id="openPyqHeroBtn">PYQ Hardness (24–26) →</button>
            <button class="btn hero-btn-outline" id="openVizHeroBtn">Visual Lab (70 Sims)</button>
            <button class="btn hero-btn-outline" id="openSolversHeroBtn">Mini-Solvers &amp; Compare</button>
            <button class="btn hero-btn-outline" id="openAtlasHeroBtn">Visual Atlas + Tanglish (103)</button>
            <button class="btn hero-btn-outline" id="openGaHeroBtn">GA Lab (18 FS · 550Q)</button>
            <button class="btn hero-btn-outline" id="openPredBtn">Live Exam Center (6 Sets)</button>
            <button class="btn hero-btn-outline" id="openFormulasHeroBtn">Formula Sheet</button>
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
    $("#openPyqHeroBtn").addEventListener("click", () => navigate("pyq_report"));
    $("#openVizHeroBtn").addEventListener("click", () => navigate("visual_lab"));
    const osv = $("#openSolversHeroBtn"); if (osv) osv.addEventListener("click", () => navigate("solvers"));
    $("#openAtlasHeroBtn").addEventListener("click", () => navigate("atlas"));
    $("#openGaHeroBtn").addEventListener("click", () => navigate("ga_lab"));
    $("#openFormulasHeroBtn").addEventListener("click", () => navigate("formulas"));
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
    const extra = ATLAS_EXTRA[active.id] || {};
    const v6 = ATLAS_V6[active.id] || {};
    const lm = state.langMode || "both";
    const rtList = deep.realTime || [];
    const varExList = extra.varExamples || [];
    const varList = deep.variations || [];
    const totalExCnt = (active.examples || []).length + varExList.length + rtList.length;
    const connLinks = (v6.connectsTo || []).map((id) => ATLAS_BY_ID.get(id)).filter(Boolean);
    const catalogArr = (window.GATE_VISUALS && window.GATE_VISUALS.catalog) || [];
    const catByKind = new Map(catalogArr.map((r) => [r[0], r]));
    const mappedSims = (TOPIC_SIMS[active.id] || []).filter((k) => catByKind.has(k));
    const baseKind = active.visual && active.visual.kind;
    if (baseKind && catByKind.has(baseKind) && !mappedSims.includes(baseKind)) mappedSims.push(baseKind);
    const curSimKind = (activeTopicSim[active.id] && mappedSims.includes(activeTopicSim[active.id]))
      ? activeTopicSim[active.id]
      : (mappedSims[0] || baseKind || "");
    const curSimMeta = catByKind.get(curSimKind);
    const curCmp = SIM_EXAMPLES[curSimKind] || [
      active.examples && active.examples[0] ? active.examples[0].replace(/\*\*/g, "").slice(0, 150) : active.purpose,
      v6.commonMistakeFix || "Compare standard formula assumptions with edge cases before submitting!",
    ];

    const activeV11 = renderV11Extras(active.id, active.code);
    const curDepth = state.noteDepth || "deep";
    let tabBody = "";
    if (atlasTab === "tutor") {
      tabBody = `
        <div class="study-steps-bar">
          <div class="study-step-pill" data-stepgo="viz"><span class="study-step-num">1</span><span>Play the Animated Lab</span></div>
          <div class="study-step-pill" data-stepgo="examples"><span class="study-step-num">2</span><span>Compare ${totalExCnt} Examples</span></div>
          <div class="study-step-pill" data-stepgo="quiz"><span class="study-step-num">3</span><span>Test ${cqs.length} Concept Qs</span></div>
        </div>
        ${v6.analogy ? `
          <section class="analogy-box" id="sec-tldr">
            <div class="block-hdr"><span>Everyday Visual Analogy (v6 Mental Model)</span><span class="chip chip-primary" style="font-size:10px;">Remember Forever</span></div>
            ${lm !== "tanglish" ? `<p>${clozeHtml(renderInline(v6.analogy))}</p>` : ""}
            ${lm !== "en" && v6.tanglishAnalogy ? `<div class="analogy-tanglish"><strong>Tanglish Hook:</strong> ${clozeHtml(renderInline(v6.tanglishAnalogy))}</div>` : ""}
          </section>` : ""}
        ${v6.commonMistakeFix ? `
          <div class="mistake-fix-box">
            <strong>Mindset Flip (Exam-Hall Save):</strong> ${clozeHtml(renderInline(v6.commonMistakeFix))}
          </div>` : ""}
        ${lm !== "en" && deep.tanglish ? `
          <section class="tanglish-box depth-exam">
            <div class="block-hdr"><span>Tanglish Intuition (Simple Explanation)</span><span class="chip chip-tertiary" style="font-size:10px;">EN | Tanglish | Both</span></div>
            <p>${clozeHtml(renderInline(deep.tanglish))}</p>
          </section>` : ""}
        <div class="purpose-grid depth-exam">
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
          <div class="career-box depth-deep">
            <h4>Career, Production &amp; Interview Impact</h4>
            <p>${renderInline(deep.career)}</p>
          </div>` : ""}
        ${lm !== "tanglish" ? `
          <section class="playbook-block b-examples depth-exam">
            <div class="block-hdr">Visual Intuition (Plain English First)</div>
            <p>${renderInline(active.intuition)}</p>
          </section>` : ""}
        <div class="viz-box depth-exam" id="atlasVizCard">
          <div class="viz-hdr">
            <span>${curSimMeta && curSimMeta[2].includes("(PRO)") ? "★ PRO Realistic Animated Lab" : "Interactive Concept Visualizer"}</span>
            <span class="chip chip-primary chip-mono">${escHtml(active.code)} · ${mappedSims.length} lab${mappedSims.length===1?"":"s"}</span>
          </div>
          ${mappedSims.length > 1 ? `<div class="sim-switcher">${mappedSims.map((k) => {
            const meta = catByKind.get(k);
            const nm = meta ? meta[2].replace(" (PRO)", " ★").replace(" (NEW)", "") : k;
            return `<button class="sim-sw-btn ${k===curSimKind?"active":""}" type="button" data-tsim="${k}">${escHtml(nm)}</button>`;
          }).join("")}</div>` : ""}
          ${curSimMeta && curSimMeta[3] ? `<div class="viz-try-box" style="margin-bottom:9px;"><strong>Try This:</strong> ${escHtml(curSimMeta[3])}</div>` : ""}
          <div id="atlasVizMount"></div>
          <div class="sim-compare-grid" style="margin-top:10px;">
            <div class="sim-cmp-box sim-cmp-std"><strong>Standard Case</strong>${escHtml(curCmp[0])}</div>
            <div class="sim-cmp-box sim-cmp-twist"><strong>Twist / Trap Case</strong>${escHtml(curCmp[1])}</div>
          </div>
        </div>
        ${activeV11.fcHtml ? `<div class="depth-exam" id="sec-chart">${activeV11.fcHtml}</div>` : ""}
        ${activeV11.mcHtml}
        <div class="depth-deep">${renderPlaylistDeck(active.code)}</div>
        ${(deep.deepPoints || []).length ? `
          <section class="playbook-block b-terms depth-deep">
            <div class="block-hdr">Deep Key Points, Proofs &amp; Subtle Distinctions</div>
            <ul class="deep-list">${deep.deepPoints.map((dp) => `<li>${clozeHtml(renderInline(dp))}</li>`).join("")}</ul>
          </section>` : ""}
        ${activeV11.drvHtml}
        ${(extra.extraPoints || []).length ? `
          <section class="playbook-block b-angles depth-deep">
            <div class="block-hdr">Advanced Exam-Hall Mastery Notes (v5)</div>
            <ul class="deep-list">${extra.extraPoints.map((ep) => `<li>${clozeHtml(renderInline(ep))}</li>`).join("")}</ul>
          </section>` : ""}
        <section class="playbook-block b-theory" id="sec-theory">
          <div class="block-hdr">Complete Revision Theory &amp; Formulas</div>
          ${clozeHtml(renderRich(active.theory))}
        </section>
        ${deep.formulaCard ? `
          <div class="formula-card-box" id="sec-formula">
            <div class="formula-card-lbl">One-Line Exam Formula Card</div>
            <div>${clozeHtml(`<code class="inline-code">${escHtml(deep.formulaCard)}</code>`)}</div>
          </div>` : ""}
        ${(extra.checklist || []).length ? `
          <div class="chk-list-box" id="sec-traps">
            <h4>Before You Submit Your Answer — Anti-Error Checklist</h4>
            <ul>${extra.checklist.map((ck) => `<li>${clozeHtml(renderInline(ck))}</li>`).join("")}</ul>
          </div>` : ""}
        <section class="playbook-block b-tricks">
          <div class="block-hdr">1-Minute Quick Revision Card</div>
          <ul>${(active.quickRev || []).map((r) => `<li>${clozeHtml(renderInline(r))}</li>`).join("")}</ul>
        </section>
        ${activeV11.marginHtml}
      `;
    } else if (atlasTab === "examples") {
      tabBody = `
        <div style="font-size:13px;color:var(--text-muted);margin-bottom:12px;">Work through <strong>${(active.examples || []).length} graded exam steps</strong> + <strong>${varExList.length} variation-matched worked examples</strong> + <strong>${rtList.length} real-time industry applications</strong> (${totalExCnt} total!):</div>
        ${active.examples.map((ex, i) => `
          <div class="ex-card ${i === 2 ? "ex-twist" : (i === 3 ? "ex-edge" : "")}">
            ${renderRich(ex)}
          </div>
        `).join("")}
        ${varExList.length ? `
          <h3 style="font-size:16.5px;margin:20px 0 10px;">Variation-by-Variation Solved Examples (v5 — ${varExList.length})</h3>
          ${varExList.map(([tag, body]) => `
            <div class="vex-card">
              <div class="vex-badge">${escHtml(tag)}</div>
              <div>${renderRich(body)}</div>
            </div>`).join("")}` : ""}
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
                ${att ? `<div style="display:flex;gap:5px;align-items:center;"><span class="chip ${att.correct?"chip-success":"chip-error"}">${att.correct?"✓ Correct":"✗ Wrong"}</span><a class="report-q-link" href="${escHtml(reportQUrl(q, "Atlas " + active.id))}" target="_blank" rel="noopener noreferrer" title="Report issue on GitHub">Report</a></div>` : `<div style="display:flex;gap:5px;align-items:center;"><button class="btn btn-sm" data-cqhint="${q.id}">Hint ${(cqHintStep[q.id]||0)}/3</button><button class="btn btn-sm btn-primary" data-cqchk="${q.id}">Check</button><a class="report-q-link" href="${escHtml(reportQUrl(q, "Atlas " + active.id))}" target="_blank" rel="noopener noreferrer" title="Report issue on GitHub">Report</a></div>`}
              </div>
              <div class="q-prompt" style="margin-bottom:8px;font-size:14px;">${renderRich(q.q)}</div>
              ${ansHtml}
              ${!att && (cqHintStep[q.id]||0) > 0 ? `<div class="hint-ladder">${buildHintLadder(q).slice(0, cqHintStep[q.id]).map((h, hi) => `<div class="hint-step"><strong>Hint ${hi+1} (${h.lbl}):</strong> ${renderInline(h.txt)}</div>`).join("")}</div>` : ""}
              ${att ? `<div class="sol-drawer" style="margin-top:8px;padding:10px 12px;">
                <div><strong>Key:</strong> <code class="inline-code">${escHtml(fmtAnswerKey(q))}</code> &nbsp;|&nbsp; ${renderRich(q.sol)}</div>
                ${q.tr ? `<div class="sol-trick" style="margin-top:6px;"><strong>Trick:</strong> ${renderInline(q.tr)}</div>` : ""}
                ${!att.correct ? renderErrorTagRow(q.id) : ""}
              </div>` : ""}
            </div>`;
        }).join("")}
        ${(() => {
          if (!c100Loaded.has(active.code)) {
            if (!c100Promises[active.code] && !c100LoadErr) {
              loadC100Section(active.code).then(() => {
                if (currentView === "atlas" && atlasTab === "quiz") render();
              });
            }
            return `
              <section class="c100-section card" style="margin-top:22px;">
                <div class="c100-head">
                  <div>
                    <h3 style="font-size:17px;">100 Extra Predictable Solved Q&amp;As — ${escHtml(active.title)}</h3>
                    <div style="font-size:12px;color:var(--text-muted);margin-top:2px;">Lazy-loading <code class="inline-code">data/concept_100/${active.code.toLowerCase()}.js</code> (${(ATLAS_PARTS[active.code] || []).length} topics × 100 solved drills)...</div>
                  </div>
                  <button class="btn btn-sm btn-primary" id="c100RetryLoadBtn">${c100LoadErr ? "Retry Load" : "Loading..."}</button>
                </div>
                ${c100LoadErr ? `<div class="sim-err-friendly" style="margin-top:10px;font-size:12.5px;">${escHtml(c100LoadErr)}</div>` : ""}
              </section>`;
          }
          const rawList = (c100ByCode[active.code] && c100ByCode[active.code][active.id]) || [];
          const qStr = c100Search.trim().toLowerCase();
          const filtered = rawList.filter((q) => {
            if (c100Type !== "ALL" && q.t !== c100Type) return false;
            if (c100Marks !== "ALL" && String(q.m) !== c100Marks) return false;
            if (qStr && !`${q.id} ${q.q} ${q.sol} ${q.ang} ${q.tr}`.toLowerCase().includes(qStr)) return false;
            return true;
          });
          const pages = Math.max(1, Math.ceil(filtered.length / C100_PAGE_SIZE));
          if (c100Page >= pages) c100Page = pages - 1;
          const slice = filtered.slice(c100Page * C100_PAGE_SIZE, (c100Page + 1) * C100_PAGE_SIZE);
          const doneList = rawList.filter((q) => state.c100Attempts && state.c100Attempts[q.id]);
          const rightCnt = doneList.filter((q) => state.c100Attempts[q.id].correct).length;
          return `
            <section class="c100-section" id="c100Section">
              <div class="c100-head">
                <div>
                  <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
                    <h3 style="font-size:17.5px;">100 Extra Predictable Solved Q&amp;As</h3>
                    <span class="chip chip-primary chip-mono">${rawList.length} Solver-Verified Drills</span>
                    <span class="chip chip-success chip-mono">${rightCnt}/${doneList.length} quiz correct</span>
                  </div>
                  <div style="font-size:12px;color:var(--text-muted);margin-top:3px;">Programmatically solved parametric drills tailored to <strong>${escHtml(active.title)}</strong> — separate from the 800 curated editorial &amp; 1,030 core concept quiz Qs.</div>
                </div>
                <div class="c100-mode-toggle" role="group" aria-label="Study or Quiz Mode">
                  <button type="button" class="c100-mode-btn ${c100Mode==="study"?"active":""}" data-c100mode="study">Solved Study Mode</button>
                  <button type="button" class="c100-mode-btn ${c100Mode==="quiz"?"active":""}" data-c100mode="quiz">Interactive Quiz</button>
                </div>
              </div>

              <div class="c100-toolbar">
                <div class="c100-filter-pills">
                  ${["ALL","MCQ","MSQ","NAT"].map((tp) => `<button type="button" class="cat-pill ${c100Type===tp?"active":""}" data-c100type="${tp}">${tp}</button>`).join("")}
                  ${[["ALL","All Marks"],["1","1M"],["2","2M"]].map(([mk, lb]) => `<button type="button" class="cat-pill ${c100Marks===mk?"active":""}" data-c100marks="${mk}">${lb}</button>`).join("")}
                </div>
                <input type="search" class="input" id="c100SearchInp" placeholder="Filter 100 Qs (formula, trick, ID)..." value="${escHtml(c100Search)}" style="max-width:260px;" />
                <div style="display:flex;gap:6px;flex-wrap:wrap;margin-left:auto;">
                  <button type="button" class="btn btn-sm" id="c100ToggleSolBtn">${c100ShowAll ? "Hide Solutions" : "Show All Solutions"}</button>
                  ${doneList.length ? `<button type="button" class="btn btn-sm" id="c100ResetBtn">Reset Progress</button>` : ""}
                </div>
              </div>

              <div class="c100-pager">
                <span style="font-size:12px;color:var(--text-muted);">Showing <strong>${filtered.length ? c100Page * C100_PAGE_SIZE + 1 : 0}–${Math.min((c100Page + 1) * C100_PAGE_SIZE, filtered.length)}</strong> of <strong>${filtered.length}</strong> matches</span>
                <div style="display:flex;gap:6px;align-items:center;">
                  <button type="button" class="btn btn-sm" id="c100PrevPage" ${c100Page <= 0 ? "disabled" : ""}>← Prev</button>
                  <span class="chip chip-neutral chip-mono">${c100Page + 1} / ${pages}</span>
                  <button type="button" class="btn btn-sm" id="c100NextPage" ${c100Page >= pages - 1 ? "disabled" : ""}>Next →</button>
                </div>
              </div>

              ${slice.length ? slice.map((q, si) => {
                const num = rawList.indexOf(q) + 1;
                const att = state.c100Attempts && state.c100Attempts[q.id];
                const isStudy = c100Mode === "study";
                const revealSol = isStudy ? c100ShowAll : (!!att || c100ShowAll);
                const val = att ? att.userAns : (c100Draft[q.id] !== undefined ? c100Draft[q.id] : (q.t === "MSQ" ? [] : ""));
                let bodyHtml = "";
                if (q.t === "MCQ" || q.t === "MSQ") {
                  bodyHtml = `<div class="opt-list" style="margin:8px 0;">
                    ${q.o.map((opt, oi) => {
                      const L = ["A","B","C","D"][oi];
                      const isSel = q.t === "MCQ" ? val === L : Array.isArray(val) && val.includes(L);
                      const isKey = q.t === "MCQ" ? q.a === L : q.a.includes(L);
                      let cls = "";
                      if (isStudy) { if (c100ShowAll && isKey) cls = "correct"; }
                      else if (att) { if (isKey) cls = "correct"; else if (isSel && !isKey) cls = "wrong"; }
                      else if (isSel) cls = "selected";
                      return `<button type="button" class="opt-item ${cls}" style="padding:8px 11px;" ${isStudy ? "disabled" : `data-c100opt="${q.id}|${L}|${q.t}" ${att ? "disabled" : ""}`}>
                        <span class="opt-key" style="width:22px;height:22px;font-size:11px;">${L}</span>
                        <span class="opt-body" style="font-size:13px;">${renderInline(opt)}</span>
                      </button>`;
                    }).join("")}
                  </div>`;
                } else if (!isStudy) {
                  bodyHtml = `<div class="nat-box" style="margin:8px 0;padding:9px 11px;">
                    <input type="text" class="nat-input tabular" style="margin-top:0;font-size:16px;width:210px;max-width:100%;" data-c100nat="${q.id}" value="${escHtml(val)}" placeholder="Enter answer..." ${att ? "disabled" : ""} />
                  </div>`;
                }
                return `
                  <article class="c100-card">
                    <div class="c100-card-top">
                      <div class="q-chips">
                        <span class="chip chip-primary chip-mono">#${num}</span>
                        <span class="chip ${q.t==="MSQ"?"chip-warning":q.t==="NAT"?"chip-primary":"chip-neutral"}">${q.t}</span>
                        <span class="chip chip-tertiary chip-mono">${q.m}M</span>
                        <span class="chip chip-neutral">${escHtml(q.ang)}</span>
                      </div>
                      ${isStudy
                        ? `<div style="display:flex;gap:6px;align-items:center;">${c100ShowAll ? `<span class="chip chip-success chip-mono">Ans: ${escHtml(fmtAnswerKey(q))}</span>` : `<span class="chip chip-neutral chip-mono">Solved</span>`}<a class="report-q-link" href="${escHtml(reportQUrl(q, "C100 " + active.id))}" target="_blank" rel="noopener noreferrer" title="Report issue on GitHub">Report</a></div>`
                        : `<div style="display:flex;gap:6px;align-items:center;">${att ? `<span class="chip ${att.correct?"chip-success":"chip-error"}">${att.correct?"✓ Correct":"✗ Wrong"}</span>` : `<button type="button" class="btn btn-sm btn-primary" data-c100chk="${q.id}">Check</button>`}<a class="report-q-link" href="${escHtml(reportQUrl(q, "C100 " + active.id))}" target="_blank" rel="noopener noreferrer" title="Report issue on GitHub">Report</a></div>`}
                    </div>
                    <div class="q-prompt" style="margin-bottom:6px;font-size:13.8px;">${renderRich(q.q)}</div>
                    ${bodyHtml}
                    ${revealSol ? `
                      <div class="c100-sol-box">
                        <div><strong>Answer Key:</strong> <code class="inline-code">${escHtml(fmtAnswerKey(q))}</code> &nbsp;|&nbsp; ${renderRich(q.sol)}</div>
                        ${q.tr ? `<div class="sol-trick" style="margin-top:5px;"><strong>Shortcut:</strong> ${renderInline(q.tr)}</div>` : ""}
                        ${att && !att.correct ? renderErrorTagRow(q.id) : ""}
                      </div>` : ""}
                  </article>`;
              }).join("") : `<div class="card empty-state">No drills match your current filter/search.</div>`}

              <div class="c100-pager" style="margin-top:12px;">
                <span style="font-size:12px;color:var(--text-faint);">ID prefix: <code class="inline-code">C100-${escHtml(active.id)}-*</code></span>
                <div style="display:flex;gap:6px;align-items:center;">
                  <button type="button" class="btn btn-sm" id="c100PrevPageBot" ${c100Page <= 0 ? "disabled" : ""}>← Prev</button>
                  <span class="chip chip-neutral chip-mono">${c100Page + 1} / ${pages}</span>
                  <button type="button" class="btn btn-sm" id="c100NextPageBot" ${c100Page >= pages - 1 ? "disabled" : ""}>Next →</button>
                </div>
              </div>
            </section>`;
        })()}
      `;
    }

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>Visual Concept Atlas (103 Syllabus Topics)</h1>
          <div class="page-sub">1-to-1 coverage of official GATE 2027 DA &amp; GA PDFs · Everyday Analogies &amp; Concept Graph · 70 Interactive Visuals (26 PRO) · 1,200+ Examples · 1,030 Core + 10,300 Extra Solved Qs</div>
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

        <article class="reader-card" data-depth="${curDepth}">
          <div class="reader-inner" style="max-width:78ch;">
            <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
              <span class="chip chip-primary chip-mono">${active.code}</span>
              <span class="chip chip-neutral">${escHtml(active.section)}</span>
              <span class="chip chip-success chip-mono">${cqRight.length}/${cqs.length} quiz</span>
            </div>
            <div class="atlas-syllabus-pill"><strong>Official Syllabus:</strong> "${escHtml(active.syllabusQuote)}"</div>
            <h2 class="reader-title" style="margin-top:10px;">${escHtml(active.title)}</h2>
            <p style="color:var(--text-muted);font-size:14.5px;margin:0 0 12px;">${renderInline(active.tagline)}</p>

            ${atlasTab === "tutor" ? renderV11Toolbar(active.id, active.code, [
              ...(v6.analogy ? [["sec-tldr", "TL;DR"]] : []),
              ["atlasVizCard", "Visual Lab"],
              ...(activeV11.fcHtml ? [["sec-chart", "Flowchart"]] : []),
              ...(activeV11.mcHtml ? [["sec-micro", "Quick Check"]] : []),
              ["sec-theory", "Theory"],
              ...(deep.formulaCard ? [["sec-formula", "Formula"]] : []),
              ...(activeV11.drvHtml ? [["sec-proof", "Proof"]] : []),
              ...((extra.checklist||[]).length ? [["sec-traps", "Traps"]] : []),
              ["sec-mynote", "My Note"],
            ]) : ""}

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
                ["quiz", `4. Test Concept (${cqs.length}+100 Qs)`]
              ].map(([k, lbl]) => `<button class="atlas-tab ${atlasTab === k ? "active" : ""}" data-atab="${k}">${lbl}</button>`).join("")}
            </div>

            ${tabBody}

            ${connLinks.length ? `
              <div class="connect-chips">
                <strong style="font-size:12px;color:var(--text-muted);">Connected Concepts Graph:</strong>
                ${connLinks.map((ct) => `<button class="connect-chip" type="button" data-connto="${ct.id}"><span>${ct.code}</span> · ${escHtml(ct.title.split(":")[0].slice(0, 32))} →</button>`).join("")}
              </div>` : ""}

            <div style="display:flex;justify-content:space-between;gap:10px;margin-top:22px;padding-top:16px;border-top:1px solid var(--border-subtle);">
              <button class="btn btn-sm" id="prevAtlasBtn" ${prevT ? "" : "disabled"}>← ${prevT ? escHtml(prevT.title.slice(0, 26)) : "Start"}</button>
              <button class="btn btn-sm btn-primary" id="nextAtlasBtn" ${nextT ? "" : "disabled"}>${nextT ? escHtml(nextT.title.slice(0, 26)) : "End"} →</button>
            </div>
          </div>
        </article>
      </div>
    `;

    // Mount live PRO/interactive visualizer!
    if (atlasTab === "tutor" && window.GATE_VISUALS) {
      const spec = (curSimKind && curSimKind !== baseKind)
        ? { kind: curSimKind, params: {}, caption: (active.visual && active.visual.caption) || "" }
        : (active.visual || { kind: curSimKind });
      window.GATE_VISUALS.mount($("#atlasVizMount"), spec);
    }

    $$("[data-tsim]", root).forEach((b) => b.addEventListener("click", () => {
      if (window.GATE_VISUALS && window.GATE_VISUALS.destroyAll) window.GATE_VISUALS.destroyAll();
      activeTopicSim[active.id] = b.dataset.tsim;
      render();
    }));
    $$("[data-stepgo]", root).forEach((el) => el.addEventListener("click", () => {
      const dest = el.dataset.stepgo;
      if (dest === "viz") {
        const vc = $("#atlasVizCard", root);
        if (vc && vc.scrollIntoView) vc.scrollIntoView({ behavior: "smooth", block: "center" });
      } else { atlasTab = dest; render(); }
    }));

    $$("[data-tid]", root).forEach((b) => b.addEventListener("click", () => {
      state.lastAtlasId = b.dataset.tid; atlasTab = "tutor"; c100Page = 0; c100Search = ""; saveState(); render(); window.scrollTo(0, 0);
    }));
    $$("[data-connto]", root).forEach((b) => b.addEventListener("click", () => {
      state.lastAtlasId = b.dataset.connto; atlasTab = "tutor"; c100Page = 0; c100Search = ""; saveState(); render(); window.scrollTo(0, 0);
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
    if (prevT) $("#prevAtlasBtn").addEventListener("click", () => { state.lastAtlasId = prevT.id; atlasTab = "tutor"; c100Page = 0; c100Search = ""; saveState(); render(); window.scrollTo(0, 0); });
    if (nextT) $("#nextAtlasBtn").addEventListener("click", () => { state.lastAtlasId = nextT.id; atlasTab = "tutor"; c100Page = 0; c100Search = ""; saveState(); render(); window.scrollTo(0, 0); });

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
    $$("[data-cqhint]", root).forEach((b) => b.addEventListener("click", () => {
      const qid = b.dataset.cqhint;
      cqHintStep[qid] = ((cqHintStep[qid] || 0) + 1) % 4;
      render();
    }));
    bindV11Events(root, active.id);
    $$("[data-cqchk]", root).forEach((b) => b.addEventListener("click", () => {
      const qid = b.dataset.cqchk;
      const qObj = cqs.find((x) => x.id === qid);
      if (!qObj) return;
      const val = qObj.t === "NAT" ? (cqDraft[qid] || "") : cqDraft[qid];
      const res = gradeQuestion(qObj, val);
      if (!res.attempted) { alert("Select an option or enter a numeric value first."); return; }
      if (!state.cqAttempts) state.cqAttempts = {};
      state.cqAttempts[qid] = { userAns: val, correct: res.correct, ts: Date.now() };
      if (!res.correct) enrollSRS("q:" + qid, `${active.code} Quiz · ${qObj.ang || active.title}`, qObj.q, "atlas", { topicId: active.id, tab: "quiz" });
      saveState(); render();
    }));
    bindErrorTagBtns(root);

    // v10 Concept 100-Q Solved/Quiz handlers
    const c100Retry = $("#c100RetryLoadBtn");
    if (c100Retry) c100Retry.addEventListener("click", () => {
      c100LoadErr = "";
      loadC100Section(active.code).then(() => render());
    });
    $$("[data-c100mode]", root).forEach((b) => b.addEventListener("click", () => {
      c100Mode = b.dataset.c100mode;
      c100ShowAll = (c100Mode === "study");
      render();
    }));
    $$("[data-c100type]", root).forEach((b) => b.addEventListener("click", () => {
      c100Type = b.dataset.c100type; c100Page = 0; render();
    }));
    $$("[data-c100marks]", root).forEach((b) => b.addEventListener("click", () => {
      c100Marks = b.dataset.c100marks; c100Page = 0; render();
    }));
    const c100Inp = $("#c100SearchInp");
    if (c100Inp) c100Inp.addEventListener("input", (e) => {
      c100Search = e.target.value; c100Page = 0;
      const pos = e.target.selectionStart;
      render();
      const ni = $("#c100SearchInp");
      if (ni) { ni.focus(); ni.setSelectionRange(pos, pos); }
    });
    const c100SolBtn = $("#c100ToggleSolBtn");
    if (c100SolBtn) c100SolBtn.addEventListener("click", () => { c100ShowAll = !c100ShowAll; render(); });
    const c100Reset = $("#c100ResetBtn");
    if (c100Reset) c100Reset.addEventListener("click", () => {
      const lst = (c100ByCode[active.code] && c100ByCode[active.code][active.id]) || [];
      for (const q of lst) { if (state.c100Attempts) delete state.c100Attempts[q.id]; delete c100Draft[q.id]; }
      saveState(); render();
    });
    const scrollC100Top = () => {
      const sec = $("#c100Section");
      if (sec && sec.scrollIntoView) sec.scrollIntoView({ behavior: "smooth", block: "start" });
    };
    ["#c100PrevPage", "#c100PrevPageBot"].forEach((sel) => {
      const el = $(sel);
      if (el) el.addEventListener("click", () => { if (c100Page > 0) { c100Page--; render(); scrollC100Top(); } });
    });
    ["#c100NextPage", "#c100NextPageBot"].forEach((sel) => {
      const el = $(sel);
      if (el) el.addEventListener("click", () => { c100Page++; render(); scrollC100Top(); });
    });
    $$("[data-c100opt]", root).forEach((b) => b.addEventListener("click", () => {
      const [qid, L, tp] = b.dataset.c100opt.split("|");
      if (tp === "MCQ") c100Draft[qid] = L;
      else {
        const cur = Array.isArray(c100Draft[qid]) ? [...c100Draft[qid]] : [];
        const i = cur.indexOf(L);
        if (i >= 0) cur.splice(i, 1); else cur.push(L);
        c100Draft[qid] = cur.sort();
      }
      render();
    }));
    $$("[data-c100nat]", root).forEach((inp) => inp.addEventListener("input", (e) => {
      c100Draft[inp.dataset.c100nat] = e.target.value;
    }));
    $$("[data-c100chk]", root).forEach((b) => b.addEventListener("click", () => {
      const qid = b.dataset.c100chk;
      const lst = (c100ByCode[active.code] && c100ByCode[active.code][active.id]) || [];
      const qObj = lst.find((x) => x.id === qid);
      if (!qObj) return;
      const val = qObj.t === "NAT" ? (c100Draft[qid] || "") : c100Draft[qid];
      const res = gradeQuestion(qObj, val);
      if (!res.attempted) { alert("Select an option or enter a numeric value first."); return; }
      if (!state.c100Attempts) state.c100Attempts = {};
      state.c100Attempts[qid] = { userAns: val, correct: res.correct, ts: Date.now() };
      if (!res.correct) enrollSRS("q:" + qid, `${active.code} Drill · ${qObj.ang || active.title}`, qObj.q, "atlas", { topicId: active.id, tab: "quiz" });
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
    const allSrs = Object.values(state.srs || {}).filter(Boolean);
    const dueCards = allSrs.filter((c) => c.dueTs <= Date.now()).sort((a, b) => a.dueTs - b.dueTs);
    const tagEntries = Object.entries(state.errorTags || {});
    const tagCounts = ERR_REASONS.map(([k, lb]) => [k, lb, tagEntries.filter(([, r]) => r === k).length]);
    const maxTag = Math.max(1, ...tagCounts.map((r) => r[2]));

    let tabBody = "";
    if (revTab === "due") {
      const top = dueCards[0];
      tabBody = `
        <div class="srs-toolbar">
          <span><strong>${dueCards.length}</strong> due now · <strong>${allSrs.length}</strong> total cards in SM-2 deck</span>
          <div style="display:flex;gap:6px;flex-wrap:wrap;">
            <button type="button" class="btn btn-sm btn-secondary" id="enrollStarredBtn">+ Enroll Starred Formulas</button>
            <button type="button" class="btn btn-sm" id="enrollWeakBtn">+ Enroll Next 5 Unmastered</button>
          </div>
        </div>
        ${top ? `
          <div class="srs-card">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
              <span class="chip chip-primary chip-mono">SM-2 Due · Reps: ${top.reps}</span>
              <span class="chip chip-neutral chip-mono">Ease: ${top.ease.toFixed(2)} · Prev: ${top.interval}d</span>
            </div>
            <h3 style="font-size:19px;margin:10px 0 8px;">${escHtml(top.label)}</h3>
            ${srsShowAns
              ? `<div class="srs-ans-box">${renderRich(top.sub || "Review full concept notes & key traps.")}</div>
                 <div class="srs-grade-row">
                   <button type="button" class="btn btn-sm chip-error" data-srsg="${escHtml(top.key)}|1">Again (10m)</button>
                   <button type="button" class="btn btn-sm chip-warning" data-srsg="${escHtml(top.key)}|2">Hard (${Math.max(1, Math.round((top.interval||1)*1.2))}d)</button>
                   <button type="button" class="btn btn-sm chip-success" data-srsg="${escHtml(top.key)}|3">Good (${top.reps===0?1:(top.reps===1?3:Math.max(4,Math.round(top.interval*top.ease)))}d)</button>
                   <button type="button" class="btn btn-sm btn-primary" data-srsg="${escHtml(top.key)}|4">Easy (${top.reps===0?4:Math.max(6,Math.round(top.interval*top.ease*1.3))}d)</button>
                 </div>`
              : `<button type="button" class="btn btn-primary" id="srsRevealBtn" style="margin-top:8px;">Show Answer / Recall Check</button>`}
            <div style="margin-top:12px;"><button type="button" class="btn btn-sm" id="srsJumpSrcBtn">Open Source Topic / Q ↗</button></div>
          </div>` : `<div class="card empty-state"><h3>All caught up! 🎉</h3><p style="margin-top:6px;">Wrong answers enroll automatically — or enroll starred formulas / unmastered topics above.</p></div>`}`;
    } else if (revTab === "errors") {
      const totalWrong = Object.values(state.attempts || {}).filter((a) => a && a.checked && !a.correct).length + Object.values(state.cqAttempts || {}).filter((a) => a && !a.correct).length + Object.values(state.c100Attempts || {}).filter((a) => a && !a.correct).length;
      tabBody = `
        <div class="card" style="margin-bottom:14px;">
          <h3 style="font-size:17px;margin-bottom:4px;">Where Marks Actually Leak</h3>
          <div style="font-size:12.5px;color:var(--text-muted);margin-bottom:12px;"><strong>${tagEntries.length}</strong> tagged mistakes of <strong>${totalWrong}</strong> total wrong attempts (tag wrong answers right below any solution drawer!).</div>
          <svg viewBox="0 0 560 175" class="fc-svg" xmlns="http://www.w3.org/2000/svg">
            ${tagCounts.map(([, lb, cnt], idx) => {
              const y = 14 + idx * 31;
              const bw = Math.round((cnt / maxTag) * 310);
              return `<text x="6" y="${y + 16}" font-size="12" font-weight="600" fill="var(--text)">${lb}</text>
                <rect x="148" y="${y}" width="310" height="22" rx="6" fill="var(--surface-mid)"/>
                <rect x="148" y="${y}" width="${cnt ? Math.max(10, bw) : 0}" height="22" rx="6" fill="${idx===0?'var(--error)':(idx===2?'var(--warning)':'var(--primary)')}"/>
                <text x="470" y="${y + 16}" font-size="12" font-weight="700" fill="var(--text)">${cnt}</text>`;
            }).join("")}
          </svg>
        </div>
        ${tagEntries.length ? `<div class="card"><h4 style="margin-bottom:8px;">Recently Tagged Questions (${tagEntries.length})</h4><div style="display:flex;gap:6px;flex-wrap:wrap;">${tagEntries.slice(0, 40).map(([qid, r]) => `<span class="chip chip-neutral chip-mono">${escHtml(qid)} · ${escHtml(r)}</span>`).join("")}</div></div>` : `<div class="card empty-state">No mistakes tagged yet — get a question wrong and tap <code>Why missed?</code> to track patterns!</div>`}`;
    } else {
      tabBody = `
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
      </div>`;
    }

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>Revision &amp; Spaced-Repetition Deck (v12)</h1>
          <div class="page-sub">${dueCards.length} due today · ${tagEntries.length} mistakes tagged · ${masteredCnt}/${ATLAS_TOPICS.length} topics mastered</div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
          ${revTab === "all" ? `<input type="search" class="input" id="revSearchInp" placeholder="Filter formulas..." value="${escHtml(revSearch)}" style="width:200px;" /><label class="btn btn-sm" style="cursor:pointer;"><input type="checkbox" id="revPendChk" ${revOnlyPending ? "checked" : ""} style="accent-color:var(--primary);" /><span>Unmastered Only</span></label>` : ""}
          <button class="btn btn-sm" id="printRevBtn">Print Cheat-Sheet</button>
        </div>
      </div>
      <div class="atlas-tabs">
        <button type="button" class="atlas-tab ${revTab==="all"?"active":""}" data-rvtab="all">1. All ${ATLAS_TOPICS.length} Cards</button>
        <button type="button" class="atlas-tab ${revTab==="due"?"active":""}" data-rvtab="due">2. Daily Due Queue (${dueCards.length})</button>
        <button type="button" class="atlas-tab ${revTab==="errors"?"active":""}" data-rvtab="errors">3. Error Breakdown (${tagEntries.length})</button>
      </div>
      ${tabBody}
    `;

    $$("[data-rvtab]", root).forEach((b) => b.addEventListener("click", () => { revTab = b.dataset.rvtab; srsShowAns = false; render(); }));
    $$("[data-revcat]", root).forEach((b) => b.addEventListener("click", () => { revCat = b.dataset.revcat; render(); }));
    const rp = $("#revPendChk"); if (rp) rp.addEventListener("change", (e) => { revOnlyPending = e.target.checked; render(); });
    $("#printRevBtn").addEventListener("click", () => window.print());
    const rsi = $("#revSearchInp");
    if (rsi) rsi.addEventListener("input", (e) => {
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
    const esb = $("#enrollStarredBtn");
    if (esb) esb.addEventListener("click", () => {
      Object.entries(state.formulaStars || {}).filter(([, v]) => v).forEach(([tid]) => {
        const t = ATLAS_BY_ID.get(tid); const d = ATLAS_DEEP[tid] || {};
        if (t) enrollSRS("formula:" + tid, `${t.code} Formula · ${t.title}`, d.formulaCard || (t.quickRev || []).join(" · "), "atlas", { topicId: tid, tab: "tutor" });
      });
      saveState(); render();
    });
    const ewb = $("#enrollWeakBtn");
    if (ewb) ewb.addEventListener("click", () => {
      ATLAS_TOPICS.filter((t) => !(state.atlasMastered && state.atlasMastered[t.id])).slice(0, 5).forEach((t) => {
        const d = ATLAS_DEEP[t.id] || {};
        enrollSRS("topic:" + t.id, `${t.code} · ${t.title}`, d.formulaCard || (t.quickRev || []).join("\n"), "atlas", { topicId: t.id, tab: "tutor" });
      });
      saveState(); render();
    });
    const srb = $("#srsRevealBtn"); if (srb) srb.addEventListener("click", () => { srsShowAns = true; render(); });
    $$("[data-srsg]", root).forEach((b) => b.addEventListener("click", () => {
      const [key, q] = b.dataset.srsg.split("|");
      reviewSRS(key, Number(q)); render();
    }));
    const sjs = $("#srsJumpSrcBtn");
    if (sjs && dueCards[0]) sjs.addEventListener("click", () => navigate(dueCards[0].view || "atlas", dueCards[0].opts || {}));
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
        ${renderPlaylistDeck("GA")}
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
          <input type="search" class="input" id="gaPatSearchInp" placeholder="Search ${pats.length} patterns..." value="${escHtml(gaPatSearch)}" style="width:240px;" />
        </div>
        <div style="font-size:12.5px;color:var(--text-muted);margin-bottom:12px;">Showing <strong>${shownPats.length} / ${pats.length}</strong> recurring GATE GA patterns with variations, Tanglish hooks &amp; live visualizers (Pipes, Alligation, Boats, CI/SI, Cube Nets, Trains, Venn, Pie, Calendar!):</div>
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
    } else if (gaLabTab === "sims") {
      const gaSims = ((window.GATE_VISUALS || {}).catalog || []).filter((x) => x[1] === "GA");
      tabHtml = `
        <div style="font-size:13px;color:var(--text-muted);margin-bottom:12px;">Interact smoothly with all <strong>${gaSims.length} animated General Aptitude simulators</strong> — drag sliders continuously, click cube net faces, and hit Play!</div>
        <div class="viz-gallery-grid">
          ${gaSims.map(([kind, _sec, lbl, guide, topicId]) => `
            <div class="viz-gal-card ${lbl.includes("(NEW)") ? "is-new" : ""}">
              <div class="viz-gal-head">
                <h3>${escHtml(lbl.replace(" (NEW)", ""))}</h3>
                ${lbl.includes("(NEW)") ? `<span class="chip chip-secondary" style="font-size:10px;">NEW</span>` : `<span class="chip chip-primary chip-mono" style="font-size:10px;">GA SIM</span>`}
              </div>
              ${guide ? `<div class="viz-try-box"><strong>Try This:</strong> ${escHtml(guide)}</div>` : ""}
              <div id="gasim-${kind}"></div>
              ${SIM_EXAMPLES[kind] ? `<div class="sim-compare-grid"><div class="sim-cmp-box sim-cmp-std"><strong>Standard Example</strong>${escHtml(SIM_EXAMPLES[kind][0])}</div><div class="sim-cmp-box sim-cmp-twist"><strong>Twist / Trap Example</strong>${escHtml(SIM_EXAMPLES[kind][1])}</div></div>` : ""}
              ${topicId ? `<div class="viz-card-foot"><span style="font-size:11px;color:var(--text-faint);">Linked Atlas Topic</span><button class="btn btn-sm btn-ghost" data-gasimnote="${topicId}">Read Notes ↗</button></div>` : ""}
            </div>`).join("")}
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
                ${!att.correct ? renderErrorTagRow(q.id) : ""}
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
        <button class="atlas-tab ${gaLabTab === "sims" ? "active" : ""}" data-gltab="sims">4. Animated Visual Sims (${((window.GATE_VISUALS || {}).catalog || []).filter((x) => x[1] === "GA").length})</button>
      </div>
      ${tabHtml}
    `;

    // Mount inline visualizers for expanded GA pattern cards or Sims tab
    if (gaLabTab === "patterns" && window.GATE_VISUALS) {
      for (const p of pats) {
        if (gaOpenViz[p.id] && p.viz) {
          const el = $(`#gaviz-${p.id}`, root);
          if (el) window.GATE_VISUALS.mount(el, { kind: p.viz });
        }
      }
    }
    if (gaLabTab === "sims" && window.GATE_VISUALS) {
      const gaSims = (window.GATE_VISUALS.catalog || []).filter((x) => x[1] === "GA");
      for (const [kind] of gaSims) {
        const el = $(`#gasim-${kind}`, root);
        if (el) window.GATE_VISUALS.mount(el, { kind });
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
    } else if (gaLabTab === "sims") {
      $$("[data-gasimnote]", root).forEach((b) => b.addEventListener("click", () => navigate("atlas", { topicId: b.dataset.gasimnote, tab: "tutor" })));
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

  // Shared helper: Curated Best YouTube Playlists Deck (All 8 Sections!)
  function renderPlaylistDeck(code) {
    const info = PLAYLISTS[code];
    if (!info || !(info.playlists || []).length) return "";
    return `
      <section class="yt-deck">
        <div class="yt-deck-head">
          <h4><span class="yt-dot">▶</span> Best YouTube Playlists &amp; Visual Guides — ${escHtml(info.name)}</h4>
          <span class="chip chip-neutral chip-mono">${info.playlists.length} curated</span>
        </div>
        <p class="yt-tip">${escHtml(info.watchTip || "")}</p>
        <div class="yt-grid">
          ${info.playlists.map((pl) => `
            <a class="yt-card" href="${escHtml(pl.url)}" target="_blank" rel="noopener noreferrer">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
                <span class="yt-order-badge">${escHtml(pl.order)}</span>
                <span class="chip chip-neutral chip-mono" style="font-size:10px;">${escHtml(pl.hours)}</span>
              </div>
              <div class="yt-card-title">${escHtml(pl.title)} ↗</div>
              <div class="yt-card-meta">${escHtml(pl.by)}</div>
              <div class="yt-card-best">${escHtml(pl.bestFor)}</div>
            </a>
          `).join("")}
        </div>
      </section>
    `;
  }

  // ========================================================================
  // VIEW 1E (v7): INTERACTIVE MASTER FORMULA SHEET (KaTeX Tables + 103 Cards)
  // ========================================================================
  function renderFormulas(root) {
    const q = fsSearch.trim().toLowerCase();
    const sections = ATLAS_ORDER.filter((c) => fsCat === "ALL" || fsCat === c);
    const gaFsCats = GA_MASTER.formulaSheet || [];
    const stars = state.formulaStars || {};
    const starCnt = Object.values(stars).filter(Boolean).length;
    const catalog = (window.GATE_VISUALS && window.GATE_VISUALS.catalog) || [];
    const topicToViz = {};
    for (const row of catalog) { if (row[4] && !topicToViz[row[4]]) topicToViz[row[4]] = row[0]; }

    const blocksHtml = sections.map((code) => {
      const m = CODE_TO_META[code];
      const ft = FORMULA_TABLES[code];
      const tableHtml = (ft && !fsStarOnly) ? (() => {
        const rows = (ft.rows || []).filter((r) => !q || r.join(" ").toLowerCase().includes(q) || code.toLowerCase().includes(q));
        if (!rows.length) return "";
        return `
          <div class="fs-table-card">
            <h3><span>${escHtml(ft.title)}</span><span class="chip chip-primary chip-mono">${rows.length} rows</span></h3>
            <div class="table-wrap">
              <table class="data-table">
                <thead><tr>${ft.headers.map((h) => `<th>${escHtml(h)}</th>`).join("")}</tr></thead>
                <tbody>
                  ${rows.map((r) => `<tr>${r.map((cell, ci) => `<td>${ci === 0 ? `<strong>${renderInline(cell)}</strong>` : renderInline(cell)}</td>`).join("")}</tr>`).join("")}
                </tbody>
              </table>
            </div>
          </div>`;
      })() : "";

      const topics = (ATLAS_PARTS[code] || []).filter((t) => {
        const d = ATLAS_DEEP[t.id] || {};
        const v6 = ATLAS_V6[t.id] || {};
        if (fsStarOnly && !stars[t.id]) return false;
        if (!q) return true;
        return `${t.title} ${d.formulaCard || ""} ${v6.commonMistakeFix || ""} ${v6.analogy || ""} ${t.tagline}`.toLowerCase().includes(q);
      });
      if (!tableHtml && !topics.length) return "";

      const cardsHtml = topics.length ? `
        <div style="display:flex;justify-content:space-between;align-items:center;margin:8px 0 8px;">
          <h3 style="font-size:15.5px;">${code} · ${escHtml(m ? m.name : code)} — Topic Formula Cards (${topics.length})</h3>
          <button class="btn btn-sm btn-ghost" data-fsvizsec="${code}">Open ${code} Visual Labs →</button>
        </div>
        <div class="fs-topic-grid">
          ${topics.map((t) => {
            const d = ATLAS_DEEP[t.id] || {};
            const v6 = ATLAS_V6[t.id] || {};
            const rawF = d.formulaCard || t.tagline || "";
            const parts = rawF.split(/\s*\|\s*/).filter(Boolean);
            const isStar = !!stars[t.id];
            const vizKind = (t.visual && t.visual.kind) || topicToViz[t.id] || "";
            return `
              <div class="fs-card-v7 ${isStar ? "starred" : ""}">
                <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px;">
                  <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap;">
                    <span class="chip chip-primary chip-mono" style="font-size:10px;">${code}</span>
                    <strong style="font-size:13.6px;line-height:1.25;">${escHtml(t.title)}</strong>
                  </div>
                  <button class="fs-star-btn ${isStar ? "active" : ""}" data-fsstar="${t.id}" title="Star for exam-eve revision">${isStar ? "★" : "☆"}</button>
                </div>
                <div class="fs-pill-wrap">
                  ${parts.map((pt) => `<span class="fs-formula-chip">${escHtml(pt)}</span>`).join("")}
                </div>
                ${fsShowTraps && v6.commonMistakeFix ? `<div class="fs-mini-trap"><strong>Trap Fix:</strong> ${renderInline(v6.commonMistakeFix)}</div>` : ""}
                ${fsShowAnalogy && v6.analogy ? `<div class="fs-mini-analogy"><strong>Picture it:</strong> ${renderInline(v6.analogy)}</div>` : ""}
                <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:auto;padding-top:4px;">
                  <button class="btn btn-sm" data-fscopy="${t.id}">${fsCopiedId === t.id ? "Copied ✓" : "Copy"}</button>
                  ${vizKind ? `<button class="btn btn-sm btn-secondary" data-fsviz="${vizKind}">Launch Sim</button>` : ""}
                  <button class="btn btn-sm btn-ghost" data-fsopen="${t.id}">Open Notes ↗</button>
                </div>
              </div>`;
          }).join("")}
        </div>` : "";
      return tableHtml + cardsHtml;
    }).join("");

    const showGaExtras = !fsStarOnly && (fsCat === "ALL" || fsCat === "GA");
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
          <h1>Master Formula Sheet (v7 — KaTeX Tables + 103 Cards + ${gaFsCats.length} GA Packs)</h1>
          <div class="page-sub">Printable exam-eve desk reference with KaTeX comparison tables, split formula chips, exam traps, copy buttons, star filters &amp; instant sim launchers</div>
        </div>
        <button class="btn btn-sm btn-primary" id="printMasterFsBtn">Print / Save PDF</button>
      </div>
      <div class="fs-toolbar">
        <input type="search" class="input" id="fsSearchInp" placeholder="Search formulas, distributions, B+, SVM..." value="${escHtml(fsSearch)}" style="flex:1;min-width:210px;" />
        <label class="btn btn-sm" style="cursor:pointer;"><input type="checkbox" id="fsTrapChk" ${fsShowTraps ? "checked" : ""} style="accent-color:var(--secondary);" /><span>Traps</span></label>
        <label class="btn btn-sm" style="cursor:pointer;"><input type="checkbox" id="fsAnChk" ${fsShowAnalogy ? "checked" : ""} style="accent-color:var(--primary);" /><span>Analogies</span></label>
        <label class="btn btn-sm ${fsStarOnly ? "active-toggle" : ""}" style="cursor:pointer;"><input type="checkbox" id="fsStarChk" ${fsStarOnly ? "checked" : ""} style="accent-color:#D97706;" /><span>★ Starred (${starCnt})</span></label>
      </div>
      <div class="cat-pills">
        ${["ALL", ...ATLAS_ORDER].map((c) => `<button class="cat-pill ${fsCat === c ? "active" : ""}" data-fscat="${c}">${c}</button>`).join("")}
      </div>
      ${blocksHtml || `<div class="card empty-state"><h3>No matching formulas found</h3><p style="margin-top:6px;">Clear your search or turn off the Starred-only filter.</p></div>`}
      ${gaTablesHtml ? `<h3 style="font-size:16.5px;margin:12px 0 10px;">General Aptitude Complete Formula Packs (${gaFsCats.length})</h3><div class="formula-sheet-grid">${gaTablesHtml}</div>` : ""}
    `;

    $$("[data-fscat]", root).forEach((b) => b.addEventListener("click", () => { fsCat = b.dataset.fscat; render(); }));
    $("#printMasterFsBtn").addEventListener("click", () => window.print());
    $("#fsTrapChk").addEventListener("change", (e) => { fsShowTraps = e.target.checked; render(); });
    $("#fsAnChk").addEventListener("change", (e) => { fsShowAnalogy = e.target.checked; render(); });
    $("#fsStarChk").addEventListener("change", (e) => { fsStarOnly = e.target.checked; render(); });
    $("#fsSearchInp").addEventListener("input", (e) => {
      fsSearch = e.target.value; const pos = e.target.selectionStart; render();
      const inp = $("#fsSearchInp"); if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
    });
    $$("[data-fsopen]", root).forEach((b) => b.addEventListener("click", () => navigate("atlas", { topicId: b.dataset.fsopen, tab: "tutor" })));
    $$("[data-fsviz]", root).forEach((b) => b.addEventListener("click", () => {
      vizCat = "ALL"; vizSearch = ""; vizOpenMap[b.dataset.fsviz] = true; navigate("visual_lab");
    }));
    $$("[data-fsvizsec]", root).forEach((b) => b.addEventListener("click", () => {
      vizCat = b.dataset.fsvizsec; vizSearch = ""; navigate("visual_lab");
    }));
    $$("[data-fsstar]", root).forEach((b) => b.addEventListener("click", () => {
      const id = b.dataset.fsstar;
      if (!state.formulaStars) state.formulaStars = {};
      state.formulaStars[id] = !state.formulaStars[id];
      saveState(); render();
    }));
    $$("[data-fscopy]", root).forEach((b) => b.addEventListener("click", () => {
      const id = b.dataset.fscopy;
      const t = ATLAS_BY_ID.get(id);
      const d = ATLAS_DEEP[id] || {};
      const txt = `${t ? t.title : id}: ${d.formulaCard || (t ? t.tagline : "")}`;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(txt).catch(() => {});
      }
      fsCopiedId = id; render();
      setTimeout(() => { if (fsCopiedId === id) { fsCopiedId = ""; if (currentView === "formulas") render(); } }, 1400);
    }));
  }

  // ========================================================================
  // VIEW 1F (v6): OFFICIAL 2024–2026 PYQ HARDNESS REPORT & COMPARISON
  // ========================================================================
  function renderPyqReport(root) {
    const years = PYQ_REPORT.years || [];
    const matrix = PYQ_REPORT.subjectMatrix || [];
    const cross = PYQ_REPORT.crossDisciplinarySummary || [];
    const comp = PYQ_REPORT.comparisonMatrix || [];
    const meta = PYQ_REPORT.meta || {};

    const groupedBarsSvg = () => {
      const coreRows = matrix.filter((r) => r.code !== "GA");
      const maxM = 24;
      const bw = 16, gap = 3, groupW = bw * 3 + gap * 2 + 24;
      const W = 56 + coreRows.length * groupW;
      const H = 205;
      const baseY = 165, chartH = 128;
      const yOf = (v) => baseY - (v / maxM) * chartH;
      const grid = [0, 5, 10, 15, 20].map((v) =>
        `<line x1="42" y1="${yOf(v)}" x2="${W-16}" y2="${yOf(v)}" stroke="var(--border-subtle)" stroke-dasharray="${v ? "3,3" : ""}"/>
         <text x="36" y="${yOf(v)+4}" text-anchor="end" font-size="10" fill="var(--text-faint)">${v}M</text>`
      ).join("");
      const bars = coreRows.map((r, i) => {
        const x0 = 56 + i * groupW;
        const cols = [["y24", "var(--primary)", r.y24], ["y25", "var(--warning)", r.y25], ["y26", "var(--secondary)", r.y26]];
        return cols.map(([, col, val], j) => {
          const x = x0 + j * (bw + gap);
          const bh = Math.max(2, (val / maxM) * chartH);
          return `<rect class="svg-bar-anim" style="animation-delay:${(i*45+j*25)}ms" x="${x}" y="${baseY - bh}" width="${bw}" height="${bh}" rx="3" fill="${col}"/>
                  <text x="${x + bw/2}" y="${baseY - bh - 4}" text-anchor="middle" font-size="9" font-weight="700" fill="var(--text-muted)">${val}</text>`;
        }).join("") + `<text x="${x0 + (bw*3+gap*2)/2}" y="${baseY + 18}" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">${r.code}</text>`;
      }).join("");
      return `<svg viewBox="0 0 ${W} ${H}" style="width:100%;max-width:780px;height:auto;display:block;margin:0 auto;" role="img" aria-label="2024 to 2026 marks comparison bar chart">${grid}${bars}</svg>
        <div class="pyq-legend" style="justify-content:center;">
          <span><i class="pyq-swatch" style="background:var(--primary);"></i>2024 IISc (Moderate)</span>
          <span><i class="pyq-swatch" style="background:var(--warning);"></i>2025 IITR (MSQ-Heavy)</span>
          <span><i class="pyq-swatch" style="background:var(--secondary);"></i>2026 IITG (Hard / NAT-Heavy)</span>
        </div>`;
    };

    const cutoffSvg = () => {
      const W = 540, H = 178, baseY = 142, chartH = 105;
      const xPts = [110, 270, 430];
      const yCut = (v) => baseY - (v / 100) * chartH;
      const linePath = (arr) => arr.map((v, i) => `${i ? "L" : "M"}${xPts[i]},${yCut(v).toFixed(1)}`).join(" ");
      const airPts = years.map((y) => y.air1);
      const urPts = years.map((y) => y.urCutoff);
      return `<svg viewBox="0 0 ${W} ${H}" style="width:100%;max-width:560px;height:auto;display:block;margin:0 auto;" role="img" aria-label="AIR-1 score vs UR qualifying cutoff 2024 to 2026">
        ${[0,25,50,75,100].map((v) => `<line x1="56" y1="${yCut(v)}" x2="490" y2="${yCut(v)}" stroke="var(--border-subtle)" stroke-dasharray="${v ? "3,3" : ""}"/><text x="48" y="${yCut(v)+4}" text-anchor="end" font-size="10" fill="var(--text-faint)">${v}</text>`).join("")}
        <path d="${linePath(airPts)}" fill="none" stroke="var(--success)" stroke-width="2.6"/>
        <path d="${linePath(urPts)}" fill="none" stroke="var(--error)" stroke-width="2.6"/>
        ${years.map((y, i) => `
          <circle cx="${xPts[i]}" cy="${yCut(y.air1)}" r="5" fill="var(--success)"/>
          <text x="${xPts[i]}" y="${yCut(y.air1)-9}" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--success)">AIR-1: ${y.air1}</text>
          <circle cx="${xPts[i]}" cy="${yCut(y.urCutoff)}" r="5" fill="var(--error)"/>
          <text x="${xPts[i]}" y="${yCut(y.urCutoff)+16}" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--error)">UR: ${y.urCutoff}</text>
          <text x="${xPts[i]}" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="var(--text)">${y.year} (${(y.appeared/1000).toFixed(1)}k)</text>
        `).join("")}
      </svg>`;
    };

    const typeStackSvg = () => {
      const rows = [
        ...years.map((y) => ({ lbl: `${y.year} Official (85M)`, mcq: y.coreTypes.MCQ[1], msq: y.coreTypes.MSQ[1], nat: y.coreTypes.NAT[1] })),
        { lbl: "2027 Flagship (85M)", mcq: 34, msq: 22, nat: 29 }
      ];
      const W = 540, rowH = 34, startX = 152, barW = 340;
      const svgRows = rows.map((r, i) => {
        const y = 18 + i * rowH;
        const tot = r.mcq + r.msq + r.nat;
        const w1 = (r.mcq / tot) * barW, w2 = (r.msq / tot) * barW, w3 = (r.nat / tot) * barW;
        return `<text x="142" y="${y + 15}" text-anchor="end" font-size="11" font-weight="600" fill="var(--text)">${r.lbl}</text>
          <rect x="${startX}" y="${y}" width="${w1.toFixed(1)}" height="21" rx="3" fill="var(--primary)"/>
          <rect x="${(startX+w1).toFixed(1)}" y="${y}" width="${w2.toFixed(1)}" height="21" fill="var(--warning)"/>
          <rect x="${(startX+w1+w2).toFixed(1)}" y="${y}" width="${w3.toFixed(1)}" height="21" rx="3" fill="var(--success)"/>
          <text x="${startX+w1/2}" y="${y+14}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">${r.mcq}M</text>
          <text x="${startX+w1+w2/2}" y="${y+14}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">${r.msq}M</text>
          <text x="${startX+w1+w2+w3/2}" y="${y+14}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fff">${r.nat}M</text>`;
      }).join("");
      return `<svg viewBox="0 0 ${W} ${26 + rows.length * rowH}" style="width:100%;max-width:560px;height:auto;display:block;margin:0 auto;" role="img" aria-label="Core MCQ MSQ NAT mark share stacked bars">${svgRows}</svg>
        <div class="pyq-legend" style="justify-content:center;">
          <span><i class="pyq-swatch" style="background:var(--primary);"></i>MCQ (negative marking)</span>
          <span><i class="pyq-swatch" style="background:var(--warning);"></i>MSQ (0 neg)</span>
          <span><i class="pyq-swatch" style="background:var(--success);"></i>NAT (0 neg)</span>
        </div>`;
    };

    const renderYearDetail = (y) => {
      const hCls = y.hardnessScore < 7.2 ? "h-mod" : y.hardnessScore < 8.5 ? "h-mid" : "h-hard";
      const hCol = y.hardnessScore < 7.2 ? "var(--success)" : y.hardnessScore < 8.5 ? "var(--warning)" : "var(--error)";
      return `
        <div class="card" style="margin-bottom:16px;">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap;margin-bottom:12px;">
            <div>
              <h2 style="font-size:22px;">GATE DA ${y.year} — ${escHtml(y.institute)}</h2>
              <div class="page-sub">Topper: <strong>${escHtml(y.topper)}</strong> (${y.air1.toFixed(2)}/100) · Appeared: <strong>${y.appeared.toLocaleString()}</strong></div>
            </div>
            <span class="hardness-badge ${hCls}">${escHtml(y.hardnessLabel)} · ${y.hardnessScore}/10</span>
          </div>
          <div class="hardness-meter"><div class="hardness-meter-fill" style="width:${y.hardnessScore * 10}%;background:${hCol};"></div></div>
          <div class="kpi-grid" style="margin-top:14px;">
            <div class="kpi-card"><div class="kpi-label">UR Cutoff</div><div class="kpi-val">${y.urCutoff}</div><div class="kpi-note">OBC ${y.obcCutoff} · SC/ST ${y.scCutoff}</div></div>
            <div class="kpi-card"><div class="kpi-label">Big-4 Share</div><div class="kpi-val">${y.big4Pct}%</div><div class="kpi-note">${y.big4Marks} / 85M core</div></div>
            <div class="kpi-card"><div class="kpi-label">Zero-Penalty</div><div class="kpi-val">${y.zeroPenaltyPct}%</div><div class="kpi-note">MSQ + NAT core marks</div></div>
            <div class="kpi-card"><div class="kpi-label">Core Mix</div><div class="kpi-val" style="font-size:15px;">${y.coreTypes.MCQ[0]}/${y.coreTypes.MSQ[0]}/${y.coreTypes.NAT[0]}</div><div class="kpi-note">MCQ / MSQ / NAT Qs</div></div>
            <div class="kpi-card"><div class="kpi-label">Cross-Topic</div><div class="kpi-val">${y.crossDiscMarks}M</div><div class="kpi-note">multi-subject links</div></div>
          </div>
          <div class="table-wrap" style="margin-bottom:14px;"><table class="data-table">
            <thead><tr><th>Section</th><th>Marks</th><th>Questions</th><th>% of Paper</th></tr></thead>
            <tbody>${["PS","PDSA","ML","DBMS","LA","AI","CO","GA"].map((c) => `<tr><td><strong>${c}</strong></td><td class="tabular">${y.secMarks[c]}M</td><td class="tabular">${y.secQs[c]} Qs</td><td class="tabular">${y.secMarks[c]}%</td></tr>`).join("")}</tbody>
          </table></div>
          <ul style="font-size:13.5px;line-height:1.62;margin:0 0 10px;padding-left:20px;">${y.highlights.map((h) => `<li>${escHtml(h)}</li>`).join("")}</ul>
          <div class="career-box" style="margin-bottom:0;"><h4>AIR-1 Takeaway from ${y.year}</h4><p>${escHtml(y.takeaway)}</p></div>
        </div>`;
    };

    let tabBody = "";
    if (pyqTab === "overview") {
      tabBody = `
        <div class="pyq-year-grid">
          ${years.map((y) => {
            const hCls = y.hardnessScore < 7.2 ? "h-mod" : y.hardnessScore < 8.5 ? "h-mid" : "h-hard";
            const hCol = y.hardnessScore < 7.2 ? "var(--success)" : y.hardnessScore < 8.5 ? "var(--warning)" : "var(--error)";
            return `<div class="bench-card" style="border-top:3px solid ${hCol};cursor:pointer;" data-pyqjump="y${y.year}">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
                <strong style="font-family:var(--font-display);font-size:16.5px;">${y.year} · ${escHtml(y.institute)}</strong>
                <span class="hardness-badge ${hCls}">${y.hardnessScore}/10</span>
              </div>
              <div style="font-size:12px;font-weight:700;color:${hCol};margin-top:4px;">${escHtml(y.hardnessLabel)}</div>
              <div class="hardness-meter"><div class="hardness-meter-fill" style="width:${y.hardnessScore * 10}%;background:${hCol};"></div></div>
              <div style="font-size:12.4px;color:var(--text-muted);margin-top:6px;">
                UR Cutoff: <strong>${y.urCutoff}</strong> · AIR-1: <strong>${y.air1}</strong> · Big-4: <strong>${y.big4Pct}%</strong><br/>
                Appeared: <strong>${y.appeared.toLocaleString()}</strong> · Zero-Penalty: <strong>${y.zeroPenaltyPct}%</strong>
              </div>
            </div>`;
          }).join("")}
        </div>
        <div class="pyq-chart-card">
          <h3 style="font-size:16.5px;margin-bottom:10px;">3-Year Core Subject Marks Shift (2024 → 2025 → 2026)</h3>
          ${groupedBarsSvg()}
        </div>
        <div class="mock-grid">
          <div class="pyq-chart-card" style="margin-bottom:0;">
            <h3 style="font-size:16px;margin-bottom:10px;">AIR-1 Score vs UR Qualifying Cutoff</h3>
            ${cutoffSvg()}
            <div style="font-size:12px;color:var(--text-muted);margin-top:8px;">UR cutoff fell <strong>−10.7 marks</strong> (37.1 → 26.4) while candidates rose <strong>+76.6%</strong> (39.2k → 69.2k).</div>
          </div>
          <div class="pyq-chart-card" style="margin-bottom:0;">
            <h3 style="font-size:16px;margin-bottom:10px;">Core Question-Type Share (85M)</h3>
            ${typeStackSvg()}
            <div style="font-size:12px;color:var(--text-muted);margin-top:8px;">Zero-penalty MSQ+NAT reached <strong>60.0% (51/85M)</strong> in 2026 — skipping NATs destroys rank!</div>
          </div>
        </div>
        <div class="card" style="margin-top:16px;">
          <h3 style="font-size:17px;margin-bottom:10px;">Complete 3-Year Official Weightage &amp; Type Matrix (195 Official Qs)</h3>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th>Sec</th><th>2024</th><th>2025</th><th>2026</th><th>3-Yr Total</th><th>Avg / Yr</th><th>Core %</th><th>MCQ (Q/M)</th><th>MSQ (Q/M)</th><th>NAT (Q/M)</th><th>Trend</th></tr></thead>
            <tbody>${matrix.map((r) => `<tr>
              <td><strong>${r.code}</strong></td>
              <td class="tabular">${r.y24}M (${r.q24}Q)</td>
              <td class="tabular">${r.y25}M (${r.q25}Q)</td>
              <td class="tabular">${r.y26}M (${r.q26}Q)</td>
              <td class="tabular"><strong>${r.totalM}M</strong></td>
              <td class="tabular">${r.avgM.toFixed(1)}M</td>
              <td class="tabular">${r.corePct ? r.corePct.toFixed(1) + "%" : "Fixed"}</td>
              <td class="tabular">${r.mcq[0]}Q/${r.mcq[1]}M</td>
              <td class="tabular">${r.msq[0]}Q/${r.msq[1]}M</td>
              <td class="tabular">${r.nat[0]}Q/${r.nat[1]}M</td>
              <td style="font-size:12px;">${escHtml(r.trend)}</td>
            </tr>`).join("")}</tbody>
          </table></div>
        </div>
        <div class="card" style="margin-top:16px;">
          <h3 style="font-size:16.5px;margin-bottom:8px;">Cross-Disciplinary Questions Trend (16 Qs / 24 Marks Total)</h3>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th>Year</th><th>Count</th><th>Marks</th><th>Representative Combinations</th></tr></thead>
            <tbody>${cross.map((c) => `<tr><td class="tabular"><strong>${c.year}</strong></td><td class="tabular">${c.qs} Qs</td><td class="tabular">${c.marks}M</td><td>${escHtml(c.examples)}</td></tr>`).join("")}</tbody>
          </table></div>
        </div>`;
    } else if (pyqTab === "y2024" || pyqTab === "y2025" || pyqTab === "y2026") {
      const yObj = years.find((y) => `y${y.year}` === pyqTab) || years[0];
      tabBody = renderYearDetail(yObj);
    } else {
      tabBody = `
        <div class="card" style="margin-bottom:16px;">
          <h2 style="font-size:20px;margin-bottom:6px;">Honest Comparison: Official PYQs vs GATE DA 2027 Studio Questions</h2>
          <div class="page-sub" style="margin-bottom:12px;">Use each bank for what it actually excels at — never mistake speed drills for full multi-concept IIT novel wording!</div>
          <div class="table-wrap"><table class="data-table">
            <thead><tr><th>Question Source</th><th>Volume</th><th>Question Style</th><th>Type Mix</th><th>Difficulty</th><th>Best Use</th><th>Honest Gap</th></tr></thead>
            <tbody>${comp.map((c) => `<tr>
              <td><strong>${escHtml(c.bank)}</strong></td>
              <td class="chip-mono">${escHtml(c.count)}</td>
              <td style="font-size:12.4px;">${escHtml(c.style)}</td>
              <td style="font-size:12px;">${escHtml(c.typeMix)}</td>
              <td class="chip-mono" style="font-size:11.5px;">${escHtml(c.difficulty)}</td>
              <td style="font-size:12.4px;">${escHtml(c.bestUse)}</td>
              <td style="font-size:12.2px;color:var(--secondary);">${escHtml(c.honestGap)}</td>
            </tr>`).join("")}</tbody>
          </table></div>
          <div class="career-box" style="margin-top:14px;margin-bottom:0;">
            <h4>Recommended AIR-1 Hybrid Workflow</h4>
            <p>1. Learn intuition in <strong>Visual Atlas (103 topics)</strong> + <strong>Visual Lab (70 sims)</strong> → 2. Build muscle memory in <strong>10K + 10.3K Drills &amp; GA 550 Qs</strong> → 3. Sharpen trap radar on <strong>800 Editorial Qs + Official 2024–2026 PDFs</strong> → 4. Test real stamina across <strong>Flagship + Sets A–E</strong> in the Live Exam Center!</p>
          </div>
        </div>`;
    }

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>2024–2026 Official PYQ Hardness Report</h1>
          <div class="page-sub">Data from 195 official questions (IISc 2024 · IITR 2025 · IITG 2026) · Transparent Difficulty Ratings · Our Qs vs PYQs</div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button class="btn btn-sm btn-primary" id="pyqGoLiveBtn">Attempt Live Exam Center →</button>
          <button class="btn btn-sm" id="pyqPrintBtn">Print Report</button>
        </div>
      </div>
      <div class="atlas-tabs">
        ${[
          ["overview", "Overview & Charts"],
          ["y2024", "2024 IISc (6.8/10)"],
          ["y2025", "2025 IITR (8.1/10)"],
          ["y2026", "2026 IITG (8.9/10)"],
          ["compare", "Our Qs vs PYQs"]
        ].map(([k, lbl]) => `<button class="atlas-tab ${pyqTab === k ? "active" : ""}" data-pyqtab="${k}">${lbl}</button>`).join("")}
      </div>
      ${tabBody}
      <div class="disclaimer-note">${escHtml(meta.caveat || "")}</div>
    `;

    $("#pyqGoLiveBtn").addEventListener("click", () => navigate("predicted"));
    $("#pyqPrintBtn").addEventListener("click", () => window.print());
    $$("[data-pyqtab]", root).forEach((b) => b.addEventListener("click", () => { pyqTab = b.dataset.pyqtab; render(); }));
    $$("[data-pyqjump]", root).forEach((el) => el.addEventListener("click", () => { pyqTab = el.dataset.pyqjump; render(); window.scrollTo(0, 0); }));
  }

  // ========================================================================
  // VIEW 1G (v8): PRO ANIMATED VISUAL LAB (54 SIMULATORS + SIDE-BY-SIDE COMPARE!)
  // ========================================================================
  function renderVisualLab(root) {
    const catalog = (window.GATE_VISUALS && window.GATE_VISUALS.catalog) || [];
    const sq = vizSearch.trim().toLowerCase();
    const shown = catalog.filter(([kind, sec, lbl, guide]) => {
      if (vizCat === "PRO" && !lbl.includes("(PRO)")) return false;
      else if (vizCat !== "ALL" && vizCat !== "PRO" && sec !== vizCat) return false;
      if (sq && !`${kind} ${sec} ${lbl} ${guide || ""}`.toLowerCase().includes(sq)) return false;
      return true;
    });
    const proCnt = catalog.filter((x) => x[2].includes("(PRO)")).length;
    const featured = [
      ["sim_bayes_crowd", "Bayes Clinic"],
      ["sim_gd_race", "GD Marble Race"],
      ["sim_eigen_warp", "Eigen Morph"],
      ["sim_pipe_realism", "Glass Tank"],
      ["sim_astar_maze", "A* Maze Race"],
      ["sim_dijk_neg", "Dijkstra Fail"],
      ["sim_svm_kernel", "SVM 3D Lift"],
      ["sim_btree_search", "B+ Disk Race"],
      ["sim_sql_null", "SQL NULL Trap"],
      ["sim_pca_shadow", "PCA Lamp"],
    ];

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>Interactive Visual Lab (${catalog.length} Simulators · ${proCnt} PRO Animated)</h1>
          <div class="page-sub">Realistic gradients, motion physics, live races &amp; <strong>Standard vs Twist</strong> worked example comparisons right under the visual!</div>
        </div>
        <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
          <input type="search" class="input" id="vizSearchInp" placeholder="Search 54 labs (e.g., race, maze, lift, tank)..." value="${escHtml(vizSearch)}" style="width:240px;" />
          <button class="btn btn-sm" id="vizExpandAllBtn">Expand Shown</button>
          <button class="btn btn-sm" id="vizCollapseAllBtn">Collapse All</button>
        </div>
      </div>
      <div class="viz-featured-strip">
        <strong style="font-size:12px;color:var(--on-primary-tint);">Launch PRO Animated Labs:</strong>
        ${featured.map(([k, lbl]) => `<button class="btn btn-sm btn-primary" data-vizfeat="${k}">${lbl}</button>`).join("")}
      </div>
      <div class="cat-pills">
        ${["ALL", "PRO", ...ATLAS_ORDER].map((c) => {
          const cnt = c === "ALL" ? catalog.length : c === "PRO" ? proCnt : catalog.filter((x) => x[1] === c).length;
          return `<button class="cat-pill ${vizCat === c ? "active" : ""}" data-vizcat="${c}">${c} (${cnt})</button>`;
        }).join("")}
      </div>
      ${shown.length ? `
        <div class="viz-gallery-grid">
          ${shown.map(([kind, sec, lbl, guide, topicId]) => {
            const isOpen = !!vizOpenMap[kind];
            const isPro = lbl.includes("(PRO)");
            const isNew = lbl.includes("(NEW)");
            const cleanLbl = lbl.replace(" (PRO)", "").replace(" (NEW)", "");
            const cmp = SIM_EXAMPLES[kind];
            return `
              <div class="viz-gal-card ${isPro ? "is-pro" : (isNew ? "is-new" : "")}">
                <div class="viz-gal-head">
                  <div style="display:flex;gap:6px;align-items:center;flex-wrap:wrap;">
                    <span class="chip chip-primary chip-mono" style="font-size:10px;">${sec}</span>
                    ${isPro ? `<span class="sim-pro-badge">★ PRO v8</span>` : (isNew ? `<span class="chip chip-secondary" style="font-size:10px;">NEW</span>` : "")}
                  </div>
                  <button class="btn btn-sm ${isOpen ? "btn-primary" : ""}" data-viztog="${kind}">${isOpen ? "Hide Sim" : "Launch Sim"}</button>
                </div>
                <h3>${escHtml(cleanLbl)}</h3>
                ${guide ? `<div class="viz-try-box"><strong>Try This:</strong> ${escHtml(guide)}</div>` : ""}
                ${isOpen ? `<div id="vlab-${kind}"></div>` : `<div style="font-size:12px;color:var(--text-faint);">Click <strong>Launch Sim</strong> to mount interactive SVG live inline.</div>`}
                ${cmp ? `<div class="sim-compare-grid">
                  <div class="sim-cmp-box sim-cmp-std"><strong>Standard Example</strong>${escHtml(cmp[0])}</div>
                  <div class="sim-cmp-box sim-cmp-twist"><strong>Twist / Trap Example</strong>${escHtml(cmp[1])}</div>
                </div>` : ""}
                <div class="viz-card-foot">
                  <span style="font-size:11px;color:var(--text-faint);font-family:var(--font-mono);">${kind}</span>
                  ${topicId ? `<button class="btn btn-sm btn-ghost" data-viznote="${topicId}">Read Notes &amp; Playlists ↗</button>` : ""}
                </div>
              </div>`;
          }).join("")}
        </div>` : `<div class="card empty-state"><h3>No matching simulators</h3><button class="btn btn-sm btn-primary" id="vizResetBtn" style="margin-top:8px;">Reset Filters</button></div>`}
    `;

    if (window.GATE_VISUALS) {
      for (const [kind] of shown) {
        if (vizOpenMap[kind]) {
          const el = $(`#vlab-${kind}`, root);
          if (el) window.GATE_VISUALS.mount(el, { kind });
        }
      }
    }

    $$("[data-vizcat]", root).forEach((b) => b.addEventListener("click", () => { if (window.GATE_VISUALS.destroyAll) window.GATE_VISUALS.destroyAll(); vizCat = b.dataset.vizcat; render(); }));
    $$("[data-vizfeat]", root).forEach((b) => b.addEventListener("click", () => {
      if (window.GATE_VISUALS.destroyAll) window.GATE_VISUALS.destroyAll();
      vizCat = "ALL"; vizSearch = ""; vizOpenMap = { [b.dataset.vizfeat]: true }; render();
    }));
    $$("[data-viznote]", root).forEach((b) => b.addEventListener("click", () => navigate("atlas", { topicId: b.dataset.viznote, tab: "tutor" })));
    const rb = $("#vizResetBtn"); if (rb) rb.addEventListener("click", () => { vizCat = "ALL"; vizSearch = ""; render(); });
    $("#vizSearchInp").addEventListener("input", (e) => {
      vizSearch = e.target.value; const pos = e.target.selectionStart; render();
      const inp = $("#vizSearchInp"); if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
    });
    $$("[data-viztog]", root).forEach((b) => b.addEventListener("click", () => {
      if (window.GATE_VISUALS.destroyAll) window.GATE_VISUALS.destroyAll();
      const k = b.dataset.viztog; vizOpenMap[k] = !vizOpenMap[k]; render();
    }));
    $("#vizExpandAllBtn").addEventListener("click", () => {
      shown.forEach(([k]) => { vizOpenMap[k] = true; });
      render();
    });
    $("#vizCollapseAllBtn").addEventListener("click", () => { if (window.GATE_VISUALS.destroyAll) window.GATE_VISUALS.destroyAll(); vizOpenMap = {}; render(); });
  }

  // ========================================================================
  // v6: CTRL+K COMMAND PALETTE, SCROLL PROGRESS & BACK-TO-TOP
  // ========================================================================
  function updateReadProgress() {
    const bar = $("#readProgress");
    const topBtn = $("#backToTop");
    const y = Number(window.scrollY || 0);
    if (topBtn) topBtn.hidden = y < 420;
    if (!bar) return;
    const h = (document.documentElement.scrollHeight || 1) - (window.innerHeight || 0);
    const pct = h > 20 ? Math.min(100, Math.max(0, (y / h) * 100)) : 0;
    bar.style.width = `${pct.toFixed(1)}%`;
  }

  function buildCmdIndex(query) {
    const q = (query || "").trim().toLowerCase();
    const views = [
      ["dashboard", "Study Dashboard", "View · KPIs & mastery overview"],
      ["pyq_report", "PYQ Hardness Report (2024–2026)", "View · Charts, cutoffs & PYQ comparison"],
      ["visual_lab", "Interactive Visual Lab (70 Sims)", "View · 26 PRO realistic animated labs"],
      ["solvers", "GATE Mini-Solvers, Showdowns & Flowcharts", "View · FD/BCNF, B+ Tree, Matrix, Bayes + 10 Pairs"],
      ["atlas", "Visual Concept Atlas (103 Topics)", "View · Analogies, Tanglish & concept graph"],
      ["revision", "1-Minute Revision Cards", "View · Printable formula grid"],
      ["ga_lab", "GA Master Lab (18 FS · 52P · 550Q)", "View · General Aptitude hub"],
      ["formulas", "Master Formula Sheet", "View · Printable desk reference"],
      ["notes", "Notes & Playbook (22)", "View · 5-block theory reader"],
      ["practice", "Practice Arena (10,000 Qs)", "View · Filtered MCQ/MSQ/NAT bank"],
      ["predicted", "Live Exam Center (6 Sets + 1K)", "View · TCS-iON real exam simulator"],
      ["mock", "Custom Mock & Analytics", "View · Subtopic heatmap & mistakes"],
      ["roadmap", "AIR-1 Roadmap & Resources", "View · 51-day sprint, NCERT, 48 links"],
    ].map(([id, title, sub]) => ({ kind: "view", id, title, sub }));
    const topics = ATLAS_TOPICS.map((t) => ({ kind: "topic", id: t.id, title: `${t.code} · ${t.title}`, sub: `Atlas Topic · ${t.tagline}` }));
    const pats = (GA_MASTER.patterns || []).map((p) => ({ kind: "ga", id: p.id, title: `GA · ${p.title}`, sub: `Pattern · ${p.formula}` }));
    const vizs = ((window.GATE_VISUALS || {}).catalog || []).map(([k, s, l]) => ({ kind: "viz", id: k, sec: s, title: `Sim · ${l.replace(" (NEW)", "")}`, sub: `Visualizer (${s})` }));
    const svs = [["fd","FD / BCNF Checker"],["bplus","B+ Tree & Disk Block"],["matrix","2×2 / 3×3 Matrix Inspector"],["bayes","Bayes Confusion Tree"],["ml","ML Confusion & Ridge/Lasso"],["stats","Normal / CI / Poisson"]].map(([id, lb]) => ({ kind: "solver", id, title: `Solver · ${lb}`, sub: "Mini-Solver (plug your own numbers)" }));
    const cmps = (V11.comparators || []).map((c) => ({ kind: "cmp", id: c.id, sec: c.sec, title: `Compare · ${c.title}`, sub: `Concept Showdown (${c.sec})` }));
    const fcs = ((FLOWCHARTS && FLOWCHARTS.list) || []).map((fc) => ({ kind: "fc", id: fc.id, title: `Flowchart · ${fc.title}`, sub: `Decision Tree (${fc.sec})` }));
    const all = [...views, ...svs, ...cmps, ...fcs, ...topics, ...pats, ...vizs];
    const hits = !q ? [...views, ...vizs.slice(0, 8), ...topics.slice(0, 8)] : all.filter((it) => `${it.title} ${it.sub} ${it.id}`.toLowerCase().includes(q));
    return hits.slice(0, 28);
  }

  function renderCmdResults() {
    const resEl = $("#cmdResults");
    if (!resEl) return;
    if (!cmdItems.length) {
      resEl.innerHTML = `<div class="empty-state" style="padding:20px;font-size:12.5px;">No matching views, topics, GA patterns, or simulators.</div>`;
      return;
    }
    resEl.innerHTML = cmdItems.map((it, idx) => `
      <button class="cmd-item ${idx === cmdActiveIdx ? "active" : ""}" type="button" data-cidx="${idx}">
        <div style="min-width:0;">
          <strong>${escHtml(it.title)}</strong>
          <span class="cmd-item-sub">${escHtml(it.sub)}</span>
        </div>
        <span class="chip chip-neutral" style="font-size:10px;">${it.kind.toUpperCase()}</span>
      </button>`).join("");
    $$("[data-cidx]", resEl).forEach((b) => b.addEventListener("click", () => runCmdItem(cmdItems[Number(b.dataset.cidx)])));
  }

  function runCmdItem(it) {
    if (!it) return;
    closeCmdPalette();
    if (it.kind === "view") navigate(it.id);
    else if (it.kind === "topic") navigate("atlas", { topicId: it.id, tab: "tutor" });
    else if (it.kind === "ga") { gaLabTab = "patterns"; gaPatCat = "ALL"; gaPatSearch = ""; gaOpenViz[it.id] = true; navigate("ga_lab"); }
    else if (it.kind === "viz") { vizCat = "ALL"; vizSearch = ""; vizOpenMap[it.id] = true; navigate("visual_lab"); }
    else if (it.kind === "solver") { solverHubTab = "solvers"; solverState.kind = it.id; navigate("solvers"); }
    else if (it.kind === "cmp") { solverHubTab = "compare"; solverCmpSec = it.sec || "ALL"; navigate("solvers"); }
    else if (it.kind === "fc") { solverHubTab = "flowcharts"; navigate("solvers"); }
  }

  function openCmdPalette() {
    const m = $("#cmdPalette");
    if (!m) return;
    m.hidden = false;
    const inp = $("#cmdInput");
    if (inp) { inp.value = ""; cmdActiveIdx = 0; cmdItems = buildCmdIndex(""); renderCmdResults(); inp.focus(); }
  }
  function closeCmdPalette() {
    const m = $("#cmdPalette");
    if (m) m.hidden = true;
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
    const noteSimFallback = { PS: "sim_bayes_crowd", LA: "sim_eigen_warp", CO: "sim_gd_race", PDSA: "sim_dijk_neg", DBMS: "sim_btree_search", ML: "sim_svm_kernel", AI: "sim_astar_maze", GA: "sim_pipe_realism" };
    const noteSimKind = (TOPIC_SIMS[active.id] && TOPIC_SIMS[active.id][0]) || noteSimFallback[active.code] || "";
    const noteV6 = ATLAS_V6[active.id] || {};
    const nSimOpen = !!noteOpenSim[active.id];
    const noteV11 = renderV11Extras(active.id, active.code);
    const noteDepth = state.noteDepth || "deep";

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

        <article class="reader-card" data-depth="${noteDepth}">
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
            ${renderV11Toolbar(active.id, active.code, [
              ...(noteV6.analogy ? [["sec-ntldr", "TL;DR"]] : []),
              ...(noteV11.fcHtml ? [["sec-chart", "Flowchart"]] : []),
              ...(noteV11.mcHtml ? [["sec-micro", "Quick Check"]] : []),
              ["sec-ntheory", "Theory"],
              ["sec-nexamples", "Examples"],
              ...(noteV11.drvHtml ? [["sec-proof", "Proof"]] : []),
              ["sec-nangles", "Angles & Tricks"],
              ["sec-mynote", "My Note"],
            ])}

            <div class="reader-toolbar">
              <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
                <label class="btn btn-sm ${isMastered ? "chip-success" : ""}" style="cursor:pointer;">
                  <input type="checkbox" id="masteredChk" ${isMastered ? "checked" : ""} style="accent-color:var(--success);" />
                  <span>${isMastered ? "Mastered" : "Mark Mastered"}</span>
                </label>
                <button class="btn btn-sm ${isBm ? "active-toggle" : ""}" id="noteBmBtn">${isBm ? "★ Bookmarked" : "☆ Bookmark"}</button>
                <button class="btn btn-sm ${nSimOpen ? "btn-primary" : "btn-secondary"}" id="noteToggleSimBtn">${nSimOpen ? "Hide Live Sim" : "▶ Play Live Sim"}</button>
                <button class="btn btn-sm" id="noteOpenVizBtn">All ${active.code} Labs</button>
                <button class="btn btn-sm" id="noteOpenFsBtn">Formula Sheet</button>
              </div>
              <button class="btn btn-sm btn-primary" id="practiceConceptBtn">Drill ${active.code} (1,250 Qs) →</button>
            </div>

            ${noteV6.analogy ? `<div class="note-tldr-strip" id="sec-ntldr"><strong>Quick Friendly Picture:</strong> ${clozeHtml(renderInline(noteV6.analogy))}${noteV6.commonMistakeFix ? `<div style="margin-top:4px;"><strong>Exam-Hall Save:</strong> ${clozeHtml(renderInline(noteV6.commonMistakeFix))}</div>` : ""}</div>` : ""}
            ${nSimOpen && noteSimKind ? `<div class="note-sim-drawer"><div class="viz-hdr"><span>★ Inline PRO Interactive Simulator</span><span class="chip chip-primary chip-mono">${escHtml(noteSimKind)}</span></div><div id="noteSimMount"></div>${SIM_EXAMPLES[noteSimKind] ? `<div class="sim-compare-grid" style="margin-top:8px;"><div class="sim-cmp-box sim-cmp-std"><strong>Standard Example</strong>${escHtml(SIM_EXAMPLES[noteSimKind][0])}</div><div class="sim-cmp-box sim-cmp-twist"><strong>Twist / Trap Example</strong>${escHtml(SIM_EXAMPLES[noteSimKind][1])}</div></div>` : ""}</div>` : ""}

            <div class="depth-deep">${renderPlaylistDeck(active.code)}</div>
            ${noteV11.fcHtml ? `<div class="depth-exam" id="sec-chart">${noteV11.fcHtml}</div>` : ""}
            ${noteV11.mcHtml}

            <section class="playbook-block b-theory" id="sec-ntheory">
              <div class="block-hdr">1. Core Theory &amp; Formulas</div>
              ${clozeHtml(renderRich(active.theory))}
            </section>
            ${noteV11.drvHtml}
            <section class="playbook-block b-examples depth-exam" id="sec-nexamples">
              <div class="block-hdr">2. Worked Examples (Step-by-Step)</div>
              <ul>${active.examples.map((ex) => `<li>${clozeHtml(renderInline(ex))}</li>`).join("")}</ul>
            </section>
            <section class="playbook-block b-angles depth-exam" id="sec-nangles">
              <div class="block-hdr">3. All Exam Angles (How IITs Twist This)</div>
              <ul>${active.angles.map((ag) => `<li>${clozeHtml(renderInline(ag))}</li>`).join("")}</ul>
            </section>
            <section class="playbook-block b-tricks">
              <div class="block-hdr">4. Hidden Techniques &amp; Speed Shortcuts</div>
              <ul>${active.tricks.map((tr) => `<li>${clozeHtml(renderInline(tr))}</li>`).join("")}</ul>
            </section>
            <section class="playbook-block b-terms depth-deep">
              <div class="block-hdr">5. Look-Alike Terms Decoder</div>
              <table class="data-table">
                <thead><tr><th>Term A</th><th>Term B</th><th>Exact Difference / Trap</th></tr></thead>
                <tbody>
                  ${active.terms.map((row) => `
                    <tr>
                      <td><strong>${renderInline(row[0])}</strong></td>
                      <td><strong>${renderInline(row[1])}</strong></td>
                      <td>${clozeHtml(renderInline(row[2]))}</td>
                    </tr>
                  `).join("")}
                </tbody>
              </table>
            </section>
            ${noteV11.marginHtml}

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
    if (nSimOpen && noteSimKind && window.GATE_VISUALS) {
      window.GATE_VISUALS.mount($("#noteSimMount", root), { kind: noteSimKind });
    }
    const nts = $("#noteToggleSimBtn"); if (nts) nts.addEventListener("click", () => {
      if (window.GATE_VISUALS && window.GATE_VISUALS.destroyAll) window.GATE_VISUALS.destroyAll();
      noteOpenSim[active.id] = !noteOpenSim[active.id]; render();
    });
    $("#printNoteBtn").addEventListener("click", () => window.print());
    const nov = $("#noteOpenVizBtn"); if (nov) nov.addEventListener("click", () => { vizCat = active.code; vizSearch = ""; navigate("visual_lab"); });
    const nof = $("#noteOpenFsBtn"); if (nof) nof.addEventListener("click", () => { fsCat = active.code; fsSearch = ""; navigate("formulas"); });
    $("#practiceConceptBtn").addEventListener("click", () =>
      navigate("practice", { filter: { section: active.section, subtopic: active.subtopic_link || "ALL" } })
    );
    if (prevC) $("#prevNoteBtn").addEventListener("click", () => { state.lastNoteId = prevC.id; saveState(); render(); window.scrollTo(0, 0); });
    if (nextC) $("#nextNoteBtn").addEventListener("click", () => { state.lastNoteId = nextC.id; saveState(); render(); window.scrollTo(0, 0); });
    bindV11Events(root, active.id);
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
              <button class="btn btn-sm ${hintStep > 0 ? "active-toggle" : ""}" id="hintBtn">${hintStep === 0 ? "Hint Ladder (0/3)" : (hintStep < 3 ? `Next Hint (${hintStep}/3)` : "Hide Hints (3/3)")}</button>
              ${noteMatch ? `<button class="btn btn-sm btn-ghost" id="jumpNoteFromQ">Concept Notes ↗</button>` : ""}
              <a class="report-q-link" href="${escHtml(reportQUrl(q, "Practice " + q.code))}" target="_blank" rel="noopener noreferrer" title="Report typo or wrong answer on GitHub">⚑ Report Q</a>
            </div>
            <div class="q-actions-group">
              <button class="btn btn-sm" id="prevQBtn" ${currentIdx === 0 ? "disabled" : ""}>← Prev</button>
              <button class="btn btn-sm btn-primary" id="nextQBtn" ${currentIdx >= filteredQs.length - 1 ? "disabled" : ""}>Next →</button>
            </div>
          </div>

          ${hintStep > 0 ? `<div class="hint-ladder">${buildHintLadder(q).slice(0, hintStep).map((h, hi) => `<div class="hint-step"><strong>Hint ${hi+1} (${h.lbl}):</strong> ${renderInline(h.txt)}</div>`).join("")}</div>` : ""}

          ${checked ? `
            <div class="sol-drawer">
              <div class="sol-banner ${att.correct ? "ok" : "bad"}">
                <span>${att.correct ? "✓ Correct!" : "✗ Incorrect"} · Answer Key: <strong>${escHtml(fmtAnswerKey(q))}</strong></span>
                <span class="chip-mono">${att.correct ? `+${q.marks}` : (q.type === "MCQ" ? negTxt : "0")} marks</span>
              </div>
              <div><strong>Step-by-Step Solution:</strong> ${renderRich(q.solution)}</div>
              <div style="margin-top:8px;font-size:13px;color:var(--text-muted);"><strong>Pattern Angle:</strong> ${renderInline(q.pattern_angle)}</div>
              <div class="sol-trick"><strong>Hidden Technique / Shortcut:</strong> ${renderInline(q.hidden_trick)}</div>
              ${!att.correct ? renderErrorTagRow(q.id) : ""}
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
      currentIdx = 0; palPage = 0; draftAns = null; hintStep = 0;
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

    $("#hintBtn").addEventListener("click", () => { hintStep = (hintStep + 1) % 4; render(); });
    bindErrorTagBtns(root);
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
            currentIdx = 0; palPage = 0; draftAns = null; hintStep = 0;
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
        currentIdx = 0; palPage = 0; draftAns = null; hintStep = 0;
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
    draftAns = null; hintStep = 0;
    state.lastQid = filteredQs[idx].id;
    saveState(); render();
  }

  function checkCurrent(q) {
    const val = q.type === "NAT" && $("#natInput") ? $("#natInput").value : draftAns;
    const res = gradeQuestion(q, val);
    if (!res.attempted) { alert(q.type === "NAT" ? "Enter a numeric answer first." : "Select an option first."); return; }
    state.attempts[q.id] = { userAns: val, correct: res.correct, checked: true, ts: Date.now() };
    if (!res.correct) enrollSRS("q:" + q.id, `${q.id} · ${q.subtopic}`, q.prompt, "practice", { filter: { section: q.section }, qid: q.id });
    draftAns = null;
    saveState(); render();
  }

  // ========================================================================
  // VIEW 4: REAL GATE DA LIVE EXAM CENTER (6 Full Papers + 1,000 Pred Pool)
  // ========================================================================
  function stopPredTimer() {
    if (predTimerId) { clearInterval(predTimerId); predTimerId = null; }
  }
  function startPredTimer() {
    stopPredTimer();
    predTimerId = setInterval(() => {
      const lv = state.live;
      if (!lv || !lv.active || lv.submitted || lv.paused) { stopPredTimer(); return; }
      lv.remainingSec = Math.max(0, lv.remainingSec - 1);
      const curQ = lv.qs[lv.idx];
      if (curQ) {
        if (!lv.qTimes) lv.qTimes = {};
        lv.qTimes[curQ.id] = (lv.qTimes[curQ.id] || 0) + 1;
      }
      const el = $("#predTimerDisplay");
      if (el) el.textContent = fmtTime(lv.remainingSec);
      const qt = $("#curQTimeDisp");
      if (qt && curQ) qt.textContent = fmtTime(lv.qTimes[curQ.id] || 0);
      if (lv.remainingSec % 15 === 0) saveState();
      if (lv.remainingSec <= 0) submitLiveExam();
    }, 1000);
  }

  function seededShuffle(arr, seed) {
    const a = [...arr];
    let s = seed >>> 0;
    const rnd = () => { s = (Math.imul(1664525, s) + 1013904223) >>> 0; return s / 4294967296; };
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(rnd() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function assembleBlueprintPaper(paperId) {
    if (paperId === "flagship") {
      return { paperId: "flagship", label: "Flagship Predicted 2027 Paper", minutes: 180, isFlagship: true, qs: PREDICTED_QS.map((q, i) => Object.assign({}, q, { qno: i + 1 })) };
    }
    const pool = PRED_1000;
    const g1 = seededShuffle(pool.filter((q) => q.s === "GA" && q.m === 1 && q.t === "MCQ"), 20271);
    const g2 = seededShuffle(pool.filter((q) => q.s === "GA" && q.m === 2 && q.t === "MCQ"), 20272);
    const c1m = seededShuffle(pool.filter((q) => q.s !== "GA" && q.m === 1 && q.t === "MCQ"), 20273);
    const c1s = seededShuffle(pool.filter((q) => q.s !== "GA" && q.m === 1 && q.t === "MSQ"), 20274);
    const c1n = seededShuffle(pool.filter((q) => q.s !== "GA" && q.m === 1 && q.t === "NAT"), 20275);
    const c2m = seededShuffle(pool.filter((q) => q.s !== "GA" && q.m === 2 && q.t === "MCQ"), 20276);
    const c2s = seededShuffle(pool.filter((q) => q.s !== "GA" && q.m === 2 && q.t === "MSQ"), 20277);
    const c2n = seededShuffle(pool.filter((q) => q.s !== "GA" && q.m === 2 && q.t === "NAT"), 20278);

    const setMap = { setA: 0, setB: 1, setC: 2, setD: 3, setE: 4 };
    if (paperId in setMap) {
      const k = setMap[paperId];
      const pick = [
        ...g1.slice(k * 5, k * 5 + 5),
        ...g2.slice(k * 5, k * 5 + 5),
        ...c1m.slice(k * 12, k * 12 + 12),
        ...c1s.slice(k * 6, k * 6 + 6),
        ...c1n.slice(k * 7, k * 7 + 7),
        ...c2m.slice(k * 11, k * 11 + 11),
        ...c2s.slice(k * 8, k * 8 + 8),
        ...c2n.slice(k * 11, k * 11 + 11),
      ];
      return { paperId, label: `Live Full Paper ${paperId.replace("set", "Set ")}`, minutes: 180, isFlagship: false, qs: pick.map((q, i) => Object.assign({}, q, { qno: i + 1 })) };
    }
    if (paperId === "rand65") {
      const sd = Date.now() & 0xffffff;
      const pick = [
        ...seededShuffle(g1, sd + 1).slice(0, 5),
        ...seededShuffle(g2, sd + 2).slice(0, 5),
        ...seededShuffle(c1m, sd + 3).slice(0, 12),
        ...seededShuffle(c1s, sd + 4).slice(0, 6),
        ...seededShuffle(c1n, sd + 5).slice(0, 7),
        ...seededShuffle(c2m, sd + 6).slice(0, 11),
        ...seededShuffle(c2s, sd + 7).slice(0, 8),
        ...seededShuffle(c2n, sd + 8).slice(0, 11),
      ];
      return { paperId: "rand65", label: "Fresh Random 65Q Live Paper", minutes: 180, isFlagship: false, qs: pick.map((q, i) => Object.assign({}, q, { qno: i + 1 })) };
    }
    if (paperId === "quick30") {
      const sd = Date.now() & 0xffffff;
      const pick = [
        ...seededShuffle(g1, sd).slice(0, 3),
        ...seededShuffle(g2, sd + 1).slice(0, 2),
        ...seededShuffle(c1m, sd + 2).slice(0, 6),
        ...seededShuffle(c1s, sd + 3).slice(0, 4),
        ...seededShuffle(c1n, sd + 4).slice(0, 5),
        ...seededShuffle(c2m, sd + 5).slice(0, 3),
        ...seededShuffle(c2s, sd + 6).slice(0, 3),
        ...seededShuffle(c2n, sd + 7).slice(0, 4),
      ];
      return { paperId: "quick30", label: "Quick 30-Q Live Sprint", minutes: 60, isFlagship: false, qs: pick.map((q, i) => Object.assign({}, q, { qno: i + 1 })) };
    }
    const sd = Date.now() & 0xffffff;
    const gaPick = [...seededShuffle(g1, sd).slice(0, 8), ...seededShuffle(g2, sd + 1).slice(0, 7)];
    return { paperId: "ga15", label: "GA Live Speed Test (15Q)", minutes: 25, isFlagship: false, qs: gaPick.map((q, i) => Object.assign({}, q, { qno: i + 1 })) };
  }

  function submitLiveExam() {
    stopPredTimer();
    const lv = state.live;
    if (!lv) return;
    let score = 0, maxMarks = 0, correct = 0, wrong = 0, skipped = 0;
    const bySec = {};
    const byType = { MCQ: [0, 0, 0], MSQ: [0, 0, 0], NAT: [0, 0, 0] };
    let totalTime = 0;
    for (const q of lv.qs) {
      maxMarks += q.m;
      totalTime += (lv.qTimes && lv.qTimes[q.id]) || 0;
      const g = gradeQuestion(q, lv.responses[q.id]);
      score += g.score;
      if (!bySec[q.s]) bySec[q.s] = { marks: 0, got: 0, ok: 0, wr: 0, sk: 0 };
      bySec[q.s].marks += q.m;
      bySec[q.s].got += g.score;
      if (!g.attempted) { skipped++; bySec[q.s].sk++; byType[q.t][2]++; }
      else if (g.correct) { correct++; bySec[q.s].ok++; byType[q.t][0]++; }
      else { wrong++; bySec[q.s].wr++; byType[q.t][1]++; }
    }
    lv.submitted = true;
    lv.paused = false;
    lv.result = {
      ts: Date.now(), label: lv.label, maxMarks, totalTime,
      score: Number(score.toFixed(2)), correct, wrong, skipped,
      acc: (correct + wrong) ? (correct / (correct + wrong)) * 100 : 0,
      bySec, byType
    };
    if (!Array.isArray(state.liveHistory)) state.liveHistory = [];
    state.liveHistory.unshift({ ts: lv.result.ts, label: lv.label, score: lv.result.score, maxMarks, acc: lv.result.acc, correct, wrong, skipped, totalTime });
    state.liveHistory = state.liveHistory.slice(0, 20);
    if (lv.isFlagship) {
      state.pred.submitted = true;
      state.pred.result = lv.result;
      state.pred.responses = lv.responses;
    }
    saveState();
    render();
  }

  function tcsStateClass(q, src) {
    const o = src || state.live || state.pred;
    const vis = !!(o.visited && o.visited[q.id]);
    const ans = hasResp(o.responses && o.responses[q.id]);
    const rev = !!(o.review && o.review[q.id]);
    if (!vis) return "tcs-nv";
    if (ans && rev) return "tcs-ansrev";
    if (rev) return "tcs-rev";
    if (ans) return "tcs-ans";
    return "tcs-na";
  }

  function openQuestionPaperModal(lv) {
    const old = document.getElementById("gateQpModal");
    if (old) old.remove();
    const modal = document.createElement("div");
    modal.id = "gateQpModal";
    modal.className = "modal-backdrop";
    modal.innerHTML = `<div class="modal-card" role="dialog" aria-label="Full Question Paper View">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
        <h3 style="font-size:18px;">${escHtml(lv.label)} — Question Paper View (${lv.qs.length} Qs)</h3>
        <button class="btn btn-sm" id="qpCloseBtn">Close</button>
      </div>
      ${lv.qs.map((q) => `<div class="qp-item">
        <div style="display:flex;justify-content:space-between;gap:8px;margin-bottom:3px;">
          <strong>Q.${q.qno} <span class="chip chip-neutral" style="margin-left:4px;">${q.t} · ${q.m}M</span></strong>
          <button class="btn btn-sm btn-ghost" data-qpgo="${q.qno - 1}" style="padding:1px 6px;">Jump →</button>
        </div>
        <div>${renderInline(q.q)}</div>
      </div>`).join("")}
    </div>`;
    document.body.appendChild(modal);
    typesetMath(modal);
    modal.addEventListener("click", (e) => { if (e.target === modal) modal.remove(); });
    modal.querySelector("#qpCloseBtn").onclick = () => modal.remove();
    modal.querySelectorAll("[data-qpgo]").forEach((b) => b.onclick = () => {
      const idx = Number(b.dataset.qpgo);
      lv.idx = idx;
      lv.sectionTab = lv.qs[idx].s === "GA" ? "GA" : "CORE";
      lv.visited[lv.qs[idx].id] = true;
      modal.remove(); saveState(); render();
    });
  }

  function renderPredicted(root) {
    const lv = state.live;

    // 1. Live Exam Instructions & Declaration Screen (TCS-iON Style!)
    if (lv && lv.instr && !lv.active && !lv.submitted) {
      const hasGa = lv.qs.some((q) => q.s === "GA");
      const hasCore = lv.qs.some((q) => q.s !== "GA");
      const maxM = lv.qs.reduce((a, q) => a + q.m, 0);
      root.innerHTML = `
        <div class="page-head">
          <div>
            <h1>${escHtml(lv.label)} — Official Exam Instructions</h1>
            <div class="page-sub">${lv.qs.length} Questions · ${maxM} Marks · ${lv.minutes} Minutes · TCS-iON Simulator</div>
          </div>
          <button class="btn btn-sm" id="cancelInstrBtn">← Back to Live Exam Center</button>
        </div>
        <div class="tcs-instr-box">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding-bottom:12px;border-bottom:1px solid var(--border-subtle);margin-bottom:14px;">
            <div>
              <div style="font-size:11px;text-transform:uppercase;color:var(--text-faint);font-weight:700;">Candidate Name (stored locally)</div>
              <input type="text" class="input" id="candNameInp" value="${escHtml(state.candName || "GATE DA 2027 Aspirant")}" style="width:260px;margin-top:4px;" />
            </div>
            <div style="display:flex;gap:8px;flex-wrap:wrap;">
              <span class="chip chip-primary chip-mono">${lv.qs.length} Qs</span>
              <span class="chip chip-secondary chip-mono">${maxM} Marks</span>
              <span class="chip chip-tertiary chip-mono">${lv.minutes} Min</span>
            </div>
          </div>
          <h3 style="font-size:16px;margin-bottom:8px;">Please Read the Following Instructions Carefully</h3>
          <ul style="font-size:13.2px;line-height:1.65;margin:0 0 14px;padding-left:20px;">
            <li><strong>Timer:</strong> Countdown runs live in the top-right corner. You can pause cleanly if interrupted, or auto-submit occurs at <code class="inline-code">00:00</code>.</li>
            <li><strong>Marking Scheme:</strong> <strong>1M MCQ:</strong> +1 / −1/3 &nbsp;|&nbsp; <strong>2M MCQ:</strong> +2 / −2/3 &nbsp;|&nbsp; <strong>MSQ &amp; NAT:</strong> <strong>zero negative marking</strong>, no partial credit on MSQ.</li>
            <li><strong>Sections:</strong> ${hasGa ? "General Aptitude (`GA`)" : ""}${hasGa && hasCore ? " &amp; " : ""}${hasCore ? "Core Technical (`CORE`)" : ""} — switch freely between tabs anytime.</li>
            <li><strong>Tools:</strong> Built-in GATE Virtual Calculator (<code class="inline-code">Calc</code>), <strong>Question Paper View</strong>, per-question time tracker, and auto-saved responses (including NAT typing!).</li>
            <li><strong>5-State Palette:</strong> Grey = Not Visited · Orange = Not Answered · Green = Answered · Purple = Marked for Review · Purple+Green Dot = Answered &amp; Marked (evaluated on submit!).</li>
          </ul>
          <label class="tcs-ack-row">
            <input type="checkbox" id="tcsAckChk" ${lv.instrAck ? "checked" : ""} style="margin-top:3px;accent-color:var(--primary);" />
            <span>I have read and understood the instructions. I agree that this mock simulates GATE DA 2027 scoring and timing for practice (not an official IIT Madras exam).</span>
          </label>
          <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:16px;">
            <button class="btn btn-primary" id="beginLiveExamBtn" ${lv.instrAck ? "" : "disabled"}>I am ready to begin →</button>
            <button class="btn btn-sm" id="skipToSolBtn">Skip &amp; Reveal Solutions</button>
          </div>
        </div>`;
      $("#cancelInstrBtn").addEventListener("click", () => { state.live = null; saveState(); render(); });
      $("#candNameInp").addEventListener("input", (e) => { state.candName = e.target.value; });
      $("#tcsAckChk").addEventListener("change", (e) => { lv.instrAck = e.target.checked; $("#beginLiveExamBtn").disabled = !e.target.checked; });
      $("#beginLiveExamBtn").addEventListener("click", () => {
        if (!lv.instrAck) return;
        lv.instr = false; lv.active = true; lv.paused = false;
        lv.remainingSec = lv.minutes * 60;
        lv.visited = { [lv.qs[0].id]: true };
        lv.sectionTab = lv.qs[0].s === "GA" ? "GA" : "CORE";
        saveState(); startPredTimer(); render();
      });
      $("#skipToSolBtn").addEventListener("click", () => {
        if (confirm("Reveal all solutions and answer keys for this paper immediately?")) {
          lv.instr = false; lv.active = true; submitLiveExam();
        }
      });
      return;
    }

    // 2. Active Real GATE DA Live Exam Mode
    if (lv && lv.active && !lv.submitted) {
      const q = lv.qs[lv.idx];
      lv.visited[q.id] = true;
      const gaQs = lv.qs.filter((it) => it.s === "GA");
      const coreQs = lv.qs.filter((it) => it.s !== "GA");
      const tabQs = (lv.sectionTab === "GA" && gaQs.length) ? gaQs : (coreQs.length ? coreQs : lv.qs);
      const resp = lv.responses[q.id];
      const negTxt = q.t === "MCQ" ? (q.m === 1 ? "−0.33" : "−0.67") : "0 neg";

      let ansUI = "";
      if (lv.paused) {
        ansUI = `<div class="card-low empty-state" style="padding:36px 16px;"><h3>Exam Paused</h3><p style="margin:6px 0 12px;">Your clock and per-question timer are frozen safely.</p><button class="btn btn-primary" id="resumeLiveCenterBtn">▶ Resume Exam</button></div>`;
      } else if (q.t === "MCQ" || q.t === "MSQ") {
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
          <div style="font-size:12px;color:var(--text-muted);font-weight:600;">NAT Response (zero negative marking · auto-saved!)</div>
          <input type="text" class="nat-input tabular" id="predNatInput" value="${escHtml(resp || "")}" placeholder="Enter numeric answer..." />
        </div>`;
      }

      const nvCnt = lv.qs.filter((it) => !lv.visited[it.id]).length;
      const naCnt = lv.qs.filter((it) => lv.visited[it.id] && !hasResp(lv.responses[it.id]) && !lv.review[it.id]).length;
      const anCnt = lv.qs.filter((it) => hasResp(lv.responses[it.id]) && !lv.review[it.id]).length;
      const rvCnt = lv.qs.filter((it) => !hasResp(lv.responses[it.id]) && lv.review[it.id]).length;
      const arCnt = lv.qs.filter((it) => hasResp(lv.responses[it.id]) && lv.review[it.id]).length;

      root.innerHTML = `
        <div class="page-head" style="margin-bottom:12px;">
          <div>
            <h1 style="font-size:22px;">${escHtml(lv.label)}</h1>
            <div class="page-sub">Candidate: <strong>${escHtml(state.candName || "Aspirant")}</strong> · Time on Q.${q.qno}: <strong class="tabular" id="curQTimeDisp">${fmtTime((lv.qTimes && lv.qTimes[q.id]) || 0)}</strong></div>
          </div>
          <div style="display:flex;gap:6px;align-items:center;flex-wrap:wrap;">
            <span class="chip chip-secondary chip-mono" style="font-size:15px;padding:6px 11px;" id="predTimerDisplay">${fmtTime(lv.remainingSec)}</span>
            <button class="btn btn-sm" id="livePauseBtn">${lv.paused ? "▶ Resume" : "❚❚ Pause"}</button>
            <button class="btn btn-sm" id="liveCalcBtn">Calc</button>
            <button class="btn btn-sm" id="liveQpBtn">Question Paper</button>
            <button class="btn btn-sm" id="liveFsBtn">Fullscreen</button>
            <button class="btn btn-sm btn-primary" id="submitPredBtn">Submit Exam</button>
          </div>
        </div>

        <div class="tcs-tabs">
          ${gaQs.length ? `<button class="tcs-tab ${lv.sectionTab === "GA" ? "active" : ""}" data-ptab="GA">General Aptitude (${gaQs.length} Qs)</button>` : ""}
          ${coreQs.length ? `<button class="tcs-tab ${lv.sectionTab === "CORE" ? "active" : ""}" data-ptab="CORE">Core Technical (${coreQs.length} Qs)</button>` : ""}
        </div>

        <div class="arena-layout">
          <div class="q-card">
            <div class="q-head">
              <div class="q-chips">
                <span class="chip chip-primary chip-mono">Question No. ${q.qno} / ${lv.qs.length}</span>
                <span class="chip ${q.t === "MSQ" ? "chip-warning" : q.t === "NAT" ? "chip-primary" : "chip-neutral"}">${q.t}</span>
                <span class="chip chip-tertiary chip-mono">${q.m}M · ${negTxt}</span>
              </div>
              <span class="chip chip-neutral">${q.s === "GA" ? "General Aptitude" : "Core Technical"}</span>
            </div>
            ${lv.paused ? ansUI : `
              <div class="q-prompt">${renderRich(q.q)}</div>
              ${q.t === "MSQ" ? `<div style="font-size:12px;color:var(--warning);margin:-10px 0 10px;font-weight:600;">MSQ: Select ALL correct options.</div>` : ""}
              ${ansUI}
              <div class="q-actions">
                <div class="q-actions-group">
                  <button class="btn btn-sm" id="predMarkNextBtn">Mark for Review &amp; Next</button>
                  <button class="btn btn-sm" id="predClearBtn">Clear Response</button>
                </div>
                <div class="q-actions-group">
                  <button class="btn btn-sm" id="predPrevBtn" ${lv.idx === 0 ? "disabled" : ""}>← Prev</button>
                  <button class="btn btn-sm btn-primary" id="predSaveNextBtn">Save &amp; Next →</button>
                </div>
              </div>`}
          </div>

          <aside class="palette-panel">
            <div style="font-size:12px;font-weight:600;margin-bottom:8px;">${lv.sectionTab === "GA" && gaQs.length ? "GA Palette" : "Core Palette"}</div>
            <div class="palette-grid" style="max-height:380px;">
              ${tabQs.map((it) => {
                const gi = it.qno - 1;
                return `<button class="pal-cell ${gi === lv.idx ? "current" : ""} ${tcsStateClass(it, lv)}" data-pgo="${gi}">${it.qno}</button>`;
              }).join("")}
            </div>
            <div class="pal-legend" style="grid-template-columns:1fr;gap:4px;" id="livePalLegend">
              <span><span class="leg-dot" style="background:var(--success-container);border:1px solid var(--success);"></span>Answered (${anCnt})</span>
              <span><span class="leg-dot" style="background:var(--secondary-tint);border:1px solid var(--secondary);"></span>Not Answered (${naCnt})</span>
              <span><span class="leg-dot" style="background:var(--surface-low);border:1px solid var(--border);"></span>Not Visited (${nvCnt})</span>
              <span><span class="leg-dot" style="background:#EFE7FF;border:1px solid #7C3AED;border-radius:50%;"></span>Marked for Review (${rvCnt})</span>
              <span><span class="leg-dot" style="background:#EFE7FF;border:1px solid var(--success);border-radius:50%;"></span>Answered &amp; Marked (${arCnt})</span>
            </div>
          </aside>
        </div>
      `;

      const togglePause = () => { lv.paused = !lv.paused; if (lv.paused) stopPredTimer(); else startPredTimer(); saveState(); render(); };
      $("#livePauseBtn").addEventListener("click", togglePause);
      const rcBtn = $("#resumeLiveCenterBtn"); if (rcBtn) rcBtn.addEventListener("click", togglePause);
      $("#liveCalcBtn").addEventListener("click", () => { const cw = $("#calcWidget"); cw.hidden = !cw.hidden; if (!cw.hidden) $("#calcInput").focus(); });
      $("#liveQpBtn").addEventListener("click", () => openQuestionPaperModal(lv));
      $("#liveFsBtn").addEventListener("click", () => {
        if (!document.fullscreenElement && document.documentElement.requestFullscreen) document.documentElement.requestFullscreen().catch(() => {});
        else if (document.exitFullscreen) document.exitFullscreen().catch(() => {});
      });
      $$("[data-ptab]", root).forEach((b) => b.addEventListener("click", () => {
        lv.sectionTab = b.dataset.ptab;
        const firstIdx = lv.qs.findIndex((it) => lv.sectionTab === "GA" ? it.s === "GA" : it.s !== "GA");
        if (firstIdx >= 0) { lv.idx = firstIdx; lv.visited[lv.qs[firstIdx].id] = true; }
        saveState(); render();
      }));
      $$("[data-popt]", root).forEach((b) => b.addEventListener("click", () => {
        const L = b.dataset.popt;
        if (q.t === "MCQ") lv.responses[q.id] = L;
        else {
          const cur = Array.isArray(lv.responses[q.id]) ? [...lv.responses[q.id]] : [];
          const i = cur.indexOf(L);
          if (i >= 0) cur.splice(i, 1); else cur.push(L);
          lv.responses[q.id] = cur.sort();
        }
        saveState(); render();
      }));
      const pnat = $("#predNatInput");
      if (pnat) pnat.addEventListener("input", (e) => {
        lv.responses[q.id] = e.target.value;
        // Live palette update + debounced auto-save fixes v4 refresh-loss bug!
        const palCell = $(`[data-pgo="${lv.idx}"]`, root);
        if (palCell) palCell.className = `pal-cell current ${tcsStateClass(q, lv)}`;
        clearTimeout(predNatSaveTimer);
        predNatSaveTimer = setTimeout(() => saveState(), 250);
      });
      const goP = (nextI) => {
        const cl = Math.max(0, Math.min(lv.qs.length - 1, nextI));
        lv.idx = cl;
        lv.sectionTab = lv.qs[cl].s === "GA" ? "GA" : "CORE";
        lv.visited[lv.qs[cl].id] = true;
        saveState(); render();
      };
      const cb = $("#predClearBtn"); if (cb) cb.addEventListener("click", () => { delete lv.responses[q.id]; delete lv.review[q.id]; saveState(); render(); });
      const pb = $("#predPrevBtn"); if (pb) pb.addEventListener("click", () => goP(lv.idx - 1));
      const sb = $("#predSaveNextBtn"); if (sb) sb.addEventListener("click", () => { delete lv.review[q.id]; goP(lv.idx < lv.qs.length - 1 ? lv.idx + 1 : lv.idx); });
      const mb = $("#predMarkNextBtn"); if (mb) mb.addEventListener("click", () => { lv.review[q.id] = true; goP(lv.idx < lv.qs.length - 1 ? lv.idx + 1 : lv.idx); });
      $$("[data-pgo]", root).forEach((b) => b.addEventListener("click", () => goP(Number(b.dataset.pgo))));
      $("#submitPredBtn").addEventListener("click", () => {
        const ansNow = lv.qs.filter((it) => hasResp(lv.responses[it.id])).length;
        if (confirm(`Submit "${lv.label}" now?\nAnswered: ${ansNow} / ${lv.qs.length}\nUnattempted: ${lv.qs.length - ansNow}`)) submitLiveExam();
      });
      return;
    }

    // 3. Post-Submission Rich Scorecard + Inline SVG Section Chart + Match Tracker
    if (lv && lv.submitted && lv.result) {
      const res = lv.result;
      const pctScore = res.maxMarks ? (res.score / res.maxMarks) * 100 : 0;
      const est = estimateRankBand(pctScore);
      const matchVals = Object.values((state.pred && state.pred.actualMatch) || {});
      const mExact = matchVals.filter((v) => v === "exact").length;
      const mPart = matchVals.filter((v) => v === "partial").length;
      const mMiss = matchVals.filter((v) => v === "miss").length;
      const mRate = (mExact + mPart + mMiss) ? ((mExact + 0.5 * mPart) / (mExact + mPart + mMiss)) * 100 : null;

      const secEntries = Object.entries(res.bySec);
      const svgBars = secEntries.map(([s, d], i) => {
        const pct = d.marks ? Math.max(0, (d.got / d.marks) * 100) : 0;
        const x = 40 + i * 62;
        const bh = Math.round((pct / 100) * 110);
        return `<rect x="${x}" y="${132 - bh}" width="40" height="${bh}" rx="4" fill="${pct>=70?"var(--success)":pct>=40?"var(--primary)":"var(--secondary)"}" opacity="0.88"/>
          <text x="${x+20}" y="${126 - bh}" text-anchor="middle" font-size="10.5" font-weight="700" fill="var(--text)">${pct.toFixed(0)}%</text>
          <text x="${x+20}" y="149" text-anchor="middle" font-size="10.5" font-weight="600" fill="var(--text-muted)">${s}</text>`;
      }).join("");
      const chartW = Math.max(420, 60 + secEntries.length * 62);
      const slowestIds = new Set(Object.entries(lv.qTimes || {}).sort((a, b) => b[1] - a[1]).slice(0, 8).map((x) => x[0]));

      const filteredReview = lv.qs.filter((q) => {
        if (predReviewFilter === "WRONG") {
          const g = gradeQuestion(q, lv.responses[q.id]);
          return g.attempted && !g.correct;
        }
        if (predReviewFilter === "SLOW") return slowestIds.has(q.id);
        if (predReviewFilter === "HIGH") return q.pred_conf === "High";
        if (predReviewFilter === "MATCH") return !!(state.pred.actualMatch && state.pred.actualMatch[q.id]);
        return true;
      });

      root.innerHTML = `
        <div class="page-head">
          <div>
            <h1>${escHtml(res.label)} — Scorecard &amp; Review</h1>
            <div class="page-sub">Candidate: <strong>${escHtml(state.candName || "Aspirant")}</strong> · Total Time: <strong class="tabular">${fmtTime(res.totalTime || 0)}</strong> · Avg/Q: <strong class="tabular">${fmtTime((res.totalTime || 0) / Math.max(1, lv.qs.length))}</strong></div>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button class="btn btn-sm" id="printScorecardBtn">Print Scorecard</button>
            <button class="btn btn-sm btn-primary" id="backLiveHubBtn">← Live Exam Center</button>
          </div>
        </div>

        <div class="kpi-grid">
          <div class="kpi-card"><div class="kpi-label">Raw Score</div><div class="kpi-val">${res.score} / ${res.maxMarks}</div><div class="kpi-note">${pctScore.toFixed(1)}% raw · real neg</div></div>
          <div class="kpi-card"><div class="kpi-label">Illustrative Band</div><div class="kpi-val" style="font-size:15px;">${escHtml(est.label)}</div><div class="kpi-note">${escHtml(est.band)} (trend est.)</div></div>
          <div class="kpi-card"><div class="kpi-label">Correct / Wrong / Skip</div><div class="kpi-val" style="font-size:18px;">${res.correct} / ${res.wrong} / ${res.skipped}</div><div class="kpi-note">Acc: ${res.acc.toFixed(1)}%</div></div>
          <div class="kpi-card"><div class="kpi-label">MCQ / MSQ / NAT</div><div class="kpi-val" style="font-size:14px;">${res.byType.MCQ[0]}✓ ${res.byType.MSQ[0]}✓ ${res.byType.NAT[0]}✓</div><div class="kpi-note">Wrong: ${res.byType.MCQ[1]} / ${res.byType.MSQ[1]} / ${res.byType.NAT[1]}</div></div>
          <div class="kpi-card"><div class="kpi-label">${lv.isFlagship ? "Feb 14 Match" : "AIR-1 Gap"}</div><div class="kpi-val">${lv.isFlagship ? (mRate === null ? "—" : mRate.toFixed(0) + "%") : ((92.11 - pctScore) > 0 ? "−" + (92.11 - pctScore).toFixed(1) : "+" + (pctScore - 92.11).toFixed(1))}</div><div class="kpi-note">${lv.isFlagship ? `${mExact}E · ${mPart}P · ${mMiss}M` : "vs 2024–26 avg"}</div></div>
        </div>

        <div class="card" style="margin-bottom:16px;">
          <h3 style="font-size:16.5px;margin-bottom:10px;">Section-Wise Score % Chart</h3>
          <div class="svg-chart-wrap">
            <svg viewBox="0 0 ${chartW} 165" style="width:100%;max-width:680px;height:auto;display:block;margin:0 auto;" role="img" aria-label="Section score bar chart">
              <line x1="25" y1="132" x2="${chartW-20}" y2="132" stroke="var(--border)" stroke-width="1.5"/>
              ${svgBars}
            </svg>
          </div>
          <div class="disclaimer-note">${escHtml((RESOURCES.examMeta && RESOURCES.examMeta.disclaimer) || "")}</div>
        </div>

        <div class="cat-pills">
          ${[["ALL",`All ${lv.qs.length} Qs`],["WRONG","My Mistakes"],["SLOW","Slowest 8 Qs"],["HIGH","High Confidence"],...(lv.isFlagship ? [["MATCH","Tagged Feb 14"]] : [])].map(([k,lbl]) =>
            `<button class="cat-pill ${predReviewFilter===k?"active":""}" data-pfilt="${k}">${lbl}</button>`
          ).join("")}
        </div>

        ${filteredReview.map((q) => {
          const g = gradeQuestion(q, lv.responses[q.id]);
          const qt = (lv.qTimes && lv.qTimes[q.id]) || 0;
          const cCls = q.pred_conf === "High" ? "pred-badge-high" : q.pred_conf === "Medium" ? "pred-badge-med" : "pred-badge-wild";
          const mv = (state.pred.actualMatch || {})[q.id] || "";
          return `
            <div class="pred-review-card">
              <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:8px;">
                <div class="q-chips">
                  <span class="chip chip-primary chip-mono">Q.${q.qno}</span>
                  <span class="chip chip-neutral">${q.s} · ${escHtml(q.st)}</span>
                  <span class="chip chip-tertiary chip-mono">${q.t} · ${q.m}M</span>
                  <span class="chip chip-neutral chip-mono">⏱ ${fmtTime(qt)}</span>
                  <span class="chip ${cCls}">${q.pred_conf || "High"}</span>
                  <span class="chip ${!g.attempted ? "chip-neutral" : (g.correct ? "chip-success" : "chip-error")}">${!g.attempted ? "Skipped" : (g.correct ? `+${q.m}` : g.score.toFixed(2))}</span>
                </div>
                ${lv.isFlagship ? `<div class="match-btn-grp">
                  <span style="font-size:11px;color:var(--text-faint);">Feb 14:</span>
                  <button class="match-btn m-exact ${mv==="exact"?"active":""}" data-mq="${q.id}" data-mv="exact">Exact</button>
                  <button class="match-btn m-partial ${mv==="partial"?"active":""}" data-mq="${q.id}" data-mv="partial">Partial</button>
                  <button class="match-btn m-miss ${mv==="miss"?"active":""}" data-mq="${q.id}" data-mv="miss">Miss</button>
                </div>` : ""}
              </div>
              <div class="q-prompt" style="margin-bottom:10px;font-size:14px;">${renderRich(q.q)}</div>
              <div style="font-size:12.5px;margin-bottom:6px;"><strong>Key:</strong> <code class="inline-code">${escHtml(fmtAnswerKey(q))}</code></div>
              <div style="font-size:13px;margin-bottom:6px;"><strong>Solution:</strong> ${renderRich(q.sol)}</div>
              <div class="sol-trick" style="margin-top:6px;"><strong>Why predicted:</strong> ${renderInline(q.pred_why || "Aligned to 2024–2026 trend.")} &nbsp;|&nbsp; <strong>Trick:</strong> ${renderInline(q.tr || "")}</div>
            </div>`;
        }).join("")}
      `;
      $("#printScorecardBtn").addEventListener("click", () => window.print());
      $("#backLiveHubBtn").addEventListener("click", () => { state.live = null; saveState(); render(); });
      $$("[data-pfilt]", root).forEach((b) => b.addEventListener("click", () => { predReviewFilter = b.dataset.pfilt; render(); }));
      $$("[data-mq]", root).forEach((b) => b.addEventListener("click", () => {
        const qid = b.dataset.mq, val = b.dataset.mv;
        if (!state.pred.actualMatch) state.pred.actualMatch = {};
        if (state.pred.actualMatch[qid] === val) delete state.pred.actualMatch[qid];
        else state.pred.actualMatch[qid] = val;
        saveState(); render();
      }));
      return;
    }

    // 4. Live Exam Center Hub (Paper Sets A-E + Flagship + 1,000 Predictable Browser!)
    const startPaper = async (paperId) => {
      if (paperId !== "flagship" && PRED_1000.length < 1000) {
        root.innerHTML = `<div class="card empty-state" style="margin-top:40px;"><h3>Loading 1,000 Predictable Questions Pool...</h3><p style="margin-top:6px;">Lazy-loading <code class="inline-code">data/predicted_1000.js</code> (~60 KB gzipped)...</p></div>`;
        const ok = await loadPred1000();
        if (!ok) { alert("Could not load data/predicted_1000.js — please refresh."); render(); return; }
      }
      const p = assembleBlueprintPaper(paperId);
      state.live = {
        active: false, submitted: false, paused: false, instr: true, instrAck: false,
        paperId: p.paperId, label: p.label, minutes: p.minutes, isFlagship: p.isFlagship,
        qs: p.qs, idx: 0, sectionTab: p.qs[0].s === "GA" ? "GA" : "CORE",
        responses: {}, review: {}, visited: {}, qTimes: {}, remainingSec: p.minutes * 60, result: null
      };
      predReviewFilter = "ALL";
      saveState(); render();
    };

    let hubBody = "";
    if (liveHubTab === "papers") {
      const sets = [
        { id: "flagship", cls: "flagship", tag: "FLAGSHIP · 65Q / 100M", title: "Predicted GATE DA 2027 Paper", desc: "65 hand-crafted flagship questions + Feb 14, 2027 Actual Match Tracker.", mins: "180 min" },
        { id: "setA", cls: "", tag: "SET A · DISJOINT 65Q", title: "Live Real-Exam Paper — Set A", desc: "Exact IITM blueprint (`GA 15M + Core 1M 25M + Core 2M 60M`) from the 1,000 pool.", mins: "180 min" },
        { id: "setB", cls: "", tag: "SET B · DISJOINT 65Q", title: "Live Real-Exam Paper — Set B", desc: "Zero overlap with Flagship or Set A! Fresh PS, PDSA, ML, DBMS, LA, AI, CO, GA.", mins: "180 min" },
        { id: "setC", cls: "", tag: "SET C · DISJOINT 65Q", title: "Live Real-Exam Paper — Set C", desc: "Zero overlap with Sets A/B — authentic negative marking & per-Q time tracking.", mins: "180 min" },
        { id: "setD", cls: "", tag: "SET D · DISJOINT 65Q", title: "Live Real-Exam Paper — Set D", desc: "Zero overlap with Sets A/B/C — built for peak exam-week stamina.", mins: "180 min" },
        { id: "setE", cls: "", tag: "SET E · DISJOINT 65Q", title: "Live Real-Exam Paper — Set E", desc: "5th unique full-length paper from the 1,000 Predictable Questions bank!", mins: "180 min" },
        { id: "rand65", cls: "", tag: "DYNAMIC · 65Q / 100M", title: "Generate Fresh Random 65Q", desc: "Assembles a brand-new balanced 65Q/100M realistic paper every single click.", mins: "180 min" },
        { id: "quick30", cls: "", tag: "SPRINT · 30Q MIX", title: "Quick Live Mixed Test", desc: "Timed 60-minute GATE simulation across GA + Core MCQ/MSQ/NAT.", mins: "60 min" },
        { id: "ga15", cls: "", tag: "SPEED · 15Q GA", title: "GA Live Speed Test", desc: "15 rapid General Aptitude MCQs to lock down 15/15 marks!", mins: "25 min" },
      ];
      hubBody = `
        <div class="live-set-grid">
          ${sets.map((s) => `
            <div class="live-set-card ${s.cls}">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
                <span class="chip ${s.cls ? "chip-secondary" : "chip-primary"} chip-mono" style="font-size:10px;">${s.tag}</span>
                <span class="chip chip-neutral chip-mono" style="font-size:10px;">${s.mins}</span>
              </div>
              <h3>${s.title}</h3>
              <p style="font-size:12.6px;color:var(--text-muted);margin:0;">${renderInline(s.desc)}</p>
              <button class="btn btn-sm btn-primary" style="margin-top:auto;" data-startpaper="${s.id}">Open Instructions &amp; Start →</button>
            </div>`).join("")}
        </div>
        ${(state.liveHistory || []).length ? `
          <div class="card" style="margin-bottom:16px;">
            <h3 style="font-size:16.5px;margin-bottom:8px;">Your Recent Live Exam Attempts (${state.liveHistory.length})</h3>
            <div class="table-wrap"><table class="data-table">
              <thead><tr><th>Paper</th><th>Score</th><th>Acc</th><th>C / W / S</th><th>Time</th></tr></thead>
              <tbody>${state.liveHistory.slice(0, 10).map((h) => `<tr><td>${escHtml(h.label)}</td><td class="tabular"><strong>${h.score}/${h.maxMarks}</strong></td><td class="tabular">${h.acc.toFixed(0)}%</td><td class="tabular">${h.correct}/${h.wrong}/${h.skipped}</td><td class="tabular">${fmtTime(h.totalTime || 0)}</td></tr>`).join("")}</tbody>
            </table></div>
          </div>` : ""}
        <div class="disclaimer-note">${escHtml((RESOURCES.examMeta && RESOURCES.examMeta.disclaimer) || "")}</div>
      `;
    } else {
      if (PRED_1000.length < 1000) {
        hubBody = `<div class="card empty-state"><h3>Loading 1,000 Predictable Questions...</h3></div>`;
        loadPred1000().then(() => render());
      } else {
        const sq = pr1kSearch.trim().toLowerCase();
        const filtered = PRED_1000.filter((q) => {
          if (pr1kSec !== "ALL" && q.s !== pr1kSec) return false;
          if (pr1kType !== "ALL" && q.t !== pr1kType) return false;
          if (pr1kMarks !== "ALL" && String(q.m) !== pr1kMarks) return false;
          if (sq && !`${q.id} ${q.st} ${q.q} ${q.ang} ${q.tr} ${q.pred_why}`.toLowerCase().includes(sq)) return false;
          return true;
        });
        const pageSize = 25;
        const maxPg = Math.max(1, Math.ceil(filtered.length / pageSize));
        if (pr1kPage >= maxPg) pr1kPage = maxPg - 1;
        const slice = filtered.slice(pr1kPage * pageSize, pr1kPage * pageSize + pageSize);
        const solvedCnt = Object.keys(state.pr1kAttempts || {}).length;
        const okCnt = Object.values(state.pr1kAttempts || {}).filter((x) => x.correct).length;

        hubBody = `
          <div class="bank-banner">
            <span><strong>1,000 Separate Trend-Based Predictable Qs</strong> (zero overlap with 10K bank!) · Solved: <strong>${solvedCnt}/1,000</strong> (${okCnt} correct) · Showing <strong>${filtered.length}</strong></span>
            ${solvedCnt ? `<button class="btn btn-sm" id="resetPr1kBtn">Reset</button>` : ""}
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:12px;">
            <select class="select" id="pr1kSecSel" style="width:120px;">${["ALL", ...ATLAS_ORDER].map((s) => `<option value="${s}" ${pr1kSec===s?"selected":""}>${s}</option>`).join("")}</select>
            <select class="select" id="pr1kTypeSel" style="width:110px;">${["ALL","MCQ","MSQ","NAT"].map((t) => `<option value="${t}" ${pr1kType===t?"selected":""}>${t}</option>`).join("")}</select>
            <select class="select" id="pr1kMarksSel" style="width:105px;"><option value="ALL" ${pr1kMarks==="ALL"?"selected":""}>1M &amp; 2M</option><option value="1" ${pr1kMarks==="1"?"selected":""}>1M</option><option value="2" ${pr1kMarks==="2"?"selected":""}>2M</option></select>
            <input type="search" class="input" id="pr1kSearchInp" placeholder="Search 1,000 predictable Qs..." value="${escHtml(pr1kSearch)}" style="flex:1;min-width:190px;" />
          </div>
          ${slice.map((q) => {
            const att = state.pr1kAttempts && state.pr1kAttempts[q.id];
            const val = att ? att.userAns : (pr1kDraft[q.id] !== undefined ? pr1kDraft[q.id] : (q.t === "MSQ" ? [] : ""));
            const ansUi = (q.t === "MCQ" || q.t === "MSQ")
              ? `<div class="opt-list" style="margin:8px 0;">${q.o.map((opt, oi) => {
                  const L = ["A","B","C","D"][oi];
                  const isSel = q.t === "MCQ" ? val === L : Array.isArray(val) && val.includes(L);
                  const isKey = q.t === "MCQ" ? q.a === L : q.a.includes(L);
                  let cls = ""; if (att) { if (isKey) cls = "correct"; else if (isSel && !isKey) cls = "wrong"; } else if (isSel) cls = "selected";
                  return `<button class="opt-item ${cls}" style="padding:7px 11px;" data-p1opt="${q.id}|${L}|${q.t}" ${att?"disabled":""}><span class="opt-key" style="width:22px;height:22px;font-size:11px;">${L}</span><span class="opt-body" style="font-size:13px;">${renderInline(opt)}</span></button>`;
                }).join("")}</div>`
              : `<div class="nat-box" style="margin:8px 0;padding:8px 10px;"><input type="text" class="nat-input tabular" style="margin-top:0;font-size:14px;width:200px;" data-p1nat="${q.id}" value="${escHtml(val)}" placeholder="Enter numeric value..." ${att?"disabled":""}/></div>`;
            return `<div class="cq-item">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:wrap;margin-bottom:6px;">
                <div class="q-chips"><span class="chip chip-primary chip-mono">${q.id}</span><span class="chip chip-neutral">${q.s} · ${escHtml(q.st)}</span><span class="chip ${q.t==="MSQ"?"chip-warning":"chip-neutral"}">${q.t} · ${q.m}M</span><span class="chip ${q.pred_conf==="High"?"pred-badge-high":"pred-badge-med"}">${q.pred_conf}</span></div>
                ${att ? `<span class="chip ${att.correct?"chip-success":"chip-error"}">${att.correct?"✓ Correct":"✗ Wrong"}</span>` : `<button class="btn btn-sm btn-primary" data-p1chk="${q.id}">Check</button>`}
              </div>
              <div class="q-prompt" style="font-size:13.8px;margin-bottom:6px;">${renderRich(q.q)}</div>
              ${ansUi}
              ${att ? `<div class="sol-drawer" style="margin-top:6px;padding:9px 12px;"><div><strong>Key:</strong> <code class="inline-code">${escHtml(fmtAnswerKey(q))}</code> | ${renderRich(q.sol)}</div><div class="sol-trick" style="margin-top:5px;"><strong>Why predicted:</strong> ${renderInline(q.pred_why)} | <strong>Trick:</strong> ${renderInline(q.tr)}</div></div>` : ""}
            </div>`;
          }).join("")}
          <div style="display:flex;justify-content:center;gap:10px;align-items:center;margin-top:14px;">
            <button class="btn btn-sm" id="p1PrevPg" ${pr1kPage===0?"disabled":""}>← Prev</button>
            <span class="tabular" style="font-size:12.5px;">Page ${pr1kPage+1} / ${maxPg}</span>
            <button class="btn btn-sm" id="p1NextPg" ${pr1kPage>=maxPg-1?"disabled":""}>Next →</button>
          </div>
        `;
      }
    }

    root.innerHTML = `
      <div class="page-head">
        <div>
          <h1>GATE DA 2027 Live Exam Center</h1>
          <div class="page-sub">Real TCS-iON simulator · <strong>6 disjoint 65Q / 100M Live Papers</strong> + Quick Tests + Separate <strong>1,000 Trend-Based Predictable Questions</strong></div>
        </div>
      </div>
      <div class="atlas-tabs">
        <button class="atlas-tab ${liveHubTab==="papers"?"active":""}" data-lhtab="papers">1. Live Exam Papers (6 Full + Quick)</button>
        <button class="atlas-tab ${liveHubTab==="browse1k"?"active":""}" data-lhtab="browse1k">2. Browse 1,000 Predictable Qs</button>
      </div>
      ${hubBody}
    `;

    $$("[data-lhtab]", root).forEach((b) => b.addEventListener("click", () => { liveHubTab = b.dataset.lhtab; render(); }));
    $$("[data-startpaper]", root).forEach((b) => b.addEventListener("click", () => startPaper(b.dataset.startpaper)));

    if (liveHubTab === "browse1k" && PRED_1000.length >= 1000) {
      $("#pr1kSecSel").addEventListener("change", (e) => { pr1kSec = e.target.value; pr1kPage = 0; render(); });
      $("#pr1kTypeSel").addEventListener("change", (e) => { pr1kType = e.target.value; pr1kPage = 0; render(); });
      $("#pr1kMarksSel").addEventListener("change", (e) => { pr1kMarks = e.target.value; pr1kPage = 0; render(); });
      $("#pr1kSearchInp").addEventListener("input", (e) => {
        pr1kSearch = e.target.value; pr1kPage = 0; const pos = e.target.selectionStart; render();
        const inp = $("#pr1kSearchInp"); if (inp) { inp.focus(); inp.setSelectionRange(pos, pos); }
      });
      const rst = $("#resetPr1kBtn"); if (rst) rst.addEventListener("click", () => { state.pr1kAttempts = {}; pr1kDraft = {}; saveState(); render(); });
      const pp = $("#p1PrevPg"), pn = $("#p1NextPg");
      if (pp) pp.addEventListener("click", () => { pr1kPage--; render(); window.scrollTo(0, 0); });
      if (pn) pn.addEventListener("click", () => { pr1kPage++; render(); window.scrollTo(0, 0); });
      $$("[data-p1opt]", root).forEach((b) => b.addEventListener("click", () => {
        const [qid, L, tp] = b.dataset.p1opt.split("|");
        if (tp === "MCQ") pr1kDraft[qid] = L;
        else { const cur = Array.isArray(pr1kDraft[qid]) ? [...pr1kDraft[qid]] : []; const i = cur.indexOf(L); if (i >= 0) cur.splice(i, 1); else cur.push(L); pr1kDraft[qid] = cur.sort(); }
        render();
      }));
      $$("[data-p1nat]", root).forEach((inp) => inp.addEventListener("input", (e) => { pr1kDraft[inp.dataset.p1nat] = e.target.value; }));
      $$("[data-p1chk]", root).forEach((b) => b.addEventListener("click", () => {
        const qid = b.dataset.p1chk;
        const qObj = PRED_1000.find((x) => x.id === qid);
        if (!qObj) return;
        const val = qObj.t === "NAT" ? (pr1kDraft[qid] || "") : pr1kDraft[qid];
        const res = gradeQuestion(qObj, val);
        if (!res.attempted) { alert("Select an option or enter a numeric value first."); return; }
        if (!state.pr1kAttempts) state.pr1kAttempts = {};
        state.pr1kAttempts[qid] = { userAns: val, correct: res.correct, ts: Date.now() };
        saveState(); render();
      }));
    }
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
    const closeDrawer = () => {
      $("#navRail").classList.remove("open");
      const bd = $("#navBackdrop");
      if (bd) bd.hidden = true;
    };
    $("#mobileMenuBtn").addEventListener("click", () => {
      const open = $("#navRail").classList.toggle("open");
      const bd = $("#navBackdrop");
      if (bd) bd.hidden = !open;
    });
    const navBd = $("#navBackdrop");
    if (navBd) navBd.addEventListener("click", closeDrawer);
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
    const hb = $("#healthCheckBtn");
    if (hb) hb.addEventListener("click", () => { if (window.GATE_MONITOR) window.GATE_MONITOR.openHealthModal(); });

    // v6 Command Palette, Reading Progress & Back-to-Top
    const cmdOpen = $("#cmdOpenBtn"), mobCmd = $("#mobileSearchBtn"), cmdClose = $("#cmdCloseBtn"), cmdBg = $("#cmdPalette"), cmdInp = $("#cmdInput");
    if (cmdOpen) cmdOpen.addEventListener("click", openCmdPalette);
    if (mobCmd) mobCmd.addEventListener("click", openCmdPalette);
    if (cmdClose) cmdClose.addEventListener("click", closeCmdPalette);
    if (cmdBg) cmdBg.addEventListener("click", (e) => { if (e.target === cmdBg) closeCmdPalette(); });
    if (cmdInp) {
      cmdInp.addEventListener("input", (e) => { cmdItems = buildCmdIndex(e.target.value); cmdActiveIdx = 0; renderCmdResults(); });
      cmdInp.addEventListener("keydown", (e) => {
        if (e.key === "ArrowDown") { e.preventDefault(); cmdActiveIdx = Math.min(cmdItems.length - 1, cmdActiveIdx + 1); renderCmdResults(); }
        else if (e.key === "ArrowUp") { e.preventDefault(); cmdActiveIdx = Math.max(0, cmdActiveIdx - 1); renderCmdResults(); }
        else if (e.key === "Enter") { e.preventDefault(); runCmdItem(cmdItems[cmdActiveIdx]); }
        else if (e.key === "Escape") closeCmdPalette();
      });
    }
    const bt = $("#backToTop");
    if (bt) bt.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
    if (window.addEventListener) window.addEventListener("scroll", updateReadProgress, { passive: true });

    const cw = $("#calcWidget"), ci = $("#calcInput"), co = $("#calcOut");
    $("#calcToggle").addEventListener("click", () => {
      cw.hidden = !cw.hidden;
      if (!cw.hidden) { closeDrawer(); ci.focus(); }
    });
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

    document.addEventListener("click", (e) => {
      const pill = e.target && e.target.closest && e.target.closest(".cloze-pill");
      if (pill) { pill.classList.toggle("revealed"); return; }
    });
    document.addEventListener("keydown", (e) => {
      const pill = e.target && e.target.closest && e.target.closest(".cloze-pill");
      if (pill && (e.key === "Enter" || e.key === " ")) { e.preventDefault(); pill.classList.toggle("revealed"); return; }
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        const m = $("#cmdPalette");
        if (m && m.hidden) openCmdPalette(); else closeCmdPalette();
        return;
      }
      if (e.key === "Escape") { closeCmdPalette(); closeDrawer(); return; }
      if (currentView !== "practice") return;
      const tag = (e.target.tagName || "").toLowerCase();
      if (tag === "input" || tag === "textarea" || tag === "select") return;
      const q = filteredQs[currentIdx];
      if (!q) return;
      const k = e.key.toLowerCase();
      if (k === "arrowright") goQ(currentIdx + 1);
      else if (k === "arrowleft") goQ(currentIdx - 1);
      else if (k === "h") { hintStep = (hintStep + 1) % 4; render(); }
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
    window.addEventListener("hashchange", () => { if (window.location) applyHash(window.location.hash); });
    if (window.location && window.location.protocol && window.location.protocol.startsWith("http") && navigator && navigator.serviceWorker && typeof navigator.serviceWorker.register === "function") {
      navigator.serviceWorker.register("sw.js").then((reg) => {
        if (!reg || !reg.addEventListener) return;
        reg.addEventListener("updatefound", () => {
          const nw = reg.installing;
          if (!nw) return;
          nw.addEventListener("statechange", () => {
            if (nw.state === "installed" && navigator.serviceWorker.controller && !document.getElementById("swUpdateToast")) {
              const t = document.createElement("div");
              t.id = "swUpdateToast"; t.className = "sw-toast";
              t.innerHTML = `<span>New update ready</span><button type="button" class="btn btn-sm btn-primary" id="swRefreshBtn">Refresh</button>`;
              document.body.appendChild(t);
              const rb = document.getElementById("swRefreshBtn");
              if (rb) rb.addEventListener("click", () => location.reload());
            }
          });
        });
      }).catch(() => {});
    }
    if (!applyHash(window.location && window.location.hash)) render();
  }

  init();
})();
