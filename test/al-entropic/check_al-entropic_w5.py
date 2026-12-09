"""Wave-5 check of al-entropic with a qubit solver written without the wave-3 author's code.

Questions:
  (i)  The attack's check (i): with the full three-component field (no symmetry assumed) and a
       general qubit state, does the smoothed roof R_tau, computed by maximising the dual
       Phi_tau(W) of Statement 2(b) on a two-dimensional sphere quadrature, obey Statement 2(c)
       (field bound), Statement 3(a) (cap bound, minimised over h), Statement 3(e)(ii), and
       Statement 4(b) (both sides), and does E = R_tau - R_f grow like (r-1) tau ln(1/tau) = tau ln(1/tau)
       for a smooth cost with two isolated nondegenerate contacts (Statement 4(c),(d))?
       Cost: f = 1 - n_x^2 (the variance of sigma_x) at Bloch vector (0.3, 0.2, 0.4); its roof
       F_Q/4 and optimal witness H come from rf-ratio (computed here from its formulas).
  (ii) The attack's finding F1 on a qubit: f = min(z^2, 2(1 - |z|)) vanishes on the equator (gap
       quadratic in one direction) and at the two poles (quadratic in two directions). At Bloch
       vector (0, 0, s) the roof is 0 and every optimal law puts mass at least s on the poles.
       Heuristic prediction: E ~ (1/2 + s/2) tau ln(1/tau), so the coefficient depends on the state
       and is not half an integer, while the free-energy term -tau ln int e^{-f/tau} dnu carries only
       (1/2) tau ln(1/tau); the rest sits in tau D(p_tau nu || p_H nu) (Statement 4(a), H = 0).
       The limit law should put mass s on the north pole and 1 - s, uniform, on the equator.

Quadrature: z in [-1, 1] by composite Gauss-Legendre panels (8 nodes), azimuth by the trapezoid
rule; nu = (dz/2)(dphi/2pi) (Statement 1(c)). Grid error = change under a finer grid.
Witness W = w0 I + w.sigma; y_W(n) = w0 + w.n; Phi_tau(w) = w.r - tau ln int e^{(w.n - f)/tau} dnu,
maximised by Newton's method (gradient r - E[n], Hessian -Cov[n]/tau).

Command (from the repository root):
  bin/light -- .venv/bin/python test/al-entropic/check_al-entropic_w5.py              # -> scratch/al-entropic/
  bin/light -- .venv/bin/python test/al-entropic/check_al-entropic_w5.py --write-runs # -> runs/al-entropic/
No random numbers. Floating point; nothing is certified.
"""

import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from scipy.special import logsumexp

OUTDIR = Path("runs/al-entropic") if "--write-runs" in sys.argv else Path("scratch/al-entropic")
OUT = OUTDIR / "al-entropic-w5.txt"
lines, fails = [], []


def log(s=""):
    print(s, flush=True)
    lines.append(s)


def check(name, ok, detail=""):
    log(f"  [{'ok' if ok else 'FAIL'}] {name} {detail}")
    if not ok:
        fails.append(name)


# ---------------- quadrature ----------------
def z_nodes(edges, k=8):
    x, w = leggauss(k)
    a, b = edges[:-1, None], edges[1:, None]
    z = (a + b) / 2 + (b - a) / 2 * x[None, :]
    wz = (b - a) / 2 * w[None, :]
    return z.ravel(), wz.ravel()


def sphere_grid(nz_panels, nphi):
    z, wz = z_nodes(np.linspace(-1, 1, nz_panels + 1))
    phi = 2 * np.pi * np.arange(nphi) / nphi
    s = np.sqrt(np.clip(1 - z * z, 0, None))
    n = np.stack([np.outer(s, np.cos(phi)).ravel(), np.outer(s, np.sin(phi)).ravel(),
                  np.repeat(z, nphi)])
    lw = np.log(np.repeat(wz / 2, nphi) / nphi)       # log of nu-weights
    return n, lw


