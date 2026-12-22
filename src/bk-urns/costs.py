"""Question: do the families of node bk-urns, Statement 6(a), and node bk-chords, Statement 3(b), put the bosons below the least value
of the cost over unit vectors, by the amount the second-order formulas predict?
Command: bin/light -- .venv/bin/python src/bk-urns/costs.py      (writes runs/bk-urns/costs.json)
Floating point. The energy is the lowest eigenvalue; the minimum over the sphere is a grid plus local refinement (an upper bound on the true
minimum, so a reported violation could in principle be overstated; the refinement starts from the 12 best grid points).
"""
import json, math, pathlib, subprocess, sys
import mpmath as mp
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from bosons import spin, funcm


def pqd(phi, dphi, ddphi, a, h):
    return phi(a + h) - phi(a) - h * dphi(a), phi(a - h) - phi(a) + h * dphi(a), h * h * ddphi(a)


def K(phi, dphi, ddphi, a, h):
    p, q, d = pqd(phi, dphi, ddphi, a, h); return 4 * p * q / ((p + q) * d)


def Kprime(phi, dphi, ddphi, a, h):
    p, q, d = pqd(phi, dphi, ddphi, a, h); return (p + q) / d


def sphere_min(F, xscale):
    """Least value of F(v), v = array (3, ...), over the unit sphere; the minimiser is expected at |x| of order xscale."""
    x = np.unique(np.concatenate([np.linspace(-1, 1, 401), xscale * np.linspace(-6, 6, 241)])); x = x[abs(x) <= 1]
    t = np.linspace(0, 2 * np.pi, 121); X, T = np.meshgrid(x, t, indexing="ij"); R = np.sqrt(1 - X ** 2)
    f = F(np.array([X, R * np.cos(T), R * np.sin(T)])); best = float(f.min())
    for k in np.argsort(f.ravel())[:12]:
        i = np.unravel_index(k, f.shape)
        g = lambda q: float(F(np.array([np.sin(q[0] * xscale), np.cos(q[0] * xscale) * np.cos(q[1]), np.cos(q[0] * xscale) * np.sin(q[1])])))
        r = minimize(g, [np.arcsin(X[i]) / xscale, T[i]], method="Nelder-Mead", options=dict(xatol=1e-9, fatol=1e-18, maxiter=1500)); best = min(best, r.fun)
    return best


def family6a(N, cost, a, h, a2, h2, mu, s, digits=40):
    """(min F_s - lowest eigenvalue of hat F_s)/s^2 for the family of Statement 6(a), and its predicted limit. Multiprecision (the numbers
    differ by s^2 times a small factor). The minimum over the sphere: 49 azimuths, golden-section search in x/s on [-6,6] at each."""
    if N % 2: raise ValueError("Statement 6(a) is for even N")
    mp.mp.dps = digits; a, h, a2, h2, s = (mp.mpf(x) for x in (a, h, a2, h2, s)); j = mp.mpf(N) / 2; phi, dphi, ddphi = MPCOST[cost]
    p, q, d = pqd(phi, dphi, ddphi, a, h); p2, q2, d2 = pqd(phi, dphi, ddphi, a2, h2)
    if not (d > 0 and d2 > 0): raise ValueError("need phi''(a), phi''(a') > 0")
    psi = lambda x: phi(a + h * x) - phi(a) - h * x * dphi(a); psi2 = lambda x: phi(a2 + h2 * x) - phi(a2) - h2 * x * dphi(a2)
    lam = mp.sqrt(mu * d / d2); c, t, cl, tl = mp.cos(s), mp.sin(s), mp.cos(lam * s), mp.sin(lam * s)
    T = [(mu, psi, (c, t, 0)), (mu, psi, (-c, t, 0)), (1, psi2, (cl, 0, tl)), (1, psi2, (cl, 0, -tl))]
    J = [mp.zeros(N + 1) for _ in range(3)]; m = [j - k for k in range(N + 1)]
    for k in range(N + 1): J[0][k, k] = m[k]
    for k in range(N):
        u = mp.sqrt(j * (j + 1) - m[k + 1] * (m[k + 1] + 1)) / 2; J[1][k, k + 1] = J[1][k + 1, k] = u; J[2][k, k + 1] = -1j * u; J[2][k + 1, k] = 1j * u
    H = mp.zeros(N + 1)
    for w, f, n in T:
        E, Q = mp.eighe(n[0] * J[0] + n[1] * J[1] + n[2] * J[2]); H += w * Q * mp.diag([f(mp.nint(2 * e) / 2) for e in E]) * Q.H
    low = mp.eighe(H, eigvals_only=True)[0]; best = None; gr = (mp.sqrt(5) - 1) / 2
    for k in range(49):
        th = mp.pi * k / 48; ct, st = mp.cos(th), mp.sin(th)

        def F(xi):
            x = s * xi; R = mp.sqrt(1 - x * x); v = (x, R * ct, R * st); return sum(w * f(j * (n[0] * v[0] + n[1] * v[1] + n[2] * v[2])) for w, f, n in T)
        lo, hi = mp.mpf(-6), mp.mpf(6); x1, x2 = hi - gr * (hi - lo), lo + gr * (hi - lo); f1, f2 = F(x1), F(x2)
        for _ in range(70):
            if f1 < f2: hi, x2, f2 = x2, x1, f1; x1 = hi - gr * (hi - lo); f1 = F(x1)
            else: lo, x1, f1 = x1, x2, f2; x2 = lo + gr * (hi - lo); f2 = F(x2)
        best = min(f1, f2) if best is None else min(best, f1, f2)
    b = j * (j + 1); kap = (q - p) / (p + q); unit = mu * d * s * s
    pred = j * j - b / 2 * (4 * p * q / ((p + q) * d) + (1 + kap ** 2 / lam ** 2) * (p2 + q2) / d2)
    return float((best - low) / unit), float(pred)


