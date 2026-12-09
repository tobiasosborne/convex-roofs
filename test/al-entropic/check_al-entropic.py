#!/usr/bin/env python3
"""Smallest-case check of node al-entropic (cooling the smoothed roof).

Question.  For one qubit, does the smoothed roof R_tau, computed numerically through its dual
(node al-entropic, Statement 2(b)), lie between the node's lower bounds and its upper bounds
(Statements 3 and 4)?  How does R_tau - R_f scale with tau for a Lipschitz cone cost (rate
2 tau ln(1/tau)), a smooth cost with two contacts (rate tau ln(1/tau)) and a cost whose contacts
form a circle (rate tau ln(1/tau)/2)?  Where do the minimisers p_tau nu go as tau -> 0
(Statements 3(c), 5 and the conjecture of the node)?  Part A checks the cap facts (Statement 1) by
Monte Carlo for r = 2, 3, 4, and part B checks that kappa is the least admissible constant.

Command (from the repository root):
    bin/light -- .venv/bin/python test/al-entropic/check_al-entropic.py --write-runs
(without --write-runs the outputs go to scratch/al-entropic/).  Labels follow the node's
statement numbers since wave 5; E = R_tau - R_f is the excess (D is kept for relative entropy).

Outputs: runs/al-entropic/al-entropic-output.txt (LaTeX-safe summary quoted by the node) and
runs/al-entropic/al-entropic-data.json (all numbers, parameters, seeds, commit).

Exact roofs used: R_f(rho) = s^2 for f = Var(sigma_x) = 1 - x^2 at Bloch vector (0,0,s) (node
rf-ratio, opening example and Statement 2); R_f = 0 for the cone cost (two-pole ensemble), for
z^2 at I/2 (equator) and for the four-point cost (four equatorial rays), since these costs are
>= 0 and vanish on an ensemble of the given mean.  Everything is numerical (floating point);
nothing here is certified.
"""
import json
import math
import os
import subprocess
import sys
import time

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import erf, i0e, i1e, logsumexp

T0 = time.time()
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUTDIR = os.path.join(ROOT, "runs" if "--write-runs" in sys.argv else "scratch", "al-entropic")
os.makedirs(OUTDIR, exist_ok=True)
SEED = 20261208
TAUS = [0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001, 0.0005]
lines = []          # LaTeX-safe summary lines
data = {}           # everything
fails = []


def out(s=""):
    print(s)
    lines.append(s)


def check(cond, msg):
    if not cond:
        fails.append(msg)
        out("FAIL " + msg)


def git_head():
    try:
        return subprocess.check_output(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"],
                                       text=True).strip()
    except Exception:
        return "unknown"


# ---------------------------------------------------------------------------------------------
# Part A: caps.  nu(dist <= h) = h^(2(r-1)); mean of the cap law = (1-h^2) Q + h^2 I / r.
# ---------------------------------------------------------------------------------------------
def part_a():
    rng = np.random.default_rng(SEED)
    n = 200_000
    res = []
    worst = 0.0
    for r in (2, 3, 4):
        g = (rng.standard_normal((n, r)) + 1j * rng.standard_normal((n, r))) / math.sqrt(2)
        z = g / np.linalg.norm(g, axis=1, keepdims=True)
        u = 1.0 - np.abs(z[:, 0]) ** 2          # dist^2 to Q = e_1
        for h in (0.3, 0.6):
            inside = u <= h * h
            frac = inside.mean()
            pred = h ** (2 * (r - 1))
            se = math.sqrt(pred * (1 - pred) / n)
            zc = z[inside]
            M = (zc[:, :, None] * zc.conj()[:, None, :]).mean(axis=0)
            Mp = h * h * np.eye(r) / r
            Mp[0, 0] += 1 - h * h
            merr = np.abs(M - Mp).max()
            tol_m = 5.0 / math.sqrt(inside.sum())
            zscore = abs(frac - pred) / se
            worst = max(worst, zscore)
            check(zscore < 5, f"cap mass r={r} h={h}")
            check(merr < tol_m, f"cap mean r={r} h={h}")
            res.append(dict(r=r, h=h, mass=frac, pred=pred, z=zscore, mean_err=merr, tol=tol_m))
    data["A_caps"] = dict(n=n, seed=SEED, rows=res)
    out("A. Caps (Monte Carlo, n = 200000 rays per rank, seed %d):" % SEED)
    for row in res:
        out("   r=%d h=%.1f  mass %.5f  predicted %.5f  (%.2f s.e.)  cap-mean error %.1e (tol %.1e)"
            % (row["r"], row["h"], row["mass"], row["pred"], row["z"], row["mean_err"], row["tol"]))


