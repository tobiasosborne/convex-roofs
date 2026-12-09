"""The width on the circle (node rf-width, paragraph "On the circle").

Question. For the rebit costs f = cos 3theta and f = cos^2 theta on the circle of pure rebits, what
is the width w(m) = max - min of the mean cost over the circle laws with first Fourier coefficient
c_1 = m (Bloch number m = z + i x)? For f = cos 3theta: is the distance from the observables a = 1,
is w(m) = 2 exactly on the hexagon conv E_+ cap conv E_- = {|Re(m e^{-i pi j/3})| <= 1/2, j = 0, 1, 2}
and below 2 outside it, and where does w(m) sit between the bounds of the node's statement (iv),
2 lambda_min a = 1 - |m| <= 2 a sh(rho, sigma_*) <= w(m) <= 2a = 2? For f = cos^2 theta: is
w(m) = 1 - |m|^2 (proved by hand in the node)?

From the repository root:
    bin/light -- .venv/bin/python test/rf-width/circle_rf-width.py               (writes scratch only)
    bin/light -- .venv/bin/python test/rf-width/circle_rf-width.py --write-runs  (writes runs/)
Output: circle.json (all numbers) and circle.txt (the lines quoted in the node), in
scratch/rf-width/check-output/ by default and in runs/rf-width/ only with --write-runs.

Method (floating point; no random numbers).
  * Width by the moment matrix of rb-toeplitz, Statement 3: the least and the largest mean cost
    are the minimum and the maximum of the integral written with c_0 = 1, c_1 = m, c_2, ..., c_k
    over Hermitian Toeplitz T_k(c) >= 0 (cvxpy, solver CLARABEL); for cos 3theta the mean cost is
    Re c_3, for cos^2 theta it is (1 + Re c_2)/2.
  * Width by a second method that shares nothing with the first: linear programmes over laws on
    3600 equally spaced circle points with mean m (HiGHS). Grid laws are genuine laws, so the grid
    width is a lower bound for the true width.
  * a on the circle: Chebyshev linear programme min t s.t. |f - c0 - c1 cos - c2 sin| <= t on the
    grid (a lower bound for a; W = 0 gives the upper bound ||f||_inf = 1).
  * The middle bound: sh(rho, sigma) = largest t with t sigma <= rho, maximised over sigma on a
    grid of the hexagon (polar grid, 200 x 120 points plus the six vertices); every grid sigma has
    width 2 (node, (iii)), so each value 2 sh is a valid lower bound for w by (iv). The column
    "max 2 sh (grid)" is the largest value over these grid states, so it is a lower estimate of the
    best middle bound; at a mean m inside the hexagon the exact best value is 2 (take sigma = rho).
Tolerances (as in the code): the SDP and LP widths agree two-sidedly within 1e-4, and one-sidedly
the LP width (grid laws are genuine laws) is at most the SDP width plus 1e-6; the observed largest
difference is a few 1e-6. Comparisons with exact values: 1e-6 for a and for the width 2 inside the
hexagon; 1e-4 for the cos^2 widths against 1 - |m|^2; outside the hexagon w < 2 - 1e-4.
"""

import json
import os
import sys

import cvxpy as cp
import numpy as np
from scipy.optimize import linprog

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WRITE_RUNS = "--write-runs" in sys.argv[1:]
OUT = (os.path.join(ROOT, "runs", "rf-width") if WRITE_RUNS
       else os.path.join(ROOT, "scratch", "rf-width", "check-output"))
COMMAND = ("bin/light -- .venv/bin/python test/rf-width/circle_rf-width.py"
           + (" --write-runs" if WRITE_RUNS else ""))
NGRID = 3600
TH = 2 * np.pi * np.arange(NGRID) / NGRID
TOL = 1e-6


def width_sdp(k, coeff, m):
    """max - min of Re(sum_l coeff[l] c_l) + const over T_k(c) >= 0, c_0 = 1, c_1 = m."""
    vals = []
    for sign in (+1, -1):
        T = cp.Variable((k + 1, k + 1), hermitian=True)
        cons = [T >> 0]
        cons += [T[j, j] == 1 for j in range(k + 1)]
        cons += [T[j, j + 1] == m for j in range(k)]
        for d in range(2, k + 1):
            cons += [T[j, j + d] == T[0, d] for j in range(1, k + 1 - d)]
        obj = sum(coeff[l] * cp.real(T[0, l]) for l in coeff)
        prob = cp.Problem(cp.Maximize(sign * obj), cons)
        prob.solve(solver=cp.CLARABEL)
        vals.append(sign * prob.value)
    return vals[0] - vals[1]


