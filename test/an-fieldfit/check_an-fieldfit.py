"""Check of node an-fieldfit on one qubit.

Question: for a qubit cost without symmetry and a mean of full rank, does the Gibbs law of the
fitted field have mean exactly rho; does the gap identity hold on other laws of the same mean;
are the gradient and second derivative of the smoothed roof equal to W_tau and tau*C^{-1}
(central finite differences); do the bounds of Statement 1(iii)-(v) hold; and do the closed
qubit formulas for f = 0 (Langevin function) agree with the solver?

Command (from the repository root):
    bin/light -- .venv/bin/python test/an-fieldfit/check_an-fieldfit.py
Output: runs/an-fieldfit/check.txt (also printed). Numerical, double precision; no random numbers.

Conventions (dictionary): nu uniform on the Bloch sphere, so the height u = n_z is uniform on
[-1,1] and the azimuth uniform; W = w.sigma has y_W(n) = w.n; rho = (I + b.sigma)/2 has
Tr(W rho) = w.b. Dictionary covariance C in the unit basis sigma_k/sqrt2: C = Cov(n)/2.
A unit traceless step Delta = sigma_k/sqrt2 moves the Bloch vector by sqrt2 e_k.
"""
import subprocess
import numpy as np

OUT = "runs/an-fieldfit/check.txt"
lines = []


def say(s=""):
    print(s)
    lines.append(s)


# ---- quadrature on the Bloch sphere: Gauss-Legendre in u, equally spaced azimuths ----------
def sphere_rule(nu_, nphi):
    u, wu = np.polynomial.legendre.leggauss(nu_)
    phi = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
    U, PH = np.meshgrid(u, phi, indexing="ij")
    s = np.sqrt(1 - U**2)
    n = np.stack([s * np.cos(PH), s * np.sin(PH), U], -1).reshape(-1, 3)
    w = (np.outer(wu / 2, np.full(nphi, 1 / nphi))).reshape(-1)  # sums to 1
    return n, w


def cost(n):
    x, y, z = n[:, 0], n[:, 1], n[:, 2]
    return z**2 + 0.3 * x + 0.2 * x * y   # no symmetry, smooth


def gibbs(w, f, n, wt, tau):
    a = (n @ w - f) / tau
    amax = a.max()
    e = np.exp(a - amax) * wt
    Z = e.sum()
    q = e / Z                       # q_W times the quadrature weight
    Lam = tau * (np.log(Z) + amax)  # Lambda_tau(W)
    return q, Lam


def fit(b, f, n, wt, tau, w0=None, tol=1e-14):
    """Newton's method on Phi(w) = w.b - Lambda(w); gradient b - mean, Hessian -Cov/tau."""
    w = np.zeros(3) if w0 is None else w0.copy()
    for it in range(200):
        q, Lam = gibbs(w, f, n, wt, tau)
        m = q @ n
        g = b - m
        if np.max(abs(g)) < tol:
            break
        Cv = (n * q[:, None]).T @ n - np.outer(m, m)
        step = np.linalg.solve(Cv / tau, g)
        t = 1.0
        phi0 = w @ b - Lam
        while True:           # damped Newton: accept only an increase of Phi
            wn = w + t * step
            _, Ln = gibbs(wn, f, n, wt, tau)
            if wn @ b - Ln >= phi0 - 1e-15 or t < 1e-6:
                break
            t /= 2
        w = wn
    q, Lam = gibbs(w, f, n, wt, tau)
    m = q @ n
    Cv = (n * q[:, None]).T @ n - np.outer(m, m)
    R = w @ b - Lam
    return w, q, R, m, Cv


def relent(q, wt):
    """D(mu||nu) for mu with quadrature masses q (density q/wt)."""
    mask = q > 0
    return float(np.sum(q[mask] * np.log(q[mask] / wt[mask])))


