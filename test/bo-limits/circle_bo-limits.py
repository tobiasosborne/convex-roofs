"""Check of node bo-limits, Statement 5 (on the circle): blocks of real states on span{00, 11}.

Question. For rho = (I + zZ + xX)/2 on the logical span of |00>, |11> (one rebit, Bloch number
m = z + ix), does the level of the n-use block rho^{(x)n} obey Statement 5,
    0 <= n F(|x|) - L_N^S(rho^{(x)n}) <= delta_N^S   (Alice's space of dimension q = 2^n),
with F(s) = h2((1 + sqrt(1 - s^2))/2)?  And do the two halves of its proof hold at the minimiser:
    H(w) >= n N F(|x|)   and   H(w) - N L_N^S <= N delta_N^S,
where w is the word read by measuring all n N logical qubits in the basis |00>, |11>?

Method. One boson is a block of n logical qubits, a letter u in {0,1}^n, so the bosonic space is
Sym^N(C^q) with the occupation basis |t> (t = how many bosons carry each letter). Alice's state is
diagonal in the word basis and uniform on the words of one occupation t, so the yield depends only
on the diagonal p_t = <t|Gamma|t>:
    N * yield = sum_t p_t sum_lambda (f^lambda K(lambda, t) / |T_t|) log2 f^lambda,
with K(lambda, t) the number of semistandard tableaux of shape lambda and content t (counted by
removing horizontal strips) and |T_t| the multinomial coefficient. The level is the minimum of this
linear function over real positive Gamma on Sym^N(C^q) with one-boson density rho^{(x)n}: a
semidefinite programme, solved with cvxpy/Clarabel. Exact identities checked first (integers):
    sum_lambda f^lambda K(lambda, t) = |T_t|,   sum_t K(lambda, t) = dim U_lambda (hook-content).
At n = 1 the levels are compared with rb-formation's stored levels at m = 0.8i
(runs/rebit/rb-bosons/levels.json, key "mixed" as copied into runs/rebit/rb-formation/check.json).
Status: numerical (Clarabel, gap and feasibility tolerance 1e-9); no random numbers. Only interior
points are solved (the Bell ray, rank one, has a single bosonic state and is checked exactly by
check_bo-limits.py).

Command (from the repository root):
    bin/light -- .venv/bin/python test/bo-limits/circle_bo-limits.py
Output: runs/bo-limits/circle_bo-limits.json and runs/bo-limits/circle_bo-limits.txt.
"""

import itertools
import json
import os
import subprocess
from functools import lru_cache
from math import comb, e, factorial, log2, prod, sqrt

import cvxpy as cp
import numpy as np
import scipy.sparse as sp

TOL = 1e-6          # tolerance for inequalities involving SDP values (solver accuracy ~1e-8)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "runs", "bo-limits")


def partitions(n, max_rows, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    if max_rows == 0:
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, max_rows - 1, first):
            yield (first,) + rest


def hooks_contents(lam):
    conj = [sum(1 for row in lam if row > j) for j in range(lam[0])] if lam else []
    hooks, contents = [], []
    for i, row in enumerate(lam):
        for j in range(row):
            hooks.append(row - j + conj[j] - i - 1)
            contents.append(j - i)
    return hooks, contents


@lru_cache(maxsize=None)
def f_dim(lam):
    hooks, _ = hooks_contents(lam)
    val, rem = divmod(factorial(sum(lam)), prod(hooks))
    assert rem == 0
    return val


def u_dim(lam, q):
    if len(lam) > q:
        return 0
    hooks, contents = hooks_contents(lam)
    val, rem = divmod(prod(q + c for c in contents), prod(hooks))
    assert rem == 0
    return val


@lru_cache(maxsize=None)
def kostka(lam, content):
    """Semistandard tableaux of shape lam and content (c_1, ..., c_k): remove the largest letter
    as a horizontal strip of size c_k, recursively."""
    lam = tuple(x for x in lam if x > 0)
    if not content:
        return 1 if not lam else 0
    k = content[-1]
    rest = content[:-1]
    if sum(lam) != sum(content):
        return 0
    total = 0
    # nu with lam/nu a horizontal strip: lam[i+1] <= nu[i] <= lam[i]
    ranges = [range(lam[i + 1] if i + 1 < len(lam) else 0, lam[i] + 1) for i in range(len(lam))]
    for nu in itertools.product(*ranges):
        if sum(lam) - sum(nu) == k:
            total += kostka(tuple(nu), rest)
    return total