# ---------------------------------------------------------------------------------------------
# Part B: kappa is the least c with rho_minus >= (1-c) rho, and kappa = 1 at h^2 = r lambda_min.
# ---------------------------------------------------------------------------------------------
def kappa(h, r, lmin):
    return h * h * (1 - r * lmin) / (r * lmin * (1 - h * h))


def part_b():
    rng = np.random.default_rng(SEED + 1)
    worst = 0.0
    worst_one = 0.0
    for r in (2, 3, 4):
        for _ in range(20):
            G = rng.standard_normal((r, r)) + 1j * rng.standard_normal((r, r))
            rho = G @ G.conj().T
            rho /= np.trace(rho).real
            lam = np.linalg.eigvalsh(rho)
            lmin = lam[0]
            for frac in (0.3, 0.7, 1.0):
                h2 = frac * r * lmin
                if h2 >= 1:
                    continue
                k = kappa(math.sqrt(h2), r, lmin)
                rm = (rho - h2 * np.eye(r) / r) / (1 - h2)
                ev = np.linalg.eigvalsh(rm - (1 - k) * rho)
                worst = max(worst, abs(ev[0]))
                check(ev[0] > -1e-12, "kappa admissible")
                if frac == 1.0:
                    worst_one = max(worst_one, abs(k - 1))
    check(worst < 1e-12 and worst_one < 1e-12, "kappa least / kappa=1 at the radius")
    data["B_kappa"] = dict(seed=SEED + 1, worst_least_eig=worst, worst_kappa_minus_1=worst_one)
    out("B. kappa (60 random states, r = 2,3,4, seed %d): least eigenvalue of" % (SEED + 1))
    out("   rho_minus - (1-kappa) rho is 0 up to %.1e; kappa = 1 at h^2 = r lambda_min up to %.1e"
        % (worst, worst_one))


# ---------------------------------------------------------------------------------------------
# Part C: one-dimensional qubit problems.  Witness W = w sigma_z (by symmetry), y_W = w z.
# Grid: hemispheres, z = +-(1 - 2 s^2), nu-weight 2 s ds, s in [0, 1/sqrt 2], graded GL panels.
# ---------------------------------------------------------------------------------------------
def grid_1d(npan=400, m=16):
    edges = np.concatenate([[0.0], np.geomspace(1e-9, 1 / math.sqrt(2), npan)])
    x, w = leggauss(m)
    a, b = edges[:-1, None], edges[1:, None]
    s = ((b - a) / 2 * x[None, :] + (a + b) / 2).ravel()
    ws = ((b - a) / 2 * w[None, :]).ravel()
    S = np.concatenate([s, s])
    sign = np.concatenate([np.ones_like(s), -np.ones_like(s)])
    z = sign * (1 - 2 * S * S)
    om = np.concatenate([2 * s * ws, 2 * s * ws])        # sums to 1
    one_m_z2 = 4 * S * S * (1 - S * S)                   # 1 - z^2, accurate near the poles
    d_near = S                                           # dist to the pole of this hemisphere
    d_far = np.sqrt(1 - S * S)                           # dist to the other pole
    return dict(z=z, om=om, omz2=one_m_z2, dn=d_near, df=d_far, sign=sign)


