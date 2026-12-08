"""Check node an-equation: the roof equation face by face, in the smallest cases.

Question.
  (1) Qubit. For two costs on the Bloch sphere, a quadratic one (curved everywhere) and a
      slab cost k(m.n), k(s) = (|s|-1/2)_+^2 (flat on a three-dimensional piece), is the
      closed-form roof of the node equal to the roof computed by a linear programme on a sphere
      grid, and does it satisfy lambda_low(D^2 u) = 0 at interior points (finite-difference
      Hessian), with the flat direction found by the programme's atoms? For the polynomial cost
      (1+s)s^2, s = m.n, does the programme confirm the roof (s_+)^2(1+s) on the axis, whose
      second derivative jumps from 0 to 2 at the centre?
  (2) Sharpness of the count r-1: for the qutrit cost f(P) = ||offdiag P||_2^2 the smooth lower
      test phi(sigma) = ||offdiag sigma||_2^2 at a diagonal full-rank state has exactly r-1 = 2
      zero eigenvalues and 6 positive ones.
  (3) Qutrit, f = 0 (roof 0). The second solution u(sigma) = -lambda_low(block of sigma on
      span{e1,e2}): zero on pure states, convex, constant along the four coupling directions at
      full rank (so both tests hold there), u(I/3) = -1/3; on the face of span{e1,e2} it has a
      cone at the centre (a lower test with positive Hessian), and on a random face not
      containing e3 a cone at the predicted point; on faces containing e3 it vanishes.
      The same construction in dimension 4. Sharp counts of nonpositive eigenvalues of lower
      tests at full rank: d^2-3 at generic states, d^2-4 at states whose block is a multiple of I.
      Statement 2(a) also at lower ranks.

Command (from the repository root):
  bin/light -- .venv/bin/python test/an-equation/check_an-equation.py
Output: runs/an-equation/check.txt (parameters, seeds, commit and the numbers).
Numerical, floating point. Seeds and tolerances are printed in the header of the output file.
"""
import datetime
import os
import subprocess
import sys

import numpy as np
import scipy
from scipy.optimize import linprog

SEED = 20261208
N_GRID = 3000
N_POINTS = 40
TOL = 1e-9
OUT = os.path.join(os.path.dirname(__file__), "..", "..", "runs", "an-equation", "check.txt")

rng = np.random.default_rng(SEED)
lines = []


def say(s):
    print(s)
    lines.append(s)


# ---------------------------------------------------------------- qubit part
def fibonacci_sphere(n):
    k = np.arange(n) + 0.5
    z = 1 - 2 * k / n
    phi = np.pi * (1 + 5 ** 0.5) * k
    s = np.sqrt(1 - z * z)
    return np.stack([s * np.cos(phi), s * np.sin(phi), z], axis=1)


GRID = fibonacci_sphere(N_GRID)


def lp_roof(fvals, r):
    """Least cost of a law on the grid rays with Bloch mean r (an upper bound on the roof)."""
    A_eq = np.vstack([np.ones(N_GRID), GRID.T])
    b_eq = np.concatenate([[1.0], r])
    res = linprog(fvals, A_eq=A_eq, b_eq=b_eq, bounds=(0, None), method="highs")
    assert res.status == 0, res.message
    resid = np.abs(A_eq @ res.x - b_eq).max()
    assert resid < 1e-9, resid
    return res.fun, res.x


def fd_hessian(F, r, h=1e-3):
    H = np.zeros((3, 3))
    E = np.eye(3)
    for i in range(3):
        for j in range(3):
            H[i, j] = (F(r + h * E[i] + h * E[j]) - F(r + h * E[i] - h * E[j])
                       - F(r - h * E[i] + h * E[j]) + F(r - h * E[i] - h * E[j])) / (4 * h * h)
    return (H + H.T) / 2


