"""Check of node an-ldp: the price -(tau/m) ln Pr{|mean - rho|_2 < eps} of a rare sample mean.

Question: for one qubit and one rebit, is the price, computed without sampling the rare event, inside
the bounds of Statements 1 and 3, does it tend to R_f(rho) - min f on a cooling schedule, and do the
two window conditions of Statement 2 fail in the way the node says?

Command (repository root; the parts are independent and may run at the same time):
    nice -n 10 bin/light -- .venv/bin/python -B test/an-ldp/check_an-ldp.py exact|sphere|circle|lists|mc|attack
    nice -n 10 bin/light -- .venv/bin/python -B test/an-ldp/check_an-ldp.py join     (writes check.txt)
Output: runs/an-ldp/<part>.txt and runs/an-ldp/check.txt.

Methods. exact: f = 0 on the sphere in rational arithmetic. The z-component of a sum S of m uniform unit
vectors is a sum of m uniform heights (Irwin-Hall density g); the density of S at radius R is
-g'(R)/(2 pi R), so Pr{|S - d e| < a} = (1/d) int_{d-a}^{d+a} g(R)(d-R) dR for 0 < a <= d.
sphere, circle: the law is tilted to every height in the window, where the sum is typical, and its
density there is a Fourier integral; the exponentially small factor is carried as a logarithm. Floating
point. mc: importance sampling under the tilted law (seeded), an independent test of 'sphere'.
Conventions: mean Bloch vector u, |P-Q|_2 = |n-n'|/sqrt2, so the window is |u - s e_z| < sqrt2 eps on
the sphere. On the circle the window is |u - s| < eps in the Bloch number.
"""
import sys
from fractions import Fraction as Fr
from math import comb, factorial, log, sqrt, exp, pi
import numpy as np
from scipy.special import j0, j1, i0e, i1e
from scipy.optimize import brentq

R = "runs/an-ldp/"
part = sys.argv[1]
if part not in ("exact", "sphere", "circle", "lists", "mc", "attack", "join"):
    sys.exit(__doc__)
lines, bad = [], []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def check(ok, what):
    if not ok:
        bad.append(what)


def lnfr(x):
    """ln of a positive Fraction of any size."""
    n, d = x.numerator, x.denominator
    kn, kd = max(n.bit_length() - 60, 0), max(d.bit_length() - 60, 0)
    return log(n >> kn) - log(d >> kd) + (kn - kd) * log(2)


def exact_lnP(m, s, delta):
    """ln Pr{|S/m - s e| < delta}, S a sum of m uniform unit vectors; s, delta Fractions, delta <= s."""
    d, a = m * s, m * delta
    assert 0 < a <= d

    def G(j, x):
        t = sum(((-1) ** k * comb(m, k) * (x + m - 2 * k) ** (m - 1 + j)
                 for k in range(m + 1) if x + m - 2 * k > 0), Fr(0))
        return t / (2 ** m * factorial(m - 1 + j))
    hi, lo = d + a, d - a
    return lnfr((-a * G(1, hi) + G(2, hi) - a * G(1, lo) - G(2, lo)) / d)


# ---------- one qubit, axially symmetric cost f(z): the fitted field w Z at mean height t -----------
ZN, ZW = np.polynomial.legendre.leggauss(400)
ZW = ZW / 2


def lnZ(f, w, tau):
    a = (w * ZN - f(ZN)) / tau
    return a.max() + log(np.sum(ZW * np.exp(a - a.max())))


def tilted(f, w, tau):
    a = (w * ZN - f(ZN)) / tau
    p = ZW * np.exp(a - a.max())
    return p / p.sum()


def fit(f, t, tau):
    return brentq(lambda w: tilted(f, w, tau) @ ZN - t, -400, 400, xtol=1e-13)


def J(f, t, tau):
    """R_tau - F_tau at Bloch vector (0,0,t): the fixed-temperature price of Statement 3."""
    w = fit(f, t, tau)
    return w * t - tau * lnZ(f, w, tau) + tau * lnZ(f, 0.0, tau), w