class Case:
    """A qubit cost depending on (z, phi) whose phi-average of exp(-f/tau) is known in closed form."""

    def __init__(self, name, kind, s_target, Rf, L, osc, omega):
        self.name, self.kind, self.s, self.Rf, self.L, self.osc = name, kind, s_target, Rf, L, osc
        self.omega = omega      # omega_H(h) upper bound used in Statement 4(b)
        self.lmin = (1 - abs(s_target)) / 2

    def ell(self, G, tau):
        """ln E_phi exp(-f/tau) and E[f | z] under the phi-tilted law."""
        z = G["z"]
        if self.kind == "cone":
            f = np.minimum(G["dn"], G["df"])
            return -f / tau, f
        if self.kind == "band":
            f = z * z
            return -f / tau, f
        if self.kind == "var":                           # f = 1 - x^2
            a = G["omz2"] / (2 * tau)
            ell = -z * z / tau + np.log(i0e(a))
            ex2 = G["omz2"] * (1 + i1e(a) / i0e(a)) / 2
            return ell, 1 - ex2
        raise ValueError

    def ell_H(self, G, tau):
        """ln E_phi exp(-g_H/tau) for the optimal witness H with e(H) = 0."""
        if self.kind in ("cone", "band"):
            return self.ell(G, tau)[0]                   # H = 0
        a = G["omz2"] / (2 * tau)                        # g_H = y^2 + (z - s)^2
        return -(G["z"] - self.s) ** 2 / tau + np.log(i0e(a))


def solve_1d(case, G, tau, w0=0.0):
    ell, fb = case.ell(G, tau)
    lo = np.log(G["om"]) + ell
    z = G["z"]

    def phi(w):
        return w * case.s - tau * logsumexp(lo + w * z / tau)

    w = w0
    for it in range(200):
        e = lo + w * z / tau
        p = np.exp(e - logsumexp(e))
        mz = p @ z
        vz = p @ (z - mz) ** 2
        g = case.s - mz
        if abs(g) < 1e-14:
            break
        step = tau * g / vz
        f0 = phi(w)
        t = 1.0
        while phi(w + t * step) < f0 - 1e-15 and t > 1e-8:
            t /= 2
        w += t * step
    e = lo + w * z / tau
    p = np.exp(e - logsumexp(e))
    R = phi(w)
    Ef = p @ fb
    return dict(w=w, R=R, mean_res=abs(p @ z - case.s), Ef=Ef, p=p, iters=it)


def b2(case, tau, r=2):
    hmax = min(math.sqrt(r * case.lmin), 1 - 1e-12)
    h = np.geomspace(1e-8, hmax, 40000)
    k = h * h * (1 - r * case.lmin) / (r * case.lmin * (1 - h * h))
    val = case.L * h + k * case.osc + 2 * (r - 1) * tau * np.log(1 / h)
    i = np.argmin(val)
    return val[i], h[i]


def b2_rate(case, tau, r=2):
    """Statement 3(d): closed form after h = 2(r-1)tau/L, valid for tau <= tau_0."""
    L, lm = case.L, case.lmin
    tau0 = L * math.sqrt(r * lm / 2) / (2 * (r - 1))
    if tau > tau0:
        return float("nan")
    return (2 * (r - 1) * tau * (1 + math.log(L / (2 * (r - 1) * tau)))
            + 8 * (r - 1) ** 2 * (1 - r * lm) * tau * tau * case.osc / (r * lm * L * L))


def b3(case, tau, r=2):
    hmax = min(math.sqrt(r * case.lmin), 1 - 1e-12)
    h = np.geomspace(1e-8, hmax, 40000)
    k = h * h * (1 - r * case.lmin) / (r * case.lmin * (1 - h * h))
    val = case.omega(h) + (k + h * h) * case.osc + 2 * (r - 1) * tau * np.log(1 / h)
    return val.min()


