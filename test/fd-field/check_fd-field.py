"""Do the three parts of the theorem of fd-field hold, with its constants, for two rebit costs at N = 2, ..., 12?

Run from the repository root:
  nice -n 10 bin/light -- .venv/bin/python -B test/fd-field/check_fd-field.py
Writes runs/fd-field/check.json (numbers) and runs/fd-field/check.txt (tables). Imports nothing from src/ or test/.

Costs (operators on two modes, written in the circular modes |+>, |->, Z + iX = 2|+><-|, Y = |+><+| - |-><-|;
occupation j = number of bosons in |+>):
  sq  K_2 = Z x Z, cost n_z^2 on the sphere, cos^2(theta) on the circle; roof z^2
  c3  the harmonic extension Re (n_z + i n_x)^3 of cos(3 theta), K_3 = ((Z+iX)^{x3} + h.c.)/2
The levels are semidefinite programmes; each is bracketed from below by the least eigenvalue at the field W read off
the solver's multipliers, so the solver's own claim of optimality is not used. Everything here is numerical
(floating point), except the two "exact" blocks, which use fractions.
"""
import json
import math
import subprocess
import time
import warnings
from fractions import Fraction as Fr

import cvxpy as cp
import numpy as np
from scipy.optimize import linprog

TOL = 2e-6
START = time.time()
FLAGGED = [0, 0]  # programmes the solver called inaccurate, programmes solved


# ---- the constants of the theorem ---------------------------------------------------------------
def dim(n, r):
    return math.comb(n + r - 1, r - 1)


def beta_exact_parts(N, k, r):
    """m and theta_N in rationals."""
    m = Fr(dim(N - k, r), dim(N, r)) * (1 + Fr((r - 1) * k, N))
    return m, Fr(r - 1, N + r - 1)


def beta(N, k, r):
    m, th = beta_exact_parts(N, k, r)
    return min(1.0, float(max(1 / m - 1, (k - 1) * th)) + math.sqrt(k * (k - 1) / 2) * float(th))


def beta_simple(N, k, r):
    return min(1.0, (1 + 1 / math.sqrt(2)) * (r - 1) * k / N)


# ---- operators on N bosons in the circular occupation basis --------------------------------------
def hop(N, d):
    """(a_+^dag)^d (a_-)^d / (N)_d: the average of (|+><-|)^{x d} over the d-element sets of particles."""
    M = np.zeros((N + 1, N + 1))
    for j in range(N - d + 1):
        up = math.prod(j + i for i in range(1, d + 1))
        down = math.prod(N - j - i for i in range(d))
        M[j + d, j] = math.sqrt(up * down) / math.perm(N, d)
    return M


def one_body(N):
    """dGamma/N of Z, X, Y."""
    h = hop(N, 1)
    return h + h.T, (h - h.T) / 1j, np.diag([(2 * j - N) / N for j in range(N + 1)]).astype(complex)


def hamiltonian(cost, N):
    if cost == "sq":
        S = N * one_body(N)[0]
        return ((S @ S - N * np.eye(N + 1)) / (N * (N - 1))).astype(complex)
    h = 8 * hop(N, 3)
    return ((h + h.T) / 2).astype(complex)


DEG = {"sq": 2, "c3": 3}


def circle_symbol(cost, th):
    return np.cos(th) ** 2 if cost == "sq" else np.cos(3 * th)


def condensate(N, u):
    """|z;N> for a unit vector u = (u_-, u_+)."""
    return np.array([math.sqrt(math.comb(N, j)) * u[1] ** j * u[0] ** (N - j) for j in range(N + 1)])


def solve(prob):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # counted instead; every value is compared with an independent one below
        prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-10, tol_gap_rel=1e-10, tol_feas=1e-10)
    FLAGGED[0] += prob.status == "optimal_inaccurate"
    FLAGGED[1] += 1
    assert prob.status in ("optimal", "optimal_inaccurate"), prob.status


def level(cost, N, z, x):
    """[lower, upper] for the least energy over all states on N bosons with density (I + zZ + xX)/2, and the field."""
    H, (Sz, Sx, Sy) = hamiltonian(cost, N), one_body(N)
    G = cp.Variable((N + 1, N + 1), hermitian=True)
    cons = [G >> 0, cp.real(cp.trace(G)) == 1] + [cp.real(cp.trace(S @ G)) == v for S, v in ((Sz, z), (Sx, x), (Sy, 0))]
    prob = cp.Problem(cp.Minimize(cp.real(cp.trace(H @ G))), cons)
    solve(prob)
    best = -np.inf
    for sign in (1, -1):  # the solver's sign convention for multipliers is not relied on
        a, b, c = (sign * float(cons[i].dual_value) for i in (2, 3, 4))
        best = max(best, a * z + b * x + np.linalg.eigvalsh(H - a * Sz - b * Sx - c * Sy)[0])
    return best, prob.value


