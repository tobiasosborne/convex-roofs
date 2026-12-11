"""The 1/N correction of the Schur yield for a pure state (explore/large-n, prediction 6a).

Question: for a pure state P with Schmidt probabilities s (r nonzero entries), the level of the
project's Schur measurement is L_N(P) = (1/N) E_λ[log2 f^λ], λ distributed as the Schur–Weyl law
of σ^{⊗N}, σ = diag(s) (nodes/bo-limits.tex, Statement 3, step <1>1).  Large-N lore (Stirling on
the hook formula, Gaussian fluctuations of λ/N; Keyl–Werner) predicts
    N (S(s) - L_N) = c(s) log2 N + O(1),
with c = (r-1)/2 when the entries of s are distinct and c = (r-1)(r+2)/4 when s is flat.
Exact rational/log-gamma evaluation of the distribution (no sampling).

Exact command:  bin/light -- .venv/bin/python src/large-n/boson_corrections.py
Writes runs/large-n/boson_corrections.json.
"""
from __future__ import annotations

import itertools
import json
import math
import os
import subprocess

import mpmath as mp

mp.mp.dps = 40


def partitions(N, r):
    """Partitions of N with at most r parts, as r-tuples (decreasing)."""
    def rec(n, k, maxpart):
        if k == 1:
            if n <= maxpart:
                yield (n,)
            return
        for first in range(min(n, maxpart), -1, -1):
            if first * k < n:
                break
            for rest in rec(n - first, k - 1, first):
                yield (first,) + rest
    yield from rec(N, r, N)


def log_dim_sn(lam):
    """log f^λ by the hook-content (Frobenius) formula: N! prod_{i<j}(l_i - l_j) / prod l_i!."""
    r = len(lam)
    N = sum(lam)
    l = [lam[i] + r - 1 - i for i in range(r)]
    val = mp.loggamma(N + 1) - sum(mp.loggamma(x + 1) for x in l)
    for i in range(r):
        for j in range(i + 1, r):
            val += mp.log(l[i] - l[j])
    return val


def _det(A):
    """Leibniz determinant (mpmath's LU flags tiny but exact determinants as singular)."""
    r = len(A)
    tot = mp.mpf(0)
    for perm in itertools.permutations(range(r)):
        sign = 1
        for i in range(r):
            for j in range(i + 1, r):
                if perm[i] > perm[j]:
                    sign = -sign
        term = mp.mpf(sign)
        for i in range(r):
            term *= A[i][perm[i]]
        tot += term
    return tot


def log_schur(lam, s):
    """log s_λ(s) by the bialternant formula det(s_j^{λ_i + r - i}) / det(s_j^{r - i}) (distinct s)."""
    r = len(lam)
    sm = [mp.mpf(x) for x in s]
    A = [[sm[j] ** (lam[i] + r - 1 - i) for j in range(r)] for i in range(r)]
    B = [[sm[j] ** (r - 1 - i) for j in range(r)] for i in range(r)]
    return mp.log(_det(A) / _det(B))


def log_schur_flat(lam, r):
    """s_λ(1/r, …, 1/r) = r^{-N} · dim of the U(r) irrep λ (Weyl)."""
    N = sum(lam)
    l = [lam[i] + r - 1 - i for i in range(r)]
    num = mp.mpf(1)
    den = mp.mpf(1)
    for i in range(r):
        for j in range(i + 1, r):
            num *= (l[i] - l[j])
            den *= (j - i)
    return mp.log(num / den) - N * mp.log(r)


def level(N, s):
    r = len(s)
    flat = len(set(s)) == 1
    tot, acc = mp.mpf(0), mp.mpf(0)
    for lam in partitions(N, r):
        lf = log_dim_sn(lam)
        ls = log_schur_flat(lam, r) if flat else log_schur(lam, s)
        pr = mp.e ** (lf + ls)
        tot += pr
        acc += pr * lf
    return acc / tot / N / mp.log(2), tot


def main():
    cases = {"qubit_0.8_0.2": [0.8, 0.2], "qubit_flat": [0.5, 0.5],
             "qutrit_0.6_0.3_0.1": [0.6, 0.3, 0.1], "qutrit_flat": [1 / 3, 1 / 3, 1 / 3]}
    Ns = {2: [8, 16, 32, 64, 128, 256, 512, 1024, 2048], 3: [8, 16, 32, 64, 128, 256]}
    out = {"question": __doc__.split("\n\n")[1], "command": "bin/light -- .venv/bin/python src/large-n/boson_corrections.py",
           "commit": subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                                    cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip(),
           "cases": {}}
    for name, s in cases.items():
        r = len(s)
        S = -sum(x * math.log2(x) for x in s)
        flat = len(set(s)) == 1
        c_pred = (r - 1) * (r + 2) / 4 if flat else (r - 1) / 2
        rows = []
        prev = None
        for N in Ns[r]:
            L, tot = level(N, s)
            gap = float(N * (S - L))
            slope = None if prev is None else (gap - prev[1]) / (math.log2(N) - math.log2(prev[0]))
            rows.append({"N": N, "L_N": float(L), "N_times_S_minus_L": gap,
                         "local_slope_vs_log2N": slope, "prob_total_check": float(tot)})
            prev = (N, gap)
            print(name, N, float(L), gap, slope, flush=True)
        out["cases"][name] = {"s": s, "S": S, "predicted_coefficient": c_pred, "rows": rows}
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "runs", "large-n", "boson_corrections.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
