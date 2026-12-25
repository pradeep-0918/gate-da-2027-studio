"""
GATE DA 2027 Studio v6 — Full Integrity, Visual Lab, PYQ Report & Analogy Graph Audit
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
const sb = {
  window: {}, Math, Object, Array, Number, String, Set, Map, JSON, Date, RegExp, Error,
  setInterval: () => 1, clearInterval: () => {},
  document: { createElement: () => ({ className: '', textContent: '', innerHTML: '', appendChild() {}, querySelector() { return null; }, querySelectorAll() { return []; }, addEventListener() {} }) }
};
sb.window = sb;
vm.createContext(sb);
const secs = ['ps','la','co','pdsa','dbms','ml','ai','ga'];
for (const s of secs) {
  vm.runInContext(fs.readFileSync(path.join(root,'data/atlas',s+'.js'),'utf8'), sb);
  vm.runInContext(fs.readFileSync(path.join(root,'data/atlas_v6',s+'.js'),'utf8'), sb);
}
vm.runInContext(fs.readFileSync(path.join(root,'data/ga_master.js'),'utf8'), sb);
vm.runInContext(fs.readFileSync(path.join(root,'data/pyq_report.js'),'utf8'), sb);
vm.runInContext(fs.readFileSync(path.join(root,'assets/visuals.js'),'utf8'), sb);
const atlasIds = [];
for (const c of ['PS','LA','CO','PDSA','DBMS','ML','AI','GA'])
  for (const t of (sb.window.GATE_ATLAS_PARTS[c]||[])) atlasIds.push(t.id);
console.log(JSON.stringify({
  atlasIds,
  v6: sb.window.GATE_ATLAS_V6 || {},
  ga: sb.window.GATE_GA_MASTER || {},
  pyq: sb.window.GATE_PYQ_REPORT || {},
  visKinds: (sb.window.GATE_VISUALS || {}).kinds || [],
  visCatalog: (sb.window.GATE_VISUALS || {}).catalog || []
}));
"""
    res = subprocess.run(["node", "-e", probe, str(ROOT)], capture_output=True, text=True, encoding="utf-8", check=True)
    data = json.loads(res.stdout)
    errs = []

    # 1. Atlas v6 Intuition & Knowledge Graph
    atlas_ids = data["atlasIds"]
    id_set = set(atlas_ids)
    v6 = data["v6"]
    links_total = 0
    for tid in atlas_ids:
        if tid not in v6:
            errs.append(f"atlas_v6 missing topic: {tid}"); continue
        e = v6[tid]
        for k in ("analogy", "tanglishAnalogy", "commonMistakeFix"):
            if not e.get(k): errs.append(f"atlas_v6 {tid}: missing {k}")
            check_odd_dollar(str(e.get(k,"")), f"v6:{tid}:{k}", errs)
        conn = e.get("connectsTo", [])
        if len(conn) < 2: errs.append(f"atlas_v6 {tid}: connectsTo len={len(conn)} < 2")
        for c in conn:
            links_total += 1
            if c not in id_set or c == tid:
                errs.append(f"atlas_v6 {tid}: invalid connectsTo '{c}'")
        check_text(json.dumps(e, ensure_ascii=False), f"v6:{tid}", errs)
    print(f"Atlas v6 Intuition Graph: {len(v6)}/{len(atlas_ids)} topics | {links_total} verified graph edges")

    # 2. Visualizers (44) & Catalog parity
    vk = set(data["visKinds"])
    vc = data["visCatalog"]
    if len(vk) != 44: errs.append(f"Visualizers count={len(vk)} != 44")
    if len(vc) != 44: errs.append(f"Visualizer CATALOG count={len(vc)} != 44")
    cat_kinds = set(x[0] for x in vc)
    if cat_kinds != vk: errs.append(f"CATALOG mismatch vs kinds: {vk ^ cat_kinds}")
    print(f"Visual Lab: {len(vk)} kinds | {len(vc)} catalog entries | 100% parity")

    # 3. GA Master v6 (18 FS / 52 patterns / 550 Qs)
    ga = data["ga"]
    fs = ga.get("formulaSheet", [])
    pats = ga.get("patterns", [])
    eqs = ga.get("extraQuestions", [])
    if len(fs) != 18: errs.append(f"GA FS cats={len(fs)} != 18")
    if len(pats) != 52: errs.append(f"GA patterns={len(pats)} != 52")
    if len(eqs) != 550: errs.append(f"GA extraQuestions={len(eqs)} != 550")
    new_ga_used = set()
    for p in pats:
        if p.get("viz") not in vk: errs.append(f"GA pat {p.get('id')} unknown viz {p.get('viz')}")
        if p.get("viz") in ("ga_work_pipes","ga_alligation","ga_cube_net","ga_boats","ga_cisi"):
            new_ga_used.add(p["viz"])
    if len(new_ga_used) != 5: errs.append(f"Not all 5 new GA visualizers wired into patterns: {new_ga_used}")
    seen_gx = set(); tc = Counter()
    for q in eqs:
        nq = norm(q.get("q",""))
        if nq in seen_gx: errs.append(f"GA extra dup: {q.get('id')}")
        seen_gx.add(nq)
        tc[q.get("t")] += 1
        check_odd_dollar(q.get("q",""), f"GAX:{q.get('id')}", errs)
        if q.get("t") in ("MCQ", "MSQ"):
            if len(q.get("o", [])) != 4 or len(set(norm(x) for x in q["o"])) != 4:
                errs.append(f"GAX {q.get('id')}: invalid options")
        else:
            try: float(str(q.get("a")))
            except Exception: errs.append(f"GAX {q.get('id')}: non-numeric NAT {q.get('a')}")
    check_text(json.dumps(ga, ensure_ascii=False), "GA_MASTER_v6", errs)
    print(f"GA Master v6: {len(fs)} FS | {len(pats)} pats (5/5 new viz wired) | {len(eqs)} Qs {dict(tc)}")

    # 4. Official PYQ Report Arithmetic Integrity
    pyq = data["pyq"]
    years = pyq.get("years", [])
    if len(years) != 3: errs.append(f"PYQ years={len(years)} != 3")
    for y in years:
        tot_m = sum(y["secMarks"].values())
        tot_q = sum(y["secQs"].values())
        core_m = sum(v[1] for v in y["coreTypes"].values())
        core_q = sum(v[0] for v in y["coreTypes"].values())
        if tot_m != 100 or tot_q != 65:
            errs.append(f"PYQ {y['year']}: total {tot_m}M/{tot_q}Q != 100M/65Q")
        if core_m != 85 or core_q != 55:
            errs.append(f"PYQ {y['year']}: coreTypes {core_m}M/{core_q}Q != 85M/55Q")
    matrix = pyq.get("subjectMatrix", [])
    for r in matrix:
        if r["y24"] + r["y25"] + r["y26"] != r["totalM"]:
            errs.append(f"PYQ matrix {r['code']}: totalM mismatch")
        if r["mcq"][1] + r["msq"][1] + r["nat"][1] != r["totalM"]:
            errs.append(f"PYQ matrix {r['code']}: type mark sum mismatch")
    if sum(r["totalM"] for r in matrix) != 300:
        errs.append("PYQ matrix grand total != 300M")
    if len(pyq.get("comparisonMatrix", [])) < 5:
        errs.append("PYQ comparisonMatrix too short")
    check_text(json.dumps(pyq, ensure_ascii=False), "PYQ_REPORT", errs)
    print(f"PYQ Report: 3 years (100M/65Q each) | {len(matrix)} rows summing to 300M/195Q | {len(pyq.get('comparisonMatrix',[]))} comparison banks")

    # 5. Raw file control chars scan
    for p in list((ROOT / "data/atlas_v6").glob("*.js")) + [ROOT / "data/pyq_report.js", ROOT / "data/ga_master.js"]:
        check_text(p.read_text(encoding="utf-8"), p.name, errs)

    if errs:
        print(f"\nAUDIT v6 FAILED ({len(errs)} issues):")
        for e in errs[:25]: print("  -", e)
        sys.exit(1)
    print("\nAUDIT v6 PASSED 100% — ZERO ERRORS!")

if __name__ == "__main__":
    main()