def multinomial(t):
    out = factorial(sum(t))
    for c in t:
        out //= factorial(c)
    return out


def occupations(q, N):
    """All t in Z_{>=0}^q with sum N."""
    if q == 1:
        yield (N,)
        return
    for first in range(N, -1, -1):
        for rest in occupations(q - 1, N - first):
            yield (first,) + rest


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -p * log2(p) - (1 - p) * log2(1 - p)


def F(s):
    return h2((1 + sqrt(max(0.0, 1 - s * s))) / 2)


def entropy(ps):
    return -sum(p * log2(p) for p in ps if p > 1e-15)


def level(z, x, n, N):
    q = 2 ** n
    basis = list(occupations(q, N))
    index = {t: i for i, t in enumerate(basis)}
    D = len(basis)
    lams = list(partitions(N, q))
    # exact identities, then the yield coefficient of each occupation
    yields = np.zeros(D)
    for i, t in enumerate(basis):
        tt = tuple(t)
        K = {lam: kostka(lam, tt) for lam in lams}
        assert sum(f_dim(lam) * K[lam] for lam in lams) == multinomial(t)
        yields[i] = sum(f_dim(lam) * K[lam] * log2(f_dim(lam)) for lam in lams) / multinomial(t) / N
    for lam in lams:
        assert sum(kostka(lam, tuple(t)) for t in basis) == u_dim(lam, q)
    # one-boson target rho^{(x)n}
    r1 = np.array([[(1 + z) / 2, x / 2], [x / 2, (1 - z) / 2]])
    target = np.array([[1.0]])
    for _ in range(n):
        target = np.kron(target, r1)
    # a_u^dag a_v in the occupation basis; Tr(E G) = sum_{ij} E_ij G_ji, one sparse row each
    G = cp.Variable((D, D), symmetric=True)
    rows, cols, vals, rhs = [], [], [], []
    k = 0
    for u in range(q):
        for v in range(u, q):
            for j, t in enumerate(basis):
                if t[v] == 0:
                    continue
                t2 = list(t)
                t2[v] -= 1
                amp = sqrt(t[v]) * sqrt(t2[u] + 1)
                t2[u] += 1
                i = index[tuple(t2)]
                rows.append(k)
                cols.append(j * D + i)      # G_ji in column-major vec(G) (cvxpy order 'F')
                vals.append(amp / N)
            rhs.append(target[u, v])
            k += 1
    A = sp.csr_matrix((vals, (rows, cols)), shape=(k, D * D))
    cons = [G >> 0, cp.trace(G) == 1, A @ cp.vec(G, order="F") == np.array(rhs)]
    prob = cp.Problem(cp.Minimize(yields @ cp.diag(G)), cons)
    prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-9, tol_gap_rel=1e-9, tol_feas=1e-9)
    p = np.clip(np.diag(G.value), 0, None)
    p = p / p.sum()
    Lval = float(yields @ p)
    Hw = entropy(p) + float(sum(pi * log2(multinomial(t)) for pi, t in zip(p, basis) if pi > 1e-15))
    Nd = log2(sum(u_dim(lam, q) for lam in lams))
    return {"z": z, "x": x, "n": n, "N": N, "q": q, "dim": D, "status": prob.status,
            "L": Lval, "L_over_n": Lval / n, "nF": n * F(abs(x)), "delta": Nd / N,
            "H_w": Hw, "nNF": n * N * F(abs(x)), "H_w_minus_N_L": Hw - N * Lval, "N_delta": Nd}


