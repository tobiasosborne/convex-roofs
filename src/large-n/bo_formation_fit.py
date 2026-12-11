"""Compare prediction 6a with the gap ratios quoted in nodes/bo-formation.tex (explore/large-n).

Question: nodes/bo-formation.tex, the remark after the rate statement (lines 332–334 of the file
on 2026-12-11), quotes gap·N/log2 N for E_F - L_N^S: 1.14 at N = 128 and 1.09 at N = 2048 for the
Bell condensate; 0.81 at N = 128 and 0.74 at N = 512 for rho_{4/5}.  Prediction 6a says
N·gap = c·log2 N + k + o(1), so gap·N/log2 N = c + k/log2 N, with c = 1 for a flat qubit spectrum
(the Bell condensate is a pure state with Schmidt probabilities (1/2, 1/2)) and c = 1/2 when the
optimal atoms have two distinct Schmidt probabilities.  (i) Do the flat-qubit values of
runs/large-n/boson_corrections.json reproduce the quoted Bell numbers?  (ii) Solving the two
quoted rho_{4/5} values for (c, k) gives which c?

Inputs: the four quoted numbers below (two significant digits, as printed in the node) and
runs/large-n/boson_corrections.json.
Exact command:  .venv/bin/python src/large-n/bo_formation_fit.py
Writes runs/large-n/bo_formation_fit.json.
"""
from __future__ import annotations

import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "..", "..", "runs", "large-n")

QUOTED_BELL = {128: 1.14, 2048: 1.09}        # nodes/bo-formation.tex, line 333
QUOTED_RHO45 = {128: 0.81, 512: 0.74}        # nodes/bo-formation.tex, lines 332–333


def main():
    bc = json.load(open(os.path.join(RUNS, "boson_corrections.json")))
    flat = {r["N"]: r["N_times_S_minus_L"] for r in bc["cases"]["qubit_flat"]["rows"]}
    bell = [{"N": N, "quoted": q, "computed_gap_times_N_over_log2N": flat[N] / math.log2(N)}
            for N, q in QUOTED_BELL.items()]
    (N1, g1), (N2, g2) = sorted(QUOTED_RHO45.items())
    k = (g1 - g2) / (1 / math.log2(N1) - 1 / math.log2(N2))
    c = g1 - k / math.log2(N1)
    out = {"question": __doc__.split("\n\n")[1],
           "command": ".venv/bin/python src/large-n/bo_formation_fit.py",
           "bell_condensate": bell,
           "rho_4_5_two_point_fit": {"c": c, "k": k, "predicted_c": 0.5,
                                     "note": "inputs have two significant digits; c is uncertain by about ±0.05"}}
    with open(os.path.join(RUNS, "bo_formation_fit.json"), "w") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
