"""Check of node al-grid on the circle (section "On the circle"): the grid bound against rb-toeplitz.

Question: read on the circle of real rays (the rebit), does the a priori bound of al-grid,
Statement 2(d), give the same constant as the grid estimate of rb-toeplitz, Statement 5, and
does it bracket the rebit roof computed by src/rebit (rb-numerics)?  Concretely, for a regular
grid of G Bloch angles 2*pi*j/G and an interior Bloch number m:
  * covering radius among real rays h = sin(pi/(2G)), and 1 - 2h^2 = cos(pi/G) = r_G (rb-toeplitz);
  * Statement 1 on the circle: the grid programme is feasible at |m| < r_G, infeasible just beyond
    r_G in the direction e^{i pi/G} of a side's normal;
  * Statement 2(d) on the circle (s = theta/2 the ray angle, so kappa_f = 4 B, arcsin h = pi/(2G)):
        V_G - R  <=  E_al = (1/2)(4B + 2 b*) (pi/(2G))^2,   b* = (M_G - V_G)/(lambda_min - h^2),
    with lambda_min = (1-|m|)/2; and rb-toeplitz's  E_rbt = ((2pi/G)^2/8)(B + osc f/(r_G - r_0)).
    Algebra: E_al <= E_rbt always (b* <= 2 osc f/(r_G - r_0)); checked here.
  * Statement 3(a), smooth form, with the LP's own dual (a, b): osc y = 2|b|.
  * Statement 2(b): steepness 2|b| of the LP dual <= b*.
  * the sharp case of rb-toeplitz: f = cos^2(theta), m = 0, G = 4j+2: V_G = sin^2(pi/G), and the
    ratio E_al / (V_G - R) tends to 3/2.
B is the provable bound A_f = 2 sum_l l^2 |f_l| >= max |f''| (rb-toeplitz H3); for cos^2 it is exact.
The rebit roof R is rebit.solve (Toeplitz SDP, grid LP and hull, which agree: rb-numerics).

Command (from the repository root):
    bin/light -- .venv/bin/python test/al-grid/check_al-grid_circle.py [--write-runs]
Output: scratch/al-grid/al-grid-circle.txt; with --write-runs, runs/al-grid/al-grid-circle.txt.
Numerical (floating point; HiGHS for the grid programme; tolerance TOL below). No random numbers.
"""
import os
import subprocess
import sys
import warnings

import numpy as np
from scipy.optimize import linprog

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "src"))
import rebit  # noqa: E402

OUTDIR = os.path.join(ROOT, "runs" if "--write-runs" in sys.argv[1:] else "scratch", "al-grid")
TOL = 1e-8
lines = []


def out(s=""):
    lines.append(s)
    print(s)


def grid_lp(th, fv, m):
    A = np.vstack([np.ones_like(th), np.cos(th), np.sin(th)])
    r = linprog(fv, A_eq=A, b_eq=[1.0, m.real, m.imag], bounds=(0, None), method="highs-ds",
                options=dict(primal_feasibility_tolerance=1e-10, dual_feasibility_tolerance=1e-10))
    if r.status != 0:
        return None
    a, bx, by = r.eqlin.marginals
    return float(r.fun), r.x, float(a), complex(bx, by)


