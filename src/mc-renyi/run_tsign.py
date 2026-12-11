"""Run: the Rényi total correlation T_p = S_p(A1) + S_p(A2) - S_p(A1A2) can be negative (node mc-renyi).

Question: does T_p >= 0 (true for p = 1, subadditivity) survive for p != 1?  Two explicit ladder
states Ψ = Σ_xy √P(x,y) |x y>_{A1A2} |x y>_{B1B2} (Alice's reduced state is diagonal with entries
P, so S_p(A1A2) = H_p(P), S_p(A_j) = H_p of the marginal):
  (a) p = 2, the 'cross' on a 3×3 grid: weight 1/3 at the centre, 1/6 on each of the four arms;
  (b) p = 1/2, weight 1 - ε at one cell and ε/8 on the eight others, ε = 1/100;
  (c) the house example: two rungs of span{00, 11}, P = (0, 1/3, 1/3, 1/3) on {0,1}², for which
      S_p(A1A2) = log2 3 for every p and T_∞ = log2(3/4); T_p on a grid of p and its zero.
Exact arithmetic is not needed: the values are closed forms evaluated in floating point.
Command: bin/light -- .venv/bin/python -B src/mc-renyi/run_tsign.py
Output: runs/mc-renyi/tsign.json
"""
import json, math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from core import renyi

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REV = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
cross = np.array([[0, 1 / 6, 0], [1 / 6, 1 / 3, 1 / 6], [0, 1 / 6, 0]])
eps = 0.01
peak = np.full((3, 3), eps / 8)
peak[0, 0] = 1 - eps
out = {"question": "explicit ladder states with negative Renyi total correlation", "git": REV,
       "command": "bin/light -- .venv/bin/python -B src/mc-renyi/run_tsign.py", "examples": []}
for name, P, p in (("cross", cross, 2.0), ("peak", peak, 0.5)):
    HXY = renyi(P.ravel(), p)
    HX, HY = renyi(P.sum(1), p), renyi(P.sum(0), p)
    out["examples"].append({"name": name, "p": p, "P": P.tolist(), "S_A1A2": HXY, "S_A1": HX, "S_A2": HY,
                            "T_p": HX + HY - HXY})
    print(name, p, HXY, HX, HY, HX + HY - HXY)
from scipy.optimize import brentq
house = np.array([[0, 1 / 3], [1 / 3, 1 / 3]])
Tp = lambda p: 2 * renyi(house.sum(1), p) - renyi(house.ravel(), p)
grid = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 10.0, math.inf]
out["house"] = {"P": house.tolist(), "T_p": [{"p": "inf" if p == math.inf else p, "T": Tp(p)} for p in grid],
                "T_inf_closed": math.log2(3 / 4), "zero_of_T_p": brentq(Tp, 1.5, 50.0, xtol=1e-12)}
print(out["house"])
json.dump(out, open(os.path.join(ROOT, "runs", "mc-renyi", "tsign.json"), "w"), indent=1)
