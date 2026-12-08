"""Independent implementation of the level minima for tiny N (node co-level), sharing no code with
src/co-level/.

Question.  Compute L_N^pol(f; rho) and L_N^S(rho) for small N directly from their definitions in
dictionary.tex, as a minimum over all states Gamma on Sym^N V (primal semidefinite programme in
cvxpy/Clarabel), in the labelled tensor-product space V^{(x)N}:
  * Sym^N V is the +1 eigenspace of the average of the N! slot permutations (built as Kronecker
    permutation matrices), with an orthonormal basis U from a numerical eigendecomposition;
  * Gamma = U X U^dagger, X >= 0, Tr X = 1, and the one-particle marginal is the partial trace over
    slots 2..N;
  * H_N = K on slots 1..k (on symmetric states every k-subset gives the same expectation);
  * M_N = (1/N) sum_J log2 f_J P_J for a qubit Alice: P_J the projector on total spin J of Alice's
    N halves (from the spin operators S^2), f_J = C(N, j) - C(N, j-1), j = N/2 - J.
Command: imported by test/co-level/test_independent.py.  All numbers are numerical (solver
tolerance about 1e-8).
"""
from math import comb, log2
from itertools import permutations

import numpy as np
import cvxpy as cp


def _perm_matrix(d, N, perm):
    dim = d ** N
    P = np.zeros((dim, dim))
    for idx in range(dim):
        digits = np.unravel_index(idx, (d,) * N)
        new = [0] * N
        for s in range(N):
            new[perm[s]] = digits[s]
        P[np.ravel_multi_index(new, (d,) * N), idx] = 1
    return P


def sym_isometry(d, N):
    perms = list(permutations(range(N)))
    Pi = sum(_perm_matrix(d, N, p) for p in perms) / len(perms)
    w, v = np.linalg.eigh((Pi + Pi.T) / 2)
    return v[:, w > 0.5]


def first_marginal(G, d, N):
    T = G.reshape(d, d ** (N - 1), d, d ** (N - 1))
    return np.einsum("ajbj->ab", T)


def _solve(Op, U, rho, d, N):
    D = U.shape[1]
    real = np.allclose(np.imag(rho), 0) and np.allclose(np.imag(Op), 0)
    Opc = U.conj().T @ Op @ U
    X = cp.Variable((D, D), symmetric=True) if real else cp.Variable((D, D), hermitian=True)
    if real:
        Opc, Uu, rr = Opc.real, U.real, rho.real
    else:
        Uu, rr = U, rho
    G = Uu @ X @ Uu.conj().T
    # partial trace over slots 2..N via selection matrices
    m = d ** (N - 1)
    cons = [X >> 0, cp.trace(X) == 1]
    for a in range(d):
        for b in range(d):
            ia = [a * m + j for j in range(m)]
            ib = [b * m + j for j in range(m)]
            Sa = np.zeros((m, d * m))
            Sb = np.zeros((m, d * m))
            Sa[np.arange(m), ia] = 1
            Sb[np.arange(m), ib] = 1
            cons.append(cp.trace(Sa @ G @ Sb.T) == rr[a, b])
    obj = cp.trace(Opc @ X) if real else cp.real(cp.trace(Opc @ X))
    prob = cp.Problem(cp.Minimize(obj), cons)
    prob.solve(solver=cp.CLARABEL)
    return float(prob.value)


def level_pol(k, K, rho, N):
    d = rho.shape[0]
    U = sym_isometry(d, N)
    Op = np.kron(K, np.eye(d ** (N - k)))
    return _solve(Op, U, rho, d, N)


def schur_yield_qubit_alice(dB, N):
    """M_N on (C^2 (x) C^dB)^{(x)N}, slots ordered (a1 b1)(a2 b2)..."""
    sx = np.array([[0, 1], [1, 0]]) / 2
    sy = np.array([[0, -1j], [1j, 0]]) / 2
    sz = np.array([[1, 0], [0, -1]]) / 2
    d = 2 * dB
    dim = d ** N
    S2 = np.zeros((dim, dim), complex)
    for s_op in (sx, sy, sz):
        tot = np.zeros((dim, dim), complex)
        for s in range(N):
            mats = [np.eye(d)] * N
            mats[s] = np.kron(s_op, np.eye(dB))
            m = mats[0]
            for x in mats[1:]:
                m = np.kron(m, x)
            tot += m
        S2 += tot @ tot
    w, v = np.linalg.eigh((S2 + S2.conj().T) / 2)
    M = np.zeros((dim, dim), complex)
    for j in range(N // 2 + 1):
        J = N / 2 - j
        f = comb(N, j) - (comb(N, j - 1) if j else 0)
        sel = np.abs(w - J * (J + 1)) < 1e-6
        P = v[:, sel] @ v[:, sel].conj().T
        M += log2(f) / N * P
    return M.real if np.allclose(M.imag, 0) else M


def level_formation_qubit_alice(rho, dB, N):
    d = 2 * dB
    U = sym_isometry(d, N)
    return _solve(schur_yield_qubit_alice(dB, N), U, rho, d, N)


def wootters_EF(rho):
    """Wootters' formation for two qubits (rf-flat, Statement 2): F(kappa)."""
    Y = np.array([[0, -1j], [1j, 0]])
    J = np.kron(Y, Y)
    rt = J @ rho.conj() @ J
    ev = np.sqrt(np.clip(np.sort(np.linalg.eigvals(rho @ rt).real)[::-1], 0, None))
    kap = max(0.0, ev[0] - ev[1] - ev[2] - ev[3])
    t = (1 - np.sqrt(1 - kap ** 2)) / 2
    if t <= 0:
        return 0.0
    return float(-t * np.log2(t) - (1 - t) * np.log2(1 - t))