def solve(n, lw, f, r, tau, w=None, iters=60):
    """Maximise Phi_tau(w) = w.r - tau ln sum exp((w.n - f)/tau + lw)."""
    w = np.zeros(3) if w is None else w.copy()

    def phi(w):
        e = (w @ n - f) / tau + lw
        L = logsumexp(e)
        return w @ r - tau * L, e - L

    val, lp = phi(w)
    for _ in range(iters):
        p = np.exp(lp)
        mean = n @ p
        grad = r - mean
        C = (n * p) @ n.T - np.outer(mean, mean)
        if np.linalg.norm(grad) < 1e-13:
            break
        step = np.linalg.lstsq(C / tau, grad, rcond=1e-14)[0]   # least squares: in the 1-d
        # reduction below n_x = n_y = 0 and C is singular in those directions (grad is 0 there)
        t = 1.0
        while True:
            v2, lp2 = phi(w + t * step)
            if v2 >= val - 1e-15 or t < 1e-8:
                break
            t /= 2
        w, val, lp = w + t * step, v2, lp2
    p = np.exp(lp)
    res = np.linalg.norm(n @ p - r)
    Ef = f @ p
    D = float(np.sum(p * (lp - lw)))      # D(p nu || nu) = sum p_i ln(p_i / nu_i)
    return dict(w=w, R=val, p=p, res=res, Ef=Ef, D=D)


# ---------------- case (i): f = 1 - n_x^2 at a general state ----------------
def rf_ratio_roof_and_witness(rvec):
    """rf-ratio: roof of Var(A) = F_Q/4 and witness W = B - rho^{-1/2} X rho X rho^{-1/2}
    with rho X + X rho = 2 sqrt(rho) A sqrt(rho), B = A^2 (C = I)."""
    X_, Y_, Z_ = (np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
                  np.array([[1, 0], [0, -1]], complex))
    rho = (np.eye(2) + rvec[0] * X_ + rvec[1] * Y_ + rvec[2] * Z_) / 2
    A = X_
    s, U = np.linalg.eigh(rho)
    sq = U @ np.diag(np.sqrt(s)) @ U.conj().T
    isq = U @ np.diag(1 / np.sqrt(s)) @ U.conj().T
    E = U.conj().T @ (sq @ A @ sq) @ U
    Xb = 2 * E / (s[:, None] + s[None, :])
    Xm = U @ Xb @ U.conj().T
    roof = np.trace(rho @ A @ A).real - np.trace(rho @ Xm @ Xm).real
    W = A @ A - isq @ Xm @ rho @ Xm @ isq
    # as w0 + w.n
    w0 = np.trace(W).real / 2
    wv = np.array([np.trace(W @ P).real / 2 for P in (X_, Y_, Z_)])
    lmin = s.min()
    return roof, w0, wv, lmin