def part_c():
    G = grid_1d()
    G2 = grid_1d(npan=800, m=20)                          # refinement, for the grid error
    s0 = 0.4
    cases = [
        Case("var", "var", s0, s0 * s0, 4.0, 1.0, lambda h: 4 * h * h),
        Case("cone", "cone", s0, 0.0, 1.0, 1 / math.sqrt(2), lambda h: h),
        Case("cone-I/2", "cone", 0.0, 0.0, 1.0, 1 / math.sqrt(2), lambda h: h),
        Case("band-I/2", "band", 0.0, 0.0, 4.0, 1.0, lambda h: 4 * h * h * (1 - h * h)),
    ]
    out("C. One qubit, 1-d quadrature after the exact azimuthal integral (grid: 2 x 400 graded")
    out("   Gauss-Legendre panels of 16 nodes; grid error = change on 2 x 800 panels of 20 nodes).")
    out("   var: f = 1 - x^2 at Bloch (0,0,0.4), R_f = 0.16 (rf-ratio), L = 4, osc f = 1.")
    out("   cone: f = min dist to the poles at Bloch (0,0,0.4), R_f = 0, L = 1, osc f = 1/sqrt2.")
    out("   cone-I/2, band-I/2 (f = z^2): exact R_tau known in closed form.")
    out("   Columns: tau, E = R_tau - R_f, LB3 = -tau ln int exp(-g_H/tau), B2 = Statement 3(a) bound")
    out("   minimised over h, B3 = Statement 4(b) bound, c = local slope of E/tau against ln(1/tau).")
    # the constant c_minus of Statement 4(d) for the smooth cost: min g_H / dist(P, C(H))^2 on a 2-d grid.
    th = np.linspace(1e-4, math.pi - 1e-4, 1501)[:, None]
    ph = np.linspace(0, 2 * math.pi, 3001)[None, :]
    x, y, zz = np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th) + 0 * ph
    c = math.sqrt(1 - s0 * s0)
    gH = y * y + (zz - s0) ** 2
    d2 = np.minimum((1 - (c * x + s0 * zz)) / 2, (1 - (-c * x + s0 * zz)) / 2)
    mask = d2 > 1e-8
    cminus = float((gH[mask] / d2[mask]).min())
    out_h5 = ("   var: g_H = y^2 + (z - 0.4)^2 (from the rf-ratio witness); min g_H / dist(P,C(H))^2")
    out_h5b = ("        on a 1501 x 3001 grid = %.4f, so Statement 4(d) holds with c_minus about %.3f" % (cminus, cminus))
    gap_pred = {"var": 0.0, "cone": 0.7 * math.log(1.4) + 0.3 * math.log(0.6),
                "cone-I/2": 0.0, "band-I/2": 0.0}
    data["C"] = {"var_H5_constant": cminus}
    for case in cases:
        rows = []
        w = 0.0
        out("   [%s]" % case.name)
        prev = None
        for tau in TAUS:
            sol = solve_1d(case, G, tau, w)
            w = sol["w"]
            sol2 = solve_1d(case, G2, tau, w)
            gerr = abs(sol2["R"] - sol["R"])
            D = sol["R"] - case.Rf
            lb3 = -tau * logsumexp(np.log(G["om"]) + case.ell_H(G, tau))
            B2, hopt = b2(case, tau)
            B3 = b3(case, tau)
            br = b2_rate(case, tau)
            lam_lb = tau * math.log(1 / (math.e * case.lmin))      # Statement 3(e)(ii), r = 2
            row = dict(tau=tau, w=w, R=sol["R"], D=D, mean_res=sol["mean_res"], grid_err=gerr,
                       cost_excess=sol["Ef"] - case.Rf, tauD=sol["R"] - sol["Ef"], LB3=lb3,
                       B2=B2, h_opt=hopt, B2rate=br, B3=B3, lmin_lb=lam_lb)
            if case.name == "cone":
                row["north_mass"] = float(sol["p"][G["sign"] > 0].sum())
            if case.name == "band-I/2":
                exact = -tau * math.log(math.sqrt(math.pi * tau) * erf(1 / math.sqrt(tau)) / 2)
                row["exact"] = exact
                row["P(|z|>0.1)"] = float(sol["p"][np.abs(G["z"]) > 0.1].sum())
                row["P_bound"] = 2 * 0.9 * math.exp(-3 * 0.01 / (4 * tau)) / 0.1
            if case.name == "cone-I/2":
                a = 1 / math.sqrt(2)
                row["exact"] = -tau * math.log(4 * tau * tau * (1 - math.exp(-a / tau) * (1 + a / tau)))
                row["sharp_lb"] = 2 * tau * math.log(1 / tau) - tau * math.log(4)
            c = float("nan")
            if prev is not None:
                c = (D / tau - prev[1] / prev[0]) / (math.log(1 / tau) - math.log(1 / prev[0]))
            tol = 1e-9 + 10 * gerr
            row["slope"] = c
            row["gap_rel"] = (D - lb3) / tau                 # = D(p_tau nu | p_H nu), Statement 4(a)
            row["gap_rel_limit_pred"] = gap_pred[case.name]
            if case.name == "var":
                A = 4.0 + 1.0 * (1 + 2 * (1 - 2 * case.lmin) / (2 * case.lmin))
                row["B3rate"] = tau * (1 + math.log(A / tau))          # Statement 4(c), r = 2
                row["LB3b"] = tau * math.log(cminus / tau) - tau * math.log(2.0)   # Statement 4(d), k = 2
                check(D <= row["B3rate"] + tol and row["LB3b"] <= D + tol, f"var 4(c),(d) tau={tau}")
            prev = (tau, D)
            rows.append(row)
            tol = 1e-9 + 10 * gerr
            check(sol["mean_res"] < 1e-11, f"{case.name} mean residual tau={tau}")
            check(lb3 <= D + tol, f"{case.name} LB3 <= D tau={tau}")
            check(D <= B2 + tol and D <= B3 + tol, f"{case.name} D <= bounds tau={tau}")
            check(D >= lam_lb - tol, f"{case.name} lambda_min lower bound tau={tau}")
            check(sol["Ef"] - case.Rf >= -tol and sol["R"] - sol["Ef"] >= -tol,
                  f"{case.name} both parts nonneg tau={tau}")
            if not math.isnan(br):
                check(D <= br + tol, f"{case.name} D <= closed-form rate bound tau={tau}")
            if "exact" in row:
                check(abs(row["exact"] - sol["R"]) < 1e-10, f"{case.name} exact tau={tau}")
            line = ("   tau=%.4f E=%.6e LB3=%.6e B2=%.4e B3=%.4e c=%s gridErr=%.0e"
                    % (tau, D, lb3, B2, B3, "  -  " if math.isnan(c) else "%.3f" % c, gerr))
            out(line)
            extra = []
            if "exact" in row:
                extra.append("|R_tau - exact| = %.1e" % abs(row["exact"] - sol["R"]))
            if "north_mass" in row:
                extra.append("mass of northern hemisphere %.6f" % row["north_mass"])
            if "P(|z|>0.1)" in row:
                extra.append("P(|z|>0.1) = %.2e (bound %.2e)" % (row["P(|z|>0.1)"], row["P_bound"]))
            if "sharp_lb" in row:
                extra.append("2 tau ln(1/tau) - tau ln 4 = %.6e" % row["sharp_lb"])
            if not math.isnan(br):
                extra.append("closed-form B2 = %.4e" % br)
            if "B3rate" in row:
                extra.append("4(c) bound %.4e, 4(d) lower bound %.4e" % (row["B3rate"], row["LB3b"]))
            extra.append("cost excess %.3e, tau D(p|nu) %.3e" % (row["cost_excess"], row["tauD"]))
            extra.append("(E - LB3)/tau = D(p_tau nu|p_H nu) = %.5f (limit predicted %.5f)"
                         % (row["gap_rel"], row["gap_rel_limit_pred"]))
            out("        " + "; ".join(extra))
        data["C"][case.name] = rows
    out(out_h5)
    out(out_h5b)



