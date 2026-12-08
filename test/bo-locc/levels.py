"""Shared helpers for test/bo-locc: two-qubit formation (Wootters closed form, node rf-flat,
Statement 2) and the Schur level minimum L_N^S (dictionary, Section "Entanglement") for two qubits,
as a semidefinite programme solved with cvxpy/Clarabel (numerical, not certified).

Conventions: V = A (x) B = C^2 (x) C^2, basis index 2a+b; N particles in particle-major order.
"""
from itertools import permutations
from math import comb, log2

import numpy as np

X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
I2 = np.eye(2, dtype=complex)


def h2(t):
    t = min(max(t, 0.0), 1.0)
    if t <= 0.0 or t >= 1.0:
        return 0.0
    return -t * log2(t) - (1 - t) * log2(1 - t)


def entropy_bits(sigma):
    ev = np.linalg.eigvalsh((sigma + sigma.conj().T) / 2)
    ev = ev[ev > 1e-15]
    return float(-(ev * np.log2(ev)).sum())


def reduced_A(z):
    """Alice's reduced state of a unit (or unnormalised) vector z of C^2 (x) C^2."""
    Zm = z.reshape(2, 2)
    s = Zm @ Zm.conj().T
    return s / np.trace(s).real


def reduced_B(z):
    Zm = z.reshape(2, 2)
    s = (Zm.T @ Zm.conj())
    return s / np.trace(s).real


def ent_entropy(z):
    return entropy_bits(reduced_A(z))


def sqrtm_psd(m):
    w, U = np.linalg.eigh((m + m.conj().T) / 2)
    w = np.clip(w, 0, None)
    return (U * np.sqrt(w)) @ U.conj().T


def concurrence(rho):
    """kappa = max(0, d1-d2-d3-d4), d_j the eigenvalues of R=(sqrt(rho) rho~ sqrt(rho))^(1/2)
    (node rf-flat, Statement 2)."""
    J = np.kron(Y, Y)
    rt = J @ rho.conj() @ J
    s = sqrtm_psd(rho)
    R = sqrtm_psd(s @ rt @ s)
    d = np.sort(np.linalg.eigvalsh(R))[::-1]
    return max(0.0, d[0] - d[1] - d[2] - d[3])


def formation(rho):
    """E_F(rho) = h2((1 - sqrt(1-kappa^2))/2) (node rf-flat, Statement 2)."""
    k = min(concurrence(rho), 1.0)
    return h2((1 - np.sqrt(max(0.0, 1 - k * k))) / 2)


def random_state(rng, rank=4):
    G = rng.normal(size=(4, rank)) + 1j * rng.normal(size=(4, rank))
    r = G @ G.conj().T
    return r / np.trace(r).real


def random_instrument(rng, m, d_in=2, d_out=2):
    """m Kraus matrices K_x : C^d_in -> C^d_out with sum K_x^dag K_x = I (blocks of a random
    isometry C^d_in -> C^(m d_out))."""
    G = rng.normal(size=(m * d_out, d_in)) + 1j * rng.normal(size=(m * d_out, d_in))
    Q, _ = np.linalg.qr(G)
    return [Q[x * d_out:(x + 1) * d_out, :] for x in range(m)]


def apply_alice(K, rho):
    Kh = np.kron(K, I2)
    out = Kh @ rho @ Kh.conj().T
    return out


def apply_bob(K, rho):
    Kh = np.kron(I2, K)
    return Kh @ rho @ Kh.conj().T


# ---------------- Schur level minimum for two qubits ----------------

def perm_operator(perm, d, N):
    """Operator on (C^d)^{(x)N} sending e_{i_1..i_N} to e_{i_{perm^{-1}(1)}...}."""
    D = d ** N
    P = np.zeros((D, D))
    for idx in range(D):
        digits = np.unravel_index(idx, (d,) * N)
        new = tuple(digits[perm[k]] for k in range(N))
        P[np.ravel_multi_index(new, (d,) * N), idx] = 1.0
    return P


def sym_isometry(d, N):
    D = d ** N
    Pi = np.zeros((D, D))
    perms = list(permutations(range(N)))
    for p in perms:
        Pi += perm_operator(p, d, N)
    Pi /= len(perms)
    w, U = np.linalg.eigh(Pi)
    S = U[:, w > 0.5]
    assert S.shape[1] == comb(N + d - 1, d - 1)
    return S


def embed_one(op, k, d, N):
    mats = [np.eye(d, dtype=complex)] * N
    mats = list(mats)
    mats[k] = op
    out = mats[0]
    for m in mats[1:]:
        out = np.kron(out, m)
    return out