n, wt = sphere_rule(160, 240)
f = cost(n)
nfine, wfine = sphere_rule(400, 600)
ffine = cost(nfine)
fmax, fmin = ffine.max(), ffine.min()
osc = fmax - fmin
say("an-fieldfit check, one qubit. f(n) = n_z^2 + 0.3 n_x + 0.2 n_x n_y.")
say("Quadrature: 160 Gauss-Legendre heights x 240 azimuths (cross-checked on 400 x 600).")
say(f"max f = {fmax:.6f}, min f = {fmin:.6f} (on the 400 x 600 grid)")

b = np.array([0.3, -0.2, 0.4])
lam_min = (1 - np.linalg.norm(b)) / 2
for tau in [0.3, 0.1, 0.05]:
    say()
    say(f"== tau = {tau}, Bloch vector b = {b.tolist()}, lambda_min = {lam_min:.6f}")
    w, q, R, m, Cv = fit(b, f, n, wt, tau)
    w2, q2, R2, m2, _ = fit(b, ffine, nfine, wfine, tau, w0=w)
    say(f"fitted field W = w.sigma, w = [{w[0]:.10f}, {w[1]:.10f}, {w[2]:.10f}]")
    say(f"mean error |m(W) - b| = {np.linalg.norm(m - b):.2e};"
        f" change of w and R on the finer grid: {np.linalg.norm(w - w2):.1e}, {abs(R - R2):.1e}")
    D = relent(q, wt)
    costq = q @ f
    say(f"R_tau = Phi(W) = {R:.12f};  int f dp + tau D = {costq + tau * D:.12f}")
    # gap identity on other laws of the same mean: Gibbs laws of other costs fitted to b
    worst = 0.0
    for k, g in enumerate([np.zeros_like(f), np.cos(3 * n[:, 0]) + n[:, 1] ** 3,
                           np.exp(n[:, 2]) * n[:, 0], -2 * n[:, 1] ** 2]):
        _, qg, _, mg, _ = fit(b, g, n, wt, 0.2)
        lhs = qg @ f + tau * relent(qg, wt) - R
        rhs = tau * float(np.sum(qg * np.log(qg / q)))
        worst = max(worst, abs(lhs - rhs) + np.linalg.norm(mg - b))
        if k == 0:
            say(f"gap identity, law 1: cost - R = {lhs:.10f}, tau D(mu||p_tau) = {rhs:.10f}")
    say(f"gap identity on 4 other laws of mean b: worst |difference| = {worst:.1e} (all >= 0)")

    # gradient and Hessian of R_tau by central differences in the unit traceless basis
    def Rof(bb):
        return fit(bb, f, n, wt, tau, w0=w)[2]
    h = 1e-3 if tau >= 0.1 else 5e-4
    E = np.sqrt(2) * np.eye(3)  # Bloch displacement of a unit step sigma_k/sqrt2
    grad = np.array([(Rof(b + h * E[k]) - Rof(b - h * E[k])) / (2 * h) for k in range(3)])
    say(f"gradient (finite diff.) = {np.round(grad, 8).tolist()};"
        f" Tr(W sigma_k/sqrt2) = sqrt2 w = {np.round(np.sqrt(2) * w, 8).tolist()}")
    H = np.zeros((3, 3))
    R0 = R
    for k in range(3):
        H[k, k] = (Rof(b + h * E[k]) - 2 * R0 + Rof(b - h * E[k])) / h**2
        for l in range(k + 1, 3):
            H[k, l] = H[l, k] = (Rof(b + h * (E[k] + E[l])) - Rof(b + h * (E[k] - E[l]))
                                 - Rof(b - h * (E[k] - E[l])) + Rof(b - h * (E[k] + E[l]))) / (4 * h**2)
    C = Cv / 2
    Hpred = tau * np.linalg.inv(C)
    say(f"Hessian: max |finite diff. - tau C^-1| = {np.max(abs(H - Hpred)):.2e},"
        f" relative {np.max(abs(H - Hpred)) / np.max(abs(Hpred)):.1e}")
    ev = np.linalg.eigvalsh(Hpred)
    say(f"eigenvalues of tau C^-1 = {np.round(ev, 6).tolist()}  (all >= 2 tau = {2 * tau})")
    spread = 2 * np.linalg.norm(w)
    sb = 2 / lam_min * (osc + tau * np.log(2 / lam_min))
    ub = fmax + tau * np.log(2 / lam_min)
    say(f"spread s(W) = {spread:.6f} <= bound {sb:.6f};  R_tau = {R:.6f} <= {ub:.6f}")
    lb = fmin + tau * (np.log(1 / lam_min) - 1)
    say(f"boundary lower bound min f + tau(ln(1/lambda) - 1) = {lb:.6f} <= R_tau")

