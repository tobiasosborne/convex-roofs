"""Check of node an-curvature.

Question: on random ensembles of ranks 2, 3, 4 (several spectra), do the splitting of the variance,
the trace 1 - Tr rho^2, the test-form identity Tr(Y_D C_mu) = kappa_D(rho)/(r+1) with
kappa_D >= lambda_min, and the eigenvalue bounds of Statement 1 (iii)-(v) hold; do the five-ray
qubit ensembles and an exact qutrit 2-design attain the stated values; does a semidefinite
programme at I/3 return the predicted least largest variance 1/12 off a direction X_1; and does a
qutrit Gibbs reweighting with exact mean satisfy D^2 R = tau C^{-1} and the curvature bounds?

Command (from the repository root):
    bin/light -- .venv/bin/python test/an-curvature/check_an-curvature.py
Output: runs/an-curvature/check.txt (also printed). Numerical, double precision; seed 7.
Ensembles: rows of J rho^{1/2} for a Haar-random m x r isometry J (fd-ensembles, unitary freedom).
"""
import subprocess
import numpy as np

rng = np.random.default_rng(7)
OUT = "runs/an-curvature/check.txt"
lines = []


def say(s=""):
    print(s, flush=True)
    lines.append(s)


def herm_basis(r):
    B = []
    for a in range(r):
        for b in range(a + 1, r):
            M = np.zeros((r, r), complex); M[a, b] = M[b, a] = 1 / np.sqrt(2); B.append(M)
            M = np.zeros((r, r), complex); M[a, b] = -1j / np.sqrt(2); M[b, a] = 1j / np.sqrt(2); B.append(M)
    for k in range(1, r):
        d = np.zeros(r); d[:k] = 1; d[k] = -k; d /= np.linalg.norm(d); B.append(np.diag(d).astype(complex))
    return np.array(B)


def haar_iso(m, r):
    G = rng.normal(size=(m, r)) + 1j * rng.normal(size=(m, r))
    Q, R = np.linalg.qr(G)
    return Q * (np.diag(R) / abs(np.diag(R)))


def ensemble(rho, m):
    w, U = np.linalg.eigh(rho)
    sq = U @ np.diag(np.sqrt(w)) @ U.conj().T
    X = (haar_iso(m, rho.shape[0]) @ sq).conj()   # rows x_i, sum x_i x_i^dag = rho
    p = np.sum(abs(X) ** 2, 1)
    Z = X / np.sqrt(p)[:, None]
    return p, Z


def cov(p, Z, B):
    y = np.einsum('kab,ia,ib->ik', B, Z.conj(), Z).real
    m = p @ y
    return (y * p[:, None]).T @ y - np.outer(m, m), y


def YD(D, B):
    r = D.shape[0]
    comm = [D @ X - X @ D for X in B]
    t = np.array([np.trace(D @ X).real for X in B])
    G = np.array([[0.5 * np.trace(c1.conj().T @ c2).real for c2 in comm] for c1 in comm])
    return (G + np.outer(t, t)) / (r + 1)


def kappa(D, rho):
    c = D @ rho - rho @ D
    return (np.trace(D @ D @ rho) - np.trace(D @ rho) ** 2).real - 0.5 * np.linalg.norm(c) ** 2


def rand_traceless(r):
    A = rng.normal(size=(r, r)) + 1j * rng.normal(size=(r, r))
    A = A + A.conj().T
    A -= np.trace(A) / r * np.eye(r)
    return A / np.linalg.norm(A)


def rand_state(spec):
    G = rng.normal(size=(len(spec), len(spec))) + 1j * rng.normal(size=(len(spec), len(spec)))
    U, _ = np.linalg.qr(G)
    return U @ np.diag(spec) @ U.conj().T


say("an-curvature check. Random ensembles: m rays from Haar isometries, seed 7.")
spectra = {2: [[0.5, 0.5], [0.7, 0.3], [0.95, 0.05], [0.999, 0.001]],
           3: [[1 / 3] * 3, [0.5, 0.3, 0.2], [0.8, 0.1, 0.1], [0.98, 0.01, 0.01], [0.45, 0.45, 0.1]],
           4: [[0.25] * 4, [0.4, 0.3, 0.2, 0.1], [0.7, 0.1, 0.1, 0.1], [0.97, 0.01, 0.01, 0.01]]}
