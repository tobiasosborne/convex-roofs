"""Search (numerical, no certificate) for ensembles of rank 4 with a small third covariance eigenvalue.

Question: is lambda_{r-1}(C_mu) >= lambda_min/(r+1) (the conjecture of node an-curvature) violated
for r = 4, i.e. is lambda_3(C_mu) < lambda_min/5 for some ensemble mu of rho?
Method: ensembles of m rays from m x r isometries J (x_i = row i of J rho^{1/2}, the dictionary's
unitary freedom), local minimisation of lambda_3(C_mu)/lambda_min by BFGS with numerical
gradients from random starts. A local search can miss a violation; it proves nothing.
Command (from the repository root):
    bin/light -- .venv/bin/python test/an-curvature/search_r4.py
Output: runs/an-curvature/search_r4.txt. Seed 2026.
"""
import time
import numpy as np
import scipy.optimize as so

rng = np.random.default_rng(2026)


def herm_basis(r):
    B = []
    for a in range(r):
        for b in range(a + 1, r):
            M = np.zeros((r, r), complex); M[a, b] = M[b, a] = 1 / np.sqrt(2); B.append(M)
            M = np.zeros((r, r), complex); M[a, b] = -1j / np.sqrt(2); M[b, a] = 1j / np.sqrt(2); B.append(M)
    for k in range(1, r):
        d = np.zeros(r); d[:k] = 1; d[k] = -k; d /= np.linalg.norm(d); B.append(np.diag(d).astype(complex))
    return np.array(B)


def cov(J, sq, B):
    A = J @ sq
    X = A.conj()                      # rows: x_i with sum_i x_i x_i^dag = rho
    nrm = np.sum(abs(X) ** 2, 1)
    u = np.einsum('kab,ia,ib->ik', B, X.conj(), X).real   # x^dag B x
    m = u.sum(0)
    return (u / nrm[:, None]).T @ u - np.outer(m, m)


def run(r, spec, m, restarts, k):
    B = herm_basis(r)
    s = np.array(spec)
    sq = np.diag(np.sqrt(s))
    lam = s.min()

    def obj(x):
        G = (x[:m * r] + 1j * x[m * r:]).reshape(m, r)
        J, _ = np.linalg.qr(G)
        ev = np.sort(np.linalg.eigvalsh(cov(J, sq, B)))[::-1]
        return ev[k - 1] / lam

    best = np.inf
    for _ in range(restarts):
        res = so.minimize(obj, rng.normal(size=2 * m * r), method='BFGS', options={'maxiter': 150})
        best = min(best, res.fun)
    return best


lines = []
t0 = time.time()
r = 4
lines.append(f"r = {r}: minimum found of lambda_3(C_mu)/lambda_min; conjectured bound 1/(r+1) = {1 / (r + 1):.6f},"
             f" proved bound 1/(r^2-r+1) = {1 / (r * r - r + 1):.6f}")
for spec in [[0.25] * 4, [0.4, 0.3, 0.2, 0.1], [0.7, 0.1, 0.1, 0.1], [0.55, 0.15, 0.15, 0.15]]:
    b = run(r, spec, m=16, restarts=4, k=r - 1)
    lines.append(f"spectrum {spec}: min ratio found {b:.6f}")
    print(lines[-1], flush=True)
lines.append(f"seconds: {time.time() - t0:.0f}; command: bin/light -- .venv/bin/python test/an-curvature/search_r4.py")
open("runs/an-curvature/search_r4.txt", "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
