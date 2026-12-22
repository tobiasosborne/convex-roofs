"""Node bo-omega: checks of its statement.

Questions.
 (1) SYMBOLIC. Second derivatives of g(t,phi) = F(x) - F'(s) x cos(phi) at the well; omega^2 = a d; the closed form
     (2/ln2)^2 y(y-1), y = artanh(v)/v, v = sqrt(1-s^2); the curvatures on the unit sphere.
 (2) NUMERICAL. The same from finite differences of the entropy itself (nothing assumed about F', F''), and the
     period of the exact classical motion of small amplitude, integrated from Hamilton's equations.
 (3) NUMERICAL. The two minima by a grid search on the sphere; limits s -> 0, 1.
 (4) NUMERICAL, NOT A PROOF of anything about N bosons: gaps between the lowest pairs of levels of the
     (N+1)x(N+1) matrix of N(M_N - b dGamma(X)/N) at s = 0.6, set beside omega(0.6).
Exact command (from the repository root):
    nice -n 10 bin/light -- .venv/bin/python -B test/bo-omega/check_bo-omega.py
Output: runs/bo-omega/check.txt
"""
import os
import subprocess
from math import atanh, log, log2, pi, sqrt

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal
from scipy.special import gammaln

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
lines = []


def out(s=""):
    print(s)
    lines.append(s)


commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
out("command: nice -n 10 bin/light -- .venv/bin/python -B test/bo-omega/check_bo-omega.py")
out(f"commit: {commit} (working tree)")

# (1)
t, phi, s = sp.symbols("t phi s", positive=True)
h = lambda q: -(q * sp.log(q) + (1 - q) * sp.log(1 - q)) / sp.log(2)
v = sp.sqrt(1 - s ** 2)
F = h((1 - v) / 2)
F1, F2 = sp.diff(F, s), sp.diff(F, s, 2)
g = h(t) - F1 * 2 * sp.sqrt(t * (1 - t)) * sp.cos(phi)
at = {t: (1 - v) / 2, phi: 0}
A = sp.atanh(v)
want = {"g_t": 0, "g_phi": 0, "g_tphi": 0, "g_tt": 4 * (1 - s ** 2) / s ** 2 * F2, "g_phiphi": s * F1}
got = {"g_t": sp.diff(g, t), "g_phi": sp.diff(g, phi), "g_tphi": sp.diff(g, t, phi), "g_tt": sp.diff(g, t, 2),
       "g_phiphi": sp.diff(g, phi, 2)}
out("\n(1) exact expressions compared in 40-digit arithmetic at s = 1/7, 3/5, 9/10 (largest difference)")
for k in want:
    d = max(abs(sp.N((got[k].subs(at) - want[k]).subs(s, x), 40)) for x in (sp.Rational(1, 7), sp.Rational(3, 5), sp.Rational(9, 10)))
    out(f"  {k:9s} {float(d):.1e}")
    assert d < 1e-30
for name, e in (("F' = s A/(v ln2)", F1 - s * A / (v * sp.log(2))), ("F'' = (A-v)/(v^3 ln2)", F2 - (A - v) / (v ** 3 * sp.log(2))),
                ("omega^2 closed form", 4 * (1 - s ** 2) * F1 * F2 / s - 4 * (A / v) * (A / v - 1) / sp.log(2) ** 2)):
    d = max(abs(sp.N(e.subs(s, x), 40)) for x in (sp.Rational(1, 7), sp.Rational(3, 5), sp.Rational(9, 10)))
    out(f"  {name}: {float(d):.1e}")
    assert d < 1e-30


def Fp(s):
    v = sqrt(1 - s * s)
    return s * atanh(v) / (v * log(2))


def Fpp(s):
    v = sqrt(1 - s * s)
    return (atanh(v) - v) / (v ** 3 * log(2))


def omega(s):
    y = atanh(sqrt(1 - s * s)) / sqrt(1 - s * s)
    return 2 / log(2) * sqrt(y * (y - 1))


# (2)
def ent(n):  # entropy of the ray with Bloch vector n
    q = (1 - n[2]) / 2
    return 0.0 if q <= 0 or q >= 1 else -(q * log2(q) + (1 - q) * log2(1 - q))