def panels(lo, hi, ell, n=8):
    """Gauss-Legendre on panels doubling from lo, first width ell."""
    x, wx = np.polynomial.legendre.leggauss(n)
    e = [lo]
    while e[-1] + ell < hi and len(e) < 7:
        e.append(e[-1] + ell)
        ell *= 2
    e.append(hi)
    X = np.concatenate([(b - a) / 2 * x + (a + b) / 2 for a, b in zip(e[:-1], e[1:])])
    W = np.concatenate([(b - a) / 2 * wx for a, b in zip(e[:-1], e[1:])])
    return X, W


def krange(phi1, m, top):
    """least K with |phi1(k)|^m < 1e-13 for all scanned k > K."""
    k = np.linspace(0, top, 3000)
    big = np.nonzero(np.abs(phi1(k)) ** m > 1e-13)[0]
    assert big[-1] < 2999, "Fourier range too short"
    return k[big[-1] + 1]


def sphere_lnP(f, m, s, eps, tau, nk=160, fine=1.0, height=False):
    d = sqrt(2) * eps
    lo, hi = max(s - d, -1), min(s + d, 1)
    ell = tau / (m * abs(J(f, lo + 1e-9, tau)[1]) + 1e-300)
    X, WX = panels(lo, hi, min(ell, (hi - lo) / 2))
    x, wx = np.polynomial.legendre.leggauss(int(nk * fine))
    logs, vals = [], []
    rad = np.sqrt(1 - ZN ** 2)
    for t, wt in zip(X, WX):
        Jt, w = J(f, t, tau)
        p = tilted(f, w, tau)
        Kz = fine * krange(lambda k: np.exp(1j * np.outer(k, ZN - t)) @ p, m, 150)
        Kp = fine * krange(lambda k: j0(np.outer(k, rad)) @ p, m, 150)
        kz, wz = (x + 1) * Kz / 2, wx * Kz / 2          # even in kz after taking the real part
        kp, wp = (x + 1) * Kp / 2, wx * Kp / 2
        phi = (j0(np.outer(kp, rad)) * p) @ np.exp(1j * np.outer(ZN - t, kz))
        A = m * sqrt(max(d * d - (t - s) ** 2, 0))
        T = (1 / pi) * np.sum((wp * A * j1(kp * A))[:, None] * wz * (phi ** m).real)
        logs.append(-m * Jt / tau)
        vals.append(m * wt * T)
    logs, vals = np.array(logs), np.array(vals)
    wts = vals * np.exp(logs - logs.max())
    lnP = logs.max() + log(np.sum(wts))
    return (lnP, wts @ X / wts.sum()) if height else lnP       # and the mean height given the event


zero = lambda z: 0 * z
square = lambda z: z ** 2


# ---------- one rebit: f(theta), mean on the real axis -----------------------------------------------
TH = 2 * pi * np.arange(720) / 720
CT, ST = np.cos(TH), np.sin(TH)


def clnZ(w, tau, on):
    a = (w * CT - on * CT ** 2) / tau
    return a.max() + log(np.mean(np.exp(a - a.max())))


def cp(w, tau, on):
    a = (w * CT - on * CT ** 2) / tau
    p = np.exp(a - a.max())
    return p / p.sum()


def cJ(t, tau, on):
    w = brentq(lambda w: cp(w, tau, on) @ CT - t, -400, 400, xtol=1e-13)
    return w * t - tau * clnZ(w, tau, on) + tau * clnZ(0.0, tau, on), w


def circle_lnP(m, s, eps, tau, on=1.0, nk=240, fine=1.0):
    lo, hi = s - eps, min(s + eps, 1)
    ell = tau / (m * abs(cJ(lo + 1e-9, tau, on)[1]))
    X, WX = panels(lo, hi, min(ell, (hi - lo) / 2))
    x, wx = np.polynomial.legendre.leggauss(int(nk * fine))
    logs, vals = [], []
    for t, wt in zip(X, WX):
        Jt, w = cJ(t, tau, on)
        p = cp(w, tau, on)
        Kx = fine * krange(lambda k: np.exp(1j * np.outer(k, CT - t)) @ p, m, 200)
        Ky = fine * krange(lambda k: np.cos(np.outer(k, ST)) @ p, m, 200)
        kx, wkx = (x + 1) * Kx / 2, wx * Kx / 2
        ky, wky = (x + 1) * Ky / 2, wx * Ky / 2
        phi = (np.cos(np.outer(ky, ST)) * p) @ np.exp(1j * np.outer(CT - t, kx))
        A = m * sqrt(max(eps ** 2 - (t - s) ** 2, 0))
        T = (2 / pi ** 2) * np.sum((wky * np.sin(ky * A) / ky)[:, None] * wkx * (phi ** m).real)
        logs.append(-m * Jt / tau)
        vals.append(m * wt * T)
    logs, vals = np.array(logs), np.array(vals)
    return logs.max() + log(np.sum(vals * np.exp(logs - logs.max())))


