"""Does the largest width of a qubit cost equal twice its distance from the observables?

Question (node rf-width, one qubit): with a = min_W ||f - y_W||_inf over ALL Hermitian W, is
max_sigma [-R_{-f}(sigma) - R_f(sigma)] = 2a, do the extremal ensembles sit on the deviation sets
E_+ and E_-, and does 2 lambda_min a <= w(rho) <= 2a hold (with the sharper middle bound
2 a t_*(rho, sigma_*))? Is the bump example exact (a = (1-delta)/2, w(rho) = lambda_min)?

From the repository root:
    bin/light -- .venv/bin/python test/rf-width/check_rf-width.py               (writes scratch only)
    bin/light -- .venv/bin/python test/rf-width/check_rf-width.py --write-runs  (writes runs/)

Writes rf-width-check.json (all numbers, parameters, seeds; the run-dependent fields, the commit,
are under the key "run") and summary.txt (the lines quoted in the node), in
scratch/rf-width/check-output/ by default (untracked, so a rerun by a reviewer does not touch the
shared checkout), and in runs/rf-width/ only with --write-runs. Exit status 1 if a check fails.

Method. Grid of rays: Bloch heights z = -1 + 0.01 k (k = 0..200) times 64 equally spaced azimuths
(the poles once). y_W(n) = c + b.n for W = c I + b.sigma.
  * a_grid: linear programme min t s.t. |f - c - b.n| <= t on the grid (a lower bound for a).
  * pair LP: max f.p - f.q over grid laws p, q with equal Bloch mean; it is a rigorous lower bound
    for max_sigma w(sigma) (grid ensembles are genuine ensembles). It is the LP dual of the
    programme for a_grid, so pair LP = 2 a_grid is automatic and is NOT evidence for the node; the
    evidence is a_grid = a_up (the grid against 10^6 random rays) and the exact values. What the
    pair LP adds is its optimal ensembles, which are checked to sit on E_+ and E_-.
  * a_up: the grid-optimal residual evaluated on 10^6 random rays and refined by local
    maximisation: a numerical upper bound for a, so max w lies in [pair LP, 2 a_up].
  * At random states: both roofs by grid linear programmes, so w_grid(rho) <= w(rho); the two
    grid-optimal witnesses (LP duals), with their extreme residuals recomputed on 2*10^5 random
    rays plus local refinement, give a numerical upper bound w_up(rho) >= w(rho). Checks:
    w_grid >= 2 lam a_up (the lower bound), w_up <= 2 a_grid (the upper bound), w_up >= 2 a sh
    (the middle bound is not refuted; sh = sh(rho, sigma_*) is the node's largest share), and its
    exact grid analogue w_grid >= 2 a_grid sh_grid, where sh_grid <= sh keeps the remainder state
    inside the grid hull.
Tolerances: LP primal and dual feasibility 1e-10 (HiGHS options, LP_OPTS); agreement of two LP
values 1e-8 (10 * TOL_LP); comparisons with exact values 1e-7.
"""

import json
import os
import subprocess
import sys

import numpy as np
from scipy.optimize import linprog, minimize

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WRITE_RUNS = "--write-runs" in sys.argv[1:]
OUT = (os.path.join(ROOT, "runs", "rf-width") if WRITE_RUNS
       else os.path.join(ROOT, "scratch", "rf-width", "check-output"))
COMMAND = "bin/light -- .venv/bin/python test/rf-width/check_rf-width.py" + (" --write-runs" if WRITE_RUNS else "")
SEED_SAMPLE = 20261208
SEED_STATES = 4
N_RANDOM_RAYS = 10**6
N_STATES = 10
DELTA = 0.2
TOL_EXACT = 1e-7
TOL_LP = 1e-9
LP_OPTS = {"primal_feasibility_tolerance": 1e-10, "dual_feasibility_tolerance": 1e-10}


def grid():
    pts = [(0.0, 0.0, -1.0), (0.0, 0.0, 1.0)]
    phis = 2 * np.pi * np.arange(64) / 64
    for k in range(1, 200):
        z = -1 + 0.01 * k
        s = np.sqrt(1 - z * z)
        pts += [(s * np.cos(p), s * np.sin(p), z) for p in phis]
    return np.array(pts)


