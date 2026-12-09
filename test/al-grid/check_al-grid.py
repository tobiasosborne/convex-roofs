"""Check of node al-grid (grid programme and its two-sided bound), smallest cases.

Question: on one qubit, for grids of increasing size with computed covering radius h, does the
grid programme bracket the known roof, L <= R_f(rho) <= U, for the lower ends of Statements 2
and 3 of nodes/al-grid.tex?  Is the dual steepness below b_* = (M_G - U)/(lambda_min - h^2)?
Is the feasibility threshold of Statement 1 exact for qubit grids?  Does the two-pole grid break
the formula (Statement 5)?  Does the repair of Statement 3(b) work?  Plus one qutrit sanity check
with the chart grid of Statement 4.

Command (from the repository root):
    bin/light -- .venv/bin/python test/al-grid/check_al-grid.py [--write-runs]
Output: scratch/al-grid/al-grid-output.txt and al-grid-summary.txt; with --write-runs, the same two
files in runs/al-grid/ (read by the node).  Runtime: about 30 s.

Covering radius of a qubit grid (Statement 1, qubit part): h^2 = (1-d)/2 with
d = min_{|u|=1} max_i u.x_i.  For a grid whose Bloch vectors surround the origin, d is the least
offset of the facet planes of their convex hull (scipy ConvexHull, Qhull): a facet plane n.x = c
with all x_i on one side gives max_i n.x_i = c, and for every unit u the boundary point s*u of the
hull lies on a facet, so max_i u.x_i >= s >= c.  Cross-checked by 2*10^5 random directions
(nearest grid point by a k-d tree), which can only underestimate h.

All numbers are numerical (floating point, HiGHS LP solver); tolerances are stated in the output.
Seeds: 20261208 (states, directions), 81 (perturbation of weights).
"""
import os
import subprocess
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull, cKDTree

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTDIR = os.path.join(ROOT, "runs" if "--write-runs" in sys.argv[1:] else "scratch", "al-grid")
OUT = os.path.join(OUTDIR, "al-grid-output.txt")
SUMMARY = os.path.join(OUTDIR, "al-grid-summary.txt")  # short lines, read by the node
TOL = 1e-9  # comparison tolerance for L <= R <= U and steepness bounds
lines = []
summary = []
records = {}  # (state, cost, grid) -> dict


def summ(s=""):
    summary.append(s)


def out(s=""):
    lines.append(s)
    print(s)


# ---------- linear algebra helpers ----------
def herm_basis(r):
    """Orthonormal basis of Hermitian r x r matrices for <A,B> = tr(AB)."""
    B = []
    for j in range(r):
        E = np.zeros((r, r), complex)
        E[j, j] = 1
        B.append(E)
    for j in range(r):
        for k in range(j + 1, r):
            E = np.zeros((r, r), complex)
            E[j, k] = E[k, j] = 1 / np.sqrt(2)
            B.append(E)
            F = np.zeros((r, r), complex)
            F[j, k] = -1j / np.sqrt(2)
            F[k, j] = 1j / np.sqrt(2)
            B.append(F)
    return B


def coords(B, X):
    return np.array([np.real(np.trace(b @ X)) for b in B])


def projectors(vecs):
    v = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)
    return np.einsum("ni,nj->nij", v, v.conj())


def grid_lp(P, f, rho):
    """Grid programme: min sum w_i f_i, w >= 0, sum w_i P_i = rho.  Returns (U, w, H) or None."""
    r = rho.shape[0]
    B = herm_basis(r)
    A = np.array([[np.real(np.trace(b @ Pi)) for Pi in P] for b in B])
    bvec = coords(B, rho)
    res = linprog(f, A_eq=A, b_eq=bvec, bounds=(0, None), method="highs")
    if res.status != 0:
        return None
    y = res.eqlin.marginals
    H = sum(yk * bk for yk, bk in zip(y, B))
    return res.fun, res.x, H


def symbol(H, P):
    return np.real(np.einsum("ij,nji->n", H, P))


