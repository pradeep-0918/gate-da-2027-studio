"""Validates all 8 section JSON files and bundles them into data/questions_all.json & data/questions_all.js."""
import json, pathlib
from collections import Counter

data_dir = pathlib.Path(r"c:\New folder\gate-da-2027-hub\data")
files = ["ps", "la", "co", "pdsa", "dbms", "ml", "ai", "ga"]
all_qs = []
ids = set()
prompts = set()
dups = []

print("=== INTEGRITY AUDIT (800-QUESTION BANK) ===")
for f in files:
    arr = json.loads((data_dir / f"{f}.json").read_text(encoding="utf-8"))
    assert len(arr) == 100, f"{f} has {len(arr)} != 100"
    mcq = sum(1 for q in arr if q["type"] == "MCQ")
    msq = sum(1 for q in arr if q["type"] == "MSQ")
    nat = sum(1 for q in arr if q["type"] == "NAT")
    m1 = sum(1 for q in arr if q["marks"] == 1)
    m2 = sum(1 for q in arr if q["marks"] == 2)
    for q in arr:
        assert q["id"] not in ids, f"Dup ID {q['id']}"
        ids.add(q["id"])
        pk = q["prompt"].strip()
        if pk in prompts:
            dups.append((q["id"], pk[:60]))
        prompts.add(pk)
        if q["type"] in ("MCQ", "MSQ"):
            assert len(q["options"]) == 4, f"{q['id']} opts != 4"
            assert len(set(q["options"])) == 4, f"{q['id']} dup opts: {q['options']}"
            if q["type"] == "MCQ":
                assert q["answer"] in ("A", "B", "C", "D"), f"{q['id']} bad mcq ans {q['answer']}"
            else:
                assert isinstance(q["answer"], list) and len(q["answer"]) >= 1 and all(a in ("A","B","C","D") for a in q["answer"]), f"{q['id']} bad msq ans {q['answer']}"
        else:
            assert q["options"] == [], f"{q['id']} NAT has opts"
            assert str(q["answer"]).strip() != "", f"{q['id']} empty NAT ans"
        for field in ("solution", "pattern_angle", "hidden_trick", "subtopic", "difficulty"):
            assert str(q[field]).strip() != "", f"{q['id']} empty {field}"
    print(f"  {f.upper():<5} | 100 Qs | MCQ={mcq:2d} MSQ={msq:2d} NAT={nat:2d} | 1M={m1:2d} 2M={m2:2d} | Subtopics={len(set(q['subtopic'] for q in arr))}")
    all_qs.extend(arr)

print(f"\nTOTAL: {len(all_qs)} Qs | Dup prompts: {len(dups)}")
if dups:
    for d in dups[:10]:
        print("  DUP:", d)

# Write unified JSON + offline JS bundle
(data_dir / "questions_all.json").write_text(json.dumps(all_qs, ensure_ascii=False, indent=2), encoding="utf-8")
js_payload = "window.GATE_QUESTIONS = " + json.dumps(all_qs, ensure_ascii=False) + ";\n"
(data_dir / "questions_all.js").write_text(js_payload, encoding="utf-8")
print(f"Wrote questions_all.json & questions_all.js ({len(js_payload)/1024:.1f} KB)")
