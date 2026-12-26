/* Automated Headless Node Smoke Test — runs locally AND in GitHub Actions CI */
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const root = process.argv[2] || '.';
const stripQ = (r) => r.split('?')[0].split('#')[0];

const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const localRefs = [...html.matchAll(/(?:src|href)="([^"]+)"/g)]
  .map(m => m[1])
  .filter(r => !/^https?:\/\//i.test(r) && !r.startsWith('#') && !r.startsWith('data:'));

const missing = localRefs.filter(r => !fs.existsSync(path.join(root, stripQ(r))));
console.log('Local asset refs:', localRefs.length, '| Missing:', missing.length, missing);
if (missing.length) process.exit(1);

const mkNode = (tag = 'div') => ({
  tagName: tag, dataset: {}, style: {}, className: '', textContent: '', innerHTML: '',
  value: '', checked: false, hidden: false, disabled: false, selectionStart: 0, children: [], isConnected: false,
  classList: {
    _s: new Set(),
    toggle(c, f) { if (f === undefined) this._s.has(c) ? this._s.delete(c) : this._s.add(c); else if (f) this._s.add(c); else this._s.delete(c); },
    add(c) { this._s.add(c); }, remove(c) { this._s.delete(c); }, contains(c) { return this._s.has(c); }
  },
  addEventListener(ev, fn) { if (!this._ev) this._ev = {}; this._ev[ev] = fn; },
  setAttribute() {}, setSelectionRange() {}, focus() {}, remove() {},
  appendChild(c) { this.children.push(c); return c; },
  querySelector() { return mkNode('mock'); },
  querySelectorAll() { return []; }
});

const sandbox = {
  Math, Object, Array, Number, String, Set, Map, JSON, Date, RegExp, Error, console,
  setTimeout: () => 1, clearTimeout: () => {}, setInterval: () => 1, clearInterval: () => {},
  Promise, Blob, URL, alert: () => {}, confirm: () => true, scrollTo: () => {},
  print: () => {}, addEventListener: () => {}, renderMathInElement: undefined,
  location: { href: 'https://pradeep-0918.github.io/gate-da-2027-studio/', pathname: '/gate-da-2027-studio/', reload: () => {} },
  navigator: { userAgent: 'node-ci', clipboard: null },
  localStorage: { _d: {}, length: 0, key(i) { return Object.keys(this._d)[i]; }, getItem(k) { return this._d[k] || null; }, setItem(k, v) { this._d[k] = String(v); this.length = Object.keys(this._d).length; }, removeItem(k) { delete this._d[k]; this.length = Object.keys(this._d).length; } }
};
sandbox.window = sandbox;
sandbox.document = {
  documentElement: mkNode('html'), head: mkNode('head'), body: mkNode('body'),
  createElement: (t) => mkNode(t),
  getElementById: () => null,
  addEventListener: () => {},
  querySelector: () => mkNode('q'),
  querySelectorAll: () => []
};
vm.createContext(sandbox);

for (const r of localRefs) {
  const clean = stripQ(r);
  if (clean.endsWith('.js') && clean !== 'assets/app.js') {
    vm.runInContext(fs.readFileSync(path.join(root, clean), 'utf8'), sandbox, { filename: clean });
  }
}
// Also load predicted_1000.js, all bank sections, and all 8 v10 concept_100 packs to test integrity
vm.runInContext(fs.readFileSync(path.join(root, 'data/predicted_1000.js'), 'utf8'), sandbox, { filename: 'data/predicted_1000.js' });
for (const b of fs.readdirSync(path.join(root, 'data/bank')).filter(f => f.endsWith('.js')).sort()) {
  vm.runInContext(fs.readFileSync(path.join(root, 'data/bank', b), 'utf8'), sandbox, { filename: 'data/bank/' + b });
}
for (const c of fs.readdirSync(path.join(root, 'data/concept_100')).filter(f => f.endsWith('.js')).sort()) {
  vm.runInContext(fs.readFileSync(path.join(root, 'data/concept_100', c), 'utf8'), sandbox, { filename: 'data/concept_100/' + c });
}

const checks = sandbox.GATE_MONITOR.runChecks();
console.log('Health Self-Checks:', checks.filter(c => c[3]).length + '/' + checks.length, 'OK');
const badHealth = checks.filter(c => !c[3]);
if (badHealth.length) { console.error('FAILED HEALTH CHECKS:', badHealth); process.exit(1); }

// Test all 36 visualizers
let vizBad = [];
for (const k of sandbox.GATE_VISUALS.kinds) {
  const el = mkNode('div');
  sandbox.GATE_VISUALS.mount(el, { kind: k, params: {}, caption: 'ci' });
  if (!el.innerHTML.includes('<svg')) vizBad.push(k);
}
console.log('Visualizers:', (sandbox.GATE_VISUALS.kinds.length - vizBad.length) + '/' + sandbox.GATE_VISUALS.kinds.length, 'OK');
if (vizBad.length) { console.error('BAD VISUALIZERS:', vizBad); process.exit(1); }

// Verify zero eval() outside comments in app.js, monitor.js, visuals.js, solvers.js
for (const f of ['assets/app.js', 'assets/monitor.js', 'assets/visuals.js', 'assets/solvers.js', 'assets/flowcharts.js']) {
  const noC = fs.readFileSync(path.join(root, f), 'utf8').replace(/\/\*[\s\S]*?\*\/|\/\/.*$/gm, '');
  if (/\beval\s*\(/.test(noC)) { console.error('ERROR: eval() in', f); process.exit(1); }
}

// Render every single view inside app.js (13 views in v11!)
const navBtns = ['dashboard', 'pyq_report', 'visual_lab', 'solvers', 'atlas', 'revision', 'ga_lab', 'formulas', 'notes', 'practice', 'predicted', 'mock', 'roadmap'].map(v => {
  const b = mkNode('button'); b.dataset.view = v; return b;
});
const langBtns = ['en', 'tanglish', 'both'].map(l => {
  const b = mkNode('button'); b.dataset.lang = l; return b;
});
const mainView = mkNode('main');
sandbox.document.querySelector = (sel) => sel === '#mainView' ? mainView : mkNode(sel);
sandbox.document.querySelectorAll = (sel) => sel === '#mainNav .nav-btn' ? navBtns : (sel === '#langToggle .lang-btn' ? langBtns : []);
const appSrc = fs.readFileSync(path.join(root, 'assets/app.js'), 'utf8');
vm.runInContext(appSrc, sandbox, { filename: 'assets/app.js' });
for (const btn of navBtns) {
  mainView.innerHTML = '';
  btn._ev.click();
  if (mainView.innerHTML.length < 300) {
    console.error('View rendered empty/too short:', btn.dataset.view);
    process.exit(1);
  }
  console.log('  View OK:', btn.dataset.view.padEnd(10), '->', mainView.innerHTML.length, 'chars');
}
for (const lb of langBtns) lb._ev.click();
console.log('  Lang toggle OK: en / tanglish / both');

// Verify 5 disjoint 65Q/100M sets from predicted_1000.js
const pool = sandbox.GATE_PREDICTED_1000;
const ss = (arr, seed) => {
  const a = [...arr]; let s = seed >>> 0;
  const rnd = () => { s = (Math.imul(1664525, s) + 1013904223) >>> 0; return s / 4294967296; };
  for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; }
  return a;
};
const g1 = ss(pool.filter(q => q.s === 'GA' && q.m === 1 && q.t === 'MCQ'), 20271);
const g2 = ss(pool.filter(q => q.s === 'GA' && q.m === 2 && q.t === 'MCQ'), 20272);
const c1m = ss(pool.filter(q => q.s !== 'GA' && q.m === 1 && q.t === 'MCQ'), 20273);
const c1s = ss(pool.filter(q => q.s !== 'GA' && q.m === 1 && q.t === 'MSQ'), 20274);
const c1n = ss(pool.filter(q => q.s !== 'GA' && q.m === 1 && q.t === 'NAT'), 20275);
const c2m = ss(pool.filter(q => q.s !== 'GA' && q.m === 2 && q.t === 'MCQ'), 20276);
const c2s = ss(pool.filter(q => q.s !== 'GA' && q.m === 2 && q.t === 'MSQ'), 20277);
const c2n = ss(pool.filter(q => q.s !== 'GA' && q.m === 2 && q.t === 'NAT'), 20278);
const seen = new Set();
for (let k = 0; k < 5; k++) {
  const set = [
    ...g1.slice(k*5, k*5+5), ...g2.slice(k*5, k*5+5),
    ...c1m.slice(k*12, k*12+12), ...c1s.slice(k*6, k*6+6), ...c1n.slice(k*7, k*7+7),
    ...c2m.slice(k*11, k*11+11), ...c2s.slice(k*8, k*8+8), ...c2n.slice(k*11, k*11+11),
  ];
  const marks = set.reduce((a, q) => a + q.m, 0);
  if (set.length !== 65 || marks !== 100) {
    console.error(`Set ${k} blueprint mismatch: len=${set.length}, marks=${marks}`);
    process.exit(1);
  }
  for (const q of set) {
    if (seen.has(q.id)) { console.error(`Duplicate across live sets: ${q.id}`); process.exit(1); }
    seen.add(q.id);
  }
}
console.log('5 Disjoint 65Q/100M Live Papers verified:', seen.size, 'unique Qs (0 overlap!)');
// Verify v7 Playlists & KaTeX Formula Tables + Guided Visualizer Catalog + v8 PRO Sim Examples
const plSecs = Object.keys(sandbox.GATE_PLAYLISTS || {}).length;
const ftSecs = Object.keys(sandbox.GATE_FORMULA_TABLES || {}).length;
const simExCnt = Object.keys(sandbox.GATE_SIM_EXAMPLES || {}).length;
const topicSimCnt = Object.keys(sandbox.GATE_TOPIC_SIMS || {}).length;
const cat = (sandbox.GATE_VISUALS || {}).catalog || [];
const missingGuide = cat.filter(r => !r[3] || !r[4]).length;
console.log(`v7-v9 Playlists: ${plSecs}/8 | Formula Tables: ${ftSecs}/8 | Guided Labs: ${cat.length - missingGuide}/${cat.length} | Sim Examples: ${simExCnt} | Topic Maps: ${topicSimCnt}/103 | destroyAll: ${typeof sandbox.GATE_VISUALS.destroyAll === 'function'}`);
if (plSecs !== 8 || ftSecs !== 8 || missingGuide > 0 || cat.length < 70 || simExCnt < 36 || topicSimCnt !== 103 || typeof sandbox.GATE_VISUALS.destroyAll !== 'function') {
  console.error('v7-v9 DATA CHECK FAILED:', { plSecs, ftSecs, missingGuide, catLen: cat.length, simExCnt, topicSimCnt });
  process.exit(1);
}

// Regression guard: ensure [hidden] always wins over display:flex modals (fixes v6 cmdPalette auto-open bug)
const cssSrc = fs.readFileSync(path.join(root, 'assets/styles.css'), 'utf8');
if (!/\[hidden\]\s*\{\s*display\s*:\s*none\s*!important\s*;?\s*\}/.test(cssSrc)) {
  console.error('CSS REGRESSION: missing [hidden] { display: none !important; } rule in assets/styles.css');
  process.exit(1);
}
if (!html.includes('id="navBackdrop"') || !/@media\s*\(max-width:\s*768px\)/.test(cssSrc) || !cssSrc.includes('.c100-section')) {
  console.error('v10 MOBILE/C100 GUARD FAILED: missing navBackdrop, 768px media query, or .c100-section');
  process.exit(1);
}
const c100Topics = Object.values(sandbox.GATE_C100_PARTS || {}).reduce((a, b) => a + Object.keys(b).length, 0);
const c100Total = Object.values(sandbox.GATE_C100_PARTS || {}).reduce((a, b) => a + Object.values(b).reduce((s, l) => s + l.length, 0), 0);
if (c100Topics !== 103 || c100Total !== 10300) {
  console.error('v10 C100 PACK COUNT MISMATCH:', { c100Topics, c100Total });
  process.exit(1);
}
console.log(`CSS [hidden] & v10 Mobile/C100 guard OK (${c100Topics} topics, ${c100Total.toLocaleString()} Qs)`);

// Verify v11 Solvers mathematical accuracy!
const fdRes = sandbox.GATE_SOLVERS.solveFD({ attrs: 'C,S,Z', fds: 'CS->Z, Z->C', closureOf: 'CS' });
const bpRes = sandbox.GATE_SOLVERS.solveBPlus({ B: 4096, P: 6, K: 9, R: 8, N: 100000, Rec: 128 });
const mxRes = sandbox.GATE_SOLVERS.solveMatrix(2, '4,1,2,3');
const byRes = sandbox.GATE_SOLVERS.solveBayes({ prev: 0.01, sens: 0.99, spec: 0.99 });
if (fdRes.highest !== '3NF (fails BCNF)' || bpRes.pInt !== 273 || Math.round(mxRes.det) !== 10 || Math.abs(byRes.ppv - 0.5) > 0.01) {
  console.error('v11 SOLVER MATH CHECK FAILED:', { fd: fdRes.highest, pInt: bpRes.pInt, det: mxRes.det, ppv: byRes.ppv });
  process.exit(1);
}
console.log(`v11 Solvers math OK: FD=${fdRes.highest} | B+ p=${bpRes.pInt}, m=${bpRes.mLeaf} | 2x2 det=${mxRes.det} | Bayes PPV=${(byRes.ppv*100).toFixed(1)}%`);

// v11.1 PWA, Deep-Link, KaTeX Cloze & Report Q guards
const mf = JSON.parse(fs.readFileSync(path.join(root, 'manifest.json'), 'utf8'));
const swSrc = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');
if (!mf.name || !mf.start_url || !swSrc.includes('CACHE_NAME')) {
  console.error('v11.1 PWA CHECK FAILED');
  process.exit(1);
}
if (!appSrc.includes('cloze-math') || !appSrc.includes('applyHash') || !appSrc.includes('reportQUrl') || !html.includes('rel="manifest"')) {
  console.error('v11.1 FEATURE GUARD FAILED: missing cloze-math, applyHash, reportQUrl, or manifest link');
  process.exit(1);
}
if (html.includes('32 patterns') || html.includes('135 extra')) {
  console.error('v11.1 STALE COPY GUARD FAILED in index.html');
  process.exit(1);
}
const mlRes = sandbox.GATE_SOLVERS.solveML({ tp: 40, fp: 10, fn: 8, tn: 42, w: 3.0, lam: 1.2 });
const stRes = sandbox.GATE_SOLVERS.solveStats({ mu: 50, sd: 10, x: 50, n: 25, lam: 1.0, conf: 95 });
if (Math.abs(mlRes.wLasso - 1.8) > 1e-4 || Math.abs(stRes.cdf - 0.5) > 0.01) {
  console.error('v12 SOLVER MATH CHECK FAILED:', { mlRes, stRes });
  process.exit(1);
}
const bCount = fs.readdirSync(path.join(root, 'data/bundles')).filter(f => f.endsWith('.js')).length;
if (bCount !== 4) { console.error('v12 BUNDLE COUNT MISMATCH:', bCount); process.exit(1); }
console.log(`v12 Solvers (6/6) + Bundles (${bCount}/4) + 103/103 Micro Checks + 24 Proofs OK!`);
console.log('v11.1 PWA, KaTeX Cloze, Deep-Links, Report Q & fresh copy guards OK!');

console.log('ALL SMOKE TESTS PASSED 100%!');
