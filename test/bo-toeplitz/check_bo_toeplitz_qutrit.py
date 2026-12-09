"""General qutrit test of the sandwich of bo-toeplitz, Statement 1 (no symmetry assumed).

Question: for one qutrit (V = C^3, r = 3), a random degree-2 cost f = s_2(K) and random
non-diagonal full-rank states sigma, does the Toeplitz level l_N(sigma) = min Tr(T_N(f) Gamma)
over bosonic states with one-body density sigma satisfy
    R_f(sigma~_N) <= l_N(sigma) <= R_{B_N f}(sigma),   sigma~_N = (N sigma + I)/(N + 3)?
The roofs are not known in closed form.  The left side is proved by two identities, both tested
exactly here: T_N(f) is the condensate integral (constructions (A) and (B) below agree), and the
Husimi law of the optimal Gamma has mean sigma~_N; its law is then an ensemble of sigma~_N of cost
l_N.  In addition each side is tested against a computable bound on the correct side of the roof
(the left one is weak at these small N: the printed gap is of order one):
  left:  L^pol_M(f; sigma~_N) <= R_f(sigma~_N)  (bo-lift, Statement 1), so the test is
         L^pol_M(f; sigma~_N) <= l_N(sigma);   U_grid(f; sigma~_N) >= R_f(sigma~_N) is printed to show
         how close the bracket is;
  right: R_{B_N f}(sigma) <= U_grid(B_N f; sigma) (a grid ensemble of sigma), so the test is
         l_N(sigma) <= U_grid(B_N f; sigma).
Also checked: the Husimi law of the optimal Gamma has mean sigma~_N (Statement 1, step <1>2), via
Tr(T_N(y_W) Gamma) for the nine matrix units W, and Statement 4(i) for a random linear cost.
T_N(f) is built in two independent ways that must agree: (A) the anti-normally ordered product
(N+r)^{-1}(N+r+1)^{-1} sum K_{ij,kl} a_k a_l a_j^+ a_i^+ ; (B) the defining integral, entry by entry,
from the moments of the uniform law nu on rays, int z^mu conj(z)^mu' dnu = delta_{mu,mu'} mu! (r-1)!/(|mu|+r-1)!
(bo-lastparticle, step <1>1 of the first proof). (A) is used in the programmes.

Command (from the repository root):
    bin/light -- .venv/bin/python test/bo-toeplitz/check_bo_toeplitz_qutrit.py [--write-runs]
Output: scratch/bo-toeplitz/check-qutrit.txt; with --write-runs, runs/bo-toeplitz/check-qutrit.txt.
Numerical: SDPs by cvxpy + Clarabel (tolerance 1e-9), grid LPs by HiGHS on the chart grid of
al-grid, Statement 4 (delta = 1/3).  Seed 20261209.  Comparisons with slack 1e-6.
"""
import itertools
import os
import subprocess
import sys
import warnings
from math import factorial

import cvxpy as cp
import numpy as np
from scipy.optimize import linprog

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTDIR = os.path.join(ROOT, "runs" if "--write-runs" in sys.argv[1:] else "scratch", "bo-toeplitz")
R3 = 3
SLACK = 1e-6
lines = []


def out(s=""):
    lines.append(s)
    print(s)


def occ(n, r=R3):
    return [a for a in itertools.product(range(n + 1), repeat=r) if sum(a) == n]


def ladder(n, r=R3):
    """a_i : Sym^n -> Sym^{n-1} as matrices, i = 0..r-1."""
    src, dst = occ(n), occ(n - 1)
    idx = {a: k for k, a in enumerate(dst)}
    A = []
    for i in range(r):
        M = np.zeros((len(dst), len(src)))
        for c, a in enumerate(src):
            if a[i] > 0:
                b = list(a)
                b[i] -= 1
                M[idx[tuple(b)], c] = np.sqrt(a[i])
        A.append(M)
    return A


def toeplitz_A(K, N):
    """(A): anti-normal order, K on V(x)V with K[(i,j),(k,l)], s_2(K)(z) = sum conj(z_i z_j) K z_k z_l."""
    up = [ladder(n) for n in range(1, N + 3)]  # up[n-1][i] = a_i on Sym^n
    a_N1, a_N2 = up[N], up[N + 1]              # a_i on Sym^{N+1}, Sym^{N+2}
    D = len(occ(N))
    T = np.zeros((D, D), complex)
    for i, j, k, l in itertools.product(range(R3), repeat=4):
        c = K[i * R3 + j, k * R3 + l]
        if c == 0:
            continue
        # a_k a_l a_j^+ a_i^+ on Sym^N: a_i^+ : N -> N+1 is a_N1[i].T
        T += c * (a_N1[k] @ a_N2[l] @ a_N2[j].T @ a_N1[i].T)
    return T / ((N + R3) * (N + R3 + 1))


