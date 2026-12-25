"""
GATE DA 2027 Studio v5 — Full Integrity & Quality Audit
Validates:
  1. All 103 topics in data/atlas_deep_v5/*.js (varExamples >= 5, extraPoints >= 3, checklist >= 2)
  2. data/predicted_1000.js (EXACT 1,000 Qs, section quotas, 0 overlap with 10K bank + 65Q + 1,030 CQs,
     valid options/keys/numeric NATs, 0 ctrl chars, 0 odd $, 0 draft words)
  3. data/ga_master.js v5 (16 FS cats, 52 patterns w/ valid viz & tanglish, 450 unique valid Qs)
"""
import json, re, subprocess, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def check_text(text, label, errs):
    bad_ctrl = [(i, hex(ord(c))) for i, c in enumerate(text) if ord(c) < 32 and c not in "\n\t\r"]
    if bad_ctrl:
        errs.append(f"{label}: control chars {bad_ctrl[:4]}")
    m = re.search(r"\b(TODO|FIXME|oops|WAIT|Traceback)\b|\[object ", text)
    if m:
        errs.append(f"{label}: stray token '{m.group(0)}' near {text[max(0,m.start()-20):m.end()+20]!r}")

def check_odd_dollar(text, label, errs):
    no_dd = re.sub(r"\$\$[\s\S]*?\$\$", "", text)
    cnt = no_dd.count("$")
    if cnt % 2 == 1 and "₹" not in text:
        errs.append(f"{label}: odd $ delimiter count ({cnt}) -> {text[:90]!r}")

def norm(s): return re.sub(r"\s+", " ", str(s).strip().lower())