# ---------- bounds of the node, qubit, d = r = 2, lambda = (1-s)/2, osc f = o, modulus 4h or 0 -------
def bounds3(Jt, s, m, eps, tau, o):
    lam = (1 - s) / 2
    c = sqrt(2) / lam * (o + tau * log(2 / lam))
    v = (1 - s * s) / 2 / (m * eps ** 2)
    return Jt - eps * c, (Jt + eps * c + tau / m * log(1 / (1 - v)) if v < 1 else float("inf"))


def bound1c(Rf, F, s, m, eps, tau, o, mod):
    lam, best = (1 - s) / 2, float("inf")
    for K in sorted({2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, m} & set(range(2, m + 1))):
        for h in np.geomspace(1e-6, lam / sqrt(2), 60):
            b = (Rf - F + sqrt(2) * h / lam * o + 6 * o / K + min(mod * h, o) + 2 * tau * log(1 / h)
                 + 4 * K * tau / m * max(0, log(2 * sqrt(2) * K * h / (m * eps))))
            best = min(best, b)
    return best


if part == "exact":
    say("EXACT (rational arithmetic, one qubit, f = 0, rho at Bloch height s)")
    say("Fixed temperature tau = 1, s = 1/2, window eps = sqrt2/8 (Bloch radius 1/4) and one of order m^(-1/2):")
    Jt = J(zero, 0.5, 1.0)[0]
    kap = fit(zero, 0.5, 1.0)
    say(f"  J_1 = {Jt:.6f} (kappa = {kap:.6f}), formula kappa s - ln(sinh kappa/kappa) = "
        f"{kap*0.5-log(np.sinh(kap)/kap):.6f}; the roof reading would be 0")
    say("     m   Bloch radius   price      lower St.3   upper St.3   nu^m(E)")
    for m in (4, 16, 64, 256):
        for dl in (Fr(1, 4), Fr(3, 2) / Fr(int(sqrt(m)))):
            if dl > Fr(1, 2):
                continue
            L = exact_lnP(m, Fr(1, 2), dl)
            e = float(dl) / sqrt(2)
            lin, up = bounds3(Jt, 0.5, m, e, 1.0, 0.0)
            lo = J(zero, 0.5 - float(dl), 1.0)[0] if dl < Fr(1, 2) else 0.0
            check(lin <= lo, "linear bound")
            say(f"  {m:4d}   {float(dl):9.5f}   {-L/m:9.6f}   {lo:9.5f}   {up:9.5f}    exp({L:.3f})")
            check(lo <= -L / m <= up, f"St3 f=0 m={m}")
            check(L <= 2 * log(sqrt(2) * m * e) + 1e-12, f"crude cap bound m={m}")
    say("Too narrow a window (Statement 2, full rank): tau_m = 1/ln m, eps_m = exp(-c m/tau_m), c = 0.1;")
    say("  proved: liminf price >= 2(d-1)c = 0.2. Expected from the dimension d^2-1 = 3: 0.3.")
    for m in (8, 16, 32, 64, 128):
        t = 1 / log(m)
        e = Fr(10) ** (-max(1, round(0.1 * m / t / log(10))))
        c = t / m * lnfr(1 / e)
        L = exact_lnP(m, Fr(1, 2), e)          # Bloch radius e, i.e. eps = e/sqrt2
        pr = -t * L / m
        say(f"  m = {m:4d}  tau = {t:.4f}  (tau/m)ln(1/eps) = {c:.4f}  price = {pr:.5f}  price - J_tau = "
            f"{pr - t*Jt:.5f}  ratio to c = {(pr-t*Jt)/c:.3f}")
        eps = float(e) / sqrt(2)
        check(L <= 2 * log(sqrt(2) * m * eps) + 1e-9, "necessity full rank")
    say("Pure target rho = |0><0| on the qubit (r = 1 < d = 2): tau_m = 1/ln m, eps_m = 1/m (Bloch radius);")
    say("  tau ln(1/eps) = 1 does not vanish though (tau/m)ln(1/eps) does. Proved: price >= tau(ln(1/eps)-1).")
    for m in (8, 32, 128, 256):
        t = 1 / log(m)
        L = exact_lnP(m, Fr(1), Fr(1, m))
        eps = 1 / m / sqrt(2)
        lb = t * (log(1 / eps) - 1)
        say(f"  m = {m:4d}  tau = {t:.4f}  price = {-t*L/m:.5f}   lower bound {lb:.5f}   (roof reading: 0)")
        check(-t * L / m >= lb, "necessity pure")
    say("Same with the window eps_m = exp(-sqrt(ln m)) (Bloch radius), so tau ln(1/eps) -> 0 slowly:")
    for m in (8, 32, 128, 256):
        t = 1 / log(m)
        e = Fr(exp(-sqrt(log(m)))).limit_denominator(1000)
        L = exact_lnP(m, Fr(1), e)
        eps = float(e) / sqrt(2)
        say(f"  m = {m:4d}  price = {-t*L/m:.5f}   lower bound {t*(log(1/eps)-1):.5f}")
        check(-t * L / m >= t * (log(1 / eps) - 1), "pure, wide window")