# ---------------------------------------------------------------------------------------------
# Part D: two-dimensional problems.  Generic dual solve on a (theta, phi) grid.
# ---------------------------------------------------------------------------------------------
def grid_2d(th_edges, m, nphi):
    x, w = leggauss(m)
    a, b = th_edges[:-1, None], th_edges[1:, None]
    th = ((b - a) / 2 * x[None, :] + (a + b) / 2).ravel()
    wt = ((b - a) / 2 * w[None, :]).ravel() * np.sin(th)
    ph = np.arange(nphi) * 2 * math.pi / nphi
    n = np.stack([np.outer(np.sin(th), np.cos(ph)), np.outer(np.sin(th), np.sin(ph)),
                  np.outer(np.cos(th), np.ones(nphi))], axis=-1).reshape(-1, 3)
    om = np.outer(wt, np.full(nphi, 1.0 / nphi)).ravel() / 2      # nu-weights over the theta range
    return n, om


def solve_2d(n, lom, f, target, tau, comps, w0=None):
    """Maximise w.t - tau ln sum om exp((w.n - f)/tau) over the components comps of w."""
    w = np.zeros(3) if w0 is None else w0.copy()
    nc = n[:, comps]

    def phi(wv):
        return wv @ target - tau * logsumexp(lom + (n @ wv - f) / tau)

    for it in range(100):
        e = lom + (n @ w - f) / tau
        p = np.exp(e - logsumexp(e))
        m = p @ nc
        g = target[comps] - m
        if np.abs(g).max() < 1e-13:
            break
        C = (nc - m).T @ ((nc - m) * p[:, None])
        step = tau * np.linalg.solve(C, g)
        f0 = phi(w)
        t = 1.0
        while True:
            wn = w.copy()
            wn[comps] += t * step
            if phi(wn) >= f0 - 1e-15 or t < 1e-8:
                break
            t /= 2
        w = wn
    e = lom + (n @ w - f) / tau
    p = np.exp(e - logsumexp(e))
    return w, p, phi(w), np.abs(p @ nc - target[comps]).max()