def width_lp(fvals, m):
    A = np.vstack([np.ones(NGRID), np.cos(TH), np.sin(TH)])
    b = np.array([1.0, m.real, m.imag])
    lo = linprog(fvals, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    hi = linprog(-fvals, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    return -hi.fun - lo.fun


def chebyshev_a(fvals):
    # variables c0, c1, c2, t ; minimise t s.t. +-(f - c0 - c1 cos - c2 sin) <= t
    B = np.vstack([np.ones(NGRID), np.cos(TH), np.sin(TH)]).T
    A_ub = np.vstack([np.hstack([-B, -np.ones((NGRID, 1))]), np.hstack([B, -np.ones((NGRID, 1))])])
    b_ub = np.concatenate([-fvals, fvals])
    res = linprog([0, 0, 0, 1], A_ub=A_ub, b_ub=b_ub, bounds=[(None, None)] * 4, method="highs")
    return res.x[3]


def density(m):
    return 0.5 * np.array([[1 + m.real, m.imag], [m.imag, 1 - m.real]])   # (I + zZ + xX)/2


def share(rho, sigma):
    w, V = np.linalg.eigh(rho)
    s = V @ np.diag(w ** -0.5) @ V.T
    return min(1.0, 1.0 / np.linalg.eigvalsh(s @ sigma @ s).max())


def in_hexagon(m):
    return all(abs((m * np.exp(-1j * np.pi * j / 3)).real) <= 0.5 + 1e-12 for j in range(3))


def hexagon_grid():
    pts = [np.exp(1j * (np.pi / 6 + np.pi * j / 3)) / np.sqrt(3) for j in range(6)]
    for ang in np.linspace(0, 2 * np.pi, 120, endpoint=False):
        u = np.exp(1j * ang)
        # radius of the hexagon boundary in direction u
        R = min(0.5 / abs((u * np.exp(-1j * np.pi * j / 3)).real) for j in range(3)
                if abs((u * np.exp(-1j * np.pi * j / 3)).real) > 1e-12)
        pts += list(u * R * np.linspace(0, 1, 200))
    return pts


def main():
    report = {"command": COMMAND, "grid_points": NGRID, "points": []}
    lines = []
    ok = True
    f3 = np.cos(3 * TH)
    a3 = chebyshev_a(f3)
    ok &= abs(a3 - 1) < TOL
    report["a_cos3_grid"] = a3
    lines.append(f"cos 3theta: a on the circle grid {a3:.9f} (W = 0 gives 1; exact 1)")
    hexg = hexagon_grid()
    dirs = [("0", 1.0 + 0j), ("pi/6", np.exp(1j * np.pi / 6))]
    radii = [0.0, 0.25, 0.5, 0.55, 0.6, 0.75, 0.9]
    lines.append("cos 3theta: |m| along angle 0 (hexagon edge at 0.5) and pi/6 (vertex at 0.5774):")
    lines.append("  angle  |m|   in hex  w (moment matrix)  w (grid LP)  1-|m|  max 2 sh (grid)  2")
    for dname, u in dirs:
        for rr in radii:
            m = rr * u
            w_sdp = width_sdp(3, {3: 1.0}, m)
            w_lp = width_lp(f3, m)
            rho = density(m)
            best = max(share(rho, density(s)) for s in hexg) if rr < 1 else 0.0
            inside = in_hexagon(m)
            ok &= abs(w_sdp - w_lp) < 1e-4 and w_lp <= w_sdp + TOL
            ok &= (abs(w_sdp - 2) < TOL) if inside else (w_sdp < 2 - 1e-4)
            ok &= (1 - rr) <= 2 * best + TOL and 2 * best <= w_sdp + TOL and w_sdp <= 2 + TOL
            report["points"].append({"direction": dname, "abs_m": rr, "m": [m.real, m.imag],
                                     "in_hexagon": inside, "w_moment_matrix": w_sdp,
                                     "w_grid_lp": w_lp, "two_lambda_min_a": 1 - rr,
                                     "max_two_share_over_hexagon_grid": 2 * best})
            lines.append(f"  {dname:>5}  {rr:4.2f}  {str(inside):>5}  {w_sdp:17.6f}  {w_lp:11.6f}"
                         f"  {1 - rr:5.3f}  {2 * best:15.6f}  2")
    # cos^2 theta: w(m) = 1 - |m|^2
    f2 = np.cos(TH) ** 2
    worst = 0.0
    for dname, u in dirs + [("pi/2", 1j)]:
        for rr in radii:
            m = rr * u
            w_sdp = width_sdp(2, {2: 0.5}, m)
            w_lp = width_lp(f2, m)
            worst = max(worst, abs(w_sdp - (1 - rr ** 2)), abs(w_lp - (1 - rr ** 2)))
    ok &= worst < 1e-4
    report["cos2_max_error_vs_1_minus_m2"] = worst
    lines.append("  (max 2 sh (grid): over the grid states of the hexagon; inside the hexagon the exact best is 2)")
    lines.append(f"(cos theta)**2: w(m) = 1 - |m|**2 at 21 points (both methods) to {worst:.1e}")
    lines.append("all checks passed" if ok else "SOME CHECK FAILED")
    report["all_passed"] = bool(ok)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "circle.json"), "w") as fh:
        json.dump(report, fh, indent=1, default=float)
    with open(os.path.join(OUT, "circle.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