def random_interior(n, rmax=0.95):
    v = rng.normal(size=(n, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    rad = rmax * rng.random(n) ** (1 / 3)
    return v * rad[:, None]


# cost A: quadratic in the Bloch vector
M = rng.normal(size=(3, 3))
A = (M + M.T) / 2
b = rng.normal(size=3) / 2
a_min = np.linalg.eigvalsh(A)[0]
Ap = A - a_min * np.eye(3)


def fA(n):
    return np.einsum("...i,ij,...j->...", n, A, n) + n @ b


def RA(r):
    return r @ Ap @ r + a_min + r @ b


# cost B: k(m.n) with k(s) = (|s| - a)_+^2 convex, a = 1/2; flat (zero) on the slab |m.r| <= a
m = rng.normal(size=3)
m /= np.linalg.norm(m)
aw = 0.5


def kB(s):
    return max(abs(s) - aw, 0.0) ** 2


def fB(n):
    return np.maximum(np.abs(n @ m) - aw, 0.0) ** 2


def RB(r):
    return kB(r @ m)


say(f"Qubit: grid of {N_GRID} Fibonacci rays, {N_POINTS} random interior points per cost "
    f"(radius <= 0.95), seed {SEED}.")
for name, f, R, kink in [("quadratic", fA, RA, None), ("slab", fB, RB, aw)]:
    fv = f(GRID)
    pts = random_interior(N_POINTS)
    gaps, lows, highs_min, flat_dirs, n_flat3 = [], [], [], [], 0
    for r in pts:
        val, w = lp_roof(fv, r)
        gaps.append(val - R(r))
        if kink is not None and abs(abs(r @ m) - kink) < 0.02:
            continue  # the Hessian is not defined on the kink planes
        ev = np.linalg.eigvalsh(fd_hessian(R, r))
        lows.append(ev[0])
        highs_min.append(ev[1])
        if np.all(np.abs(ev) < 1e-6):
            n_flat3 += 1
        # flat direction from the programme's atoms: principal direction of the atoms about r
        idx = np.where(w > 1e-7)[0]
        _, sv, vt = np.linalg.svd((GRID[idx] - r) * np.sqrt(w[idx])[:, None])
        d = vt[0]
        t = 0.05
        flat_dirs.append(abs(R(r + t * d) + R(r - t * d) - 2 * R(r)) / t ** 2)
    gaps = np.array(gaps)
    assert gaps.min() > -1e-8, gaps.min()
    lows = np.array(lows)
    say(f"[{name}] LP minus closed-form roof: min {gaps.min():.2e}, max {gaps.max():.2e} "
        f"(the LP is an upper bound).")
    say(f"[{name}] Hessian at {len(lows)} points off the kinks: max |lambda_low| "
        f"{np.abs(lows).max():.2e}; least second eigenvalue {min(highs_min):.3e}; "
        f"points with all three eigenvalues zero (flat piece): {n_flat3}.")
    say(f"[{name}] second difference quotient of the closed form along the principal direction "
        f"of the LP atoms (step 0.05): max {max(flat_dirs):.3e} (largest Hessian eigenvalue "
        f"of this roof: {(2 * np.linalg.eigvalsh(Ap)[-1]) if kink is None else 2.0:.3f}).")
    assert np.abs(lows).max() < 1e-5

# cost C: the polynomial k(s) = (1 + s) s^2 of s = m.n; on the axis the roof is (s_+)^2 (1 + s)
fC = lambda n: (1 + n @ m) * (n @ m) ** 2
fvC = fC(GRID)
ss = np.round(np.arange(-0.8, 0.81, 0.2), 10)
lpC = np.array([lp_roof(fvC, s * m)[0] for s in ss])
exC = np.array([max(s, 0) ** 2 * (1 + s) for s in ss])
assert (lpC - exC).min() > -1e-8
i0 = int(np.argmin(np.abs(ss)))
hstep = 0.2
left = (lpC[i0] + lpC[i0 - 2] - 2 * lpC[i0 - 1]) / hstep ** 2
right = (lpC[i0 + 2] + lpC[i0] - 2 * lpC[i0 + 1]) / hstep ** 2
say(f"[polynomial (1+s)s^2, s = m.n] LP on the axis s = -0.8..0.8 minus (s_+)^2(1+s): "
    f"min {(lpC - exC).min():.2e}, max {(lpC - exC).max():.2e}; second difference quotients of "
    f"the LP values (step 0.2): left of 0 {left:.4f}, right of 0 {right:.4f} "
    f"(exact {0.0:.4f} and {(0.4**2*1.4 - 2*0.04*1.2)/0.04:.4f}).")

# ---------------------------------------------------------------- matrix helpers
def herm_basis(d):
    """Orthonormal basis of traceless Hermitian d x d matrices for tr(XY)."""
    B = []
    for i in range(d):
        for j in range(i + 1, d):
            X = np.zeros((d, d), complex); X[i, j] = X[j, i] = 1 / np.sqrt(2); B.append(X)
            Y = np.zeros((d, d), complex); Y[i, j] = -1j / np.sqrt(2); Y[j, i] = 1j / np.sqrt(2); B.append(Y)
    for k in range(1, d):
        D = np.zeros((d, d), complex)
        D[np.arange(k), np.arange(k)] = 1
        D[k, k] = -k
        B.append(D / np.sqrt(k * (k + 1)))
    return B


def hessian_matrix(F, sigma, basis, h=1e-4):
    n = len(basis)
    H = np.zeros((n, n))
    for i in range(n):
        for j in range(i, n):
            Ei, Ej = basis[i], basis[j]
            H[i, j] = H[j, i] = (F(sigma + h * Ei + h * Ej) - F(sigma + h * Ei - h * Ej)
                                 - F(sigma - h * Ei + h * Ej) + F(sigma - h * Ei - h * Ej)) / (4 * h * h)
    return H


def random_state(d, rank=None):
    rank = d if rank is None else rank
    G = rng.normal(size=(d, rank)) + 1j * rng.normal(size=(d, rank))
    S = G @ G.conj().T
    return S / np.trace(S).real


def random_ray(d):
    z = rng.normal(size=d) + 1j * rng.normal(size=d)
    z /= np.linalg.norm(z)
    return np.outer(z, z.conj())


# ---------------------------------------------------------------- sharpness of r-1
d = 3
offd = lambda S: float(np.sum(np.abs(S - np.diag(np.diag(S))) ** 2))
sig = np.diag([0.5, 0.3, 0.2]).astype(complex)
ev = np.linalg.eigvalsh(hessian_matrix(offd, sig, herm_basis(3)))
nz = int(np.sum(np.abs(ev) < 1e-6))
say(f"Sharpness (qutrit, f = ||offdiag P||^2, sigma = diag(0.5,0.3,0.2)): Hessian of the lower "
    f"test has {nz} zero and {int(np.sum(ev > 1e-6))} positive eigenvalues "
    f"(least positive {ev[ev > 1e-6].min():.4f}).")
assert nz == 2 and np.sum(ev > 1e-6) == 6
lr = []
for dd, rr in [(3, 2), (4, 2), (4, 3), (4, 4)]:
    w = np.arange(rr, 0, -1, dtype=float)
    sig = np.zeros((dd, dd), complex)
    sig[np.arange(rr), np.arange(rr)] = w / w.sum()
    basisU = [np.pad(B, ((0, dd - rr), (0, dd - rr))) for B in herm_basis(rr)]
    ev = np.linalg.eigvalsh(hessian_matrix(offd, sig, basisU))
    nz_ = int(np.sum(np.abs(ev) < 1e-6)); npos = int(np.sum(ev > 1e-6))
    assert nz_ == rr - 1 and npos == rr * rr - rr and np.allclose(ev[ev > 1e-6], 2, atol=1e-6)
    lr.append(f"(d,r)=({dd},{rr}): {nz_} zero, {npos} positive")
say("Sharpness at lower ranks (diagonal states, Hessian on the face of sigma): " + "; ".join(lr)
    + "; all positive eigenvalues equal 2 to 1e-6.")

# ---------------------------------------------------------------- the qutrit second solution
def u_block(S):
    """-lambda_low of the 2x2 block of S on span{e1,e2}."""
    return -np.linalg.eigvalsh(S[:2, :2])[0]


def psd_min(S):
    return np.linalg.eigvalsh(S)[0]


for d in (3, 4):
    pure = max(abs(u_block(random_ray(d))) for _ in range(2000))
    c = u_block(np.eye(d) / d)
    slack = []
    for _ in range(2000):
        S1, S2 = random_state(d, rng.integers(1, d + 1)), random_state(d, rng.integers(1, d + 1))
        slack.append((u_block(S1) + u_block(S2)) / 2 - u_block((S1 + S2) / 2))
    const = 0.0
    n_ok = 0
    for _ in range(300):
        S = random_state(d)
        X = np.zeros((d, d), complex)
        X[:2, 2:] = rng.normal(size=(2, d - 2)) + 1j * rng.normal(size=(2, d - 2))
        X = X + X.conj().T
        t = 0.5 * psd_min(S) / np.abs(np.linalg.eigvalsh(X)).max()
        assert psd_min(S + t * X) > 0
        const = max(const, abs(u_block(S + t * X) - u_block(S)))
        n_ok += 1
    say(f"Second solution, d = {d}: max |u| on 2000 random pure states {pure:.1e}; "
        f"u(I/{d}) = {c:.6f} (roof 0); least midpoint-convexity slack over 2000 random pairs "
        f"{min(slack):.1e}; max change along coupling directions at {n_ok} full-rank states {const:.1e}.")
    assert pure < 1e-12 and min(slack) > -1e-12 and const < 1e-12

# Hessian count at a full-rank qutrit state where u is smooth
S = random_state(3)
ev = np.linalg.eigvalsh(hessian_matrix(u_block, S, herm_basis(3)))
say(f"Second solution, d = 3, random full-rank state: Hessian eigenvalues "
    f"{np.array2string(ev, precision=4, suppress_small=True)} "
    f"({int(np.sum(np.abs(ev) < 1e-5))} zero, least {ev[0]:.1e}).")
assert np.sum(np.abs(ev) < 1e-5) >= 4 and ev[0] > -1e-5

# face E = span{e1,e2}: the centre is a cone point; quadratic lower test with Hessian 2*eps
cE = np.diag([0.5, 0.5, 0]).astype(complex)
basisE = [np.pad(B, ((0, 1), (0, 1))) for B in herm_basis(2)]
eps = 1.0
worst = np.inf
for _ in range(5000):
    coeff = rng.normal(size=3)
    coeff *= 0.3 * rng.random() / np.linalg.norm(coeff)
    X = sum(cf * B for cf, B in zip(coeff, basisE))
    phi = u_block(cE) + eps * np.sum(coeff ** 2)  # affine part of u vanishes on this face
    worst = min(worst, u_block(cE + X) - phi)
say(f"Face span{{e1,e2}}: u(centre) = {u_block(cE):.6f}, roof 0; lower test "
    f"phi = u(centre) + ||X||_2^2 (Hessian 2 I > 0): min of u - phi over 5000 random face "
    f"moves of size <= 0.3: {worst:.2e} (>= 0 means phi touches from below).")
assert worst > -1e-12

# a random face U not containing e3: predicted cone point (A^dag A)^{-1}, normalised
Q, _ = np.linalg.qr(rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2)))  # columns: basis of U
Amap = Q[:2, :]  # the block map restricted to U, in the basis Q
apex_U = np.linalg.inv(Amap.conj().T @ Amap)
apex_U /= np.trace(apex_U).real
apex = Q @ apex_U @ Q.conj().T
blk = apex[:2, :2]
iso = np.linalg.norm(blk - np.trace(blk) / 2 * np.eye(2))
ratios = []
for _ in range(2000):
    Y = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
    Y = Y + Y.conj().T
    Y -= np.trace(Y) / 2 * np.eye(2)
    Y /= np.linalg.norm(Y)
    X = Q @ Y @ Q.conj().T
    t = 1e-3
    ratios.append((u_block(apex + t * X) + u_block(apex - t * X) - 2 * u_block(apex)) / t)