def iproj(q, a, t):
    """w_i = a_i exp(K.q_i)/sum, sum_i w_i q_i = t (2-d K)."""
    K = np.zeros(2)
    for _ in range(100):
        e = np.log(a) + q @ K
        w = np.exp(e - logsumexp(e))
        m = w @ q
        g = t - m
        if np.abs(g).max() < 1e-15:
            break
        C = (q - m).T @ ((q - m) * w[:, None])
        K += np.linalg.solve(C, g)
    return w


def part_d():
    out("D. Two-dimensional checks (product grid: Gauss-Legendre in theta, uniform in phi).")
    # D1: symmetry reduction for the smooth cost: full 3-parameter solve at tau = 0.05.
    th_edges = np.linspace(0, math.pi, 201)
    n, om = grid_2d(th_edges, 8, 512)                    # theta over [0, pi]: weights sum to 1
    f = 1 - n[:, 0] ** 2
    tgt = np.array([0.0, 0.0, 0.4])
    w3, p3, R3, res3 = solve_2d(n, np.log(om), f, tgt, 0.05, [0, 1, 2])
    G = grid_1d()
    case = Case("var", "var", 0.4, 0.16, 4.0, 1.0, None)
    s1 = solve_1d(case, G, 0.05)
    out("   D1. var at tau = 0.05, all three witness components free: w = (%.1e, %.1e, %.10f);"
        % tuple(w3))
    out("       1-d solve: w_z = %.10f; |R_tau(2-d) - R_tau(1-d)| = %.1e"
        % (s1["w"], abs(R3 - s1["R"])))
    check(abs(w3[0]) < 1e-8 and abs(w3[1]) < 1e-8 and abs(w3[2] - s1["w"]) < 1e-7, "D1 symmetry")
    check(abs(R3 - s1["R"]) < 1e-8, "D1 value")
    data["D1"] = dict(w2d=list(w3), R2d=R3, w1d=s1["w"], R1d=s1["R"], res=res3)

    # D2, D3: four equatorial contacts with curvatures k_i: f = min_i k_i dist(P, Q_i)^2.
    q3 = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0]], float)
    edges = np.concatenate([np.linspace(0, math.pi / 2 - 0.5, 31)[:-1],
                            np.linspace(math.pi / 2 - 0.5, math.pi / 2, 151)])
    n, om = grid_2d(edges, 8, 2048)
    om = om * 2                                           # upper half, doubled (f even in z, w_z = 0)
    lom = np.log(om)
    u = (1 - n @ q3.T) / 2                                # dist^2 to the four rays
    taus = [0.02, 0.01, 0.005, 0.002, 0.001, 0.0005]
    data["D"] = {}
    for label, k, t2 in (("D2 symmetric, I/2, k = (1, 1, 2, 2)", np.array([1, 1, 2, 2.]),
                          np.array([0.0, 0.0])),
                         ("D3 conjecture test, Bloch (0.2, -0.1, 0), k = (1, 4, 0.5, 2)",
                          np.array([1, 4, 0.5, 2]), np.array([0.2, -0.1]))):
        ku = u * k[None, :]
        f = ku.min(axis=1)
        cell = ku.argmin(axis=1)
        tgt = np.array([t2[0], t2[1], 0.0])
        pred = iproj(q3[:, :2], 1 / k, t2)
        pred_unif = iproj(q3[:, :2], np.ones(4), t2)
        out("   %s:" % label)
        out("       optimal laws: weights on (+x, -x, +y, -y) with mean (%.1f, %.1f); R_f = 0"
            % tuple(t2))
        out("       conjectured limit (Laplace weights 1/k): (%.4f, %.4f, %.4f, %.4f)" % tuple(pred))
        out("       largest-entropy optimal law (for contrast): (%.4f, %.4f, %.4f, %.4f)"
            % tuple(pred_unif))
        rows = []
        w = None
        for tau in taus:
            w, p, R, res = solve_2d(n, lom, f, tgt, tau, [0, 1], w)
            wts = np.array([p[cell == i].sum() for i in range(4)])
            err = np.abs(wts - pred).max()
            rows.append(dict(tau=tau, w=list(w), R=R, mean_res=res, weights=list(wts),
                             err_vs_conjecture=err, ratio_rate=R / (tau * math.log(1 / tau))))
            check(res < 1e-11, f"{label} mean residual tau={tau}")
            err_u = np.abs(wts - pred_unif).max()
            rows[-1]["err_vs_maxent"] = err_u
            out("       tau=%.4f weights (%.4f, %.4f, %.4f, %.4f)  max|w - conj| = %.2e  "
                "max|w - maxent| = %.2e" % ((tau,) + tuple(wts) + (err, err_u)))
        e = [r_["err_vs_conjecture"] for r_ in rows]
        check(e[-1] < e[0] and e[-1] < 5e-3, f"{label} weights approach the conjecture")
        data["D"][label] = dict(k=list(k), target=list(t2), conjecture=list(pred),
                                maxent=list(pred_unif), rows=rows)
    data["D_grid"] = dict(theta_panels=len(edges) - 1, gl_nodes=8, nphi=2048)


