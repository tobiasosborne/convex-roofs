"""Does the reweighting ODE reproduce the excess cost of the fitted path, one qubit, f = Tr(ZP)^2?

Question (node al-flow, Statements 1-2). Integrate K'(beta) = C_beta^{-1} c_beta from the
largest-entropy field K(0) of rho, carrying J(beta) = int_0^beta V(s) ds. At checkpoints compare
  (1) the ODE field with an independent Newton fit of the mean at the same beta;
  (2) the excess E(beta) = int f p_beta - R_f(rho) computed directly (R_f = z0^2 exactly, rf-duality)
      with the formula int_beta^infty V(s) ds = J(beta_max) - J(beta) + tail, and the tail-free
      differences E(b_i) - E(b_{i+1}) with J(b_{i+1}) - J(b_i);
  (3) E(beta) with Var_{p_beta}(n_z) (exact for this cost: the mean of n_z is fixed at z0);
  (4) E <= G (dual gap of W_beta), G <= min_h [m_f(h) + s h + 2(r-1) tau ln(1/h)], s(W_beta) <= B(tau).
  (5) On the circle (node al-flow, "On the circle"; rb-analysis, Statements 2, 3, 5): the same cost
      f = cos^2(theta) = n_z^2 on pure rebits, rebit mean m = z0 + i x0 = (0.4, 0.3), reference law
      d theta / 2 pi. Rebit roof = z0^2. At checkpoints: Newton fit of the mean, E(beta), beta*E(beta),
      and the tail-free differences E(b_i) - E(b_{i+1}) against int V (Gauss-Legendre in ln beta).
Qubit: y_K = a.n with K = a.sigma, so s(W_beta) = 2|a|/beta; nu is uniform on the sphere,
d nu = du dphi / (4 pi), u = n_z. f(n) = n_z^2, osc f = 1, m_f(h) = min(4h, 1).
Quadrature: composite Gauss-Legendre in u (panels refined geometrically at u = z0), periodic
trapezoid in phi. Deterministic: no random numbers.

Run: bin/light -- .venv/bin/python test/al-flow/check_al-flow.py [--write-runs]
Output: scratch/al-flow/check.txt; with --write-runs, runs/al-flow/check.txt
"""

import os
import subprocess
import sys
import time

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, minimize_scalar

RHO_BLOCH = np.array([0.3, 0.2, 0.4])  # Bloch vector of rho
Z0 = RHO_BLOCH[2]
ROOF = Z0**2  # R_f(rho) for f = n_z^2 (rf-duality, opening example)
LAM_MIN = (1 - np.linalg.norm(RHO_BLOCH)) / 2
R = 2
BETA_MAX = 1.0e5
CHECKPOINTS = [0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 1e4]
N_GL = 16  # Gauss-Legendre nodes per panel
N_PHI = 64
N_PANEL_SCALES = 30
FINE = (24, 96, 40)  # refined grid (N_GL, N_PHI, scales), used only for the grid-refinement check
RTOL, ATOL = 1e-11, 1e-13
TOL_FIELD = 1e-6  # relative agreement ODE field vs Newton field
TOL_E = 1e-8  # absolute agreement of excess formulas


def build_quadrature(n_gl=N_GL, n_phi=N_PHI, scales=N_PANEL_SCALES):
    widths = [0.0] + list(np.geomspace(1e-4, 2.0, scales))
    edges = set([-1.0, 1.0])
    for w in widths:
        for e in (Z0 - w, Z0 + w):
            if -1 < e < 1:
                edges.add(e)
    edges = np.array(sorted(edges))
    x, wx = np.polynomial.legendre.leggauss(n_gl)
    us, ws = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        us.append(0.5 * (b - a) * x + 0.5 * (b + a))
        ws.append(0.5 * (b - a) * wx)
    u = np.concatenate(us)
    wu = np.concatenate(ws)
    phi = 2 * np.pi * np.arange(n_phi) / n_phi
    U, PHI = np.meshgrid(u, phi, indexing="ij")
    S = np.sqrt(np.clip(1 - U**2, 0, None))
    n = np.stack([S * np.cos(PHI), S * np.sin(PHI), U], axis=-1).reshape(-1, 3)
    w = (np.outer(wu, np.full(n_phi, 2 * np.pi / n_phi)) / (4 * np.pi)).reshape(-1)
    return n, w, len(edges) - 1


N, WQ, NPANELS = build_quadrature()
F = N[:, 2] ** 2
GRID = (N, WQ, F)