if part == "sphere":
    say("SPHERE (one qubit, quadrature): f = z^2, rho at height s = 1/2, R_f = 1/4, min f = 0")
    a = sphere_lnP(zero, 16, 0.5, 0.25 / sqrt(2), 1.0)
    b = exact_lnP(16, Fr(1, 2), Fr(1, 4))
    a2, b2 = sphere_lnP(zero, 64, 0.5, 0.25 / sqrt(2), 1.0), exact_lnP(64, Fr(1, 2), Fr(1, 4))
    say(f"  f = 0 against the exact values: ln Pr = {a:.9f} / {b:.9f} (m=16), {a2:.9f} / {b2:.9f} (m=64)")
    check(abs(a - b) < 1e-6 and abs(a2 - b2) < 1e-6, "quadrature vs exact")
    say("  schedule tau_m = m^(-1/4)/2, eps_m = m^(-1/2). Bounds: St.1(a) with the exact uniform")
    say("  probability nu^m(E); St.3 (least J_tau in the window, and the upper bound); St.1(c) minimised over")
    say("  K and h. F = F_tau.")
    say("     m    tau     eps      ln Pr       price     St1a     St3low   St3up    St1c    J_tau    F_tau")
    for m in (16, 64, 256, 1024):
        tau, eps = 0.5 * m ** -0.25, m ** -0.5
        L = sphere_lnP(square, m, 0.5, eps, tau)
        if m == 16:
            L2 = sphere_lnP(square, m, 0.5, eps, tau, fine=1.5)
            say(f"  (m = 16 with a finer and wider Fourier grid: ln Pr changes by {abs(L-L2):.1e})")
            check(abs(L - L2) < 1e-6, "grid convergence")
        F = -tau * lnZ(square, 0.0, tau)
        Jt = J(square, 0.5, tau)[0]
        dl = sqrt(2) * eps
        LU = sphere_lnP(zero, m, 0.5, eps, 1.0)
        lo1 = max(0.5 - dl, 0) ** 2 - F - tau / m * LU
        lin3, up3 = bounds3(Jt, 0.5, m, eps, tau, 1.0)
        lo3 = J(square, 0.5 - dl, tau)[0]      # J_tau is convex and even about the axis, least at 0
        check(lin3 <= lo3, "linear bound below the least J_tau")
        up1 = bound1c(0.25, F, 0.5, m, eps, tau, 1.0, 4.0)
        pr = -tau * L / m
        say(f"  {m:5d}  {tau:.4f}  {eps:.4f}  {L:10.3f}  {pr:.5f}  {lo1:8.5f} {lo3:8.5f} {up3:8.4f} {up1:8.4f}"
            f"  {Jt:.6f} {F:.5f}")
        check(lo1 <= pr <= up1 and lo3 <= pr <= up3, f"bounds m={m}")
    say("  The worked example: m = 100, tau = 0.1, eps = 0.05.")
    L, hE = sphere_lnP(square, 100, 0.5, 0.05, 0.1, height=True)
    p0 = tilted(square, 0.0, 0.1)
    w = fit(square, 0.5, 0.1)
    p1 = tilted(square, w, 0.1)
    sd = lambda p: sqrt(p @ ZN ** 2 - (p @ ZN) ** 2)
    say(f"  typical height: mean 0, spread {sd(p0):.4f}, mean cost {p0@ZN**2:.4f}; "
        f"ln Pr = {L:.3f} (log10 = {L/log(10):.2f}); price = {-0.1*L/100:.5f}; "
        f"least J_tau in the window {J(square, 0.5-0.05*sqrt(2), 0.1)[0]:.5f}")
    edge = 0.5 - 0.05 * sqrt(2)
    Je, we = J(square, edge, 0.1)
    pe = tilted(square, we, 0.1)
    say(f"  given the event the mean height is {hE:.4f}; lower edge of the window {edge:.4f}; the fitted law of the "
        f"edge has spread {sd(pe):.4f}; relative entropy of one ray to it at most (price - J_edge)/tau = "
        f"{(-0.1*L/100-Je)/0.1:.4f}")
    say(f"  the fitted law of rho itself: field {w:.5f} Z, mean height {p1@ZN:.4f}, spread {sd(p1):.4f}, "
        f"mean cost {p1@ZN**2:.4f}; J_tau = {J(square,0.5,0.1)[0]:.6f}, F_tau = {-0.1*lnZ(square,0.0,0.1):.5f}, "
        f"R_tau = {J(square,0.5,0.1)[0]-0.1*lnZ(square,0.0,0.1):.5f}")