def osc_sym(H):
    ev = np.linalg.eigvalsh(H)
    return ev[-1] - ev[0]


# ---------- qubit geometry ----------
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.array([[1, 0], [0, -1]], complex)


def bloch_state(rv):
    return 0.5 * (np.eye(2) + rv[0] * X + rv[1] * Y + rv[2] * Z)


def bloch_vectors(P):
    return np.stack([np.real(np.einsum("ij,nji->n", s, P)) for s in (X, Y, Z)], axis=1)


def rays_from_bloch(xs):
    th = np.arccos(np.clip(xs[:, 2], -1, 1))
    ph = np.arctan2(xs[:, 1], xs[:, 0])
    v = np.stack([np.cos(th / 2), np.exp(1j * ph) * np.sin(th / 2)], axis=1)
    return projectors(v)


def fibonacci(n):
    k = np.arange(n) + 0.5
    z = 1 - 2 * k / n
    phi = np.pi * (1 + 5 ** 0.5) * k
    s = np.sqrt(1 - z * z)
    return np.stack([s * np.cos(phi), s * np.sin(phi), z], axis=1)


def chart_grid(r, delta):
    """Statement 4: rays of u with u_k = 1, u_j = delta*(a + i b), |a|,|b| <= ceil(1/delta)."""
    A = int(np.ceil(1 / delta - 1e-12))
    vals = delta * np.arange(-A, A + 1)
    cplx = (vals[:, None] + 1j * vals[None, :]).ravel()
    vecs = []
    for k in range(r):
        others = np.array(np.meshgrid(*([cplx] * (r - 1)), indexing="ij")).reshape(r - 1, -1).T
        u = np.ones((others.shape[0], r), complex)
        u[:, [j for j in range(r) if j != k]] = others
        vecs.append(u)
    return projectors(np.concatenate(vecs))


def covering_qubit(xs, rng, ndir=200000):
    hull = ConvexHull(xs)
    offs = -hull.equations[:, 3]  # n.x + off = 0 form: n.x = -off, n outward unit
    i = np.argmin(offs)
    d = offs[i]
    ustar = hull.equations[i, :3]
    h = np.sqrt((1 - d) / 2)
    u = rng.normal(size=(ndir, 3))
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    dist_e, _ = cKDTree(xs).query(u)  # chord = 2 sin(theta/2) = 2 dist
    h_mc = np.max(dist_e) / 2
    return d, h, h_mc, ustar


# ---------- costs on the qubit ----------
COSTS = {
    # name: (f on Bloch vectors, exact roof at Bloch r, modulus m(t), osc f, kappa (None if not C2))
    "yZ^2": (lambda x: x[:, 2] ** 2, lambda rv: rv[2] ** 2, lambda t: min(4 * t, 1.0), 1.0, 8.0),
    "-dist(.,|0>)": (lambda x: -np.sqrt(np.clip((1 - x[:, 2]) / 2, 0, None)),
                     lambda rv: -np.sqrt((1 - rv[2]) / 2), lambda t: t, 1.0, None),
}
MAXF = {"yZ^2": 1.0, "-dist(.,|0>)": 0.0}  # max f over ALL rays (attained at a pole), not over the grid


def bounds_row(U, H, P, fvals, rho, h, lam, m, oscf, kappa):
    MG = np.max(fvals)
    b = osc_sym(H)
    g = fvals - symbol(H, P)
    trHr = np.real(np.trace(H @ rho))
    L_post = trHr + np.min(g - m(h) - h * b)                       # Statement 3(a), H as returned
    L_post2 = trHr + np.min(g - 0.5 * (kappa + 2 * b) * np.arcsin(h) ** 2) if kappa else np.nan
    if h * h < lam:
        bstar = (MG - U) / (lam - h * h)
        L_plan = U - m(h) - h * oscf / (lam - h * h)              # plan's form
        L_impr = U - m(h) - h * bstar                              # Statement 2(c)
        L_smooth = U - 0.5 * (kappa + 2 * bstar) * np.arcsin(h) ** 2 if kappa else np.nan
    else:
        bstar = L_plan = L_impr = L_smooth = np.nan
    return dict(b=b, bstar=bstar, trHr=trHr, L_plan=L_plan, L_impr=L_impr, L_smooth=L_smooth,
                L_post=L_post, L_post2=L_post2)