def moments(a, beta, grid=None):
    N, WQ, F = GRID if grid is None else grid
    expo = N @ a - beta * F
    m = expo.max()
    q = WQ * np.exp(expo - m)
    Z = q.sum()
    p = q / Z
    mean = p @ N
    dn = N - mean
    C = (dn * p[:, None]).T @ dn
    mf = p @ F
    df = F - mf
    cf = (dn * (p * df)[:, None]).sum(0)
    varf = p @ df**2
    lnZ = np.log(Z) + m
    return dict(mean=mean, C=C, mf=mf, cf=cf, varf=varf, lnZ=lnZ, p=p)


def newton_fit(beta, a0=None, grid=None):
    """Minimise Phi(a) = ln Z(a, beta) - a.r (strictly convex); gradient = mean - r."""
    a = np.zeros(3) if a0 is None else a0.copy()
    for _ in range(60):
        mo = moments(a, beta, grid)
        g = mo["mean"] - RHO_BLOCH
        if np.linalg.norm(g) < 1e-13:
            break
        step = np.linalg.solve(mo["C"], g)
        if np.linalg.norm(g) < 1e-6:  # quadratic convergence region: plain Newton step
            a = a - step
            continue
        phi0 = mo["lnZ"] - a @ RHO_BLOCH
        t = 1.0
        for _ in range(30):  # damped step (Armijo) far from the solution
            a1 = a - t * step
            if moments(a1, beta, grid)["lnZ"] - a1 @ RHO_BLOCH <= phi0 - 1e-4 * t * (g @ step):
                break
            t /= 2
        a = a1
    return a, np.linalg.norm(moments(a, beta, grid)["mean"] - RHO_BLOCH)


def max_entropy_field():
    r = np.linalg.norm(RHO_BLOCH)
    L = lambda k: 1 / np.tanh(k) - 1 / k - r  # mean height of e^{k n_z} on the sphere
    k = brentq(L, 1e-9, 1e3)
    return k * RHO_BLOCH / r


def rhs(t, y):
    beta = np.expm1(t)
    a = y[:3]
    mo = moments(a, beta)
    da = np.linalg.solve(mo["C"], mo["cf"])
    V = mo["varf"] - mo["cf"] @ da
    return np.concatenate([da, [V]]) * (1 + beta)  # d/dt with beta = e^t - 1


def e_of_w(w):
    """e(W) = min over the sphere of n_z^2 - w.n; minimise over phi analytically, u numerically."""
    wh = np.hypot(w[0], w[1])
    g = lambda u: u**2 - w[2] * u - wh * np.sqrt(max(1 - u * u, 0.0))
    us = np.linspace(-1, 1, 20001)
    vals = us**2 - w[2] * us - wh * np.sqrt(np.clip(1 - us**2, 0, None))
    i = int(np.argmin(vals))
    lo, hi = us[max(i - 1, 0)], us[min(i + 1, len(us) - 1)]
    res = minimize_scalar(g, bounds=(lo, hi), method="bounded", options={"xatol": 1e-14})
    return min(res.fun, vals[i])


# ---------------------------------------------------------------- the circle (pure rebits)
CIRC_M = np.array([0.4, 0.3])  # (z0, x0): rebit Bloch number 0.4 + 0.3i
CIRC_ROOF = CIRC_M[0] ** 2
CIRC_CHECKPOINTS = [0.5, 1, 2, 5, 10, 20, 50, 100, 200, 500, 1000, 1e4]
CIRC_N = 2**16
_TH = 2 * np.pi * np.arange(CIRC_N) / CIRC_N
CIRC_U = np.stack([np.cos(_TH), np.sin(_TH)], axis=1)
CIRC_F = np.cos(_TH) ** 2


def circ_moments(k, beta):
    expo = CIRC_U @ k - beta * CIRC_F
    q = np.exp(expo - expo.max())
    p = q / q.sum()
    mean = p @ CIRC_U
    du = CIRC_U - mean
    C = (du * p[:, None]).T @ du
    mf = p @ CIRC_F
    df = CIRC_F - mf
    cf = (du * (p * df)[:, None]).sum(0)
    V = p @ df**2 - cf @ np.linalg.solve(C, cf)
    lnZ = np.log(q.sum() / CIRC_N) + expo.max()
    return dict(mean=mean, C=C, mf=mf, V=V, lnZ=lnZ)


def circ_fit(beta, k0):
    k = k0.copy()
    for _ in range(80):
        mo = circ_moments(k, beta)
        g = mo["mean"] - CIRC_M
        if np.linalg.norm(g) < 1e-13:
            break
        step = np.linalg.solve(mo["C"], g)
        phi0 = mo["lnZ"] - k @ CIRC_M
        t = 1.0
        for _ in range(40):
            k1 = k - t * step
            if circ_moments(k1, beta)["lnZ"] - k1 @ CIRC_M <= phi0 - 1e-4 * t * (g @ step) or t < 1e-9:
                break
            t /= 2
        k = k1
    return k, np.linalg.norm(circ_moments(k, beta)["mean"] - CIRC_M)


