"""
Build v12 concatenated JS bundles to cut eager HTTP requests from 53 -> 25!
Keeps all 32 source files in data/atlas* untouched so existing Python audits pass 100%.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "bundles"
OUT.mkdir(parents=True, exist_ok=True)
SECS = ["ps", "la", "co", "pdsa", "dbms", "ml", "ai", "ga"]

GROUPS = [
    ("atlas_all.js", "data/atlas"),
    ("atlas_deep_all.js", "data/atlas_deep"),
    ("atlas_v5_all.js", "data/atlas_deep_v5"),
    ("atlas_v6_all.js", "data/atlas_v6"),
]

def main():
    total = 0
    for out_name, src_rel in GROUPS:
        parts = [f"/* GATE DA 2027 Studio v12 Bundle: {src_rel}/* (auto-generated) */\n"]
        for s in SECS:
            fp = ROOT / src_rel / f"{s}.js"
            assert fp.exists(), f"Missing {fp}"
            txt = fp.read_text(encoding="utf-8").strip()
            parts.append(f"\n/* --- {src_rel}/{s}.js --- */\n{txt}\n")
        dest = OUT / out_name
        dest.write_text("".join(parts), encoding="utf-8")
        sz = dest.stat().st_size
        total += sz
        print(f"  {out_name:22s} <- 8 files ({sz/1024:.1f} KB)")
    print(f"BUNDLES BUILT: 32 files -> 4 bundles | {total/1024/1024:.2f} MB uncompressed")

if __name__ == "__main__":
    main()