out("\n(2) numerical: sphere curvatures by finite differences; period of the classical motion (amplitude 1e-4 in t)")
for s0 in (0.3, 0.6, 0.9):
    b, th = Fp(s0), np.arcsin(s0)
    G = lambda th, al: ent((np.sin(th), 0, np.cos(th))) - b * np.sin(th) if al == 0 else \
        ent((0, 0, np.cos(al) * np.cos(th))) - b * np.cos(al) * np.sin(th)
    e = 1e-4
    along = (G(th + e, 0) - 2 * G(th, 0) + G(th - e, 0)) / e ** 2
    across = 2 * (G(th, e) - G(th, 0)) / e ** 2
    out(f"  s={s0}: along the circle {along:.6f} vs (1-s^2)F'' = {(1-s0**2)*Fpp(s0):.6f};  across {across:.6f} vs F'/s = {Fp(s0)/s0:.6f};  2 sqrt(product) = {2*sqrt(along*across):.6f}, omega = {omega(s0):.6f}")
    assert abs(2 * sqrt(along * across) - omega(s0)) < 1e-4
    ts = (1 - sqrt(1 - s0 ** 2)) / 2

    def rhs(_, y):
        q, p = y
        u = sqrt(q * (1 - q))
        return [2 * b * u * np.sin(p), -(log2((1 - q) / q) - b * (1 - 2 * q) / u * np.cos(p))]
    ev = lambda _, y: y[1]
    ev.direction = -1
    sol = solve_ivp(rhs, (0, 60 / omega(s0)), [ts + 1e-4, 0.0], events=ev, rtol=1e-11, atol=1e-13)
    per = np.diff([q for q in sol.t_events[0] if q > 1e-6]).mean()
    out(f"        2 pi / period = {2*pi/per:.6f}")
    assert abs(2 * pi / per - omega(s0)) < 1e-4

# (3)
out("\n(3) numerical")
for s0 in (0.3, 0.6, 0.9):
    T, Ph = np.meshgrid(np.linspace(1e-9, 1 - 1e-9, 2001), np.linspace(-pi, pi, 721))
    val = -(T * np.log2(T) + (1 - T) * np.log2(1 - T)) - Fp(s0) * 2 * np.sqrt(T * (1 - T)) * np.cos(Ph)
    k = np.unravel_index(val.argmin(), val.shape)
    ts = (1 - sqrt(1 - s0 ** 2)) / 2
    m = -(ts * log2(ts) + (1 - ts) * log2(1 - ts)) - s0 * Fp(s0)
    out(f"  s={s0}: grid minimum {val.min():.8f} at t={T[k]:.4f}, phi={Ph[k]:.4f}; F(s)-sF'(s) = {m:.8f}, t_* = {ts:.4f}")
    assert m - 1e-12 <= val.min() < m + 1e-5
for s0 in (1e-2, 1e-4, 1e-6):
    out(f"  s={s0:.0e}: omega = {omega(s0):.6f},  (2/ln2)(ln(2/s) - 1/2) = {2/log(2)*(log(2/s0)-0.5):.6f}")
for e in (1e-2, 1e-4):
    s0 = 1 - e
    out(f"  s=1-{e:.0e}: omega/sqrt(1-s^2) = {omega(s0)/sqrt(1-s0**2):.6f},  2/(sqrt3 ln2) = {2/(sqrt(3)*log(2)):.6f}")
s0 = 0.6
y = atanh(0.8) / 0.8
out(f"  s=0.6: omega = {omega(s0):.9f}; width of the quantised quadratic part, N Var t = {s0**2/4*sqrt(y/(y-1)):.9f}; condensate {s0**2/4:.4f}")

# (4)
out("\n(4) numerical, not proved: s = 0.6, matrix of N(M_N - b dGamma(X)/N)")
out("      N    (E2+E3-E0-E1)/2   E1-E0")
b = Fp(0.6)
for N in (64, 256, 1024, 2048):
    lb = lambda j: gammaln(N + 1) - gammaln(j + 1) - gammaln(N - j + 1)
    j = np.arange(N // 2 + 1.0)
    lf = lb(j) + np.log((N - 2 * j + 1) / (N - j + 1))
    c = np.zeros(N + 1)
    for n in range(N + 1):
        k = min(n, N - n)
        c[n] = np.sum(np.exp(lf[:k + 1] - lb(k)) * lf[:k + 1]) / log(2)
    n = np.arange(N)
    E = eigh_tridiagonal(c, -b * np.sqrt((n + 1.0) * (N - n)), select="i", select_range=(0, 3))[0]
    out(f"  {N:5d}    {(E[2]+E[3]-E[0]-E[1])/2:.6f}          {E[1]-E[0]:.2e}")
out(f"  omega(0.6) = {omega(0.6):.6f}")
out("\nall assertions passed")
open(os.path.join(ROOT, "runs", "bo-omega", "check.txt"), "w").write("\n".join(lines) + "\n")