def circle_section(out):
    out.append("# on the circle: f = cos^2(theta) on pure rebits, mean (z0, x0) = "
               f"{CIRC_M.tolist()}, rebit roof z0^2 = {CIRC_ROOF}, {CIRC_N} trapezoid angles, d theta/2pi")
    out.append("beta, mean_error, E, beta*E, V, beta^2*V")
    k = np.zeros(2)
    b_prev = 0.0
    Es, ok, rows = [], True, []
    xg, wg = np.polynomial.legendre.leggauss(16)
    ints = []
    for beta in CIRC_CHECKPOINTS:
        if b_prev > 0:  # int_{b_prev}^{beta} V, Gauss-Legendre in ln(beta), warm-started fits
            s0, s1 = np.log(b_prev), np.log(beta)
            J, kk = 0.0, k.copy()
            for x, w in zip(xg, wg):
                bb = np.exp(0.5 * (s1 - s0) * x + 0.5 * (s1 + s0))
                kk, _ = circ_fit(bb, kk)
                J += 0.5 * (s1 - s0) * w * bb * circ_moments(kk, bb)["V"]
            ints.append(J)
        for bb in (np.geomspace(max(b_prev, 0.05), beta, 8) if beta > 0.05 else [beta]):
            k, _ = circ_fit(bb, k)
        k, res = circ_fit(beta, k)
        mo = circ_moments(k, beta)
        E = mo["mf"] - CIRC_ROOF
        Es.append(E)
        ok &= res < 1e-11 and E >= -1e-13
        out.append(f"{beta:g}, {res:.1e}, {E:.10e}, {beta * E:.6f}, {mo['V']:.6e}, {beta**2 * mo['V']:.6f}")
        b_prev = beta
    worst = 0.0
    out.append("# circle, tail-free check: E(b_i) - E(b_{i+1}) against int_{b_i}^{b_{i+1}} V")
    for i, J in enumerate(ints):
        d = Es[i] - Es[i + 1]
        worst = max(worst, abs(d - J) / max(abs(d), 1e-300))
        out.append(f"[{CIRC_CHECKPOINTS[i]:g}, {CIRC_CHECKPOINTS[i + 1]:g}]: {d:.10e} vs {J:.10e}")
    out.append(f"# circle: largest relative tail-free discrepancy {worst:.2e} (tolerance 1e-6)")
    ok &= worst < 1e-6
    return ok


