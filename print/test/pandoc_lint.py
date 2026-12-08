"""Parse every file of print/build/md/ with pandoc (JSON AST) and flag text that shows a construct
was not understood: raw TeX, a stray ::: or $, a backslash, a {#…} not right after a display, a
Cite that is not a reference to eq-/sec-/node:eq-. Usage: .venv/bin/python print/test/pandoc_lint.py"""
import json, subprocess, sys
from pathlib import Path

MD = Path(__file__).resolve().parents[1] / "build" / "md"
bad = 0


def walk(x, out, prev=None, prev2=None):
    if isinstance(x, dict):
        t = x.get("t")
        if t in ("RawInline", "RawBlock"):
            out.append(f"raw: {x['c']!r}"[:120])
        if t == "Str":
            s = x["c"]
            if ":::" in s or "$" in s or "\\" in s:
                out.append(f"str: {s!r}")
            after_math = any(p and p.get("t") == "Math" and p["c"][0]["t"] == "DisplayMath"
                             for p in (prev, prev2 if prev and prev.get("t") == "Space" else None))
            if s.startswith("{#") and not after_math:
                out.append(f"loose attribute: {s!r}")
        if t == "Cite":
            for c in x["c"][0]:
                cid = c["citationId"]
                if not (cid.startswith(("eq-", "sec-")) or ":eq-" in cid or ":sec-" in cid):
                    out.append(f"cite: @{cid}")
        c = x.get("c")
        if isinstance(c, list):
            walk(c, out)
    elif isinstance(x, list):
        p = p2 = None
        for el in x:
            walk(el, out, p, p2)
            p2, p = p, (el if isinstance(el, dict) else None)


for f in sorted(MD.rglob("*.md")):
    ast = json.loads(subprocess.run(["pandoc", "-f", "markdown", "-t", "json", str(f)],
                                    capture_output=True, text=True, check=True).stdout)
    out = []
    walk(ast["blocks"], out)
    for o in out:
        print(f"{f.relative_to(MD)}: {o}")
    bad += len(out)
print(f"{bad} problems", file=sys.stderr)
sys.exit(1 if bad else 0)