def compact():
    """Short LaTeX-safe tables (no underscores, carets or percent signs) for the node."""
    C, L = data["C"], []
    L.append("Check of al-entropic, commit %s; numerical, not certified; failures: %d."
             % (data["commit"], len(fails)))
    a = data["A_caps"]["rows"]
    L.append("A. caps, r = 2,3,4, h = 0.3, 0.6, 200000 rays: largest deviation of the cap mass "
             "%.2f s.e.," % max(r_["z"] for r_ in a))
    L.append("   largest cap-mean error %.1e." % max(r_["mean_err"] for r_ in a))
    L.append("B. kappa least admissible: residual eigenvalue %.1e; kappa = 1 at the radius up to %.1e."
             % (data["B_kappa"]["worst_least_eig"], data["B_kappa"]["worst_kappa_minus_1"]))
    L.append("C. rho = (I + 0.4 Z)/2 for var and cone; E = Rtau - Rf; north = mass of z > 0.")
    L.append("  tau    |var: E     LB3       B3        B2       |cone: E    LB3       B2        north")
    for v, c in zip(C["var"], C["cone"]):
        L.append(" %.4f |%.3e %.3e %.3e %.3e |%.3e %.3e %.3e %.5f"
                 % (v["tau"], v["D"], v["LB3"], v["B3"], v["B2"], c["D"], c["LB3"], c["B2"],
                    c["north_mass"]))
    L.append("  at rho = I/2:   |band z*z: E  error     P(|z|>.1) bound   |cone: E    error     sharp LB")
    for b, c in zip(C["band-I/2"], C["cone-I/2"]):
        L.append(" %.4f |%.3e %.1e %.2e %.2e |%.3e %.1e %.3e"
                 % (b["tau"], b["D"], abs(b["exact"] - b["R"]), b["P(|z|>0.1)"], b["P_bound"],
                    c["D"], abs(c["exact"] - c["R"]), c["sharp_lb"]))
    L.append("  slope c of E/tau against ln(1/tau), last two taus: var %.3f, cone %.3f, cone I/2 %.3f,"
             % (C["var"][-1]["slope"], C["cone"][-1]["slope"], C["cone-I/2"][-1]["slope"]))
    L.append("  band %.3f.  cone: (E - LB3)/tau = %.5f at the last tau, predicted limit %.5f."
             % (C["band-I/2"][-1]["slope"], C["cone"][-1]["gap_rel"],
                C["cone"][-1]["gap_rel_limit_pred"]))
    L.append("  var: c-minus of 4(d) (grid) %.4f; at the last tau the 4(c) bound is %.3e, the 4(d) bound %.3e."
             % (C["var_H5_constant"], C["var"][-1]["B3rate"], C["var"][-1]["LB3b"]))
    d1 = data["D1"]
    L.append("D1. var, tau = 0.05, three free witness components: |wx|, |wy| < %.0e, |Rtau(2-d) - Rtau(1-d)| = %.0e."
             % (max(abs(d1["w2d"][0]), abs(d1["w2d"][1]), 1e-16), max(abs(d1["R2d"] - d1["R1d"]), 1e-17)))
    for key, dd in data["D"].items():
        L.append(key.split(",")[0] + ": k = (%s), mean (%s, 0)" % (", ".join("%g" % x for x in dd["k"]),
                                                                    ", ".join("%g" % x for x in dd["target"])))
        L.append("   conjectured limit  (%.4f, %.4f, %.4f, %.4f)" % tuple(dd["conjecture"]))
        L.append("   largest entropy    (%.4f, %.4f, %.4f, %.4f)" % tuple(dd["maxent"]))
        for r_ in dd["rows"]:
            L.append("   tau %.4f weights (%.4f, %.4f, %.4f, %.4f)  to conj. %.1e  to largest-entropy %.1e"
                     % ((r_["tau"],) + tuple(r_["weights"]) + (r_["err_vs_conjecture"], r_["err_vs_maxent"])))
    for ch in "_^%#&$~{}":
        assert all(ch not in x for x in L), ch
    with open(os.path.join(OUTDIR, "al-entropic-summary.txt"), "w") as fh:
        fh.write("\n".join(L) + "\n")


def main():
    data["command"] = "bin/light -- .venv/bin/python test/al-entropic/check_al-entropic.py --write-runs"
    data["commit"] = git_head()
    data["seed"] = SEED
    data["taus"] = TAUS
    out("Check of al-entropic (one qubit). Commit %s. Numerical, not certified." % data["commit"])
    part_a()
    part_b()
    part_c()
    part_d()
    out("Failures: %d. Run time %.0f s." % (len(fails), time.time() - T0))
    data["failures"] = fails
    compact()
    with open(os.path.join(OUTDIR, "al-entropic-output.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(os.path.join(OUTDIR, "al-entropic-data.json"), "w") as fh:
        json.dump(data, fh, indent=1, default=float)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