def main():
    t0 = time.time()
    out = []
    try:
        rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                             cwd=os.path.dirname(os.path.abspath(__file__))).stdout.strip()
    except Exception:
        rev = "unknown"
    out.append("# al-flow check: one qubit, f = Tr(ZP)^2 = n_z^2")
    out.append("# command: bin/light -- .venv/bin/python test/al-flow/check_al-flow.py"
               + (" --write-runs" if "--write-runs" in sys.argv[1:] else ""))
    out.append(f"# git HEAD at run: {rev}; deterministic (no seeds)")
    out.append(f"# rho Bloch vector = {RHO_BLOCH.tolist()}, roof R_f = z0^2 = {ROOF}, lambda_min = {LAM_MIN:.6f}")
    out.append(f"# quadrature: {NPANELS} GL panels x {N_GL} nodes in u, {N_PHI} trapezoid nodes in phi"
               f" ({len(WQ)} points); ODE: DOP853 in t = ln(1+beta), rtol={RTOL}, atol={ATOL}, beta_max={BETA_MAX:g}")
    a0 = max_entropy_field()
    mo0 = moments(a0, 0.0)
    out.append(f"# K(0): a = {a0.tolist()}, mean error {np.linalg.norm(mo0['mean'] - RHO_BLOCH):.2e}")
    ts = np.log1p(np.array(CHECKPOINTS + [BETA_MAX]))
    sol = solve_ivp(rhs, (0.0, ts[-1]), np.concatenate([a0, [0.0]]), method="DOP853", rtol=RTOL,
                    atol=ATOL, t_eval=ts, dense_output=False)
    assert sol.success, sol.message
    out.append(f"# ODE right-hand side evaluations: {sol.nfev}")
    A = sol.y[:3].T
    J = sol.y[3]
    # tail beyond beta_max: E ~ c/beta, V ~ c/beta^2 => tail ~ beta_max V(beta_max)
    moM = moments(A[-1], BETA_MAX)
    VM = moM["varf"] - moM["cf"] @ np.linalg.solve(moM["C"], moM["cf"])
    tail = BETA_MAX * VM
    EM = moM["mf"] - ROOF
    out.append(f"# at beta_max: E_direct = {EM:.6e}, beta_max*V = {tail:.6e} (tail estimate; "
               f"its relative difference {abs(tail - EM) / EM:.2e} is the O(1/beta_max) error of c/beta)")
    out.append("beta, |a_ode-a_newton|/|a|, mean_drift_ode, E_direct, E_formula(J+tail), |diff|, Var(n_z)-E,"
               " G(dual_gap), G_apriori_bound, s(W_beta), B(tau), lambda_low(C_beta), beta*E")
    ok = True
    Ed = []
    fine = build_quadrature(*FINE)
    fine = (fine[0], fine[1], fine[0][:, 2] ** 2)
    a_prev = a0.copy()
    b_prev = 0.0
    grid_dev = 0.0
    for k, beta in enumerate(CHECKPOINTS):
        a_ode = A[k]
        # independent Newton fit, continued in beta from the previous Newton fit (not from the ODE)
        a_new = a_prev
        for bb in np.geomspace(max(b_prev, 0.5), beta, 6)[1:] if beta > max(b_prev, 0.5) else []:
            a_new, _ = newton_fit(bb, a_new)
        a_new, res = newton_fit(beta, a_new)
        a_prev, b_prev = a_new, beta
        a_fine, _ = newton_fit(beta, a_new, fine)
        grid_dev = max(grid_dev, abs(moments(a_fine, beta, fine)["mf"] - moments(a_new, beta)["mf"]))
        mo = moments(a_new, beta)
        mo_ode = moments(a_ode, beta)
        rel = np.linalg.norm(a_ode - a_new) / np.linalg.norm(a_new)
        drift = np.linalg.norm(mo_ode["mean"] - RHO_BLOCH)
        E_direct = mo["mf"] - ROOF
        E_formula = J[-1] - J[k] + tail
        var_nz = mo["C"][2, 2]
        w = a_new / beta
        G = mo["mf"] - (w @ RHO_BLOCH + e_of_w(w))
        s = 2 * np.linalg.norm(w)
        hs = np.geomspace(1e-8, 1, 4000)
        bound = np.min(np.minimum(4 * hs, 1) + s * hs + 2 * (R - 1) / beta * np.log(1 / hs))
        tau = 1 / beta
        B = 2 / LAM_MIN * (1 + min(4 * LAM_MIN / 2, 1) + 2 * (R - 1) * tau * np.log(2 / LAM_MIN))
        lowC = np.linalg.eigvalsh(mo["C"])[0]
        Ed.append(E_direct)
        diff = abs(E_direct - E_formula)
        row_ok = (rel < TOL_FIELD and diff < TOL_E and abs(var_nz - E_direct) < 1e-10
                  and -1e-12 <= E_direct <= G + 1e-12 and G <= bound + 1e-12 and s <= B and res < 1e-11)
        ok &= row_ok
        out.append(f"{beta:g}, {rel:.2e}, {drift:.2e}, {E_direct:.10e}, {E_formula:.10e}, {diff:.2e}, "
                   f"{var_nz - E_direct:.1e}, {G:.6e}, {bound:.6e}, {s:.4f}, {B:.2f}, {lowC:.3e}, {beta * E_direct:.6f}"
                   + ("" if row_ok else "  <-- FAIL"))
    out.append("# tail-free check: E(b_i) - E(b_{i+1}) against J(b_{i+1}) - J(b_i)")
    worst = 0.0
    for k in range(len(CHECKPOINTS) - 1):
        d1 = Ed[k] - Ed[k + 1]
        d2 = J[k + 1] - J[k]
        worst = max(worst, abs(d1 - d2))
        out.append(f"[{CHECKPOINTS[k]:g}, {CHECKPOINTS[k + 1]:g}]: {d1:.10e} vs {d2:.10e}, |diff| {abs(d1 - d2):.2e}")
    ok &= worst < TOL_E
    out.append(f"# largest tail-free discrepancy: {worst:.2e} (tolerance {TOL_E:g})")
    out.append(f"# grid refinement: largest change of int f p_beta at the checkpoints on the grid "
               f"(N_GL, N_PHI, scales) = {FINE}: {grid_dev:.2e}")
    ok &= grid_dev < TOL_E
    out.append(f"# tolerances: field {TOL_FIELD:g} relative, excess {TOL_E:g} absolute, Var identity 1e-10")
    ok &= circle_section(out)
    out.append(f"# RESULT: {'PASS' if ok else 'FAIL'}; wall time {time.time() - t0:.1f} s")
    text = "\n".join(out) + "\n"
    here = os.path.dirname(os.path.abspath(__file__))
    sub = "runs" if "--write-runs" in sys.argv[1:] else "scratch"
    rundir = os.path.join(here, "..", "..", sub, "al-flow")
    os.makedirs(rundir, exist_ok=True)
    with open(os.path.join(rundir, "check.txt"), "w") as fh:
        fh.write(text)
    print(text)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