say(f"Random face U (e3 not in U): block of the predicted point is a multiple of I up to "
    f"{iso:.1e}; min over 2000 unit face directions of the second difference divided by the "
    f"step (a cone has this > 0): {min(ratios):.4f}.")
assert iso < 1e-12 and min(ratios) > 1e-3

# a face containing e3: u vanishes there
v = np.array([1, 1j, 0]) / np.sqrt(2)
Qc = np.stack([v, np.array([0, 0, 1])], axis=1)
mx = max(abs(u_block(Qc @ random_state(2) @ Qc.conj().T)) for _ in range(500))
say(f"Face spanned by (e1+i e2)/sqrt2 and e3: max |u| over 500 random states {mx:.1e}.")
assert mx < 1e-12

# sharp counts at full rank: generic d^2-3 zero / 2 positive (u itself is a lower test);
# vertex states (block a multiple of I): lower test phi = u(s) - tr(X_E)/2 + ||(X_E)_0||^2,
# with exactly 3 positive eigenvalues
def traceless_block(X):
    B = X[:2, :2]
    return B - np.trace(B) / 2 * np.eye(2)


for d in (3, 4):
    S = random_state(d)
    ev = np.linalg.eigvalsh(hessian_matrix(u_block, S, herm_basis(d)))
    nzg = int(np.sum(np.abs(ev) < 1e-5)); npg = int(np.sum(ev > 1e-5))
    assert nzg == d * d - 3 and npg == 2
    diagv = np.array([0.3, 0.3, 0.4]) if d == 3 else np.array([0.2, 0.2, 0.35, 0.25])
    Sv = np.diag(diagv).astype(complex)
    phi = lambda T, Sv=Sv: (u_block(Sv) - np.trace((T - Sv)[:2, :2]).real / 2
                            + float(np.sum(np.abs(traceless_block(T - Sv)) ** 2)))
    evv = np.linalg.eigvalsh(hessian_matrix(phi, Sv, herm_basis(d)))
    nzv = int(np.sum(np.abs(evv) < 1e-5)); npv = int(np.sum(evv > 1e-5))
    assert nzv == d * d - 4 and npv == 3
    worst_v = np.inf
    for _ in range(3000):
        X = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
        X = X + X.conj().T
        X -= np.trace(X) / d * np.eye(d)
        X *= 0.15 * rng.random() / np.linalg.norm(X)
        if psd_min(Sv + X) <= 0:
            continue
        worst_v = min(worst_v, u_block(Sv + X) - phi(Sv + X))
    assert worst_v > -1e-12
    say(f"Sharp counts, d = {d}: at a random full-rank state the Hessian of u has {nzg} zero and "
        f"{npg} positive eigenvalues (d^2-3 = {d*d-3}); at the vertex state diag({", ".join(f"{x:g}" for x in diagv)}) the "
        f"lower test phi has {nzv} zero and {npv} positive (d^2-4 = {d*d-4}); min of u - phi over "
        f"3000 random moves of size <= 0.15: {worst_v:.2e}.")