if part == "circle":
    say("CIRCLE (one rebit, quadrature): f = cos^2 theta, Bloch number 1/2, R_f = 1/4, min f = 0")
    say("  schedule tau_m = m^(-1/4)/2, eps_m = m^(-1/2) in the Bloch number")
    say("     m    tau     eps      ln Pr       price    lower (a)   J_tau")
    for m in (16, 64, 256, 1024):
        tau, eps = 0.5 * m ** -0.25, m ** -0.5
        L = circle_lnP(m, 0.5, eps, tau)
        if m == 16:
            L2 = circle_lnP(m, 0.5, eps, tau, fine=1.4)
            say(f"  (m = 16 with a finer and wider Fourier grid: ln Pr changes by {abs(L-L2):.1e})")
            check(abs(L - L2) < 1e-6, "circle grid")
        F = -tau * clnZ(0.0, tau, 1.0)
        LU = circle_lnP(m, 0.5, eps, 1.0, on=0.0)
        lo = max(0.5 - eps, 0) ** 2 - F - tau / m * LU
        pr = -tau * L / m
        say(f"  {m:5d}  {tau:.4f}  {eps:.4f}  {L:10.3f}  {pr:.5f}  {lo:9.5f}   {cJ(0.5,tau,1.0)[0]:.6f}")
        check(lo <= pr, f"circle lower m={m}")
    k = brentq(lambda k: i1e(k) / i0e(k) - 0.5, 0.01, 10)
    jj = k * 0.5 - (log(i0e(k)) + k)
    L = circle_lnP(64, 0.5, 0.125, 1.0, on=0.0)
    say(f"  f = 0, tau = 1: J = k/2 - ln I_0(k) = {jj:.6f} at k = {k:.6f}; solver {cJ(0.5,1.0,0.0)[0]:.6f}; "
        f"price at m = 64, eps = 1/8: {-L/64:.5f}")
    check(abs(jj - cJ(0.5, 1.0, 0.0)[0]) < 1e-9, "von Mises")
    rng = np.random.default_rng(20261222)       # independent test: importance sampling at the lower edge
    m, tau, eps, N = 16, 0.25, 0.25, 400000
    w = cJ(0.5 - 0.85 * eps, tau, 1.0)[1]
    cdf = np.cumsum(np.mean(np.exp((w * CT - CT ** 2) / tau)) ** -1 * np.exp((w * CT - CT ** 2) / tau) / 720)
    th = 2 * pi / 720 * (np.searchsorted(cdf, rng.random((N, m))) + rng.random((N, m)) - 0.5)
    logw = -np.sum(w * np.cos(th), 1) / tau + m * (clnZ(w, tau, 1.0) - clnZ(0.0, tau, 1.0))
    # th is uniform inside each grid cell: correct by the ratio of the true tilted density to the cell value
    g = lambda t: (w * np.cos(t) - np.cos(t) ** 2) / tau
    logw += np.sum(g(th) - g(2 * pi / 720 * np.round(th * 720 / (2 * pi))), 1)
    inside = (np.cos(th).mean(1) - 0.5) ** 2 + np.sin(th).mean(1) ** 2 < eps ** 2
    v = np.where(inside, np.exp(logw - logw.max()), 0)
    est, se = log(v.mean()) + logw.max(), v.std() / sqrt(N) / v.mean()
    L = circle_lnP(m, 0.5, eps, tau)
    say(f"  importance sampling, m = 16: ln Pr = {est:.4f} +- {se:.4f}, quadrature {L:.4f}")
    check(abs(est - L) < 5 * se, "circle MC")

