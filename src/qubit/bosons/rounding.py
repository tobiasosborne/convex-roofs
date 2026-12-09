"""What does last-particle rounding give on the qubit (r = 2), for the level states of qb-bosons?

Question: take a state of N bosons in two modes that attains (or nearly attains) a level, round
it by last-particle rounding (bo-lastparticle), and compare (a) the k-particle error e_k with the
accepted bounds at r = 2 (bo-lastparticle, first statement; its accepted sharpening
min{2, (2+sqrt 2)k/N}) and with the distance d_k to the closest mixture of condensates of the
same mean (an exact SDP at k <= 3 by qb-moments); (b) the cost of the rounded law with the roof.
Inputs: the bo-gap minimisers (middle Dicke vector at even N, equal mixture of the two middle
Dicke vectors at odd N), feasible level states of n_x^2 + n_y^2 and n_z^3 from SDPs, and the
equal mixture of the two circular condensates (rb-bosons, Statement 8).
Integration: Gauss-Legendre in n_z (nu nodes) times equally spaced phases; every input is also
integrated with nu = 160 and the largest change is recorded.
Command from the repository root:
    bin/light -- .venv/bin/python -B src/qubit/bosons/rounding.py
Output: runs/qubit/qb-bosons/rounding.json
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from twomode import (COSTS, bounds_r2, closest_mixture_distance, condensate, cost_operator,
                     hamiltonian, level_bracket, marginal, roof, rounding_errors)


ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "runs/qubit/qb-bosons"


def dicke(n, j):
    v = np.zeros(n + 1, dtype=complex)
    v[j] = 1
    return v


def gap_state(n):
    """The unique bo-gap minimiser at marginal I/2, with its split into Dicke vectors."""
    a = n // 2
    if n % 2 == 0:
        return np.outer(dicke(n, a), dicke(n, a)), [(1.0, dicke(n, a))]
    split = [(0.5, dicke(n, a)), (0.5, dicke(n, a + 1))]
    return sum(t * np.outer(v, v) for t, v in split), split


def study(label, state, cost, ks, extra=None, decomposition=None):
    n = len(state) - 1
    errors, mean_err, mass, (pts, w, _) = rounding_errors(state, ks, nu=96, decomposition=decomposition)
    errors2, mean_err2, mass2, (pts2, w2, _) = rounding_errors(state, ks, nu=160,
                                                               decomposition=decomposition)
    f = COSTS[cost]["f"]
    rounded_cost = float(sum(wi * f(p) for p, wi in zip(pts, w)))
    rounded_cost2 = float(sum(wi * f(p) for p, wi in zip(pts2, w2)))
    rows = []
    for k in ks:
        row = dict(k=k, e_k=errors[k], refine_change=abs(errors[k] - errors2[k]), **bounds_r2(n, k))
        if k in (2, 3):
            row["closest_mixture"] = closest_mixture_distance(marginal(state, k))[0]
        rows.append(row)
    out = dict(label=label, N=n, cost=cost, mass=mass, mean_error=mean_err,
               rounded_cost=rounded_cost, rounded_cost_refine_change=abs(rounded_cost - rounded_cost2),
               errors=rows)
    if extra:
        out.update(extra)
    print(label, n, {r["k"]: round(r["e_k"], 6) for r in rows}, round(rounded_cost, 6), flush=True)
    return out


def main():
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                            text=True).stdout.strip()
    out = dict(question=__doc__.split("Command")[0].strip(),
               command="bin/light -- .venv/bin/python -B src/qubit/bosons/rounding.py",
               commit=commit, cases=[])
    for n in range(2, 17):
        ks = sorted({2, 3, n} & set(range(2, n + 1)))
        extra = dict(level=(-1 / (n - 1) if n % 2 == 0 else -1 / n), roof=0.0)
        if n % 2 == 0:
            extra.update(e2_exact=2 * n / (n * n - 1), rounded_cost_exact=1 / (n + 1))
        state, split = gap_state(n)
        out["cases"].append(study("bo-gap minimiser", state, "sq", ks, extra, decomposition=split))
    for cost, r in (("perp", [0.6, 0, 0]), ("perp", [0.3, 0, 0.4]), ("cube", [0, 0, 0])):
        for n in (4, 8, 16):
            b = level_bracket(hamiltonian(cost_operator(cost), n), r)
            ks = [2, 3]
            out["cases"].append(study(f"level state of {cost} at {r}", b["state"], cost, ks,
                                      dict(target=r, level_upper=b["upper"], level_lower=b["lower"],
                                           roof=roof(cost, r))))
    for n in (4, 8):
        plus, minus = condensate([0, 1, 0], n), condensate([0, -1, 0], n)
        state = 0.5 * (np.outer(plus, plus.conj()) + np.outer(minus, minus.conj()))
        out["cases"].append(study("circular-condensate mixture (rb-bosons St. 8), split into condensates",
                                  state, "sq", [2, 3], dict(roof=None),
                                  decomposition=[(0.5, plus), (0.5, minus)]))
        cats = [(0.5, (plus + s * minus) / np.linalg.norm(plus + s * minus)) for s in (1, -1)]
        out["cases"].append(study("circular-condensate mixture (rb-bosons St. 8), split into cat vectors",
                                  state, "sq", [2, 3], dict(roof=None), decomposition=cats))
    RUN.mkdir(parents=True, exist_ok=True)
    (RUN / "rounding.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