def condensate_minimum(cost, N, z, x):
    """Part (a) on the circle: least energy over D_a T_N(c) D_a^dag, T_N(c) positive and Toeplitz, c_0 = 1, c_1 = z + ix."""
    D = np.diag([math.sqrt(math.comb(N, j) / 2 ** N) for j in range(N + 1)])
    T = cp.Variable((N + 1, N + 1), hermitian=True)
    cons = [T >> 0, T[0, 0] == 1, T[0, 1] == z + 1j * x] + [T[1:, 1:] == T[:-1, :-1]]
    prob = cp.Problem(cp.Minimize(cp.real(cp.trace(D @ hamiltonian(cost, N) @ D @ T))), cons)
    solve(prob)
    return prob.value


def roof_on_grid(cost, z, x, G=20000):
    """The rebit roof by a linear programme over laws on G equally spaced angles: an upper bound, off by O(1/G^2)."""
    th = 2 * np.pi * np.arange(G) / G
    res = linprog(circle_symbol(cost, th), A_eq=np.array([np.ones(G), np.cos(th), np.sin(th)]), b_eq=[1, z, x], method="highs")
    assert res.status == 0
    return res.fun


def spread(cost):
    e = np.linalg.eigvalsh(hamiltonian(cost, DEG[cost]))
    return e[-1] - e[0]


def fmt(v):
    return f"{v:.7f}"


out = {"script": "test/fd-field/check_fd-field.py",
       "command": "nice -n 10 bin/light -- .venv/bin/python -B test/fd-field/check_fd-field.py",
       "commit": subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip(),
       "status": "numerical unless a block says exact", "tolerance": TOL, "seed": 20261222, "levels": []}
lines = []

# ---- self-tests: symbols on random rays of the sphere, one-body means ------------------------------
rng = np.random.default_rng(20261222)
worst = 0.0
for N in (3, 5, 9):
    for _ in range(20):
        u = rng.normal(size=2) + 1j * rng.normal(size=2)
        u /= np.linalg.norm(u)
        v = condensate(N, u)
        nz, nx, ny = ((v.conj() @ S @ v).real for S in one_body(N))
        worst = max(worst, abs(nz ** 2 + nx ** 2 + ny ** 2 - 1), abs((v.conj() @ hamiltonian("sq", N) @ v).real - nz ** 2),
                    abs((v.conj() @ hamiltonian("c3", N) @ v).real - ((nz + 1j * nx) ** 3).real))
assert worst < 1e-12
out["symbol_error"] = worst

lines.append("beta below is the constant xi_{N,k} of the node, simple is (1 + 1/sqrt 2)(r - 1)k/N.")
# ---- the three parts ------------------------------------------------------------------------------
targets = [("sq", 0.0, 0.0), ("sq", 0.4, 0.5), ("c3", 0.0, 0.0), ("c3", 0.6, 0.2), ("sq", 0.6, 0.8), ("c3", 0.6, 0.8)]
for cost, z, x in targets:
    k, sp, pure = DEG[cost], spread(cost), abs(z * z + x * x - 1) < 1e-12
    if pure:
        roof = float(circle_symbol(cost, math.atan2(x, z)))
    else:
        roof = z * z if cost == "sq" else roof_on_grid(cost, z, x)
    lines.append(f"{cost}: z = {z}, x = {x}, roof = {fmt(roof)}, spread of K_{k} = {sp:.6f}" + ("  (pure target, r = 1)" if pure else ""))
    lines.append("   N   condensates    level        shortfall    beta*spread  simple*spread" + ("  t/(N-1)" if cost == "sq" else ""))
    prev = -np.inf
    for N in range(max(2, k), 13):
        r = 1 if pure else 2
        if pure:  # the condensate is the only state with this density: no programme to solve
            u = np.array([1, np.exp(-1j * math.atan2(x, z))]) / math.sqrt(2)
            v = condensate(N, u)
            lo = up = a = float((v.conj() @ hamiltonian(cost, N) @ v).real)
        else:
            lo, up = level(cost, N, z, x)
            a = condensate_minimum(cost, N, z, x)
        gap = roof - lo
        assert -TOL < up - lo < TOL, (cost, N, lo, up)
        assert abs(a - roof) < TOL                                      # part (a)
        assert lo >= prev - TOL and up <= roof + TOL                    # part (b), monotone and below the roof
        assert gap <= beta(N, k, r) * sp + TOL and beta(N, k, r) <= beta_simple(N, k, r) + 1e-12
        row = dict(cost=cost, z=z, x=x, N=N, roof=roof, condensates=a, level_low=lo, level_up=up, shortfall=gap,
                   bound=beta(N, k, r) * sp, simple_bound=beta_simple(N, k, r) * sp)
        if cost == "sq":
            two = 0.0 if pure else 1 / (N - 1)
            assert gap <= two + TOL
            row["two_body_bound"] = two
        if (z, x) == (0.0, 0.0):
            H = hamiltonian(cost, N)
            # field W = 0 is optimal for the roof here; e(0) = roof. Bound of the dual paragraph.
            row["mean_field_minus_ground"] = roof - np.linalg.eigvalsh(H)[0]
            assert row["mean_field_minus_ground"] <= beta(N, k, 2) * sp + 1e-9
            if cost == "sq":                                            # part (c)
                assert abs(gap - (1 / (N - 1) if N % 2 == 0 else 1 / N)) < TOL
        out["levels"].append(row)
        lines.append(f"  {N:2d}   {fmt(a):>10}  {fmt(lo):>10}   {fmt(gap):>10}   {row['bound']:9.5f}    {row['simple_bound']:9.5f}"
                     + (f"      {row['two_body_bound']:.5f}" if cost == "sq" else ""))
        prev = lo
    lines.append("")