for r in [2, 3, 4]:
    B = herm_basis(r)
    worst = dict(split=0.0, trace=0.0, ident=0.0)
    mins = dict(kap=np.inf, l1=np.inf, l2=np.inf, lr1=np.inf, lr1b=np.inf, q=np.inf)
    count = 0
    for spec in spectra[r]:
        lam = min(spec)
        for m in [r, r + 1, r * r, 2 * r * r, 40]:
            for _ in range(60):
                rho = rand_state(spec)
                p, Z = ensemble(rho, m)
                C, y = cov(p, Z, B)
                mean = np.einsum('i,iab->ab', p, np.einsum('ia,ib->iab', Z, Z.conj()))
                assert np.max(abs(mean - rho)) < 1e-12
                Vr = np.array([[(np.trace(rho @ (X1 @ X2 + X2 @ X1) / 2) - np.trace(rho @ X1) * np.trace(rho @ X2)).real
                                for X2 in B] for X1 in B])
                worst['split'] = max(worst['split'], -np.linalg.eigvalsh(Vr - C).min())
                worst['trace'] = max(worst['trace'], abs(np.trace(C) - (1 - np.trace(rho @ rho).real)))
                for _ in range(2):
                    D = rand_traceless(r)
                    Y = YD(D, B)
                    k = kappa(D, rho)
                    worst['ident'] = max(worst['ident'], abs(np.sum(Y * C) - k / (r + 1)) + abs(np.trace(Y) - 1))
                    mins['kap'] = min(mins['kap'], k / lam)
                ev = np.sort(np.linalg.eigvalsh(C))[::-1]
                mins['l1'] = min(mins['l1'], ev[0] / (lam / (r + 1)))
                if r >= 3:
                    mins['l2'] = min(mins['l2'], ev[1] / (lam / (r + 1)))
                mins['lr1'] = min(mins['lr1'], ev[r - 2] / (lam / (r * r - r + 1)))
                mins['lr1b'] = min(mins['lr1b'], ev[r - 2] / (lam / (r + 1)))
                if r == 2:
                    mins['q'] = min(mins['q'], ev[0] / ((1 - np.trace(rho @ rho).real) / 3))
                count += 1
    say()
    say(f"r = {r}: {count} ensembles (spectra {spectra[r]}, m in r, r+1, r^2, 2r^2, 40)")
    say(f"  max violation of C <= V_rho: {worst['split']:.1e}; max |trace C - (1 - Tr rho^2)|: {worst['trace']:.1e}")
    say(f"  max |Tr(Y_D C) - kappa_D/(r+1)| + |Tr Y_D - 1| over random unit D: {worst['ident']:.1e};"
        f" min kappa_D/lambda_min = {mins['kap']:.4f} (>= 1)")
    say(f"  min lambda_1/(lambda_min/(r+1)) = {mins['l1']:.4f} (>= 1)")
    if r >= 3:
        say(f"  min lambda_2/(lambda_min/(r+1)) = {mins['l2']:.4f} (>= 1)")
    say(f"  min lambda_(r-1)/(lambda_min/(r^2-r+1)) = {mins['lr1']:.4f} (>= 1);"
        f" min lambda_(r-1)/(lambda_min/(r+1)) = {mins['lr1b']:.4f} (conjecture: >= 1)")
    if r == 2:
        say(f"  min lambda_1/((1 - Tr rho^2)/3) = {mins['q']:.4f} (>= 1)")

# ---- equality cases ----------------------------------------------------------------------
say()
say("Equality cases.")
B2 = herm_basis(2)
for s in [0.0, 0.3, 0.8]:
    n = [np.array([0, 0, 1.0]), np.array([0, 0, -1.0])] + \
        [np.array([np.sqrt(1 - s * s) * np.cos(2 * np.pi * j / 3), np.sqrt(1 - s * s) * np.sin(2 * np.pi * j / 3), s]) for j in range(3)]
    p = np.array([(1 + s) / 6, (1 - s) / 6, 2 / 9, 2 / 9, 2 / 9])
    sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
    P = [(np.eye(2) + sum(v[k] * sig[k] for k in range(3))) / 2 for v in n]
    Z = np.array([np.linalg.eigh(Pi)[1][:, 1] for Pi in P])
    C, _ = cov(p, Z, B2)
    rho = np.einsum('i,iab->ab', p, np.array(P))
    target = (1 - np.trace(rho @ rho).real) / 3
    say(f"qubit, five rays, s = {s}: mean error {np.max(abs(rho - (np.eye(2) + s * sig[2]) / 2)):.1e};"
        f" eigenvalues of C = {np.round(np.linalg.eigvalsh(C), 12).tolist()}, (1 - Tr rho^2)/3 = {target:.12f}")
w3 = np.exp(2j * np.pi / 3)
vecs = [np.eye(3)[k].astype(complex) for k in range(3)]
for a in range(3):
    for j in range(3):
        vecs.append(np.array([1, w3 ** (a + j), w3 ** (4 * a + 2 * j)]) / np.sqrt(3))   # sum_k w^(a k^2 + j k) e_k
Z = np.array(vecs)
p = np.full(len(Z), 1 / len(Z))
B3 = herm_basis(3)
C, _ = cov(p, Z, B3)
rho = np.einsum('i,ia,ib->ab', p, Z, Z.conj())
say(f"qutrit, 12 rays of four mutually unbiased bases: mean error {np.max(abs(rho - np.eye(3) / 3)):.1e};"
    f" eigenvalues of C in [{np.linalg.eigvalsh(C).min():.12f}, {np.linalg.eigvalsh(C).max():.12f}], 1/12 = {1 / 12:.12f}")

