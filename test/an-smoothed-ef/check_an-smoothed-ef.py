"""Check of node an-smoothed-ef: the smoothed entanglement entropy at small temperature.

Question: do the integral formula (Statement 1), the expansion with its constant and its next term and
the explicit bounds (Statement 2), the limit at other states (Statement 3) and the formulas for the
logical rebit and the logical qubit agree with quadrature, and with random pure states?

Command (from the repository root):
    nice -n 10 bin/light -- .venv/bin/python test/an-smoothed-ef/check_an-smoothed-ef.py
Output: runs/an-smoothed-ef/check.txt (also printed). Numerical, double precision, except part 1 (exact).

Entropy in nats unless said otherwise. The small parameter is given through ell = ln(1/delta), with
delta*ell = tau, so tau = ell*exp(-ell) may lie far below the smallest double; integrals run over ln y,
y = x/delta, by Gauss-Legendre panels, and are divided by delta^k before anything underflows.
"""
import math
import subprocess
import numpy as np
import sympy as sp
from scipy.optimize import brentq, minimize_scalar
from scipy.special import digamma, gammaln, expit

OUT = "runs/an-smoothed-ef/check.txt"
lines = []


def say(s=""):
    print(s)
    lines.append(s)


def need(ok, what):
    if not ok:
        raise SystemExit("FAILED: " + what)


GX, GW = np.polynomial.legendre.leggauss(40)


def panels(lo, hi, n):
    e = np.linspace(lo, hi, n + 1)
    m, r = (e[1:] + e[:-1]) / 2, (e[1:] - e[:-1]) / 2
    return (m[:, None] + r[:, None] * GX).ravel(), (r[:, None] * GW).ravel()


def h(x):
    return -x * np.log(x) - (1 - x) * np.log1p(-x)


def cost_over_tau(y, ell, s):
    """(h(x) + x s)/tau at x = y exp(-ell); accurate when x underflows."""
    x = y * np.exp(-ell)
    second = np.where(x > 1e-12, -(1 - x) * np.log1p(-x) / np.maximum(x, 1e-300), 1.0)
    return y * (ell - np.log(y) + second + s) / ell


def scaled(ell, kap, weight, s=0.0, x0=0.5, n=120):
    """delta^(-kap) * int_0^x0 x^(kap-1) weight(x) exp(-(h(x)+x s)/tau) dx."""
    hi = min(ell + math.log(x0), math.log(60 * ell + 2000))
    t, w = panels(-60 / kap, hi, n)
    y = np.exp(t)
    return float(np.sum(w * np.exp(kap * t - cost_over_tau(y, ell, s)) * weight(y * np.exp(-ell))))


def logM(a, b):
    return gammaln(a * b) - gammaln(a) - gammaln(b)


def ratio(a, b, ell, n=120):
    """Z/(M delta^k) from Statement 1, for a = 2 or a = b = 3."""
    k = (a - 1) * (b - 1)
    if a == 2:
        return scaled(ell, k, lambda x: (1 - x) ** (b - 2) * (1 - 2 * x) ** 2, n=n) / math.gamma(k)
    need((a, b) == (3, 3), "only (2,b) and (3,3) are coded")
    # direction of B: a uniform pure state of 2x2, smaller Schmidt weight q with density 6(1-2q)^2
    q, wq = panels(0, 1, 2)
    q, wq = q ** 2 / 2, wq * q              # q = s^2/2, dq = s ds, smooths q ln q
    tot = 0.0
    for qi, wi in zip(q, wq):
        J = lambda x: ((1 - x - x * qi) * (1 - x - x * (1 - qi))) ** 2
        tot += wi * 6 * (1 - 2 * qi) ** 2 * scaled(ell, k, J, s=h(qi), x0=1 / (2 - qi), n=n)
    return tot / math.gamma(k)


def mean_entropy(m, n):                       # Page's formula, nats, m <= n
    return sum(1 / j for j in range(n + 1, m * n + 1)) - (m - 1) / (2 * n)


def ell_of(tau):                              # delta ln(1/delta) = tau, delta <= 1/e
    return brentq(lambda l: l - math.log(l) + math.log(tau), 1.0, 5 + 2 * abs(math.log(tau)))