if part == "mc":
    say("IMPORTANCE SAMPLING under a tilted law (seed 20261222), one qubit, f = z^2, against the quadrature")
    rng = np.random.default_rng(20261222)
    grid = np.linspace(-1, 1, 200001)
    for m, tau, eps in ((16, 0.25, 0.25), (64, 0.5 * 64 ** -0.25, 0.125)):
        w = J(square, 0.5 - 0.9 * sqrt(2) * eps, tau)[1]
        c = np.exp((w * grid - grid ** 2) / tau)
        cdf = np.concatenate([[0], np.cumsum((c[1:] + c[:-1]) / 2)])
        cdf /= cdf[-1]
        num = den = 0.0
        ref = None
        tot, sq, n = 0.0, 0.0, 0
        shift = -m * w * (0.5 - 0.9 * sqrt(2) * eps) / tau
        for _ in range(20):
            N = 100000
            z = np.interp(rng.random((N, m)), cdf, grid)
            ph = 2 * pi * rng.random((N, m))
            rr = np.sqrt(1 - z ** 2)
            d2 = (z.mean(1) - 0.5) ** 2 + (rr * np.cos(ph)).mean(1) ** 2 + (rr * np.sin(ph)).mean(1) ** 2
            v = np.where(d2 < 2 * eps ** 2, np.exp(-w * z.sum(1) / tau - shift), 0)
            tot += v.sum()
            sq += (v ** 2).sum()
            n += N
        mean, se = tot / n, sqrt((sq / n - (tot / n) ** 2) / n)
        est = log(mean) + shift + m * (lnZ(square, w, tau) - lnZ(square, 0.0, tau))
        L = sphere_lnP(square, m, 0.5, eps, tau)
        say(f"  m = {m}: ln Pr = {est:.4f} +- {se/mean:.4f}, quadrature {L:.4f}")
        check(abs(est - L) < 5 * se / mean, f"MC m={m}")