def main():
    probe = r"""
const fs = require('fs'), vm = require('vm'), path = require('path');
const root = process.argv[1];
const sb = { window: {} }; vm.createContext(sb);
const secs = ['ps','la','co','pdsa','dbms','ml','ai','ga'];
for (const s of secs) {
  vm.runInContext(fs.readFileSync(path.join(root,'data/atlas',s+'.js'),'utf8'), sb);
  vm.runInContext(fs.readFileSync(path.join(root,'data/atlas_deep',s+'.js'),'utf8'), sb);
  vm.runInContext(fs.readFileSync(path.join(root,'data/atlas_deep_v5',s+'.js'),'utf8'), sb);
  vm.runInContext(fs.readFileSync(path.join(root,'data/bank',s+'.js'),'utf8'), sb);
}
vm.runInContext(fs.readFileSync(path.join(root,'data/ga_master.js'),'utf8'), sb);
vm.runInContext(fs.readFileSync(path.join(root,'data/predicted_2027.js'),'utf8'), sb);
vm.runInContext(fs.readFileSync(path.join(root,'data/predicted_1000.js'),'utf8'), sb);
vm.runInContext(fs.readFileSync(path.join(root,'data/concept_questions.js'),'utf8'), sb);
const visSrc = fs.readFileSync(path.join(root,'assets/visuals.js'),'utf8');
const visKinds = [...visSrc.matchAll(/^\s*V\.(\w+)\s*=/gm)].map(m => m[1]);
const atlasIds = [];
for (const c of ['PS','LA','CO','PDSA','DBMS','ML','AI','GA'])
  for (const t of (sb.window.GATE_ATLAS_PARTS[c]||[])) atlasIds.push(t.id);
const existingPrompts = [];
for (const arr of Object.values(sb.window.GATE_BANK_PARTS||{})) for (const q of arr) existingPrompts.push(q.q);
for (const q of (sb.window.GATE_PREDICTED_2027||[])) existingPrompts.push(q.q);
for (const arr of Object.values(sb.window.GATE_CONCEPT_QS||{})) for (const q of arr) existingPrompts.push(q.q);
console.log(JSON.stringify({
  atlasIds,
  extra: sb.window.GATE_ATLAS_EXTRA || {},
  ga: sb.window.GATE_GA_MASTER || {},
  p1k: sb.window.GATE_PREDICTED_1000 || [],
  existingPrompts,
  visKinds
}));
"""
    res = subprocess.run(["node", "-e", probe, str(ROOT)], capture_output=True, text=True, encoding="utf-8", check=True)
    data = json.loads(res.stdout)
    errs = []
    vis = set(data["visKinds"])

    # 1. Atlas Deep v5
    atlas_ids = data["atlasIds"]
    extra = data["extra"]
    total_vex = 0
    for tid in atlas_ids:
        if tid not in extra:
            errs.append(f"atlas_deep_v5 missing topic: {tid}")
            continue
        e = extra[tid]
        vex = e.get("varExamples", [])
        total_vex += len(vex)
        if len(vex) < 5: errs.append(f"{tid}: varExamples={len(vex)} < 5")
        if len(e.get("extraPoints", [])) < 3: errs.append(f"{tid}: extraPoints < 3")
        if len(e.get("checklist", [])) < 2: errs.append(f"{tid}: checklist < 2")
        for pair in vex:
            if len(pair) != 2 or not pair[0] or not pair[1]:
                errs.append(f"{tid}: bad varExample pair {pair}")
            check_odd_dollar(pair[1], f"v5:{tid}", errs)
        check_text(json.dumps(e, ensure_ascii=False), f"v5:{tid}", errs)
    print(f"Atlas Deep v5: {len(extra)}/{len(atlas_ids)} topics | {total_vex} variation-matched worked examples")

    # 2. Predicted 1,000
    p1k = data["p1k"]
    existing = set(norm(p) for p in data["existingPrompts"])
    expected_secs = {"PS": 190, "PDSA": 150, "ML": 150, "DBMS": 140, "LA": 100, "AI": 70, "CO": 50, "GA": 150}
    if len(p1k) != 1000:
        errs.append(f"predicted_1000 count={len(p1k)} != 1000")
    by_sec = Counter(q.get("s") for q in p1k)
    if dict(by_sec) != expected_secs:
        errs.append(f"predicted_1000 section counts {dict(by_sec)} != {expected_secs}")
    seen_ids = set(); seen_q = set()
    for q in p1k:
        qid = q.get("id")
        if qid in seen_ids: errs.append(f"P1K dup id: {qid}")
        seen_ids.add(qid)
        nq = norm(q.get("q", ""))
        if nq in existing: errs.append(f"P1K overlaps existing bank: {qid}")
        if nq in seen_q: errs.append(f"P1K dup prompt: {qid}")
        seen_q.add(nq)
        t = q.get("t")
        if t in ("MCQ", "MSQ"):
            opts = q.get("o", [])
            if len(opts) != 4 or len(set(norm(x) for x in opts)) != 4:
                errs.append(f"P1K {qid}: invalid options {opts}")
            if t == "MCQ" and q.get("a") not in ("A","B","C","D"):
                errs.append(f"P1K {qid}: bad MCQ key {q.get('a')}")
            if t == "MSQ" and (not isinstance(q.get("a"), list) or not q.get("a") or not set(q["a"]).issubset({"A","B","C","D"})):
                errs.append(f"P1K {qid}: bad MSQ key {q.get('a')}")
        else:
            try: float(str(q.get("a")))
            except Exception: errs.append(f"P1K {qid}: non-numeric NAT {q.get('a')}")
        check_odd_dollar(q.get("q",""), f"P1K:{qid}:q", errs)
        check_odd_dollar(q.get("sol",""), f"P1K:{qid}:sol", errs)
        check_text(json.dumps(q, ensure_ascii=False), f"P1K:{qid}", errs)

    # Check 6 disjoint full 65Q/100M live papers possible
    b = Counter((q["s"]=="GA", q["m"], q["t"]) for q in p1k)
    print(f"Predicted 1,000: {len(p1k)} unique Qs | Core buckets: 1M MCQ={b[(False,1,'MCQ')]}, 1M MSQ={b[(False,1,'MSQ')]}, 1M NAT={b[(False,1,'NAT')]}, 2M MCQ={b[(False,2,'MCQ')]}, 2M MSQ={b[(False,2,'MSQ')]}, 2M NAT={b[(False,2,'NAT')]} | GA: 1M={b[(True,1,'MCQ')]}, 2M={b[(True,2,'MCQ')]}")
    if b[(False,1,"MCQ")] < 60 or b[(False,1,"MSQ")] < 30 or b[(False,1,"NAT")] < 35 or b[(False,2,"MCQ")] < 55 or b[(False,2,"MSQ")] < 40 or b[(False,2,"NAT")] < 55 or b[(True,1,"MCQ")] < 25 or b[(True,2,"MCQ")] < 25:
        errs.append("Insufficient bucket counts for 5 disjoint 65Q/100M live papers!")

    # 3. GA Master v5
    ga = data["ga"]
    fs = ga.get("formulaSheet", [])
    pats = ga.get("patterns", [])
    eqs = ga.get("extraQuestions", [])
    if len(fs) != 16: errs.append(f"GA FS cats={len(fs)} != 16")
    if len(pats) != 52: errs.append(f"GA patterns={len(pats)} != 52")
    if len(eqs) != 450: errs.append(f"GA extraQuestions={len(eqs)} != 450")
    for p in pats:
        if p.get("viz") not in vis: errs.append(f"GA pat {p.get('id')} unknown viz {p.get('viz')}")
        if not p.get("tanglish"): errs.append(f"GA pat {p.get('id')} missing tanglish")
    seen_gx = set()
    for q in eqs:
        nq = norm(q.get("q",""))
        if nq in seen_gx: errs.append(f"GA extra dup: {q.get('id')}")
        seen_gx.add(nq)
        check_odd_dollar(q.get("q",""), f"GAX:{q.get('id')}", errs)
    check_text(json.dumps(ga, ensure_ascii=False), "GA_MASTER", errs)
    print(f"GA Master v5: {len(fs)} FS cats | {len(pats)} patterns | {len(eqs)} unique extra Qs")

    # 4. Raw JS file control char scan
    for p in list((ROOT / "data/atlas_deep_v5").glob("*.js")) + [ROOT / "data/predicted_1000.js", ROOT / "data/ga_master.js"]:
        check_text(p.read_text(encoding="utf-8"), p.name, errs)

    if errs:
        print(f"\nAUDIT v5 FAILED ({len(errs)} issues):")
        for e in errs[:25]: print("  -", e)
        sys.exit(1)
    print("\nAUDIT v5 PASSED 100% — ZERO ERRORS!")

if __name__ == "__main__":
    main()