def main():
    os.makedirs(OUT, exist_ok=True)
    try:
        git = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                             capture_output=True, text=True).stdout.strip()
    except OSError:
        git = "unknown"
    res = {"command": "bin/light -- .venv/bin/python test/bo-limits/circle_bo-limits.py",
           "git": git, "status": "numerical", "tolerance": TOL, "solver": "CLARABEL", "rows": []}
    failures = []
    lines = []
    cases = [(n, N) for n in (1,) for N in range(2, 13)] + \
            [(n, N) for n in (2,) for N in range(2, 8)] + [(3, N) for N in range(2, 4)]
    points = [(0.0, 0.8), (0.5, 0.5), (0.6, 0.0)]   # interior points: rho^{(x)n} has full rank
    for z, x in points:
        for n, N in cases:
            row = level(z, x, n, N)
            print(f"z={z} x={x} n={n} N={N} dim={row['dim']} {row['status']} L={row['L']:.6f}", flush=True)
            res["rows"].append(row)
            ok = (row["status"] == "optimal"
                  and -TOL <= row["nF"] - row["L"] <= row["delta"] + TOL
                  and row["H_w"] >= row["nNF"] - TOL * N
                  and row["H_w_minus_N_L"] <= row["N_delta"] + TOL * N)
            if not ok:
                failures.append(row)
    # comparison with rb-formation at m = 0.8i, n = 1
    ref = json.load(open(os.path.join(ROOT, "runs/rebit/rb-formation/check.json")))["bosons"]["levels"]
    diffs = []
    for row in res["rows"]:
        if row["n"] == 1 and row["z"] == 0.0 and row["x"] == 0.8 and str(row["N"]) in ref:
            diffs.append(abs(row["L"] - ref[str(row["N"])]["mixed"]))
    res["max_diff_rb_formation_n1"] = max(diffs)
    res["compared_with_rb_formation"] = len(diffs)
    if max(diffs) > TOL:
        failures.append({"rb-formation comparison": max(diffs)})
    # the circle's sufficient diagonal against the general one (Statement 4) for r = r_A = 2
    diag = []
    for n in (1, 5, 10, 20):
        Nc = 4 ** n
        circle = log2(2 * e * (1 + 4 ** n / Nc)) / (2 * n)
        N1 = n * n * 8 ** n
        general = log2(2 * e * (1 + 2 * n * n * 8 ** n / N1)) / (2 * n) + (1 / n + 2 / n ** 2)
        diag.append({"n": n, "circle_bound_at_N_4_to_n": circle,
                     "general_bound_at_N_1_plus_n2_8_to_n": general})
    res["diagonals"] = diag
    res["failures"] = failures

    lines.append(f"# {res['command']}\n# git {git}, numerical (Clarabel), tolerance {TOL}")
    lines.append("Exact identities sum_lambda f K = |T_t| and sum_t K = dim U_lambda: ok (asserted)")
    lines.append(f"St.5, {len(res['rows'])} SDP levels (points (z,x) = {points}; n=1: N=2..12; "
                 f"n=2: N=2..7; n=3: N=2..3): 0 <= nF - L <= delta_N^S, H(w) >= nNF, "
                 f"H(w) - N L <= N delta_N^S: " + ("ok" if not failures else "FAILED"))
    lines.append(f"  n=1 against rb-formation at m=0.8i, {len(diffs)} values of N: max |diff| = "
                 f"{max(diffs):.2e}")
    for n in (1, 2, 3):
        rows = [r for r in res["rows"] if r["n"] == n and r["z"] == 0.0 and r["x"] == 0.8]
        lines.append(f"  m=0.8i, n={n}: L/n at N=" + ", ".join(f"{r['N']}:{r['L_over_n']:.5f}" for r in rows)
                     + f"; F(0.8) = {F(0.8):.6f}; gap nF-L at largest N {rows[-1]['nF'] - rows[-1]['L']:.4f}"
                     + f" <= delta {rows[-1]['delta']:.4f}")
    lines.append("Error bound per use, circle (Statement 5) at N=4^n against general (bol-diag) at "
                 "N=1+n^2 8^n: " + "; ".join(f"n={d['n']}: {d['circle_bound_at_N_4_to_n']:.4f} vs "
                                              f"{d['general_bound_at_N_1_plus_n2_8_to_n']:.4f}" for d in diag))
    lines.append("ALL CHECKS PASSED" if not failures else f"FAILURES: {len(failures)}")
    with open(os.path.join(OUT, "circle_bo-limits.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    with open(os.path.join(OUT, "circle_bo-limits.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    if failures:
        print(failures[:3])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