def main():
    rng = np.random.default_rng(20261208)
    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                             capture_output=True, text=True).stdout.strip()
    except Exception:
        rev = "?"
    out("# al-grid check output")
    out(f"# command: bin/light -- .venv/bin/python test/al-grid/check_al-grid.py {' '.join(sys.argv[1:])}  (git {rev})")
    out(f"# seeds: 20261208 (states, directions), 81 (weight perturbation); tolerance {TOL:g}")
    ok = True

    # ---- grids and covering radii ----
    grids = {}
    for n in (8, 32, 128, 512, 2048, 8192):
        grids[f"fib{n}"] = fibonacci(n)
    for delta in (0.5, 0.25, 0.125):
        grids[f"chart{delta:g}"] = bloch_vectors(chart_grid(2, delta))
    grids["octa6"] = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1.]])
    out("")
    out("[1] qubit grids: n, d (largest centred ball), h = sqrt((1-d)/2), Monte Carlo h (<= h)")
    cov = {}
    for name, xs in grids.items():
        d, h, h_mc, ustar = covering_qubit(xs, rng)
        cov[name] = (d, h, ustar)
        extra = ""
        if name.startswith("chart"):
            delta = float(name[5:])
            extra = f"  Statement-4 bound delta/sqrt2={delta / np.sqrt(2):.6f}"
            ok &= h <= delta / np.sqrt(2) + TOL
        ok &= h_mc <= h + 1e-12
        out(f"  {name:10s} n={len(xs):5d}  d={d:.6f}  h={h:.6f}  h_mc={h_mc:.6f}{extra}")

    # ---- Statement 1: feasibility threshold is exact for qubit grids ----
    out("")
    all_thr = True
    out("[2] Statement 1, qubit: state (d -/+ 1e-3) u* feasible / infeasible; 20 random states with |r|<d feasible")
    for name, xs in grids.items():
        d, h, ustar = cov[name]
        P = rays_from_bloch(xs)
        zero = np.zeros(len(xs))
        inside = grid_lp(P, zero, bloch_state((d - 1e-3) * ustar)) is not None
        outside = grid_lp(P, zero, bloch_state((d + 1e-3) * ustar)) is not None
        rnd = 0
        for _ in range(20):
            v = rng.normal(size=3)
            v *= rng.uniform(0, d - 1e-6) / np.linalg.norm(v)
            rnd += grid_lp(P, zero, bloch_state(v)) is not None
        ok &= inside and (not outside) and rnd == 20
        all_thr &= inside and (not outside) and rnd == 20
        out(f"  {name:10s} inside={inside} outside={outside} random_feasible={rnd}/20")

    # ---- Statement 2 / 3 on the qubit ----
    states = {"rho1": np.array([0.3, 0.2, 0.4]), "rho2": np.array([0.1, -0.2, -0.6])}
    v = rng.normal(size=3)
    states["rho3"] = v / np.linalg.norm(v) * 0.5
    out("")
    out("[3] qubit two-sided bound.  Columns: grid, h^2, lam_min, U, R (exact), U-R,")
    out("    L_plan (U-m-h osc/(lam-h^2)), L_2c (U-m-h b*), L_2d (smooth), L_3a (Statement 3a with the LP's H),")
    out("    L_3a' (smooth form), osc y_H, b*.  'nan' = h^2 >= lam_min, a priori bound not available.")
    for sname, rv in states.items():
        rho = bloch_state(rv)
        lam = (1 - np.linalg.norm(rv)) / 2
        out(f"  state {sname}: Bloch {np.round(rv, 4).tolist()}, lam_min={lam:.6f}")
        for cname, (fx, roof, m, oscf, kappa) in COSTS.items():
            R = roof(rv)
            out(f"   cost {cname}: R={R:.8f}")
            for gname in [k for k in grids if k.startswith("fib")] + ["chart0.125"]:
                xs = grids[gname]
                d, h, _ = cov[gname]
                P = rays_from_bloch(xs)
                fv = fx(xs)
                sol = grid_lp(P, fv, rho)
                if sol is None:
                    out(f"    {gname:10s} h^2={h * h:.5f}  infeasible")
                    ok &= not (h * h < lam)  # Statement 1: must be feasible when h^2 < lam
                    continue
                U, w, H = sol
                bd = bounds_row(U, H, P, fv, rho, h, lam, m, oscf, kappa)
                good = R <= U + TOL and abs(bd["trHr"] - U) < 1e-7
                for key in ("L_plan", "L_impr", "L_smooth", "L_post", "L_post2"):
                    if not np.isnan(bd[key]):
                        good &= bd[key] <= R + TOL
                if not np.isnan(bd["bstar"]):
                    good &= bd["b"] <= bd["bstar"] + 1e-6
                ok &= good
                records[(sname, cname, gname)] = dict(h=h, U=U, R=R, **bd)
                out(f"    {gname:10s} h^2={h * h:.5f} U={U:.8f} U-R={U - R:.2e} "
                    f"L_plan={bd['L_plan']:.5f} L_2c={bd['L_impr']:.5f} L_2d={bd['L_smooth']:.5f} "
                    f"L_3a={bd['L_post']:.6f} L_3a'={bd['L_post2']:.6f} "
                    f"oscyH={bd['b']:.4f} b*={bd['bstar']:.4f} ok={good}")

    # ---- Statement 3(b): repair of an inexact primal ----
    out("")
    out("[4] Statement 3(b): LP weights perturbed (relative 1e-6, seed 81), renormalised; t = |D|/(lam+|D|)")
    prng = np.random.default_rng(81)
    rep = []
    rv = states["rho1"]
    rho = bloch_state(rv)
    lam = (1 - np.linalg.norm(rv)) / 2
    xs = grids["fib512"]
    P = rays_from_bloch(xs)
    for cname, (fx, roof, m, oscf, kappa) in COSTS.items():
        fv = fx(xs)
        U, w, H = grid_lp(P, fv, rho)
        w2 = np.clip(w * (1 + 1e-6 * prng.normal(size=w.shape)) + 1e-9 * (w > 0), 0, None)
        w2 /= w2.sum()
        S = np.einsum("n,nij->ij", w2, P)
        D = rho - S
        nD = np.linalg.norm(D, 2)
        t = nD / (lam + nD)
        sig = rho + (1 - t) / t * D
        psd = np.linalg.eigvalsh(sig)[0] >= -1e-15
        Ucert = (1 - t) * np.dot(w2, fv) + t * MAXF[cname]  # Statement 3(b) needs max f over all rays
        good = psd and roof(rv) <= Ucert + TOL
        ok &= good
        rep.append(f"{cname} t={t:.1e} ok={good}")
        out(f"  {cname}: |Delta|_op={nD:.2e} t={t:.2e} lam_low(sigma_t)={np.linalg.eigvalsh(sig)[0]:.2e} "
            f"U_repaired-U={Ucert - U:.2e} ok={good}")

    rep_line = "; ".join(rep)
    # ---- Statement 5: two-pole grid ----
    out("")
    out("[5] Statement 5: two-pole grid, h^2 = 1/2 >= lam_min")
    exc_all = True
    P = projectors(np.eye(2, dtype=complex))
    h = 1 / np.sqrt(2)
    two = {"yZ": (lambda x: x[:, 2], lambda rv: rv[2], lambda t: min(2 * t, 2.0), 2.0),
           "yZ^2": (lambda x: x[:, 2] ** 2, lambda rv: rv[2] ** 2, lambda t: min(4 * t, 1.0), 1.0)}
    xs = np.array([[0, 0, 1.0], [0, 0, -1.0]])
    for p in (0.1, 0.3, 0.45):
        rv = np.array([0, 0, 2 * p - 1])
        rho = bloch_state(rv)
        lam = p
        for cname, (fx, roof, m, oscf) in two.items():
            fv = fx(xs)
            U, w, H = grid_lp(P, fv, rho)
            MG = fv.max()
            L_plan = U - m(h) - h * oscf / (lam - h * h)
            L_impr = U - m(h) - h * (MG - U) / (lam - h * h)
            exceeds = L_plan > U
            if cname == "yZ":
                exceeds = exceeds and L_impr > U
            ok &= exceeds
            exc_all &= exceeds
            out(f"  p={p:.2f} {cname:5s} R={roof(rv):+.4f} U={U:+.4f} L_plan={L_plan:+.4f} "
                f"L_2c={L_impr:+.4f}  lower end exceeds U: {exceeds}")
    rho = bloch_state(np.array([0.1, 0, 0]))
    feas = grid_lp(P, np.zeros(2), rho) is not None
    ok &= not feas
    out(f"  rho = (I + 0.1 X)/2: programme feasible = {feas}")
    two_line = None  # set after the boundary case below
    rho = 0.5 * np.eye(2)
    U, w, H = grid_lp(P, np.array([1.0, 1.0]), rho)
    bnd = abs(U - 1.0) < 1e-12
    ok &= bnd
    exc_all &= bnd
    out(f"  boundary h^2 = lam_min = 1/2: rho = I/2, f = yZ^2: U = {U:.4f}, roof = 0, gap U - R = osc f = 1: {bnd}")
    two_line = (f"lower end > U at p = 0.1, 0.3, 0.45 for yZ (both forms) and yZ^2 (plan form), and"
                f" U - R = osc f at p = 1/2: {exc_all}; off-diagonal state feasible: {feas}")

    # ---- qutrit sanity check, chart grid of Statement 4 ----
    out("")
    out("[6] qutrit, chart grid (Statement 4, h = delta), f = y_A^2, A = diag(1,0,-1), rho = diag(.38,.33,.29)")
    out("    exact roof Tr(A rho)^2 (rho commutes with A); m(t) = min(4t,1), kappa = 16")
    A3 = np.diag([1.0, 0, -1.0]).astype(complex)
    rho = np.diag([0.38, 0.33, 0.29]).astype(complex)
    lam = 0.29
    R = np.real(np.trace(A3 @ rho)) ** 2
    q_lines = []
    for delta in (0.5, 1 / 3, 0.25):
        P = chart_grid(3, delta)
        h = delta * np.sqrt((3 - 1) / 2)
        fv = symbol(A3, P) ** 2
        sol = grid_lp(P, fv, rho)
        U, w, H = sol
        bd = bounds_row(U, H, P, fv, rho, h, lam, lambda t: min(4 * t, 1.0), 1.0, 16.0)
        good = R <= U + TOL and all(np.isnan(bd[k]) or bd[k] <= R + TOL
                                    for k in ("L_plan", "L_impr", "L_smooth", "L_post", "L_post2"))
        ok &= good
        q_lines.append(f"h^2={h * h:.3f}: U-R={U - R:.1e}, R-L_3a'={R - bd['L_post2']:.2f}, ok={good}")
        out(f"  delta={delta:.4f} n={len(P):6d} h^2={h * h:.4f} R={R:.6f} U={U:.6f} U-R={U - R:.2e} "
            f"L_2c={bd['L_impr']:.4f} L_2d={bd['L_smooth']:.4f} L_3a={bd['L_post']:.4f} "
            f"L_3a'={bd['L_post2']:.4f} oscyH={bd['b']:.3f} b*={bd['bstar']:.3f} ok={good}")

    # ---- Statement 1 for a qutrit: random non-diagonal states with lambda_low > h^2 are feasible ----
    out("")
    out("[7] Statement 1, qutrit chart grids: 30 random states (random unitary, eigenvalues > h^2) feasible")
    q1 = []
    for delta in (0.5, 1 / 3):
        P = chart_grid(3, delta)
        h2 = (delta * np.sqrt((3 - 1) / 2)) ** 2
        nfeas = 0
        for _ in range(30):
            G = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
            Q, _ = np.linalg.qr(G)
            lam3 = h2 + 1e-6 + rng.dirichlet(np.ones(3)) * (1 - 3 * (h2 + 1e-6))
            rho = Q @ np.diag(lam3) @ Q.conj().T
            nfeas += grid_lp(P, np.zeros(len(P)), rho) is not None
        ok &= nfeas == 30
        q1.append(f"h^2={h2:.3f}: {nfeas}/30")
        out(f"  delta={delta:.4f} h^2={h2:.4f}: feasible {nfeas}/30")

    # ---- summary for the node: widths R - L and fitted orders in h ----
    summ("al-grid summary (full table: al-grid-output.txt in the same folder)")
    summ("qubit covering radii h (from the hull; Monte Carlo never exceeds it):")
    summ("  " + "  ".join(f"{k}:{cov[k][1]:.4f}" for k in ("fib32", "fib128", "fib512", "fib2048", "fib8192")))
    summ("  chart grids h vs bound delta/sqrt2: " + "  ".join(
        f"{d:g}:{cov[f'chart{d:g}'][1]:.4f}/{d / np.sqrt(2):.4f}" for d in (0.5, 0.25, 0.125)))
    summ("Statement 1 threshold exact on all 10 qubit grids: " + str(all_thr))
    summ("fitted order p in gap ~ h^p over fib128..fib8192 (least squares in logs):")
    summ("  state cost        U-R    R-L_2c  R-L_2d  R-L_3a  R-L_3a'   [fib8192: U-R, R-L_3a']")
    fg = ["fib128", "fib512", "fib2048", "fib8192"]
    for sname in states:
        for cname in COSTS:
            hs = np.array([records[(sname, cname, g)]["h"] for g in fg])
            def order(vals):
                vals = np.array(vals)
                if np.any(~np.isfinite(vals)) or np.any(vals <= 0):
                    return float("nan")
                return np.polyfit(np.log(hs), np.log(vals), 1)[0]
            rec = [records[(sname, cname, g)] for g in fg]
            pU = order([x["U"] - x["R"] for x in rec])
            p2c = order([x["R"] - x["L_impr"] for x in rec])
            p2d = order([x["R"] - x["L_smooth"] for x in rec])
            p3a = order([x["R"] - x["L_post"] for x in rec])
            p3b = order([x["R"] - x["L_post2"] for x in rec])
            last = rec[-1]
            w3 = last["R"] - (last["L_post2"] if np.isfinite(last["L_post2"]) else last["L_post"])
            summ(f"  {sname} {cname:12s} {pU:5.2f}  {p2c:6.2f}  {p2d:6.2f}  {p3a:6.2f}  {p3b:6.2f}"
                 f"   [{last['U'] - last['R']:.1e}, {w3:.1e}]")
    summ("steepness of the LP dual vs b* (fib8192): " + "  ".join(
        f"{s}/{c[:3]}:{records[(s, c, 'fib8192')]['b']:.2f}/{records[(s, c, 'fib8192')]['bstar']:.2f}"
        for s in states for c in COSTS))
    summ("Statement 3(b) repair: " + rep_line)
    summ("Statement 5, two-pole grid: " + two_line)
    summ("qutrit chart grid: " + "; ".join(q_lines))
    summ("qutrit Statement 1, random states with lambda_low > h^2 feasible: " + "; ".join(q1))

    out("")
    out(f"ALL CHECKS PASSED: {bool(ok)}")
    summ(f"ALL CHECKS PASSED: {bool(ok)}")
    os.makedirs(OUTDIR, exist_ok=True)
    with open(SUMMARY, "w") as fh:
        fh.write("\n".join(summary) + "\n")
    with open(OUT, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