def toeplitz_B(K, N):
    """(B): T_N(f)_{ab} = D_N sqrt(N!/a!) sqrt(N!/b!) int f z^a conj(z)^b dnu, f = sum K conj(z^I) z^J."""
    basis = occ(N)
    DN = len(basis)
    T = np.zeros((DN, DN), complex)
    fa = lambda a: np.prod([factorial(x) for x in a])
    for p, a in enumerate(basis):
        for q, b in enumerate(basis):
            s = 0
            for i, j, k, l in itertools.product(range(R3), repeat=4):
                c = K[i * R3 + j, k * R3 + l]
                if c == 0:
                    continue
                mu = list(a)
                mu[k] += 1
                mu[l] += 1
                mup = list(b)
                mup[i] += 1
                mup[j] += 1
                if mu != mup:
                    continue
                s += c * fa(mu) * factorial(R3 - 1) / factorial(N + 2 + R3 - 1)
            T[p, q] = DN * np.sqrt(factorial(N) / fa(a)) * np.sqrt(factorial(N) / fa(b)) * s
    return T


def toeplitz_lin(W, N):
    a = ladder(N + 1)
    D = len(occ(N))
    T = np.zeros((D, D), complex)
    for i, j in itertools.product(range(R3), repeat=2):
        T += W[i, j] * (a[j] @ a[i].T)
    return T / (N + R3)


def hamiltonian(K, M):
    """H_M = (M(M-1))^{-1} sum K_{ij,kl} a_i^+ a_j^+ a_l a_k on Sym^M (normal order); symbol s_2(K)."""
    aM, aM1 = ladder(M), ladder(M - 1)
    D = len(occ(M))
    H = np.zeros((D, D), complex)
    for i, j, k, l in itertools.product(range(R3), repeat=4):
        c = K[i * R3 + j, k * R3 + l]
        if c != 0:
            H += c * (aM[i].T @ aM1[j].T @ aM1[l] @ aM[k])
    return H / (M * (M - 1))


def one_body_ops(N):
    a = ladder(N)
    return [[(a[i].T @ a[j]) / N for j in range(R3)] for i in range(R3)]  # E[i][j] -> Gamma1_{ji}


def level(T, N, sigma):
    D = T.shape[0]
    G = cp.Variable((D, D), hermitian=True)
    E = one_body_ops(N)
    cons = [G >> 0, cp.real(cp.trace(G)) == 1]
    for i in range(R3):
        for j in range(R3):
            cons.append(cp.trace(G @ E[i][j]) == sigma[j, i])
    prob = cp.Problem(cp.Minimize(cp.real(cp.trace(T @ G))), cons)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        prob.solve(solver=cp.CLARABEL, tol_gap_abs=1e-9, tol_gap_rel=1e-9, tol_feas=1e-9)
    Gv = G.value
    G1 = np.array([[np.trace(Gv @ E[i][j]) for i in range(R3)] for j in range(R3)])
    return prob.value, Gv, np.abs(G1 - sigma).max(), np.linalg.eigvalsh(Gv)[0], prob.status


def chart_grid(delta):
    A = int(np.ceil(1 / delta - 1e-12))
    vals = delta * np.arange(-A, A + 1)
    cplx = (vals[:, None] + 1j * vals[None, :]).ravel()
    vecs = []
    for k in range(R3):
        others = np.array(np.meshgrid(*([cplx] * (R3 - 1)), indexing="ij")).reshape(R3 - 1, -1).T
        u = np.ones((others.shape[0], R3), complex)
        u[:, [j for j in range(R3) if j != k]] = others
        vecs.append(u)
    v = np.concatenate(vecs)
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def grid_value(fv, Z, sigma):
    P = np.einsum("ni,nj->nij", Z, Z.conj())
    rows, rhs = [], []
    for i in range(R3):
        for j in range(i, R3):
            rows.append(P[:, i, j].real)
            rhs.append(sigma[i, j].real)
            if i != j:
                rows.append(P[:, i, j].imag)
                rhs.append(sigma[i, j].imag)
    res = linprog(fv, A_eq=np.array(rows), b_eq=np.array(rhs), bounds=(0, None), method="highs")
    return res.fun if res.status == 0 else np.nan


def condensate_vectors(Z, N):
    basis = occ(N)
    coef = np.array([np.sqrt(factorial(N) / np.prod([factorial(x) for x in a])) for a in basis])
    return coef[None, :] * np.prod(Z[:, None, :] ** np.array(basis)[None, :, :], axis=2)