def main():
    OUTDIR.mkdir(parents=True, exist_ok=True)
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True,
                            text=True).stdout.strip()
    log("check_al-entropic_w5.py (wave 5; shares no code with check_al-entropic.py); commit " + commit)
    log("command: bin/light -- .venv/bin/python test/al-entropic/check_al-entropic_w5.py"
        + (" --write-runs" if "--write-runs" in sys.argv else ""))
    log("Floating point, not certified. E = R_tau - R_f.")

    # ===== (i)
    r = np.array([0.3, 0.2, 0.4])
    roof, h0, hv, lmin = rf_ratio_roof_and_witness(r)
    log(f"\n(i) f = 1 - n_x^2 at Bloch {tuple(float(x) for x in r)}; rf-ratio: R_f = F_Q/4 = {roof:.12f} "
        f"(|x x r|^2 = {r[1]**2 + r[2]**2:.12f}); lambda_min = {lmin:.6f}")
    check("rf-ratio roof = |a x r|^2", abs(roof - (r[1] ** 2 + r[2] ** 2)) < 1e-12)
    # roof by the dual linear programme on a sphere grid (rf-duality, Statement 3), as a cross-check
    ng, lg = sphere_grid(60, 240)
    fg = 1 - ng[0] ** 2
    lp = linprog(c=-np.concatenate([[1.0], r]), A_ub=np.vstack([np.ones(ng.shape[1]), ng]).T, b_ub=fg,
                 bounds=[(None, None)] * 4, method="highs")
    log(f"  grid dual LP (rf-duality, Statement 3; {ng.shape[1]} rays): {-lp.fun:.8f}")
    check("grid dual LP within 1e-3 of the rf-ratio roof", abs(-lp.fun - roof) < 1e-3)
    gH_min = (fg - (h0 + hv @ ng)).min()
    check("rf-ratio witness: g_H >= 0 on the grid, = 0 at the two chord ends",
          gH_min > -1e-12, f"(min {gH_min:.1e})")

    # |f(n) - f(n')| = |n_x - n'_x| |n_x + n'_x| <= 2 |n - n'| = 4 dist: L = 4; osc f = 1; rank 2.
    # g_H = (n_y - r_y)^2 + (n_z - r_z)^2 on the sphere (f minus an affine function, zero exactly at
    # the two chord ends q), so g_H <= |n - q|^2 = 4 dist^2: omega_H(h) <= 4 h^2, c_+ = 4.
    L, oscf, r_ = 4.0, 1.0, 2
    gH_formula = (ng[1] - r[1]) ** 2 + (ng[2] - r[2]) ** 2
    check("rf-ratio witness gap equals (n_y - r_y)^2 + (n_z - r_z)^2",
          np.abs(fg - (h0 + hv @ ng) - gH_formula).max() < 1e-12)
    grids = [(500, 1024), (800, 1536)]
    G = [sphere_grid(*g) for g in grids]
    taus = [0.1, 0.05, 0.02, 0.01, 0.005, 0.002]
    w = None
    prev = None
    log("  tau     E            gridErr  meanRes  |w0|-bound  B3a(min h)  LB4b        UB4b        slope")
    for tau in taus:
        sols = []
        for (n, lw) in G:
            f = 1 - n[0] ** 2
            sols.append(solve(n, lw, f, r, tau, w))
        s0, s1 = sols
        w = s1["w"]
        E = s1["R"] - roof
        gerr = abs(s1["R"] - s0["R"])
        n, lw = G[1]
        f = 1 - n[0] ** 2
        gH = f - (h0 + hv @ n)
        LB = -tau * logsumexp(-gH / tau + lw)                 # Statement 4(b), lower
        # Statement 2(c): traceless part w.sigma, operator norm |w|
        fb = 2 * (r_ - 1) / (r_ * lmin) * (oscf + (r_ - 1) * tau * math.log(2 / lmin))
        # Statement 3(a), minimised over admissible h (h^2 <= r lambda_min, h < 1)
        hs = np.linspace(1e-4, min(math.sqrt(r_ * lmin), 0.9999), 4000)
        kap = hs ** 2 * (1 - r_ * lmin) / (r_ * lmin * (1 - hs ** 2))
        B3a = float(np.min(L * hs + kap * oscf + 2 * (r_ - 1) * tau * np.log(1 / hs)))
        # Statement 4(b) upper: omega_H(h) <= c_+ h^2 with c_+ = 4 (g_H <= |n - q|^2 = 4 dist^2):
        cplus = 4.0
        B4b = float(np.min(cplus * hs ** 2 + (kap + hs ** 2) * oscf + 2 * (r_ - 1) * tau * np.log(1 / hs)))
        lb3e = tau * (math.log(1 / ((r_ - 1) * lmin)) - 1)
        slope = float("nan") if prev is None else (E / tau - prev[1] / prev[0]) / math.log(prev[0] / tau)
        log(f"  {tau:<7g} {E:.6e} {gerr:.0e}    {s1['res']:.0e}   {np.linalg.norm(w) / fb:.3f}       "
            f"{B3a:.4e}  {LB:.6e} {B4b:.4e}  {'' if prev is None else f'{slope:.3f}'}")
        tol = 1e-8 + 10 * gerr
        ok = (s1["res"] < 1e-9 and np.linalg.norm(w) <= fb and LB - tol <= E <= min(B3a, B4b) + tol
              and E >= lb3e - tol)
        check(f"tau={tau}: 2(c), 3(a), 3(e)(ii), 4(b)", ok)
        prev = (tau, E)
    log(f"  last local slope of E/tau against ln(1/tau): {slope:.3f} (Statement 4(c),(d): r-1 = 1)")
    check("smooth isolated contacts: slope tends to 1", abs(slope - 1) < 0.05)
    log(f"  observation: |w_tau - h| = {np.linalg.norm(w - hv):.3e} at tau = {taus[-1]} "
        f"(traceless parts of the field and of the rf-ratio witness)")

    # ===== (ii) mixed contact set on the qubit: equator + poles
    log("\n(ii) f = min(z^2, 2(1-|z|)): contacts = equator (1 quadratic direction) + poles (2)")
    # first: the full solver at moderate tau finds no transverse field
    n, lw = sphere_grid(500, 256)
    f = np.minimum(n[2] ** 2, 2 * (1 - np.abs(n[2])))
    sol = solve(n, lw, f, np.array([0.0, 0.0, 0.5]), 0.02)
    check("full solver at s = 0.5, tau = 0.02: transverse field components vanish",
          abs(sol["w"][0]) + abs(sol["w"][1]) < 1e-10, f"(|wx|+|wy| = {abs(sol['w'][0]) + abs(sol['w'][1]):.1e})")
    # then the exact azimuthal reduction, one-dimensional in z, with panels graded at 0 and +-1
    for s in (0.5, 0.2):
        log(f"  s = {s}: predicted coefficient 1/2 + s/2 = {0.5 + s / 2:.3f}")
        prev = None
        rows = []
        for tau in (1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7):
            vals = []
            for k in (1, 2):
                a = math.sqrt(tau)
                pts = np.unique(np.concatenate([
                    np.linspace(-1, 1, 200 * k + 1),
                    np.concatenate([[-1], -1 + tau * np.geomspace(1e-3, 1e3, 60 * k)]),
                    np.concatenate([[1], 1 - tau * np.geomspace(1e-3, 1e3, 60 * k)]),
                    a * np.linspace(-12, 12, 120 * k + 1)]))
                pts = pts[(pts >= -1) & (pts <= 1)]
                z, wz = z_nodes(pts)
                fz = np.minimum(z * z, 2 * (1 - np.abs(z)))
                nn = np.vstack([0 * z, 0 * z, z])
                # warm start: the field scales like tau times a slowly varying vector
                sol = solve(nn, np.log(wz / 2), fz, np.array([0, 0, s]), tau,
                            None if prev is None else np.array([0, 0, prev[2] * tau / prev[0]]),
                            iters=200)
                vals.append(sol)
            sol = vals[1]
            gerr = abs(vals[1]["R"] - vals[0]["R"])
            E = sol["R"]
            FE = -tau * logsumexp(-fz / tau + np.log(wz / 2))      # free energy of the gap (H = 0)
            north = sol["p"][z > 1 - 1e3 * tau].sum() if tau < 1e-3 else float("nan")
            south = sol["p"][z < -1 + 1e3 * tau].sum() if tau < 1e-3 else float("nan")
            slope = float("nan") if prev is None else (E / tau - prev[1] / prev[0]) / math.log(prev[0] / tau)
            fslope = float("nan") if prev is None else (FE / tau - prev[3] / prev[0]) / math.log(prev[0] / tau)
            log(f"    tau={tau:.0e}: E = {E:.6e} (gridErr {gerr:.0e}, meanRes {sol['res']:.0e}); "
                f"slope {slope:.3f}; free energy {FE:.6e}, slope {fslope:.3f}; "
                f"(E-FE)/(tau ln(1/tau)) = {(E - FE) / (tau * math.log(1 / tau)):.3f}; "
                f"north {north:.4f} south {south:.2e}")
            rows.append((tau, slope, fslope, north, south))
            prev = (tau, E, sol["w"][2], FE)
        t, sl, fsl, no, so = rows[-1]
        check(f"s={s}: slope of E/tau tends to 1/2 + s/2 = {0.5 + s / 2:.2f}", abs(sl - (0.5 + s / 2)) < 0.02,
              f"(last {sl:.4f})")
        check(f"s={s}: free-energy slope tends to 1/2", abs(fsl - 0.5) < 0.02, f"(last {fsl:.4f})")
        check(f"s={s}: north-pole mass tends to s, south to 0", abs(no - s) < 0.02 and so < 0.02,
              f"(north {no:.4f}, south {so:.2e})")

    log("\nRESULT: " + ("all checks passed" if not fails else f"{len(fails)} FAILED: {fails}"))
    OUT.write_text("\n".join(lines) + "\n")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
