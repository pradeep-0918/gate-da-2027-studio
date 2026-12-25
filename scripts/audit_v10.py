"""Audit v10: verify all 103 topics x 100 solved Q&As = 10,300 unique valid Qs in data/concept_100/."""
import json, math, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def norm(s):
    return re.sub(r"\s+", " ", str(s).strip().lower())

def main():
    probe = r"""
const fs = require('fs'), vm = require('vm'), path = require('path');
const root = process.argv[1];
const sb = { window: {} };
vm.createContext(sb);
const secs = ['ps','la','co','pdsa','dbms','ml','ai','ga'];
for (const s of secs) {
  vm.runInContext(fs.readFileSync(path.join(root, 'data/atlas', s + '.js'), 'utf8'), sb);
  vm.runInContext(fs.readFileSync(path.join(root, 'data/concept_100', s + '.js'), 'utf8'), sb);
}
const atlas = {};
for (const c of ['PS','LA','CO','PDSA','DBMS','ML','AI','GA']) {
  atlas[c] = (sb.window.GATE_ATLAS_PARTS[c] || []).map(t => t.id);
}
console.log(JSON.stringify({ atlas, c100: sb.window.GATE_C100_PARTS || {} }));
"""
    res = subprocess.run(["node", "-e", probe, str(ROOT)], capture_output=True, text=True, encoding="utf-8", check=True)
    data = json.loads(res.stdout)
    atlas = data["atlas"]
    c100 = data["c100"]

    bad = []
    seen_ids = set()
    total = 0
    types = {"MCQ": 0, "MSQ": 0, "NAT": 0}
    marks = {1: 0, 2: 0}
    set_tags = {}
    bad_word_re = re.compile(r"\b(?:TODO|FIXME|oops|WAIT|Traceback|NaN|undefined)\b")

    expected_topics = sum(len(v) for v in atlas.values())
    found_topics = 0

    for code, tids in atlas.items():
        bucket = c100.get(code)
        if not isinstance(bucket, dict):
            bad.append(f"Missing section bucket: {code}")
            continue
        extra_tids = set(bucket.keys()) - set(tids)
        if extra_tids:
            bad.append(f"{code}: unexpected extra topics {sorted(extra_tids)}")
        for tid in tids:
            qs = bucket.get(tid)
            if not isinstance(qs, list):
                bad.append(f"{code}/{tid}: missing list")
                continue
            found_topics += 1
            if len(qs) != 100:
                bad.append(f"{tid}: expected 100 Qs, got {len(qs)}")
            seen_prompts = set()
            tag_cnt = 0
            for i, q in enumerate(qs):
                total += 1
                qid = q.get("id", "")
                if not qid or qid in seen_ids:
                    bad.append(f"{tid}[{i}]: dup/empty id {qid!r}")
                seen_ids.add(qid)

                t = q.get("t")
                m = q.get("m")
                if t not in types:
                    bad.append(f"{qid}: invalid type {t!r}")
                else:
                    types[t] += 1
                if m not in marks:
                    bad.append(f"{qid}: invalid marks {m!r}")
                else:
                    marks[m] += 1

                prompt = str(q.get("q", ""))
                sol = str(q.get("sol", ""))
                ang = str(q.get("ang", ""))
                tr = str(q.get("tr", ""))
                if "*(Set #" in prompt:
                    tag_cnt += 1
                np = norm(prompt)
                if not np or np in seen_prompts:
                    bad.append(f"{qid}: empty/dup prompt")
                seen_prompts.add(np)
                if not sol.strip():
                    bad.append(f"{qid}: empty solution")
                if not ang.strip():
                    bad.append(f"{qid}: empty angle")
                if not tr.strip():
                    bad.append(f"{qid}: empty trick")

                opts = q.get("o", [])
                ans = q.get("a")
                if t == "MCQ":
                    if not isinstance(opts, list) or len(opts) != 4 or len(set(map(str, opts))) != 4:
                        bad.append(f"{qid}: bad MCQ options")
                    if ans not in ("A", "B", "C", "D"):
                        bad.append(f"{qid}: bad MCQ key {ans!r}")
                elif t == "MSQ":
                    if not isinstance(opts, list) or len(opts) != 4 or len(set(map(str, opts))) != 4:
                        bad.append(f"{qid}: bad MSQ options")
                    if not isinstance(ans, list) or not ans or any(x not in ("A", "B", "C", "D") for x in ans) or ans != sorted(set(ans)):
                        bad.append(f"{qid}: bad MSQ key {ans!r}")
                elif t == "NAT":
                    try:
                        val = float(str(ans).strip())
                        if not math.isfinite(val):
                            raise ValueError("non-finite")
                    except Exception:
                        bad.append(f"{qid}: non-numeric NAT answer {ans!r}")

                for field_name, val in [("q", prompt), ("sol", sol), ("ang", ang), ("tr", tr)] + [(f"o{oi}", str(ov)) for oi, ov in enumerate(opts)]:
                    if any(ord(ch) < 32 and ch not in "\n\t\r" for ch in val):
                        bad.append(f"{qid}.{field_name}: ctrl char")
                    # Count unescaped $ delimiters
                    unesc_dollars = len(re.findall(r"(?<!\\)\$", val))
                    if unesc_dollars % 2 != 0:
                        bad.append(f"{qid}.{field_name}: odd $ count ({unesc_dollars})")
                    if bad_word_re.search(val):
                        bad.append(f"{qid}.{field_name}: draft/bad word in {val[:80]!r}")
            if tag_cnt:
                set_tags[tid] = tag_cnt

    print(f"V10 CONCEPT 100 AUDIT: topics={found_topics}/{expected_topics} | total={total:,} | unique_ids={len(seen_ids):,}")
    print(f"  Types: {types} | Marks: {marks}")
    if set_tags:
        top = sorted(set_tags.items(), key=lambda x: -x[1])
        print(f"  Topics using *(Set #)* disambiguation: {len(top)} (max: {top[:10]})")
    if bad:
        print(f"FAIL: {len(bad)} errors! First 20:")
        for e in bad[:20]:
            print("  -", e)
        sys.exit(1)
    print("V10 CONCEPT 100 AUDIT OK: 0 errors!")

if __name__ == "__main__":
    main()
