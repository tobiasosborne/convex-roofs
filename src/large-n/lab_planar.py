"""The Rényi laboratory in the planar limit d -> infinity (explore/large-n, prediction 2).

Question: the trial (leg-pair) vector Ψ_T of nodes/mc-renyi.md, Statement 7, has Alice spectrum
λ* = (d-1)/(2d) once and μ = 1/(2d(d-1)) with multiplicity d²-1.  Where does its Rényi cost
S_p(Ψ_T) cross 2 (the threshold p_T(d)), and how does p_T(d) behave as d grows?  The planar
prediction: S_p(Ψ_T) -> p/(p-1) for p > 1, so p_T(d) -> 2, with
p_T(d) = 2 + 2/(d ln 2) + O(1/d²).  Also the purity Tr σ² of Ψ_T in closed form,
(1/4)(1 - 2(d-2)/(d(d-1))).

Exact command:  bin/light -- .venv/bin/python src/large-n/lab_planar.py
Writes runs/large-n/lab_planar.json.  Arithmetic: mpmath at 50 digits; root by bisection to 1e-40.
"""
from __future__ import annotations

import json
import os
import subprocess

import mpmath as mp

mp.mp.dps = 50


def trial_renyi(d, p):
    d = mp.mpf(d)
    lam = (d - 1) / (2 * d)
    mu = 1 / (2 * d * (d - 1))
    if p == mp.inf:
        return -mp.log(lam, 2)
    Z = lam ** p + (d * d - 1) * mu ** p
    return mp.log(Z, 2) / (1 - p)


def p_T(d):
    f = lambda p: trial_renyi(d, p) - 2
    lo, hi = mp.mpf(2), mp.mpf(2)
    while f(hi) > 0:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def purity_closed(d):
    d = mp.mpf(d)
    return (1 - 2 * (d - 2) / (d * (d - 1))) / 4


def main():
    rows = []
    for d in [3, 4, 5, 6, 7, 8, 10, 16, 32, 64, 128, 256, 1024, 4096, 16384, 65536]:
        pt = p_T(d)
        lead = 2 + 2 / (d * mp.log(2))
        pur = mp.mpf(2) ** (-trial_renyi(d, 2))
        rows.append({
            "d": d,
            "p_T": float(pt),
            "p_T_minus_2_times_d": float((pt - 2) * d),
            "planar_coefficient_2_over_ln2": float(2 / mp.log(2)),
            "residual_times_d2": float((pt - lead) * d * d),
            "S2_trial": float(trial_renyi(d, 2)),
            "purity_trial": float(pur),
            "purity_closed_form": float(purity_closed(d)),
            "b2_at_p_inf_closed": float(1 - trial_renyi(d, mp.inf) / 2),
        })
    planar = [{"p": float(p), "planar_S_p": float(p / (p - 1)),
               "b2_planar": float(max(0, (p - 2) / (2 * (p - 1)))),
               "S_p_trial_d_65536": float(trial_renyi(65536, mp.mpf(p)))}
              for p in [mp.mpf(x) for x in ("1.5", "2", "2.5", "3", "4", "6", "10")]]
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                            cwd=os.path.dirname(__file__)).stdout.strip()
    out = {"question": __doc__.split("\n\n")[1], "command": "bin/light -- .venv/bin/python src/large-n/lab_planar.py",
           "commit": commit, "precision_digits": 50, "rows": rows, "planar_limit": planar}
    path = os.path.join(os.path.dirname(__file__), "..", "..", "runs", "large-n", "lab_planar.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)
    for r in rows:
        print(r["d"], round(r["p_T"], 6), round(r["p_T_minus_2_times_d"], 4), round(r["residual_times_d2"], 3),
              round(r["purity_trial"], 6), round(r["purity_closed_form"], 6))


if __name__ == "__main__":
    main()