def main():
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                         capture_output=True, text=True).stdout.strip()
    out("# al-grid on the circle")
    out(f"# command: bin/light -- .venv/bin/python test/al-grid/check_al-grid_circle.py "
        f"{' '.join(sys.argv[1:])}  (git {rev}); tolerance {TOL:g}")
    ok = True
    Gs = [6, 10, 18, 34, 66, 130, 258, 514, 1026]

    # ---- covering radius and Statement 1 on the circle ----
    out("")
    out("[1] h = sin(pi/2G); 1-2h^2 vs r_G = cos(pi/G); feasibility at (r_G -/+ 1e-4) e^{i pi/G}")
    for G in Gs:
        th = 2 * np.pi * np.arange(G) / G
        h = np.sin(np.pi / (2 * G))
        rG = np.cos(np.pi / G)
        # covering radius from a fine sample of real rays: dist = |sin((theta - theta_i)/2)|
        t = np.linspace(0, 2 * np.pi, 200001)
        dd = np.abs(np.sin((t[:, None] - th[None, :]) / 2)) if G <= 66 else None
        hs = dd.min(axis=1).max() if dd is not None else np.nan
        u = np.exp(1j * np.pi / G)
        ins = grid_lp(th, np.zeros(G), (rG - 1e-4) * u) is not None
        outs = grid_lp(th, np.zeros(G), (rG + 1e-4) * u) is not None
        good = abs(1 - 2 * h * h - rG) < 1e-14 and ins and not outs and (np.isnan(hs) or hs <= h + 1e-12)
        ok &= good
        out(f"  G={G:5d} h={h:.6e} sampled_h={hs:.6e} 1-2h^2-r_G={1 - 2 * h * h - rG:+.1e} "
            f"inside={ins} outside={outs} ok={good}")

    # ---- the bounds against the rebit roof ----
    out("")
    out("[2] V_G - R, al-grid 2(d) error E_al, rb-toeplitz error E_rbt, Statement 3(a)' width with the LP dual,")
    out("    steepness 2|b| of the LP dual vs b*.  R = rebit.solve(...)['value'] (err_est shown).")
    states = [0, 0.3 + 0.2j, -0.5j, 0.6]
    fit = {}
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for key in ("sq", "c3", "c4", "q4"):
            cost = rebit.COSTS[key]
            fh = cost.fourier
            Af = 2 * sum(l * l * abs(fh[l]) for l in range(1, len(fh)))
            tt = np.linspace(0, 2 * np.pi, 1 << 16, endpoint=False)
            ft = cost.f(tt)
            oscf = ft.max() - ft.min()  # numerical (sampled); used only in the comparison E_rbt
            for m in states:
                m = complex(m)
                sol = rebit.solve(cost, m)
                R, err = sol["value"], sol["err_est"]
                r0 = abs(m)
                lam = (1 - r0) / 2
                rows = []
                for G in Gs:
                    th = 2 * np.pi * np.arange(G) / G
                    h = np.sin(np.pi / (2 * G))
                    rG = np.cos(np.pi / G)
                    if not r0 < rG:
                        continue
                    fv = cost.f(th)
                    V, w, a, b = grid_lp(th, fv, m)
                    MG = fv.max()
                    bstar = (MG - V) / (lam - h * h)
                    s2 = (np.pi / (2 * G)) ** 2
                    E_al = 0.5 * (4 * Af + 2 * bstar) * s2
                    E_rbt = (2 * np.pi / G) ** 2 / 8 * (Af + oscf / (rG - r0))
                    steep = 2 * abs(b)
                    y = a + (np.conj(b) * np.exp(1j * th)).real
                    L3 = a + (np.conj(b) * m).real + np.min(fv - y - 0.5 * (4 * Af + 2 * steep) * s2)
                    good = (R <= V + TOL + err and V - E_al <= R + TOL + err and L3 <= R + TOL + err
                            and E_al <= E_rbt + 1e-12 and steep <= bstar + 1e-6)
                    ok &= good
                    rows.append((G, V - R, E_al, E_rbt, R - L3, steep, bstar, good))
                out(f"  cost {key} m={m:.2f}: R={R:+.10f} (err_est {err:.1e}), A_f={Af:g}")
                for G, gap, Ea, Er, w3, st, bs, good in rows:
                    out(f"    G={G:5d} V-R={gap:.3e} E_al={Ea:.3e} E_rbt={Er:.3e} R-L3a'={w3:.3e} "
                        f"2|b|={st:.4f} b*={bs:.4f} ok={good}")
                sel = [r for r in rows if r[0] >= 34]
                fit[(key, m)] = (max(r[0] ** 2 * r[1] for r in sel), max(r[0] ** 2 * r[2] for r in sel))

    # ---- the sharp case ----
    out("")
    out("[3] sharp case f = cos^2, m = 0, G = 4j+2: V_G = sin^2(pi/G) and E_al / (V_G - R) -> 3/2")
    sq = rebit.COSTS["sq"]
    ratios = []
    for G in (6, 10, 18, 34, 66, 130, 258, 514, 1026):
        th = 2 * np.pi * np.arange(G) / G
        V, w, a, b = grid_lp(th, sq.f(th), 0j)
        h = np.sin(np.pi / (2 * G))
        bstar = (1 - V) / (0.5 - h * h)
        E_al = 0.5 * (8 + 2 * bstar) * (np.pi / (2 * G)) ** 2
        exact = np.sin(np.pi / G) ** 2
        good = abs(V - exact) < 1e-12
        ok &= good
        ratios.append(E_al / V)
        out(f"  G={G:5d} V_G={V:.6e} sin^2(pi/G)={exact:.6e} E_al={E_al:.6e} E_al/(V_G-R)={E_al / V:.5f} ok={good}")
    ok &= abs(ratios[-1] - 1.5) < 1e-4

    out("")
    out("[4] max over G = 34..1026 of G^2 (V_G - R) and of G^2 E_al (both stay bounded: order G^-2;")
    out("    the gap itself is not monotone in G, it depends on where the contacts fall between grid angles):")
    for (k, m), (g1, g2) in fit.items():
        out(f"  {k} m={m:.2f}: G^2(V_G-R) <= {g1:.3f}   G^2 E_al <= {g2:.3f}")
    out("")
    out(f"ALL CHECKS PASSED: {bool(ok)}")
    os.makedirs(OUTDIR, exist_ok=True)
    with open(os.path.join(OUTDIR, "al-grid-circle.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
