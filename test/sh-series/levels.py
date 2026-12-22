"""Node sh-series: two finite levels compared on one rebit.

Question.
 On rho_s with s = 0.8 (the rebit z = 0, x = 0.8 on span{|00>,|11>}), how far below E_F are the
 polynomial level L_N^pol of the cut entropy S_L at L = N-1 and the Schur level L_N^S, at the same
 particle number N, i.e. the same matrix size N+1?
Method. Both Hamiltonians are diagonal in the occupation n, so each level is the least sum_n p_n b_n
 over probabilities p with mean (1-2n/N) equal to 0 and (2/N) sum sqrt((n+1)(N-n) p_n p_{n+1}) >= s
 (rb-formation, Statement 3). Solved twice:
   upper value: this cone programme (cvxpy, Clarabel);
   lower value: its dual, max over B >= 0 of B s + lambda_min(diag(b) - B X_N/N), X_N/N the mean
     Pauli X on the symmetric space (any B gives a lower bound; the z constraint is dropped, which
     can only lower the value).
 The two agree up to the printed gap.
Status: numerical (double precision).
Exact command (from the repository root):
    bin/light -- .venv/bin/python -B test/sh-series/levels.py
Output: runs/sh-series/levels.json (no random numbers).
"""
import json
import os
import subprocess
from fractions import Fraction
from math import comb, log, log2, sqrt

import cvxpy as cp
import numpy as np
from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.join(ROOT, "runs", "sh-series", "levels.json")
REF = os.path.join(ROOT, "runs", "rebit", "rb-formation", "check.json")
S = 0.8
TOL = 1e-6


def b_cut(N):
    """Entries of the Hamiltonian of S_{N-1} at level N, in bits (exact sums, rounded once)."""
    out = []
    for n in range(N + 1):
        t = sum((n * Fraction(comb(N - n, j)) + (N - n) * Fraction(comb(n, j))) / (N * comb(N - 1, j) * j)
                for j in range(1, N))
        out.append(float(t) / log(2))
    return np.array(out)


def b_schur(N):
    f = [comb(N, j) - (comb(N, j - 1) if j else 0) for j in range(N // 2 + 1)]
    return np.array([sum(float(Fraction(f[j], comb(N, n))) * log2(f[j]) for j in range(min(n, N - n) + 1)) / N
                     for n in range(N + 1)])


def primal(b, N, s):
    p, q = cp.Variable(N + 1, nonneg=True), cp.Variable(N, nonneg=True)
    n = np.arange(N + 1)
    cons = [cp.sum(p) == 1, (1 - 2 * n / N) @ p == 0,
            (2 / N) * (np.sqrt((n[:-1] + 1) * (N - n[:-1])) @ q) >= s]
    cons += [cp.SOC(p[i] + p[i + 1], cp.hstack([2 * q[i], p[i] - p[i + 1]])) for i in range(N)]
    pr = cp.Problem(cp.Minimize(b @ p), cons)
    pr.solve(solver=cp.CLARABEL, tol_gap_abs=1e-10, tol_gap_rel=1e-10, tol_feas=1e-10)
    assert pr.status == "optimal", pr.status
    return float(pr.value)


def dual(b, N, s):
    n = np.arange(N)
    X = np.diag(np.sqrt((n + 1) * (N - n)) / N, 1)
    X = X + X.T
    val = lambda B: B * s + np.linalg.eigvalsh(np.diag(b) - B * X)[0]
    r = minimize_scalar(lambda B: -val(B), bounds=(0, 100), method="bounded", options={"xatol": 1e-10})
    return float(max(val(r.x), val(0.0)))


def main():
    t = (1 - sqrt(1 - S * S)) / 2
    ef = -(t * log2(t) + (1 - t) * log2(1 - t))
    ref = json.load(open(REF))["bosons"]["levels"]
    rows = []
    for N in (2, 3, 4, 8, 16, 32, 48, 96):
        row = {"N": N, "matrix_size": N + 1}
        for name, b in (("schur", b_schur(N)), ("cut", b_cut(N))):
            hi, lo = primal(b, N, S), dual(b, N, S)
            assert -TOL < hi - lo < TOL and hi <= ef + TOL, (N, name, hi, lo)
            row[name] = {"level": lo, "cone_value": hi, "gap_to_EF": ef - lo}
        if str(N) in ref and "mixed" in ref[str(N)]:
            row["schur"]["rb_formation_value"] = ref[str(N)]["mixed"]
            assert abs(ref[str(N)]["mixed"] - row["schur"]["level"]) < TOL
        assert row["cut"]["level"] > row["schur"]["level"]
        rows.append(row)
        print(N, *(f"{k}: {row[k]['level']:.6f} (cone {row[k]['cone_value']:.6f})" for k in ("schur", "cut")))
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True, cwd=HERE).stdout.strip()
    json.dump({"script": "test/sh-series/levels.py",
               "command": "bin/light -- .venv/bin/python -B test/sh-series/levels.py", "commit": rev,
               "status": "numerical", "seed": None, "s": S, "E_F": ef, "tolerance": TOL,
               "cut_level": "L_N^pol(S_{N-1} o Tr_B; rho_s)", "schur_level": "L_N^S(rho_s)", "rows": rows},
              open(OUT, "w"), indent=1)
    print("E_F", ef, "ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