# ---------------------------------------------------------------- write
try:
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                            cwd=os.path.dirname(__file__)).stdout.strip()
except Exception:
    commit = "unknown"
header = [
    "# question: the roof equation face by face: qubit closed forms vs LP and the Hessian test; "
    "sharpness of r-1; the qutrit second solution",
    "# command (from the repository root): bin/light -- .venv/bin/python test/an-equation/check_an-equation.py",
    f"# parameters: seed {SEED}; qubit grid {N_GRID} Fibonacci rays, {N_POINTS} interior points per "
    "cost, LP by scipy HiGHS (mean residual < 1e-9); finite-difference steps 1e-3 (qubit), 1e-4 "
    "(matrices); slab a = 1/2 along a random axis m; polynomial cost on the axis s = -0.8..0.8 step 0.2; zero tolerances 1e-6 (Hessian counts), "
    "1e-12 (exact identities)",
    f"# commit: {commit} (this script is not yet committed)",
    f"# written: {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')}, "
    f"python {sys.version.split()[0]}, numpy {np.__version__}, scipy {scipy.__version__}",
    "# the script ran to completion (every assertion in it passed); its output follows",
]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as fh:
    fh.write("\n".join(header + lines) + "\n")
print(f"wrote {os.path.normpath(OUT)}")
