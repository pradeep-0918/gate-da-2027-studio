from collections import Counter
import ast, pathlib

base = pathlib.Path(r"c:\New folder\gate-da-2027-hub\scripts")
for fname, fns in [
    ("gen_ps_la_co.py", ["gen_section1", "gen_section2", "gen_section3"]),
    ("gen_pdsa_dbms.py", ["gen_section4", "gen_section5"]),
    ("gen_ml_ai_ga.py", ["gen_section6", "gen_section7", "gen_section8"]),
]:
    src = (base / fname).read_text(encoding="utf-8")
    src_p = src.replace("assert len(qs) == 100", "pass # ")
    src_p = src_p.split('if __name__')[0]
    ns = {}
    exec(src_p, ns)
    print(f"=== {fname} ===")
    for fn in fns:
        try:
            arr = ns[fn]()
            print(f"  {fn}: TOTAL={len(arr)} | {dict(Counter(x['subtopic'] for x in arr))}")
        except Exception as e:
            print(f"  {fn}: ERROR {type(e).__name__}: {e}")
            # inspect an_bank if error in gen_section8
            if fn == "gen_section8":
                for ln_no, ln in enumerate(src.splitlines(), 1):
                    if ln.strip().startswith('("') and ln.count('",') < 4 and ('an_bank' in '\n'.join(src.splitlines()[max(0,ln_no-35):ln_no]) or ln_no > 950):
                        print("    suspect L", ln_no, ln[:120])