X4 = (lambda x: x ** 4, lambda x: 4 * x ** 3, lambda x: 12 * x ** 2)
EXP = (np.exp, np.exp, np.exp)
MPCOST = {"x^4": (lambda x: x ** 4, lambda x: 4 * x ** 3, lambda x: 12 * x ** 2), "e^x": (mp.exp, mp.exp, mp.exp)}


def window_family(N, m, M, delta, s):
    """Statement 3(b): four axes at angle s around x; returns (min f - <f-hat> in the state J_x = 0)/s^2 and the predicted limit."""
    if N % 2: raise ValueError("the state J_x = 0 needs even N")
    if not 0 < m <= M: raise ValueError("need 0 < m <= M")
    j = N / 2; J = spin(N)

    def phi(x):  # second derivative M on [0,delta], linear down to m on [delta, 2 delta], then m; even
        x = np.abs(x); y1 = np.minimum(x, delta); y2 = np.clip(x - delta, 0, delta); y3 = np.maximum(x - 2 * delta, 0); k = (M - m) / delta
        f1 = M * y1 ** 2 / 2; d1 = M * y1
        f2 = d1 * y2 + M * y2 ** 2 / 2 - k * y2 ** 3 / 6; d2 = d1 + M * y2 - k * y2 ** 2 / 2
        return f1 + f2 + d2 * y3 + m * y3 ** 2 / 2
    n = [np.array([math.cos(s), math.sin(s) * math.cos(al), math.sin(s) * math.sin(al)]) for al in np.arange(4) * np.pi / 2]
    e0 = np.zeros(N + 1); e0[N // 2] = 1
    E = sum(float(np.real(e0 @ funcm(phi, sum(v[i] * J[i] for i in range(3))) @ e0)) for v in n)
    F = lambda v: sum(phi(j * np.tensordot(k, v, 1)) for k in n)
    return (sphere_min(F, s) - E) / s ** 2, M * j * j - 2 * j * (j + 1) * float(phi(1.0))


def main():
    a4 = math.sqrt((3 + 2 * math.sqrt(6)) / 5 / 6); out = dict(node="bk-urns 6(a), bk-chords 3(b)", status="numerical")
    out["K_x4_min"] = dict(formula=4 * (math.sqrt(6) - 2) / 3, at_a=a4, value=float(K(*X4, a4, 1.0)),
                           grid_min=float(min(K(*X4, a, 1.0) for a in np.geomspace(1e-2, 1e2, 20001))))
    rows = []
    for name, cost, N, a, h, a2, h2, mu, s in [("x^4", X4, 6, a4, 1.0, 1.0, 0.01, 400, 1e-6), ("x^4", X4, 8, a4, 1.0, 1.0, 0.001, 100000, 1e-9), ("x^4", X4, 10, a4, 1.0, 1.0, 0.01, 400, 1e-6),
                                               ("x^4", X4, 20, a4, 1.0, 1.0, 0.01, 400, 1e-6), ("e^x", EXP, 2, 0.0, 12.0, 0.0, 0.05, 400, 1e-12), ("e^x", EXP, 4, 0.0, 16.0, 0.0, 0.05, 400, 1e-12), ("e^x", EXP, 6, 0.0, 12.0, 0.0, 0.05, 400, 1e-12)]:
        v, pred = family6a(N, name, a, h, a2, h2, mu, s)
        rows.append(dict(cost=name, N=N, a=a, h=h, a2=a2, h2=h2, mu=mu, s=s, K=float(K(*cost, a, h)), Kprime=float(Kprime(*cost, a2, h2)), threshold=2 * N / (N + 2), violation_over_mu_d_s2=v, predicted=pred))
    out["family_6a"] = rows; rows = []
    for N, ratio in [(2, 1.8), (2, 2.2), (4, 1.4), (4, 1.6), (10, 1.15), (10, 1.25)]:
        v, pred = window_family(N, 1.0, ratio, 0.01, 1e-4); rows.append(dict(N=N, M_over_m=ratio, threshold=1 + 2 / N, delta=0.01, s=1e-4, violation_over_s2=float(v), predicted=float(pred)))
    out["window_3b"] = rows; return out


if __name__ == "__main__":
    out = main(); out["commit"] = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    out["command"] = "bin/light -- .venv/bin/python src/bk-urns/costs.py"
    pathlib.Path("runs/bk-urns/costs.json").write_text(json.dumps(out, indent=1) + "\n"); print(json.dumps(out, indent=None))
    for r in out["family_6a"] + out["window_3b"]: print({k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items()})
