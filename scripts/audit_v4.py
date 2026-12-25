import json, re, os, sys
from pathlib import Path

ROOT = Path(r"c:\New folder\gate-da-2027-hub")

def check_ctrl_and_draft(text, label, errs):
    bad_ctrl = [(i, hex(ord(c))) for i, c in enumerate(text) if ord(c) < 32 and c not in "\n\t\r"]
    if bad_ctrl:
        errs.append(f"{label}: control chars found {bad_ctrl[:5]}")
    m = re.search(r"\b(TODO|FIXME|oops|WAIT|Traceback)\b|\[object ", text)
    if m:
        errs.append(f"{label}: stray draft token '{m.group(0)}' near {text[max(0,m.start()-20):m.end()+20]!r}")
    for nm in re.finditer(r"\bNaN\b", text):
        ctx = text[max(0, nm.start() - 25):nm.end() + 15]
        if not any(ok_w in ctx.lower() for ok_w in ("gradient", "shoots to", "loss", "were nan", "overflow")):
            errs.append(f"{label}: suspicious 'NaN' near {ctx!r}")

def main():
    # Parse via node to reliably inspect actual JS objects!
    import subprocess
    probe = r"""
const fs = require('fs');
const vm = require('vm');
const path = require('path');
const root = process.argv[1];
const sandbox = { window: {} };
vm.createContext(sandbox);
const secs = ['ps','la','co','pdsa','dbms','ml','ai','ga'];
for (const s of secs) vm.runInContext(fs.readFileSync(path.join(root, 'data/atlas', s+'.js'), 'utf8'), sandbox);
for (const s of secs) vm.runInContext(fs.readFileSync(path.join(root, 'data/atlas_deep', s+'.js'), 'utf8'), sandbox);
vm.runInContext(fs.readFileSync(path.join(root, 'data/ga_master.js'), 'utf8'), sandbox);
const visSrc = fs.readFileSync(path.join(root, 'assets/visuals.js'), 'utf8');
const visKinds = [...visSrc.matchAll(/^\s*V\.(\w+)\s*=/gm)].map(m => m[1]);
const atlasOrder = ['PS','LA','CO','PDSA','DBMS','ML','AI','GA'];
const atlasIds = [];
for (const c of atlasOrder) {
  for (const t of (sandbox.window.GATE_ATLAS_PARTS[c] || [])) atlasIds.push(t.id);
}
console.log(JSON.stringify({
  atlasIds,
  deepKeys: Object.keys(sandbox.window.GATE_ATLAS_DEEP || {}),
  deep: sandbox.window.GATE_ATLAS_DEEP || {},
  ga: sandbox.window.GATE_GA_MASTER || {},
  visKinds
}));
"""
    res = subprocess.run(["node", "-e", probe, str(ROOT)], capture_output=True, text=True, encoding="utf-8", check=True)
    data = json.loads(res.stdout)

    errs = []
    atlas_ids = data["atlasIds"]
    deep = data["deep"]
    vis_kinds = set(data["visKinds"])
    print(f"Atlas topics: {len(atlas_ids)} | Deep entries: {len(deep)} | Visualizers: {len(vis_kinds)}")

    missing = [tid for tid in atlas_ids if tid not in deep]
    extra = [tid for tid in deep if tid not in set(atlas_ids)]
    if missing: errs.append(f"Missing deep topics ({len(missing)}): {missing[:10]}")
    if extra: errs.append(f"Extra unmatched deep keys ({len(extra)}): {extra[:10]}")

    req_fields = ["tanglish", "career", "deepPoints", "realTime", "variations", "formulaCard"]
    for tid in atlas_ids:
        entry = deep.get(tid, {})
        for f in req_fields:
            if not entry.get(f):
                errs.append(f"{tid}: empty/missing '{f}'")
        if len(entry.get("deepPoints", [])) < 3:
            errs.append(f"{tid}: deepPoints len={len(entry.get('deepPoints', []))}")
        if len(entry.get("realTime", [])) < 2:
            errs.append(f"{tid}: realTime len={len(entry.get('realTime', []))}")
        if len(entry.get("variations", [])) < 3:
            errs.append(f"{tid}: variations len={len(entry.get('variations', []))}")
        check_ctrl_and_draft(json.dumps(entry, ensure_ascii=False), f"deep:{tid}", errs)

    # Check raw JS files for ASCII control chars too
    for p in list((ROOT / "data/atlas_deep").glob("*.js")) + [ROOT / "data/ga_master.js"]:
        raw = p.read_text(encoding="utf-8")
        check_ctrl_and_draft(raw, p.name, errs)

    ga = data["ga"]
    fs_cats = ga.get("formulaSheet", [])
    pats = ga.get("patterns", [])
    eqs = ga.get("extraQuestions", [])
    print(f"GA Master: {len(fs_cats)} formula cats | {len(pats)} patterns | {len(eqs)} extra Qs")

    for pat in pats:
        vk = pat.get("viz")
        if vk and vk not in vis_kinds:
            errs.append(f"GA pattern {pat.get('id')}: unknown viz '{vk}'")
        if not pat.get("tanglish"):
            errs.append(f"GA pattern {pat.get('id')}: missing tanglish")

    seen_ids = set()
    seen_q = set()
    type_counts = {"MCQ": 0, "MSQ": 0, "NAT": 0}
    for q in eqs:
        qid = q.get("id")
        if qid in seen_ids: errs.append(f"Dup GA extra id: {qid}")
        seen_ids.add(qid)
        qp = q.get("q", "").strip().lower()
        if qp in seen_q: errs.append(f"Dup GA extra prompt: {qid}")
        seen_q.add(qp)
        t = q.get("t")
        if t not in type_counts: errs.append(f"{qid}: invalid type {t}")
        else: type_counts[t] += 1
        if t in ("MCQ", "MSQ"):
            opts = q.get("o", [])
            if len(opts) != 4:
                errs.append(f"{qid}: expected 4 options, got {len(opts)}")
            elif len(set(o.strip().lower() for o in opts)) != 4:
                errs.append(f"{qid}: duplicate options {opts}")
            if t == "MCQ" and q.get("a") not in ("A", "B", "C", "D"):
                errs.append(f"{qid}: bad MCQ key {q.get('a')}")
            if t == "MSQ" and (not isinstance(q.get("a"), list) or not set(q.get("a")).issubset({"A","B","C","D"}) or len(q.get("a")) == 0):
                errs.append(f"{qid}: bad MSQ key {q.get('a')}")
        else:
            try: float(str(q.get("a")))
            except Exception: errs.append(f"{qid}: non-numeric NAT key {q.get('a')}")
        if not q.get("sol"): errs.append(f"{qid}: missing solution")

    print(f"GA Extra Q types: {type_counts}")
    print(f"Visualizer kinds ({len(vis_kinds)}): {sorted(vis_kinds)}")
    if errs:
        print(f"\nAUDIT FAILED ({len(errs)} issues):")
        for e in errs: print("  -", e)
        sys.exit(1)
    print("\nAUDIT v4 PASSED — ZERO ERRORS!")

if __name__ == "__main__":
    main()
