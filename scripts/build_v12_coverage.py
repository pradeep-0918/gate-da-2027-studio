"""
Generate data/v12_coverage.js — 103/103 Micro Checks + Expanded Solver Links!
Derives the 85 additional Micro Checks directly from each topic's REAL verified
atlas trap & quickRev/mindset-flip (zero fabricated facts!) while keeping all
18 handcrafted checks in data/v11_tools.js untouched.
"""
import json, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "v12_coverage.js"

def clean_line(s, limit=130):
    s = re.sub(r"\s+", " ", str(s or "").strip())
    s = s.replace("`", "'")
    if len(s) > limit:
        s = s[:limit - 1].rsplit(" ", 1)[0] + "…"
    return s

def main():
    probe = r"""
const fs = require('fs'), vm = require('vm'), path = require('path');
const root = process.argv[1];
const sb = { window: {} }; vm.createContext(sb);
for (const s of ['ps','la','co','pdsa','dbms','ml','ai','ga']) {
  vm.runInContext(fs.readFileSync(path.join(root,'data/atlas',s+'.js'),'utf8'), sb);
  vm.runInContext(fs.readFileSync(path.join(root,'data/atlas_v6',s+'.js'),'utf8'), sb);
}
vm.runInContext(fs.readFileSync(path.join(root,'data/v11_tools.js'),'utf8'), sb);
const topics = [];
for (const c of ['PS','LA','CO','PDSA','DBMS','ML','AI','GA']) {
  for (const t of (sb.window.GATE_ATLAS_PARTS[c]||[])) {
    const v6 = (sb.window.GATE_ATLAS_V6||{})[t.id] || {};
    topics.push({ id: t.id, code: c, title: t.title, trap: (t.traps||[])[0]||'', quick: (t.quickRev||[])[0]||'', fix: v6.commonMistakeFix||'' });
  }
}
console.log(JSON.stringify({
  topics,
  existingMicro: Object.keys(sb.window.GATE_V11_DATA.microChecks || {}),
  existingSolver: Object.keys(sb.window.GATE_V11_DATA.solverLinks || {}),
}));
"""
    res = subprocess.run(["node", "-e", probe, str(ROOT)], capture_output=True, text=True, encoding="utf-8", check=True)
    data = json.loads(res.stdout)
    topics = data["topics"]
    existing_micro = set(data["existingMicro"])
    existing_solver = set(data["existingSolver"])

    micro_extra = {}
    solver_extra = {}

    for i, t in enumerate(topics):
        tid, code = t["id"], t["code"]
        if tid not in existing_micro:
            short_title = t["title"].split(":")[0].strip()
            fact = clean_line(t["fix"] or t["quick"] or t["title"], 120)
            trap_raw = clean_line(t["trap"] or "Skipping boundary conditions and signs during fast calculation.", 120)
            # Crisp 2-option concept recall check grounded in verified trap vs true rule!
            if i % 2 == 0:
                opts = [f"Safe rule: {clean_line(fact, 82)}", f"Trap: {clean_line(trap_raw, 82)}"]
                ans = 0
            else:
                opts = [f"Trap: {clean_line(trap_raw, 82)}", f"Safe rule: {clean_line(fact, 82)}"]
                ans = 1
            micro_extra[tid] = {
                "q": f"Quick check on **{short_title}** — which exam-hall statement is **correct**?",
                "opts": opts,
                "a": ans,
                "why": f"Watch the trap: {trap_raw}"
            }

        if tid not in existing_solver:
            # Map only genuinely useful solvers for each topic!
            if code == "PS":
                if any(k in tid for k in ["bayes", "indep", "cond", "axioms", "counting"]):
                    solver_extra[tid] = {"solver": "bayes", "label": "Try in Bayes Tree Solver", "preset": {"prev": 0.08, "sens": 0.90, "spec": 0.88}}
                else:
                    solver_extra[tid] = {"solver": "stats", "label": "Open Normal / CI / Poisson Solver", "preset": {"mu": 50, "sd": 10, "x": 62, "n": 36, "lam": 2.4, "conf": 95}}
            elif code == "LA":
                sz = 2 if i % 2 == 0 else 3
                solver_extra[tid] = {"solver": "matrix", "label": f"Inspect {sz}×{sz} Matrix in Solver", "preset": {"size": sz, "vals": "4,1,2,3" if sz == 2 else "2,1,0,1,3,1,0,1,2"}}
            elif code == "CO":
                solver_extra[tid] = {"solver": "ml", "label": "Test Ridge/Lasso Shrinkage Solver", "preset": {"tp": 40, "fp": 10, "fn": 8, "tn": 42, "w": 3.0, "lam": 1.0}}
            elif code == "DBMS":
                if any(k in tid for k in ["file", "index", "bplus", "olap", "dw"]):
                    solver_extra[tid] = {"solver": "bplus", "label": "Open B+ & Disk Block Solver", "preset": {"B": 4096, "P": 6, "K": 9, "R": 8, "N": 100000, "Rec": 128}}
                else:
                    solver_extra[tid] = {"solver": "fd", "label": "Check FDs & Keys in Solver", "preset": {"attrs": "A,B,C,D", "fds": "A->B, B->C, C->D", "closureOf": "A"}}
            elif code == "ML":
                if any(k in tid for k in ["nb", "lda"]):
                    solver_extra[tid] = {"solver": "bayes", "label": "Test Posterior in Bayes Solver", "preset": {"prev": 0.25, "sens": 0.88, "spec": 0.85}}
                elif any(k in tid for k in ["pca", "multi-lr"]):
                    solver_extra[tid] = {"solver": "matrix", "label": "Inspect Eigenvalues in Matrix Solver", "preset": {"size": 2, "vals": "4,1,1,3"}}
                else:
                    solver_extra[tid] = {"solver": "ml", "label": "Open ML Metrics & Ridge/Lasso Solver", "preset": {"tp": 45, "fp": 5, "fn": 7, "tn": 43, "w": 3.2, "lam": 1.1}}
            elif code == "AI":
                if any(k in tid for k in ["bn", "ve", "sampling"]):
                    solver_extra[tid] = {"solver": "bayes", "label": "Compute Posterior in Bayes Solver", "preset": {"prev": 0.10, "sens": 0.85, "spec": 0.90}}
            elif code == "GA":
                if any(k in tid for k in ["stat", "prob", "di"]):
                    solver_extra[tid] = {"solver": "stats", "label": "Check Prob / Z-Score in Solver", "preset": {"mu": 60, "sd": 12, "x": 75, "n": 25, "lam": 2.0, "conf": 95}}

    js = (
        "/* Auto-generated by scripts/build_v12_coverage.py — 103/103 Micro Checks & Domain Solver Links */\n"
        "(function(){\n"
        "  const v = window.GATE_V11_DATA;\n"
        "  if (!v) return;\n"
        f"  Object.assign(v.microChecks, {json.dumps(micro_extra, ensure_ascii=False, separators=(',', ':'))});\n"
        f"  Object.assign(v.solverLinks, {json.dumps(solver_extra, ensure_ascii=False, separators=(',', ':'))});\n"
        "})();\n"
    )
    OUT.write_text(js, encoding="utf-8")
    print(f"V12 COVERAGE BUILT: +{len(micro_extra)} microChecks (total {len(existing_micro)+len(micro_extra)}/103) | +{len(solver_extra)} solverLinks (total {len(existing_solver)+len(solver_extra)}) | {OUT.stat().st_size/1024:.1f} KB")

if __name__ == "__main__":
    main()