# ---- temperature: monotone and concave, slopes between relative entropies ------------------
say()
say("== temperature, same b: tau, R_tau, D(p_tau||nu)")
taus = [0.02, 0.05, 0.1, 0.2, 0.5, 1.0]
Rs, Ds = [], []
w = None
nb, wb = sphere_rule(400, 400)
fb = cost(nb)
for tau in taus:
    w, q, R, m, Cv = fit(b, fb, nb, wb, tau, w0=w)
    Rs.append(R)
    Ds.append(relent(q, wb))
    say(f"tau = {tau:5.2f}: R_tau = {R:.10f}, D = {Ds[-1]:.10f}, mean error {np.linalg.norm(m - b):.1e}")
ok = all((taus[i + 1] - taus[i]) * Ds[i + 1] - 1e-10 <= Rs[i + 1] - Rs[i] <= (taus[i + 1] - taus[i]) * Ds[i] + 1e-10
         for i in range(len(taus) - 1))
say(f"(tau2-tau1) D(mu2) <= R_tau2 - R_tau1 <= (tau2-tau1) D(mu1) for all consecutive pairs: {ok}")

# ---- f = 0: closed formulas with the Langevin function --------------------------------------
say()
say("== f = 0 at b = (0,0,s): kappa solves coth k - 1/k = s; W = tau kappa Z;")
say("   R = tau (kappa s - ln(sinh k / k)); curvatures 2 tau / L'(k) (axis), 2 tau k / L(k) (across)")


def L(k):
    return 1 / np.tanh(k) - 1 / k


def Lp(k):
    return 1 / k**2 - 1 / np.sinh(k) ** 2


def kappa_of(s):
    lo, hi = 1e-9, 1e4
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if L(mid) < s else (lo, mid)
    return (lo + hi) / 2


tau = 0.1
for s in [0.2, 0.6, 0.9]:
    k = kappa_of(s)
    bb = np.array([0.0, 0.0, s])
    nz, wz = sphere_rule(300, 8)
    w, q, R, m, Cv = fit(bb, np.zeros(len(nz)), nz, wz, tau)
    Rc = tau * (k * s - np.log(np.sinh(k) / k))
    curv = np.sort(np.linalg.eigvalsh(tau * np.linalg.inv(Cv / 2)))
    cc = np.sort([2 * tau * k / L(k), 2 * tau * k / L(k), 2 * tau / Lp(k)])
    say(f"s = {s}: kappa = {k:.10f}; w_z/tau = {w[2] / tau:.10f}; R: solver {R:.12f}, formula {Rc:.12f};"
        f" curvatures solver {np.round(curv, 6).tolist()}, formula {np.round(cc, 6).tolist()}")
say("near the boundary (closed formulas only): R_tau/tau versus ln(1/lambda_min) - 1")
for s in [0.99, 0.999, 0.9999]:
    k = kappa_of(s)
    lam = (1 - s) / 2
    Rt = k * s - np.log(np.sinh(k) / k) if k < 600 else k * s - (k - np.log(2) - np.log(k))
    say(f"s = {s}: lambda_min = {lam:.2e}, R_tau/tau = {Rt:.6f}, ln(1/lambda) - 1 = {np.log(1 / lam) - 1:.6f};"
        f" transverse curvature * lambda_min / tau = {2 * k / L(k) * lam:.6f}")

try:
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
except Exception:
    head = "unknown"
say()
say(f"command: bin/light -- .venv/bin/python test/an-fieldfit/check_an-fieldfit.py; commit {head}")
with open(OUT, "w") as fh:
    fh.write("\n".join(lines) + "\n")