def cost(name, n):
    x, y, z = n[..., 0], n[..., 1], n[..., 2]
    if name == "zsq":
        return z**2
    if name == "bump":  # Q = |1><1|, the south pole; q = Tr(QP) = (1 - z)/2
        q = (1 - z) / 2
        return np.maximum(0.0, (q - 1 + DELTA) / DELTA)
    if name == "mixed":
        return x * z + 0.5 * y**3
    if name == "one":
        return np.ones_like(z)
    raise ValueError(name)


def chebyshev(f, N, traceless=False):
    """min t s.t. |f - c - b.n| <= t; variables (c, b1, b2, b3, t)."""
    m = len(f)
    A1 = np.hstack([-np.ones((m, 1)), -N, -np.ones((m, 1))])   # f - c - b.n <= t
    A2 = np.hstack([np.ones((m, 1)), N, -np.ones((m, 1))])     # -(f - c - b.n) <= t
    A = np.vstack([A1, A2])
    rhs = np.concatenate([-f, f])
    bounds = [(0, 0) if traceless else (None, None)] + [(None, None)] * 3 + [(0, None)]
    res = linprog(np.r_[0, 0, 0, 0, 1.0], A_ub=A, b_ub=rhs, bounds=bounds, method="highs",
                  options=LP_OPTS)
    assert res.status == 0, res.message
    return res.x[4], res.x[0], res.x[1:4]


def pair_lp(f, N):
    m = len(f)
    A = np.zeros((5, 2 * m))
    A[0, :m] = 1
    A[1, m:] = 1
    A[2:, :m] = N.T
    A[2:, m:] = -N.T
    res = linprog(np.r_[-f, f], A_eq=A, b_eq=[1, 1, 0, 0, 0], bounds=(0, None), method="highs",
                  options=LP_OPTS)
    assert res.status == 0, res.message
    return -res.fun, res.x[:m], res.x[m:]


def roofs(f, N, r):
    """Grid roofs (inner bounds) and the grid-optimal witnesses (c, b) from the LP duals."""
    A = np.vstack([np.ones(len(f)), N.T])
    b = np.r_[1.0, r]
    lo = linprog(f, A_eq=A, b_eq=b, bounds=(0, None), method="highs", options=LP_OPTS)
    hi = linprog(-f, A_eq=A, b_eq=b, bounds=(0, None), method="highs", options=LP_OPTS)
    assert lo.status == 0 and hi.status == 0
    return lo.fun, -hi.fun, lo.eqlin.marginals, -hi.eqlin.marginals