# ---- which roof: the constant circle cost with representative I - Y x Y ------------------------------
row = []
for N in range(2, 13):
    Sy = N * one_body(N)[2]
    H = np.eye(N + 1) - (Sy @ Sy - N * np.eye(N + 1)) / (N * (N - 1))
    Gam = np.zeros((N + 1, N + 1), complex)
    Gam[0, 0] = Gam[N, N] = 0.5
    assert np.linalg.eigvalsh(H)[0] > -1e-12 and abs(np.trace(H @ Gam)) < 1e-12
    assert all(abs(np.trace(S @ Gam)) < 1e-12 for S in one_body(N))
    row.append(N)
out["I_minus_YY_level_zero_at_centre_for_N"] = row
lines.append("I - YxY at the centre: level 0 for N = 2..12, circle cost constantly 1")

# ---- exact: comparison of the constants, edges ------------------------------------------------------
cnt = 0
for r in range(1, 7):
    for N in range(1, 81):
        for k in range(1, N + 1):
            m, th = beta_exact_parts(N, k, r)
            if r == 1 or k == 1:
                assert max(1 / m - 1, (k - 1) * th) == 0
            assert beta(N, k, r) <= beta_simple(N, k, r) + 1e-12 or k == 1 and beta(N, k, r) == 0
            if r == 2 and k == 2 and N >= 3:
                assert max(1 / m - 1, th) == Fr(1, N + 1)
            cnt += 1
out["constant_comparisons"] = cnt
lines.append(f"beta <= simple bound, beta = 0 at r = 1 and at k = 1, beta = 2/(N+1) at r = k = 2, N >= 3: {cnt} triples (r,N,k)")
for r, k, N in ((2, 2, 10 ** 6), (3, 4, 10 ** 6)):
    lead = (r - 1) * (k - 1 + math.sqrt(k * (k - 1) / 2))
    assert abs(N * beta(N, k, r) - lead) < 1e-3 * lead
# exact: (L+1) sum_{j<=L} 2^j/j <= 2^{L+2}
assert all((L + 1) * sum(Fr(2 ** j, j) for j in range(1, L + 1)) <= 2 ** (L + 2) for L in range(1, 81))
lines.append("(L+1) sum_{j<=L} 2^j/j <= 2^(L+2) for L <= 80 (exact)")

out["max_ratio_shortfall_to_bound"] = {c: float(max(q["shortfall"] / q["bound"] for q in out["levels"] if q["cost"] == c and q["bound"] > 0))
                                       for c in DEG}
out["largest_bracket"] = max(q["level_up"] - q["level_low"] for q in out["levels"])
out["largest_error_part_a"] = max(abs(q["condensates"] - q["roof"]) for q in out["levels"])
lines += [f"largest shortfall/bound: {out['max_ratio_shortfall_to_bound']}", f"largest bracket of a level: {out['largest_bracket']:.2e}",
          f"largest |condensate minimum - roof|: {out['largest_error_part_a']:.2e}", f"semidefinite programmes: {FLAGGED[1]}, called inaccurate by the solver: {FLAGGED[0]}", f"commit {out['commit']}"]
out["programmes"], out["programmes_flagged_inaccurate"] = FLAGGED[1], FLAGGED[0]
json.dump(out, open("runs/fd-field/check.json", "w"), indent=1)
open("runs/fd-field/check.txt", "w").write("command: " + out["command"] + "\n\n" + "\n".join(lines) + "\n")
print("\n".join(lines), f"\nall assertions passed, {time.time() - START:.1f} s")
