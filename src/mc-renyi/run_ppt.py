"""Run: proved upper bounds ζ_n(d) on the purity of Alice's leg over V^{⊗n} (node mc-renyi).

Question: the value of the corrected Christandl–Schuch–Winter linear programme (twirl, positive
partial transpose, even number of 211's; Q row as derived in the node, twice the printed one), for
d = 3..8 and n = 1, 2, 3, with an exact rational dual (upper bound) and an exact rational primal
(a feasible point attaining it), so the value is the exact optimum of the programme.  Every
certificate is re-checked by check_certificate.py (independent code).
Command (repository root):
  bin/light -- .venv/bin/python -B src/mc-renyi/run_ppt.py
Output: runs/mc-renyi/ppt_lp.json
"""
import json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from bounds import rational_certificate, rational_primal, ppt_table_numeric, ppt_table_closed

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
rev = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
out = {"question": "proved upper bound zeta_n(d) on Tr sigma_{A^n}^2 over unit vectors of (Lambda^2 C^d)^{tensor n}",
       "command": "bin/light -- .venv/bin/python -B src/mc-renyi/run_ppt.py",
       "code": "src/mc-renyi/bounds.py (solver), src/mc-renyi/check_certificate.py (independent exact check)",
       "git": rev, "programme": "corrected (Q row = 4/(d-2) (t_y - s_y/d)); the printed CSW Eq. (15) has half of it",
       "primal_format": "orbit variable (multiset of pieces, comma-separated) -> common value of p_y on each of its orderings; zero entries omitted",
       "certificates": [], "table_numeric_vs_closed_maxerr": {}, "exact_table_d": [3, 4, 5, 6]}
for d in range(3, 9):
    tab, t, labels = ppt_table_numeric(d)
    ctab, cl = ppt_table_closed(d)
    out["table_numeric_vs_closed_maxerr"][str(d)] = max(abs(tab[r][y] - float(ctab[r][y])) for r in ctab for y in cl)
    for n in (1, 2, 3):
        z, y, val = rational_certificate(d, n)
        named, _ = rational_primal(d, n)
        out["certificates"].append({"d": d, "n": n, "zeta": str(z), "zeta_float": float(z),
                                    "S2_lower_bits": -math.log2(float(z)), "lp_float": val,
                                    "dual": [str(v) for v in y],
                                    "primal": {k.replace("|", ","): v for k, v in named.items() if v != "0"}})
os.makedirs(os.path.join(ROOT, "runs", "mc-renyi"), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, "runs", "mc-renyi", "ppt_lp.json"), "w"), indent=1)
print("written")