def schur_yield_operator(N):
    """C_N/N on (C^4)^{(x)N} for a qubit Alice: sum over lambda=(N-m,m) of log2 f^lambda times the
    projector on Alice's total spin j=N/2-m, tensored with identity on Bob's halves."""
    Jsq = np.zeros((4 ** N, 4 ** N), dtype=complex)
    for P in (X, Y, Z):
        Jk = sum(embed_one(np.kron(P / 2, I2), k, 4, N) for k in range(N))
        Jsq += Jk @ Jk
    w, U = np.linalg.eigh(Jsq)
    M = np.zeros_like(Jsq)
    for m in range(N // 2 + 1):
        j = N / 2 - m
        f = comb(N, m) - (comb(N, m - 1) if m >= 1 else 0)
        sel = np.abs(w - j * (j + 1)) < 1e-6
        Pj = U[:, sel] @ U[:, sel].conj().T
        M += log2(f) * Pj
    return M / N


class SchurLevel:
    """L_N^S(rho) for two qubits as an SDP over states on Sym^N(C^4)."""

    def __init__(self, N):
        import cvxpy as cp  # noqa: F401
        self.N = N
        S = sym_isometry(4, N)
        self.S = S
        self.M = S.conj().T @ schur_yield_operator(N) @ S
        self.M = (self.M + self.M.conj().T) / 2
        # O_ab with Tr(Gamma O_ab) = (Gamma^(1))_{ab}
        self.O = {}
        for a in range(4):
            for b in range(4):
                E = np.zeros((4, 4), dtype=complex)
                E[b, a] = 1.0
                self.O[(a, b)] = S.conj().T @ embed_one(E, 0, 4, N) @ S

    def value(self, rho, solver="CLARABEL"):
        import cvxpy as cp
        D = self.S.shape[1]
        G = cp.Variable((D, D), hermitian=True)
        cons = [G >> 0]
        for (a, b), O in self.O.items():
            if a <= b:
                cons.append(cp.trace(G @ O) == rho[a, b])
        obj = cp.Minimize(cp.real(cp.trace(G @ self.M)))
        prob = cp.Problem(obj, cons)
        if solver == "SCS":
            prob.solve(solver="SCS", eps=1e-9, max_iters=200000)
        else:
            prob.solve(solver=solver)
        return float(prob.value), prob.status


def _lam_low(Hm):
    return float(np.linalg.eigvalsh((Hm + Hm.conj().T) / 2)[0])


def level_lower_bound(L, rho):
    """Dual of L_N^S: max tr(W rho) s.t. M - Lambda*(W) >= 0, with Lambda*(W) = sum_ab W_ab O_ba.
    Returns (bound, W): bound = tr(W rho) + lambda_low(M - Lambda*(W)) is a valid lower bound for
    any Hermitian W (weak duality after shifting W by a multiple of I, since Lambda*(I) = I);
    its only error is floating-point eigenvalue and trace error."""
    import cvxpy as cp
    W = cp.Variable((4, 4), hermitian=True)
    Lam = sum(W[a, b] * L.O[(b, a)] for a in range(4) for b in range(4))
    prob = cp.Problem(cp.Maximize(cp.real(cp.trace(W @ rho))), [L.M - Lam >> 0])
    prob.solve(solver="SCS", eps=1e-10, max_iters=400000)
    Wv = W.value
    Wv = (Wv + Wv.conj().T) / 2
    Lv = sum(Wv[a, b] * L.O[(b, a)] for a in range(4) for b in range(4))
    return float(np.trace(Wv @ rho).real) + _lam_low(L.M - Lv), Wv


def level_upper_bound(L, rho):
    """Primal of L_N^S: returns (bound, t) where bound >= the yield of an explicit state with
    one-particle marginal exactly rho: the solver's state, made positive, mixed with weight t with
    a mixture of condensates of a state sigma so that the marginal becomes rho; the yield of the
    added part is at most max eigenvalue of M."""
    import cvxpy as cp
    D = L.S.shape[1]
    G = cp.Variable((D, D), hermitian=True)
    cons = [G >> 0] + [cp.trace(G @ O) == rho[a, b] for (a, b), O in L.O.items() if a <= b]
    cp.Problem(cp.Minimize(cp.real(cp.trace(G @ L.M))), cons).solve(solver="SCS", eps=1e-10,
                                                                     max_iters=400000)
    Gv = (G.value + G.value.conj().T) / 2
    w, U = np.linalg.eigh(Gv)
    Gv = (U * np.clip(w, 0, None)) @ U.conj().T
    Gv /= np.trace(Gv).real
    rho_p = np.array([[np.trace(Gv @ L.O[(a, b)]) for b in range(4)] for a in range(4)])
    lam = _lam_low(rho_p)
    gap = np.linalg.norm(rho - rho_p, 2)
    t = min(1.0, 2 * gap / lam) if lam > 0 else 1.0
    sigma = rho_p + (rho - rho_p) / t
    assert _lam_low(sigma) >= 0 or t == 1.0
    Mmax = float(np.linalg.eigvalsh(L.M)[-1])
    return (1 - t) * float(np.trace(L.M @ Gv).real) + t * Mmax, t
