"""Run: where is the trial vector a local minimum of the two-copy cost? (node mc-renyi)

Question: the trial vector Ψ_T = (1/√k) Σ_i e_i ⊗ ē_i is a critical point of S_p on the unit
sphere of V ⊗ V for every p (it is the only vector, up to phase, invariant under U ⊗ U ⊗ Ū ⊗ Ū).
For which p is it a local minimum modulo its orbit?  Its orbit (the vectors reached by independent
U1 ⊗ U1, U2 ⊗ U2 on the two rungs) has real dimension d² - 1 in the tangent space; those directions
are projected out *before* the least eigenvalue is taken, so a physical mode that vanishes at the
crossing is not mistaken for an orbit direction.  Least eigenvalue on the normal space (numerical:
central differences, step 1e-5, of the analytic gradient) on a grid of p, and the crossing p_s(d)
where it changes sign (the trial's local-stability crossing; Brent root finding with xtol=1e-7).
Command (repository root):
  bin/light -- .venv/bin/python -B src/mc-renyi/run_trialbranch.py
Output: runs/mc-renyi/trial_branch.json
"""
import json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from hessian import trial_branch_spectrum
from core import trial_cost_closed
from scipy.optimize import brentq

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REV = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()


def least(d, p):
    w, orb = trial_branch_spectrum(d, p)
    return float(w.min()), orb


out = {"question": "least Hessian eigenvalue at the trial vector on the normal space of its orbit, and the crossing p_s(d)",
       "command": "bin/light -- .venv/bin/python -B src/mc-renyi/run_trialbranch.py", "git": REV,
       "status": "numerical (finite differences of the analytic gradient, step 1e-5; analytic orbit directions projected out numerically)",
       "rows": []}
grid = [0.5, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 6.0]
ds = [int(a) for a in sys.argv[1:]] or list(range(3, 9))
for d in ds:
    vals = []
    for p in grid:
        m, orb = least(d, p)
        vals.append({"p": p, "least_normal": m, "orbit_dim": orb})
    f = lambda p: least(d, p)[0]
    lo = max(v["p"] for v in vals if v["least_normal"] < 0)
    hi = min(v["p"] for v in vals if v["least_normal"] > 0 and v["p"] > lo)
    ps = brentq(f, lo, hi, xtol=1e-7)
    pT = brentq(lambda p: trial_cost_closed(d, p) - 2, 1.0001, 500, xtol=1e-12)
    out["rows"].append({"d": d, "spinodal_p_s": ps, "trial_threshold_p_T": pT, "grid": vals})
    print(d, "p_s", ps, "p_T", pT, [round(v["least_normal"], 4) for v in vals], flush=True)
json.dump(out, open(os.path.join(ROOT, "runs", "mc-renyi", "trial_branch.json"), "w"), indent=1)