def extreme(name, c, b, sign, rng, n_rays):
    """max over rays of sign*(f - c - b.n): random rays refined by local maximisation."""
    v = rng.standard_normal((n_rays, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    g = sign * (cost(name, v) - c - v @ b)
    best = g.max()

    def neg(angles):
        t, p = angles
        n = np.array([np.sin(t) * np.cos(p), np.sin(t) * np.sin(p), np.cos(t)])
        return -sign * (cost(name, n) - c - n @ b)

    for i in np.argsort(g)[-20:]:
        n = v[i]
        x0 = [np.arccos(np.clip(n[2], -1, 1)), np.arctan2(n[1], n[0])]
        res = minimize(neg, x0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-15})
        best = max(best, -res.fun)
    return float(best)


def width_upper(name, r, dual_lo, dual_hi, rng):
    """Upper bound for the true width from the two grid witnesses, corrected on all rays:
    R_f >= c + b.r + min(f - y_W) and -R_{-f} <= c' + b'.r + max(f - y_W')."""
    lo = dual_lo[0] + dual_lo[1:] @ r - extreme(name, dual_lo[0], dual_lo[1:], -1, rng, 200000)
    hi = dual_hi[0] + dual_hi[1:] @ r + extreme(name, dual_hi[0], dual_hi[1:], +1, rng, 200000)
    return hi - lo


def t_grid(N, r, s):
    """Largest t with rho - t sigma_* = (1 - t) tau, tau a mean of grid rays (an LP)."""
    m = len(N)
    A = np.zeros((4, m + 1))
    A[0, :m] = 1
    A[0, m] = 1
    A[1:, :m] = N.T
    A[1:, m] = s
    res = linprog(np.r_[np.zeros(m), -1.0], A_eq=A, b_eq=np.r_[1.0, r], bounds=(0, None),
                  method="highs", options=LP_OPTS)
    assert res.status == 0
    return res.x[m]


def a_upper(name, c, b, rng):
    return max(extreme(name, c, b, +1, rng, N_RANDOM_RAYS),
               extreme(name, c, b, -1, rng, N_RANDOM_RAYS))


def density(r):
    X = np.array([[0, 1], [1, 0]], complex)
    Y = np.array([[0, -1j], [1j, 0]])
    Z = np.diag([1.0, -1.0]).astype(complex)
    return (np.eye(2) + r[0] * X + r[1] * Y + r[2] * Z) / 2


def t_star(rho, sigma):
    w, U = np.linalg.eigh(rho)
    m = U @ np.diag(w**-0.5) @ U.conj().T
    top = np.linalg.eigvalsh(m @ sigma @ m).max()
    return min(1.0, 1.0 / top)


def main():
    N = grid()
    rng_sample = np.random.default_rng(SEED_SAMPLE)
    rng_states = np.random.default_rng(SEED_STATES)
    exact_a = {"zsq": 0.5, "bump": (1 - DELTA) / 2, "mixed": None}
    report, lines, ok = {"command": COMMAND, "grid_size": len(N), "delta": DELTA,
                         "seed_random_rays": SEED_SAMPLE, "seed_states": SEED_STATES,
                         "n_random_rays": N_RANDOM_RAYS, "costs": {}}, [], True
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                                capture_output=True, text=True).stdout.strip()
    except OSError:
        commit = "unknown"
    report["run"] = {"commit": commit,
                     "note": "run-dependent; every other field is reproduced exactly by a rerun"}

    for name in ["zsq", "bump", "mixed"]:
        f = cost(name, N)
        a_grid, c, b = chebyshev(f, N)
        val, p, q = pair_lp(f, N)
        a_up = a_upper(name, c, b, rng_sample)
        g = f - c - N @ b
        on_plus = np.abs(g[p > 1e-9] - a_grid).max()
        on_minus = np.abs(g[q > 1e-9] + a_grid).max()
        sigma_star = density(N.T @ p)
        lam_top = np.linalg.eigvalsh(sigma_star).max()
        entry = {"a_grid": a_grid, "pair_lp_value": val, "a_up": a_up, "W_c": c, "W_b": b.tolist(),
                 "sigma_star_bloch": (N.T @ p).tolist(), "lambda_max_sigma_star": lam_top,
                 "dev_on_E_plus": on_plus, "dev_on_E_minus": on_minus, "states": []}
        ok &= abs(val - 2 * a_grid) < 10 * TOL_LP and on_plus < 1e-7 and on_minus < 1e-7
        if exact_a[name] is not None:
            entry["a_exact"] = exact_a[name]
            ok &= abs(a_grid - exact_a[name]) < TOL_EXACT and abs(a_up - exact_a[name]) < TOL_EXACT
        worst_low, worst_up, worst_gridmid, worst_mid, bracket, ratios = (
            np.inf, -np.inf, np.inf, np.inf, 0.0, [])
        for _ in range(N_STATES):
            v = rng_states.standard_normal(3)
            r = v / np.linalg.norm(v) * 0.9 * rng_states.random() ** (1 / 3)
            rho = density(r)
            lam = (1 - np.linalg.norm(r)) / 2
            lo, hi, d_lo, d_hi = roofs(f, N, r)
            w = hi - lo                                   # w_grid <= true w
            w_up = width_upper(name, r, d_lo, d_hi, rng_sample)   # true w <= w_up
            ts = t_star(rho, sigma_star)
            tg = t_grid(N, r, N.T @ p)
            entry["states"].append({"bloch": r.tolist(), "lambda_min": lam, "R_f_grid": lo,
                                    "minus_R_minus_f_grid": hi, "w_grid": w, "w_up": w_up,
                                    "t_star": ts, "t_grid": tg})
            worst_low = min(worst_low, w - 2 * lam * a_up)      # 2 lam a <= w, genuinely
            worst_up = max(worst_up, w_up - 2 * a_grid)          # w <= 2a, genuinely
            worst_gridmid = min(worst_gridmid, w - val * tg)     # grid analogue, exact LP fact
            worst_mid = min(worst_mid, w_up - 2 * a_grid * ts)   # 2a t* <= w is not refuted
            bracket = max(bracket, w_up - w)
            ratios.append(w / (2 * lam * a_up))
        ok &= (worst_low > -TOL_EXACT and worst_up < TOL_EXACT and worst_gridmid > -TOL_EXACT
               and worst_mid > -TOL_EXACT)
        entry.update({"min_w_grid_minus_2lam_a_up": worst_low,
                      "max_w_up_minus_2a_grid": worst_up,
                      "min_w_grid_minus_2a_grid_t_grid": worst_gridmid,
                      "min_w_up_minus_2a_t_star": worst_mid, "max_w_up_minus_w_grid": bracket,
                      "min_ratio_w_grid_over_2lam_a_up": min(ratios)})
        report["costs"][name] = entry
        s = N.T @ p
        lines.append(f"cost {name}: a grid {a_grid:.10f}, pair LP/2 {val/2:.10f}, "
                     f"a upper (1e6 rays) {a_up:.10f}"
                     + (f", exact {exact_a[name]:.10f}" if exact_a[name] is not None else ""))
        lines.append(f"  largest-width state Bloch ({s[0]:+.4f}, {s[1]:+.4f}, {s[2]:+.4f}); "
                     f"extremal rays off E+ / E- by {on_plus:.1e} / {on_minus:.1e}")
        lines.append(f"  10 random states, true w in [w grid, w up], gap at most {bracket:.1e}:")
        lines.append(f"    min (w grid - 2 lam a up) = {worst_low:.4f}, "
                     f"max (w up - 2 a grid) = {worst_up:.4f}, "
                     f"min w grid/(2 lam a up) = {min(ratios):.3f}")
        lines.append(f"    min (w up - 2a sh) = {worst_mid:.1e}, "
                     f"grid analogue min (w grid - 2a sh grid) = {worst_gridmid:.1e}")

    # The bump at rho = diag(1 - lam, lam): exact w = lam, ratio 1/(1 - delta).
    f = cost("bump", N)
    a = (1 - DELTA) / 2
    sigma_star = density(np.array([0, 0, -1 + 2 * DELTA]))
    bump = []
    worst = 0.0
    for lam in [0.05, 0.1, 0.2, 0.3, 0.45]:
        r = np.array([0, 0, 1 - 2 * lam])
        lo, hi, _, _ = roofs(f, N, r)
        w = hi - lo
        ts = t_star(density(r), sigma_star)
        bump.append({"lambda_min": lam, "w_grid": w, "ratio": w / (2 * lam * a), "t_star": ts,
                     "two_a_t_star": 2 * a * ts})
        worst = max(worst, abs(w - lam), abs(2 * a * ts - lam))
    ok &= worst < TOL_EXACT
    report["bump_exact"] = {"entries": bump, "max_error": worst}
    lines.append(f"bump delta {DELTA}: w(rho) at lambda = 0.05, 0.1, 0.2, 0.3, 0.45 equals lambda "
                 f"to {worst:.1e}; ratio w/(2 lam a) = "
                 + ", ".join(f"{e['ratio']:.6f}" for e in bump)
                 + f" (exact {1/(1-DELTA):.6f}); 2a sh = w")

    # f = 1: all Hermitian W give a = 0; traceless W would give 1.
    f = cost("one", N)
    a_all = chebyshev(f, N)[0]
    a_traceless = chebyshev(f, N, traceless=True)[0]
    ok &= a_all < TOL_EXACT and abs(a_traceless - 1) < TOL_EXACT
    report["constant_cost"] = {"a_all_hermitian": a_all, "a_traceless": a_traceless}
    lines.append(f"f = 1: a over all Hermitian W {a_all:.1e}, over traceless W {a_traceless:.6f}")
    lines.append("all checks passed" if ok else "SOME CHECK FAILED")

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "rf-width-check.json"), "w") as fh:
        json.dump(report, fh, indent=1, default=float)
    with open(os.path.join(OUT, "summary.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    print(f"commit {commit}; wrote rf-width-check.json and summary.txt in {os.path.relpath(OUT, ROOT)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