def main():
    rng = np.random.default_rng(20261209)
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                         capture_output=True, text=True).stdout.strip()
    out("# bo-toeplitz, general qutrit test of the sandwich (Statement 1)")
    out(f"# command: bin/light -- .venv/bin/python test/bo-toeplitz/check_bo_toeplitz_qutrit.py "
        f"{' '.join(sys.argv[1:])}  (git {rev}); seed 20261209; slack {SLACK:g}")
    ok = True
    # symmetric projector on V(x)V
    S = np.zeros((9, 9))
    for i, j in itertools.product(range(3), repeat=2):
        S[i * 3 + j, i * 3 + j] += 0.5
        S[i * 3 + j, j * 3 + i] += 0.5
    Z = chart_grid(1 / 3)
    out(f"# chart grid delta = 1/3: {len(Z)} rays")
    for trial in range(3):
        G0 = rng.normal(size=(9, 9)) + 1j * rng.normal(size=(9, 9))
        K = S @ ((G0 + G0.conj().T) / 2) @ S
        Q, _ = np.linalg.qr(rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)))
        lam = 0.1 + 0.7 * rng.dirichlet(np.ones(3))
        sigma = Q @ np.diag(lam) @ Q.conj().T
        Wl = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
        Wl = (Wl + Wl.conj().T) / 2
        out(f"\ntrial {trial}: eigenvalues of sigma {np.round(lam, 4).tolist()}")
        zz = np.einsum("ni,nj->nij", Z, Z).reshape(len(Z), 9)
        fgrid = np.real(np.einsum("na,ab,nb->n", zz.conj(), K, zz))
        for N in (2, 3, 4):
            TA, TB = toeplitz_A(K, N), toeplitz_B(K, N)
            agree = np.abs(TA - TB).max()
            ok &= agree < 1e-10
            L, Gv, res, mineig, st = level(TA, N, sigma)
            st_t = (N * sigma + np.eye(3)) / (N + R3)
            # Husimi mean of the optimal Gamma
            mean = np.zeros((3, 3), complex)
            for i, j in itertools.product(range(3), repeat=2):
                Eij = np.zeros((3, 3))
                Eij[i, j] = 1
                mean[j, i] = np.trace(toeplitz_lin(Eij, N) @ Gv)
            mean_err = np.abs(mean - st_t).max()
            # left: L^pol_M(f; sigma~) <= l_N(sigma)
            Lpol = {M: level(hamiltonian(K, M), M, st_t)[0] for M in (4, 6)}
            Ugrid_left = grid_value(fgrid, Z, st_t)
            # right: l_N(sigma) <= U_grid(B_N f; sigma)
            Cv = condensate_vectors(Z, N)
            BN = np.real(np.einsum("na,ab,nb->n", Cv.conj(), TA, Cv))
            Ugrid_right = grid_value(BN, Z, sigma)
            # Statement 4(i), linear cost
            Llin = level(toeplitz_lin(Wl, N), N, sigma)[0]
            lin_pred = np.real(np.trace(Wl @ sigma) + np.trace(Wl @ (np.eye(3) - 3 * sigma)) / (N + R3))
            good = (max(Lpol.values()) <= L + SLACK and L <= Ugrid_right + SLACK and mean_err < 1e-6
                    and res < 1e-7 and mineig > -1e-7 and abs(Llin - lin_pred) < 1e-6)
            ok &= good
            out(f"  N={N}: T_N two ways agree to {agree:.1e}; level l_N = {L:+.6f} ({st}, marginal residual "
                f"{res:.1e}, least eigenvalue {mineig:+.1e}); Husimi mean - sigma~ = {mean_err:.1e}")
            out(f"        left side:  L^pol_4(sigma~) = {Lpol[4]:+.6f}, L^pol_6(sigma~) = {Lpol[6]:+.6f} <= R_f(sigma~) "
                f"<= U_grid(sigma~) = {Ugrid_left:+.6f};  l_N - L^pol_6 = {L - Lpol[6]:+.2e}")
            out(f"        right side: U_grid(B_N f; sigma) = {Ugrid_right:+.6f};  U_grid - l_N = {Ugrid_right - L:+.2e}")
            out(f"        Statement 4(i): level of a linear cost {Llin:+.8f}, formula {lin_pred:+.8f};  ok={good}")
    out("")
    out(f"ALL CHECKS PASSED: {bool(ok)}")
    os.makedirs(OUTDIR, exist_ok=True)
    with open(os.path.join(OUTDIR, "check-qutrit.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