# ---- semidefinite programme at I/3 ----------------------------------------------------------
say()
try:
    import cvxpy as cp
    N = 700
    g = rng.normal(size=(N, 3)) + 1j * rng.normal(size=(N, 3))
    Zg = np.vstack([g / np.linalg.norm(g, axis=1)[:, None], Z])
    Y = np.einsum('kab,ia,ib->ik', B3, Zg.conj(), Zg).real
    Pre = np.einsum('ia,ib->iab', Zg, Zg.conj())
    say(f"SDP at I/3 over ensembles on {len(Zg)} rays (700 uniform + the 12 above), solver Clarabel:")
    for t in [0.0, 0.3, np.pi / 6]:
        x1 = np.sqrt(2 / 3) * np.array([np.cos(t), np.cos(t - 2 * np.pi / 3), np.cos(t + 2 * np.pi / 3)])
        c1 = np.array([np.trace(Bk @ np.diag(x1)).real for Bk in B3]); c1 /= np.linalg.norm(c1)
        Q = np.linalg.svd(np.eye(8) - np.outer(c1, c1))[0][:, :7]
        w = cp.Variable(len(Zg), nonneg=True); tt = cp.Variable()
        cons = []
        for a in range(3):
            for b in range(a, 3):
                cons.append(cp.sum(cp.multiply(w, Pre[:, a, b].real)) == (1 / 3 if a == b else 0))
                if b > a:
                    cons.append(cp.sum(cp.multiply(w, Pre[:, a, b].imag)) == 0)
        cons.append((Y @ Q).T @ cp.diag(w) @ (Y @ Q) << tt * np.eye(7))
        val = cp.Problem(cp.Minimize(tt), cons).solve(solver='CLARABEL')
        say(f"  X_1 = diag{np.round(x1, 4).tolist()}: least largest variance on X_1-perp = {val:.8f} (prediction 1/12 = {1 / 12:.8f})")
except ImportError:
    say("cvxpy not available: SDP skipped")

# ---- Statement 2 on a qutrit Gibbs reweighting with exact mean --------------------------------
say()
r = 3
M = 3000
g = rng.normal(size=(M, r)) + 1j * rng.normal(size=(M, r))
Zs = g / np.linalg.norm(g, axis=1)[:, None]
ys = np.einsum('kab,ia,ib->ik', B3, Zs.conj(), Zs).real       # coordinates of P - I/3
K = rand_traceless(3)
f = np.einsum('ia,ab,ib->i', Zs.conj(), K, Zs).real ** 2 + 0.5 * abs(Zs[:, 0]) ** 2 * abs(Zs[:, 1]) ** 2
nu = np.full(M, 1 / M)
tau = 0.05


def fit(mvec, w0):
    w = w0.copy()
    for _ in range(100):
        a = (ys @ w - f) / tau
        e = np.exp(a - a.max()) * nu
        q = e / e.sum()
        mm = q @ ys
        Cq = (ys * q[:, None]).T @ ys - np.outer(mm, mm)
        gr = mvec - mm
        if np.max(abs(gr)) < 1e-13:
            break
        w = w + np.linalg.solve(Cq / tau, gr)
    Lam = tau * (np.log(e.sum()) + a.max())
    return w, q, w @ mvec - Lam, Cq


rho = rand_state([0.6, 0.3, 0.1])
lam = 0.1
mvec = np.array([np.trace(Bk @ rho).real for Bk in B3])
w, q, R, C = fit(mvec, np.zeros(8))
h = 5e-4
H = np.zeros((8, 8))
E = np.eye(8)
for k in range(8):
    for l in range(k, 8):
        vals = [fit(mvec + h * (sk * E[k] + sl * E[l]), w)[2] for sk, sl in [(1, 1), (1, -1), (-1, 1), (-1, -1)]]
        H[k, l] = H[l, k] = (vals[0] - vals[1] - vals[2] + vals[3]) / (4 * h * h)
Hp = tau * np.linalg.inv(C)
ev = np.sort(np.linalg.eigvalsh(Hp))
say(f"qutrit Gibbs reweighting of {M} uniform rays (seed 7), tau = {tau}, spectrum (0.6, 0.3, 0.1):")
say(f"  mean error {np.max(abs(q @ ys - mvec)):.1e}; max |finite-difference Hessian - tau C^-1| / max |tau C^-1| ="
    f" {np.max(abs(H - Hp)) / np.max(abs(Hp)):.1e}")
say(f"  curvatures (eigenvalues of tau C^-1) = {np.round(ev, 5).tolist()}")
say(f"  two smallest <= 4 tau/lambda_min = {4 * tau / lam:.4f}: {bool(ev[1] <= 4 * tau / lam)};"
    f" all >= 2 tau = {2 * tau}: {bool(ev[0] >= 2 * tau)}")

try:
    head = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
except Exception:
    head = "unknown"
say()
say(f"command: bin/light -- .venv/bin/python test/an-curvature/check_an-curvature.py; commit {head}")
with open(OUT, "w") as fh:
    fh.write("\n".join(lines) + "\n")