say("Check of an-smoothed-ef. Commit " + subprocess.run(
    ["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    + "; numerical unless marked exact.")

say("1. Total mass of Statement 1 (exact, sympy): (M/pi^k) int_D J dB")
x, q = sp.symbols("x q", positive=True)
for b in range(2, 7):
    k = b - 1
    M = sp.factorial(2 * b - 1) / sp.factorial(b - 1)
    v = M / sp.factorial(k - 1) * sp.integrate(sp.expand(x**(k-1) * (1-x)**(b-2) * (1-2*x)**2), (x, 0, sp.Rational(1, 2)))
    need(v == 1, "mass 2x%d" % b)
M33 = sp.factorial(8) / 4
inner = sp.integrate(sp.expand(x**3 * ((1-x-x*q) * (1-x-x*(1-q)))**2), x)
v = sp.integrate(sp.simplify(6 * (1-2*q)**2 * inner.subs(x, 1/(2-q))), (q, 0, sp.Rational(1, 2)))
v = sp.simplify(M33 / 6 * v)
need(v == 1, "mass 3x3: %s" % v)
say("   equals 1 for 2x2, 2x3, 2x4, 2x5, 2x6 and 3x3")

say("2. Random pure states (Gaussian amplitudes, 400000 draws, seed 20261222) against the formula")
rng = np.random.default_rng(20261222)
for (a, b), tau in [((2, 2), .1), ((2, 3), .15), ((2, 4), .2), ((3, 3), .25)]:
    n = 400000
    G = rng.normal(size=(n, a, b)) + 1j * rng.normal(size=(n, a, b))
    s = np.linalg.svd(G, compute_uv=False) ** 2
    s /= s.sum(1, keepdims=True)
    f = np.exp(np.sum(s * np.log(s), axis=1) / tau)
    ell, k = ell_of(tau), (a - 1) * (b - 1)
    z = math.exp(logM(a, b) - k * ell) * ratio(a, b, ell)
    sig = (f.mean() - z) / (f.std() / math.sqrt(n))
    say(f"   {a}x{b} tau={tau}: Z formula {z:.6f}, sample {f.mean():.6f}, difference {sig:+.2f} standard errors")
    need(abs(sig) < 4, "Monte Carlo")

say("3. Expansion at I/(ab). e = R/tau - k ell + ln M; the node predicts e*ell -> k*c1,")
say("   c1 = 1 + gamma - H_{b-1} - (a-2)/(2(b-1)); and the bounds of Statement 2(b) on Z/(M delta^k)")
for a, b in [(2, 2), (2, 3), (2, 4), (3, 3)]:
    k = (a - 1) * (b - 1)
    c1 = 1 + np.euler_gamma - sum(1 / j for j in range(1, b)) - (a - 2) / (2 * (b - 1))
    alt = 1 + mean_entropy(a - 1, b - 1) - digamma(k + 1)
    need(abs(c1 - alt) < 1e-12, "two forms of c1")
    say(f"   {a}x{b}: k={k}, M={math.exp(logM(a,b)):.0f}, ln M={logM(a,b):.6f}, k*c1={k*c1:+.6f}")
    for ell in [5, 10, 20, 40, 80, 400, 4000]:
        r, r2 = ratio(a, b, ell), ratio(a, b, ell, n=170)
        need(abs(r / r2 - 1) < 1e-10, "quadrature converged")
        e = -math.log(r)
        lo = 1 - (k * (1 + math.log(a - 1)) + 1 / math.e + 2 * k * (a + b - 2) / math.e) / ell
        up = 1 + 3 * k * (k + 1) / ell + math.exp(min(700, k * math.log(2 * ell) - math.exp(min(700, ell / (k + 1))) / (2 * ell)))
        need(lo <= r <= up, "bounds")
        l10 = (math.log(ell) - ell) / math.log(10)
        L = ell - math.log(ell)
        lead = k * (L + math.log(L))
        say(f"     log10 tau={l10:10.2f}  Z/(M delta^k)={r:.8f}  e*ell={e*ell:+.6f}"
            f"  [R/tau - k L - k ln L]={k*ell-logM(a,b)+e-lead:+.6f}")
    need(abs(e * ell - k * c1) < 0.02 * (1 + k), "next term")

say("4. Two qubits at I/4: Z = 6 int_0^{1/2} (1-2x)^2 exp(-h/tau) dx, R against tau*ell - tau ln 6 + gamma tau/ell")
for tau in [1e-2, 1e-4, 1e-8, 1e-16, 1e-32]:
    ell = ell_of(tau)
    r = ell - math.log(6) - math.log(ratio(2, 2, ell))
    say(f"   tau={tau:.0e}: ell={ell:.6f}, R/tau={r:.6f}, expansion {ell-math.log(6)+np.euler_gamma/ell:.6f}")
tb = 1e-4                                     # cost in bits at temperature tb: direct quadrature
t, w = panels(math.log(1e-30), math.log(.5), 200)
X = np.exp(t)
zb = 6 * np.sum(w * X * (1 - 2 * X) ** 2 * np.exp(-h(X) / math.log(2) / tb))
lb = ell_of(tb * math.log(2))
say(f"   in bits, tau=1e-4: R/tau={-math.log(zb):.6f}; rule delta ln(1/delta) = tau ln 2: "
    f"{lb-math.log(6)-math.log(ratio(2,2,lb)):.6f}")
need(abs(-math.log(zb) - lb + math.log(6) + math.log(ratio(2, 2, lb))) < 1e-9, "bits")

say("5. Other states of two qubits (Statement 3): (R(rho) - R(I/4))/tau against its limit")


def h2(s):                                    # kappa s - ln(sinh kappa/kappa), coth kappa - 1/kappa = s
    if s == 0:
        return 0.0
    k_ = brentq(lambda c: 1 / math.tanh(c) - 1 / c - s, 1e-6, 600)
    return k_ * s - lnsinhc(k_)


def lnsinhc(c):
    c = np.abs(c) + 1e-300
    return np.where(c < 1e-4, c * c / 6, c - np.log(2 * np.maximum(c, 1e-4)) + np.log1p(-np.exp(-2 * np.maximum(c, 1e-4))))


def two_qubit_nodes(tau, n=60):
    t, w = panels(math.log(tau) - 40, math.log(.5), n)
    X = np.exp(t)
    W = 6 * w * X * (1 - 2 * X) ** 2 * np.exp(-h(X) / tau)
    keep = W > 1e-18 * W.max()
    return X[keep], W[keep]


for s in [.3, .8]:                            # rho_s (x) rho_s, rho_s = (I + s Z)/2; field w(Z1 + 1Z)
    lim = 2 * h2(s)
    out = []
    for tau in [1e-1, 1e-2, 1e-3, 1e-5]:
        X, W = two_qubit_nodes(tau)
        g = lambda c: -(2 * s * c - np.log(np.sum(W * np.exp(2 * lnsinhc((1 - 2 * X) * c))) / W.sum()))
        out.append(-minimize_scalar(g, bounds=(0, 60), method="bounded", options={"xatol": 1e-9}).fun)
    say(f"   product state, s={s}: " + " ".join(f"{v:.6f}" for v in out) + f"  limit {lim:.6f}")
    need(abs(out[-1] - lim) < 1e-4, "product state")
gt, wt = panels(0, 1, 6)
ph = (np.arange(24) + .5) * math.pi / 24
for p in [-.2, .1, .3]:                       # (1-p) I/4 + p Phi; field w Phi
    lim, F, out = h2(3 * abs(p)), (1 + 3 * p) / 4, []
    for tau in [1e-1, 1e-2, 1e-3, 1e-5]:
        X, W = two_qubit_nodes(tau, 30)
        amp = 1 + 2 * np.sqrt(X * (1 - X))[:, None] * np.cos(ph)          # (x, phi)

        def g(c):
            u = c * amp / 2                   # int_0^1 exp(u t) dt
            inn = np.where(np.abs(u) < 1e-9, 1 + u / 2, np.expm1(u) / np.where(u == 0, 1, u))
            return -(c * F - math.log(np.sum(W * inn.mean(1)) / W.sum()))
        out.append(-minimize_scalar(g, bounds=(-80, 80), method="bounded", options={"xatol": 1e-9}).fun)
    say(f"   (1-p)I/4 + p Phi, p={p}: " + " ".join(f"{v:.6f}" for v in out) + f"  limit {lim:.6f}")
    need(abs(out[-1] - lim) < 2e-3, "isotropic state")
say("   (columns: tau = 1e-1, 1e-2, 1e-3, 1e-5)")

say("6. The logical rebit and the logical qubit on span{|00>,|11>} at the centre")
for name, kap, wt_, pref, c in [
        ("rebit", .5, lambda x: (1 - x) ** -.5, 2 / math.pi, .5 * (np.euler_gamma + 2 * math.log(2) - 1)),
        ("qubit", 1., lambda x: 1 + 0 * x, 2., np.euler_gamma)]:
    lead = math.log(pref * math.gamma(kap))
    say(f"   {name}: coefficient {kap}, constant -{lead:.6f}, predicted e*ell -> {c:.6f}")
    for ell in [10, 40, 400, 4000]:
        r = scaled(ell, kap, wt_) / math.gamma(kap)
        say(f"     ell={ell}: e*ell={-math.log(r)*ell:+.6f}")
    need(abs(-math.log(r) * ell - c) < 5e-3, name)
tau = 1e-3                                    # direct angular quadrature, cost in nats
th = (np.arange(4000000) + .5) * math.pi / 4000000
z = np.mean(np.exp(-h(np.sin(th / 2) ** 2) / tau))
ell = ell_of(tau)
z2 = 2 / math.pi * math.exp(-ell / 2) * scaled(ell, .5, lambda x: (1 - x) ** -.5)
say(f"   rebit, tau=1e-3: Z by equally spaced angles {z:.10f}, by the integral over x {z2:.10f}")
need(abs(z / z2 - 1) < 1e-6, "rebit direct")
for m in [.5, .9]:                            # centre moved to m on the diameter
    w0 = (1 + m) / 2
    lim = math.log(2) + w0 * math.log(w0) + (1 - w0) * math.log(1 - w0)
    out = []
    for tau in [1e-1, 1e-2, 1e-3]:
        th = (np.arange(200000) + .5) * math.pi / 200000
        E = np.exp(-h(np.sin(th / 2) ** 2) / tau)
        g = lambda c: -(m * c - math.log(np.mean(E * np.exp(c * np.cos(th))) / E.mean()))
        out.append(-minimize_scalar(g, bounds=(0, 50), method="bounded", options={"xatol": 1e-9}).fun)
    say(f"   rebit at m={m}: (R(m)-R(0))/tau = " + " ".join(f"{v:.6f}" for v in out) + f"  limit {lim:.6f}")
    need(abs(out[-1] - lim) < 2e-2, "rebit off centre")
say("All checks passed.")
open(OUT, "w").write("\n".join(lines) + "\n")