if part == "lists":
    say("LISTS (the lemma): random states of rank r in dimension 3 and 4, random ensembles, k >= r")
    rng = np.random.default_rng(20261222)
    worst, waste = 0.0, -9.0
    for _ in range(300):
        d = int(rng.integers(3, 5))
        r = int(rng.integers(1, d + 1))
        N = int(rng.integers(r, r * r + 2))
        B = np.linalg.qr(rng.normal(size=(d, r)) + 1j * rng.normal(size=(d, r)))[0]
        v = (rng.normal(size=(N, r)) + 1j * rng.normal(size=(N, r))) @ B.T
        v /= np.linalg.norm(v, axis=1)[:, None]
        p = rng.dirichlet(np.ones(N))
        k = int(rng.integers(r, 60))
        A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
        A = A + A.conj().T
        cost = lambda x: np.sin(3 * np.einsum("ij,jk,ik->i", x.conj(), A, x).real)   # osc f <= 2
        rho = np.einsum("i,ij,ik->jk", p, v, v.conj())
        n = np.floor((k - r) * p + 1e-12).astype(int)   # 1e-12: p sums to 1 only up to rounding
        T = k * rho - np.einsum("i,ij,ik->jk", n, v, v.conj())
        K = k - n.sum()
        ev, U = np.linalg.eigh(T)
        ev, U = ev[-r:].clip(0), U[:, -r:]
        check(r <= K <= r + N - 1, "K range")
        psi = np.exp(2j * pi * np.outer(np.arange(K), np.arange(r)) / K) * np.sqrt(ev / K) @ U.T
        L = np.concatenate([np.repeat(v, n, axis=0), psi])
        worst = max(worst, abs(np.einsum("ij,ik->jk", L, L.conj()) / k - rho).max(),
                    abs(np.linalg.norm(L, axis=1) - 1).max())
        waste = max(waste, (cost(L).mean() - p @ cost(v)) * k / (K * 2))
    say(f"  300 cases: largest error in mean and norms {worst:.1e}; (excess cost) k/(K osc f) at most {waste:.3f} <= 1")
    check(worst < 1e-10 and waste <= 1, "lists")

if part == "attack":
    say("COUNTING BOUNDS of Statement 2 by direct sampling of nu^m (seed 20261222, 4e6 samples each)")
    rng = np.random.default_rng(20261222)
    n, B = 4000000, 20

    def frac(event):
        return sum(event(n // B) for _ in range(B)) / n

    def rays(N, m, d):
        z = rng.normal(size=(N, m, d)) + 1j * rng.normal(size=(N, m, d))
        z /= np.linalg.norm(z, axis=2)[:, :, None]
        return np.einsum("nma,nmb->nab", z, z.conj()) / m

    for m, rho, eps in ((2, np.diag([1, 0, 0]), 0.2), (2, np.diag([.5, .5, 0]), 0.15),
                        (3, np.diag([1, 1, 1]) / 3, 0.12), (3, np.diag([.5, .3, .2]), 0.1)):
        q = frac(lambda N: (np.sum(np.abs(rays(N, m, 3) - rho) ** 2, (1, 2)) < eps ** 2).sum())
        full = np.linalg.matrix_rank(rho) == 3
        b = (sqrt(2) * m * eps) ** 4 if full else min((exp(1) * 2 * eps) ** m, (sqrt(2) * m * eps) ** 4)
        say(f"  d = 3, m = {m}, spectrum {np.round(np.diag(rho), 3).tolist()}, eps = {eps}: nu^m(E) = {q:.2e} <= {b:.2e}")
        check(q <= b, "count d=3")
    for m, R0, eps in ((2, 1.0, 0.05), (4, 1.0, 0.1), (2, 0.5, 0.1), (3, 0.5, 0.05)):
        def ev(N):
            t = 2 * pi * rng.random((N, m))
            return ((np.cos(t).mean(1) - R0) ** 2 + np.sin(t).mean(1) ** 2 < eps ** 2).sum()
        q = frac(ev)
        b = (exp(1) / 2 * sqrt(pi * eps / 2)) ** m if R0 == 1 else m * eps / 2
        say(f"  circle, m = {m}, |m_rho| = {R0}, eps = {eps}: nu^m(E) = {q:.2e} <= {b:.2e}")
        check(q <= b, "count circle")

if part == "join":
    import subprocess
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    out = [f"test/an-ldp/check_an-ldp.py at commit {head} (node files uncommitted); numerical except EXACT"]
    for q in ("exact", "sphere", "circle", "mc", "lists", "attack"):
        out += open(R + q + ".txt").read().rstrip().split("\n")
    open(R + "check.txt", "w").write("\n".join(out) + "\n")
    print("\n".join(out))
    sys.exit(any("FAILED" in x for x in out))

say(f"  part '{part}': " + ("all checks passed" if not bad else "FAILED: " + "; ".join(bad)))
open(R + part + ".txt", "w").write("\n".join(lines) + "\n")
sys.exit(bool(bad))
