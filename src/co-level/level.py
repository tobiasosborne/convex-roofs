"""The levels L_N^pol(f; rho) and L_N^S(rho) with certified dual matrices (node co-level).

Question.  Compute, for a polynomial cost f(P) = Tr(K P^{(x)k}) (node bo-lift) and for the Schur
yield M_N (nodes bo-formation, bo-schur), the level minima of dictionary.tex,
    L_N^pol(f; rho) = min { Tr(H_N Gamma) : Gamma state on Sym^N V, Gamma^(1) = rho },
    L_N^S(rho)      = min { Tr(M_N Gamma) : same constraint },
through the dual formula of bo-lift (eq. bo-lift-field),
    L_N = max_W { Tr(W rho) + lambda_low(H_N - dGamma(W)/N) },
and return a lower bound together with the dual matrix H_N - dGamma(W)/N - e I that certifies it.

Pipeline.  (1) float operators in the normalised occupation basis of Sym^N V, built by second
quantisation (annihilators a_p); M_N by numerical diagonalisation of Alice's sum of transpositions
and sum of 3-cycles in each weight block.  (2) a witness W: either the semidefinite programme
    max t + Tr(W rho)  s.t.  H_N - dGamma(W)/N - t I >= 0      (method "sdp", cvxpy + Clarabel)
or direct maximisation of a smoothed version of the concave function W -> Tr(W rho) +
lambda_low(...) by L-BFGS with decreasing temperature (method "eig").  (3) W is rounded to dyadic
rationals, lambda_low is recomputed, e is set below it by a margin, and the exact checker
certify.py (which shares no code with this file) proves positivity and returns e_cert <= e.
The certified bound is Tr(W rho) + e_cert, computed exactly and rounded down to a float.

Domain of validity (refused otherwise, with ValueError/TypeError):
  * rho: square, finite, Hermitian to 1e-12, trace one to 1e-12, eigenvalues >= -1e-12, and of
    full rank (least eigenvalue >= 1e-9) on the span of the basis vectors it touches (rows that
    are exactly zero are dropped; this is how a state such as the two-qubit family rho_s, supported
    on span{|00>,|11>}, is handled).
  * polynomial cost: a pair (k, K), integer k >= 1, K of shape (d^k, d^k) with d = dim of rho,
    Hermitian to 1e-12 (relative); N integer with k <= N.  Callable costs are refused.
  * formation: integers dA, dB >= 1, rho of shape (dA dB)^2, N >= 1, min(dA, dB) <= 3.
  * size: D_N = dim Sym^N V <= D_MAX (= 1500).
The certificate is a statement about the exact rational matrix (rho + rho^dagger)/2 normalised to
trace one (equal to the input when it is exactly Hermitian with trace one) and the exact
Hermitian part of K; every float is a dyadic rational, so no rounding enters the statement.

Commands.
    bin/light -- .venv/bin/pytest test/co-level                     (suite)
    bin/light -- .venv/bin/python src/co-level/runs.py <name>      (runs, output in runs/co-level/)
Checks: test/co-level/ (exact values of bo-gap, affine costs, bo-formation's N = 3 closed form,
Wootters' E_F from rf-flat, an independent tensor-product implementation sharing no code).
"""
from __future__ import annotations

import math
import os
import sys
import time
from fractions import Fraction
from itertools import product

import numpy as np
import scipy.sparse as sp
from scipy.linalg import eigh
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import certify  # noqa: E402  (exact checker; imports nothing from this file)

D_MAX = 1500          # largest dim Sym^N V accepted (validated range)
DENSE_MAX = 10 ** 9   # dense eigensolver throughout (D <= D_MAX)
HESS_STATES = 40      # Gibbs states used in the Newton Hessian
SDP_MAX = 0           # default method: "sdp" up to this dimension, "eig" above (eig is faster)
TOL_STATE = 1e-12
RANK_TOL = 1e-9
WITNESS_BITS = 40     # W is rounded to multiples of 2^-40 (relative to its scale)


# ============================================================================ input checks

def _check_rho(rho):
    rho = np.asarray(rho)
    if rho.ndim != 2 or rho.shape[0] != rho.shape[1] or rho.shape[0] < 1:
        raise ValueError(f"rho must be a square matrix, got shape {rho.shape}")
    if not np.all(np.isfinite(rho)):
        raise ValueError("rho has non-finite entries")
    if np.max(np.abs(rho - rho.conj().T)) > TOL_STATE:
        raise ValueError("rho is not Hermitian")
    if abs(np.trace(rho).real - 1) > TOL_STATE:
        raise ValueError("rho does not have trace one")
    h = (rho + rho.conj().T) / 2
    if np.linalg.eigvalsh(h)[0] < -TOL_STATE:
        raise ValueError("rho is not positive semidefinite")
    modes = [i for i in range(rho.shape[0]) if np.any(rho[i] != 0)]
    sub = h[np.ix_(modes, modes)]
    if np.linalg.eigvalsh(sub)[0] < RANK_TOL:
        raise ValueError("rho is rank deficient on the span of the basis vectors it touches; "
                         "pass it in a basis whose coordinate subspace is its support")
    return rho, modes


def _int_param(x, name, lo):
    if isinstance(x, bool) or not isinstance(x, (int, np.integer)):
        raise TypeError(f"{name} must be an integer")
    if x < lo:
        raise ValueError(f"{name} must be >= {lo}")
    return int(x)


def _dim_sym(r, N):
    return math.comb(N + r - 1, r - 1)


# ============================================================================ second quantisation

def _occupations(r, n):
    if r == 1:
        return [(n,)]
    return [(a,) + rest for a in range(n, -1, -1) for rest in _occupations(r - 1, n - a)]


class Fock:
    """Normalised occupation basis of Sym^n C^r for n = N, N-1, ..., N-kmax and annihilators."""

    def __init__(self, r, N, kmax):
        self.r, self.N = r, N
        self.basis = {n: _occupations(r, n) for n in range(max(0, N - kmax), N + 1)}
        self.index = {n: {o: i for i, o in enumerate(b)} for n, b in self.basis.items()}
        self._a = {}

    def a(self, p, n):
        """a_p : Sym^n -> Sym^{n-1} as a sparse matrix (a_p|alpha> = sqrt(alpha_p)|alpha - e_p>)."""
        key = (p, n)
        if key not in self._a:
            rows, cols, vals = [], [], []
            tgt = self.index[n - 1]
            for j, o in enumerate(self.basis[n]):
                if o[p]:
                    oo = list(o)
                    oo[p] -= 1
                    rows.append(tgt[tuple(oo)])
                    cols.append(j)
                    vals.append(math.sqrt(o[p]))
            self._a[key] = sp.csr_matrix((vals, (rows, cols)),
                                         shape=(len(self.basis[n - 1]), len(self.basis[n])))
        return self._a[key]

    def kbody(self, K, k):
        """H_N = (1/(N)_k) sum_{p,q} K[p,q] a+_{p1}..a+_{pk} a_{qk}..a_{q1}  (sparse, D_N x D_N)."""
        N, r = self.N, self.r
        blocks = []
        for q in product(range(r), repeat=k):
            A = self.a(q[0], N)
            for j in range(1, k):
                A = self.a(q[j], N - j) @ A
            blocks.append(A)
        big = sp.vstack(blocks).tocsr()
        Kb = sp.kron(sp.csr_matrix(K), sp.identity(len(self.basis[N - k])), format="csr")
        H = (big.conj().T @ Kb @ big) / math.perm(N, k)
        return H.tocsr()

    def onebody_ops(self):
        """E[i][j] = a_i^+ a_j on Sym^N (so dGamma(W) = sum W_ij E[i][j])."""
        N = self.N
        return [[(self.a(i, N).T @ self.a(j, N)).tocsr() for j in range(self.r)]
                for i in range(self.r)]

    def marginal(self, V, p=None):
        """One-body density of the states V[:, l] with weights p: gamma_ji = <a_i^+ a_j>/N."""
        N = self.N
        if V.ndim == 1:
            V = V[:, None]
        if p is None:
            p = np.ones(V.shape[1]) / V.shape[1]
        AV = [self.a(i, N) @ V for i in range(self.r)]
        G = np.zeros((self.r, self.r), dtype=complex)
        for i in range(self.r):
            for j in range(self.r):
                G[i, j] = np.sum(p * np.sum(AV[i].conj() * AV[j], axis=0))
        return G.T / N


# ============================================================================ Schur yield (float)

def _partitions(n, maxrows, maxpart=None):
    maxpart = n if maxpart is None else maxpart
    if n == 0:
        return [()]
    if maxrows == 0:
        return []
    return [(f,) + rest for f in range(min(n, maxpart), 0, -1)
            for rest in _partitions(n - f, maxrows - 1, f)]


_FDIM = {(): 1}


def _fdim(lam):
    """f^lambda by the branching rule (remove a corner box)."""
    lam = tuple(x for x in lam if x)
    if lam in _FDIM:
        return _FDIM[lam]
    tot = 0
    for i in range(len(lam)):
        if i == len(lam) - 1 or lam[i] > lam[i + 1]:
            mu = list(lam)
            mu[i] -= 1
            tot += _fdim(tuple(mu))
    _FDIM[lam] = tot
    return tot


def schur_yield_matrix(dA, dB, N, modes):
    """Float matrix of M_N compressed to Sym^N(span modes), normalised occupation basis.

    Built per (Alice weight, Bob weight) block of the full Sym^N(A (x) B): the sum of Alice's
    transpositions T and of her 3-cycles C3 (second-quantised 2- and 3-body operators) are
    diagonalised; type lambda is the joint eigenvalue (sum of contents, sum of squared contents
    - N(N-1)/2)."""
    d = dA * dB
    full = Fock(d, N, 3)
    D = len(full.basis[N])
    T = sp.csr_matrix((D, D))
    C3 = sp.csr_matrix((D, D))

    def perm_op(perm):
        k = len(perm)
        P = np.zeros((d ** k, d ** k))
        for v in product(range(d), repeat=k):
            al = [x // dB for x in v]
            bo = [x % dB for x in v]
            newal = [0] * k
            for j in range(k):
                newal[perm[j]] = al[j]
            u = [newal[j] * dB + bo[j] for j in range(k)]
            iu = sum(u[j] * d ** (k - 1 - j) for j in range(k))
            iv = sum(v[j] * d ** (k - 1 - j) for j in range(k))
            P[iu, iv] = 1
        return P

    if N >= 2:  # sum over unordered pairs = (N)_2 / 2 * H_N[swap]
        T = full.kbody(perm_op((1, 0)), 2) * (math.perm(N, 2) / 2)
    if N >= 3:  # each 3-cycle appears 3 times among ordered triples
        C3 = full.kbody(perm_op((1, 2, 0)), 3) * (math.perm(N, 3) / 3)
    cands = _partitions(N, min(dA, dB))
    cont = {lam: [j - i for i, row in enumerate(lam) for j in range(row)] for lam in cands}
    kap = 1.0 / (4 * N ** 3 + 4) * math.sqrt(2)
    zval = {lam: sum(cont[lam]) + kap * (sum(c * c for c in cont[lam]) - N * (N - 1) / 2)
            for lam in cands}
    zs = np.array([zval[l] for l in cands])
    if len(cands) > 1 and np.min(np.diff(np.sort(zs))) < 1e-3 * kap:
        raise ValueError("content invariants do not separate the permutation types here")

    def weights(o):
        return (tuple(sum(o[i * dB + a] for a in range(dB)) for i in range(dA)),
                tuple(sum(o[i * dB + a] for i in range(dA)) for a in range(dB)))

    sub = Fock(len(modes), N, 0)
    sbasis = sub.basis[N]
    Ds = len(sbasis)
    M = np.zeros((Ds, Ds))
    emb = []
    for o in sbasis:
        f = [0] * d
        for x, p in zip(o, modes):
            f[p] = x
        emb.append(tuple(f))
    blocks = {}
    for j, o in enumerate(emb):
        blocks.setdefault(weights(o), []).append(j)
    allw = {}
    for i, o in enumerate(full.basis[N]):
        w = weights(o)
        if w in blocks:
            allw.setdefault(w, []).append(i)
    Z = (T + kap * C3).tocsr()
    for w, sj in blocks.items():
        fi = allw[w]
        Zb = Z[fi][:, fi].toarray()
        if np.max(np.abs(Zb - Zb.T)) > 1e-9:
            raise AssertionError("block of Z not symmetric")
        vals, vecs = eigh((Zb + Zb.T) / 2)
        logs = np.empty(len(vals))
        for t, z in enumerate(vals):
            jj = int(np.argmin(np.abs(zs - z)))
            if abs(zs[jj] - z) > 1e-6 * (1 + abs(z)):
                raise AssertionError("eigenvalue of the type operator not matched to a diagram")
            logs[t] = math.log2(_fdim(cands[jj])) / N
        pos = {fi_k: t for t, fi_k in enumerate(fi)}
        rows = [pos[full.index[N][emb[j]]] for j in sj]
        Vs = vecs[rows]
        M[np.ix_(sj, sj)] = (Vs * logs) @ Vs.T
    return M


# ============================================================================ the dual problem

class _Dual:
    """phi(W) = Tr(W rho) + lambda_low(A0 - dGamma(W)/N) on Sym^N V, W = sum_a x_a B_a."""

    def __init__(self, A0, fock, rho_sub, real):
        self.A0 = sp.csr_matrix(A0)
        self.fock = fock
        self.rho = rho_sub
        self.r = r = rho_sub.shape[0]
        self.N = fock.N
        self.D = A0.shape[0]
        self.real = real
        self.E = fock.onebody_ops()
        basis = []  # orthonormal (Hilbert-Schmidt) Hermitian basis for W
        for i in range(r):
            B = np.zeros((r, r), complex)
            B[i, i] = 1
            basis.append(B)
        for i in range(r):
            for j in range(i + 1, r):
                B = np.zeros((r, r), complex)
                B[i, j] = B[j, i] = 1 / math.sqrt(2)
                basis.append(B)
                if not real:
                    B = np.zeros((r, r), complex)
                    B[i, j] = -1j / math.sqrt(2)
                    B[j, i] = 1j / math.sqrt(2)
                    basis.append(B)
        self.basis = basis
        self.trBrho = np.array([np.real(np.trace(B @ rho_sub)) for B in basis])
        # F_a = dGamma(B_a)/N in coordinate form
        R, C, V, I = [], [], [], []
        for a, B in enumerate(basis):
            F = sp.csr_matrix((self.D, self.D), dtype=complex)
            for i in range(r):
                for j in range(r):
                    if B[i, j] != 0:
                        F = F + B[i, j] * self.E[i][j]
            F = (F / self.N).tocoo()
            R.append(F.row)
            C.append(F.col)
            V.append(F.data)
            I.append(np.full(F.nnz, a))
        self.Fr = np.concatenate(R)
        self.Fc = np.concatenate(C)
        self.Fv = np.concatenate(V)
        self.Fa = np.concatenate(I)
        self.flat = self.Fr * self.D + self.Fc
        self.Fmats = []
        for a in range(len(basis)):
            sel = self.Fa == a
            Fa = sp.csr_matrix((self.Fv[sel], (self.Fr[sel], self.Fc[sel])), shape=(self.D, self.D))
            self.Fmats.append(Fa.real.tocsr() if real else Fa)
        self.dense = self.D <= DENSE_MAX
        if self.dense:
            self.A0d = self.A0.toarray()
            if real:
                self.A0d = self.A0d.real.copy()
        self.v0 = None

    def W_of(self, x):
        return sum(c * B for c, B in zip(x, self.basis))

    def x_of(self, W):
        return np.array([np.real(np.trace(B.conj().T @ W)) for B in self.basis])

    def _A_of_x(self, x):
        w = self.Fv * x[self.Fa]
        if self.dense:
            A = self.A0d.copy()
            n = self.D * self.D
            A -= np.bincount(self.flat, weights=w.real, minlength=n).reshape(self.D, self.D)
            if not self.real:
                A = A - 1j * np.bincount(self.flat, weights=w.imag,
                                         minlength=n).reshape(self.D, self.D)
            return A
        F = sp.csr_matrix((w.real if self.real else w, (self.Fr, self.Fc)),
                          shape=(self.D, self.D))
        A = self.A0 - F
        return (A.real if self.real else A).tocsr()

    def A(self, W):
        A = self._A_of_x(self.x_of(W))
        return sp.csr_matrix(A)

    def _spectrum(self, A, k, all_vals=False):
        if self.dense:
            if all_vals:
                return eigh(A, eigvals_only=True), None
            vals, vecs = eigh(A)
            return vals, vecs
        k = min(k, self.D - 2)
        vals, vecs = eigsh(A, k=k, which="SA", tol=1e-12, v0=self.v0)
        o = np.argsort(vals)
        vals, vecs = vals[o], vecs[:, o]
        self.v0 = vecs[:, 0]
        return vals, vecs

    def lam_low(self, W):
        A = self._A_of_x(self.x_of(W))
        if self.dense:
            return float(eigh(A, eigvals_only=True, subset_by_index=[0, 0])[0])
        return float(eigsh(A, k=1, which="SA", tol=1e-14)[0][0])

    def smooth(self, x, tau, keig):
        vals, vecs = self._spectrum(self._A_of_x(x), keig)
        l0 = vals[0]
        w = np.exp(-(vals - l0) / tau)
        Zs = w.sum()
        p = w / Zs
        keep = p > 1e-17
        vecs_k, p_k = vecs[:, keep], p[keep]
        val = float(self.trBrho @ x) + l0 - tau * math.log(Zs)
        # Tr(F_a Gamma) with Gamma = V diag(p) V^dagger, gathered on the nonzeros of F_a
        g = np.einsum("nl,nl->n", vecs_k[self.Fc] * p_k, vecs_k[self.Fr].conj())
        tf = np.bincount(self.Fa, weights=np.real(self.Fv * g), minlength=len(self.basis))
        grad = self.trBrho - tf
        return val, grad, (vals, vecs_k, p_k)


def _newton_stage(dual, x, tau, maxit=40, tol=1e-13):
    """Maximise phi_tau(x) = Tr(W rho) - tau log Tr exp(-A(W)/tau) by damped Newton steps.

    Hessian (Daleckii-Krein): with f^a = V^+ F_a V in the eigenbasis of A(W), p the Gibbs weights,
    K_lm = (p_l - p_m)/(lambda_l - lambda_m) (= -p_l/tau when equal), fbar_a = sum_l p_l f^a_ll,
        H_ab = sum_lm K_lm Re(f^a_lm conj(f^b_lm)) + fbar_a fbar_b / tau  (negative semidefinite).
    Only rows l with p_l > 1e-18 contribute (l or m active)."""
    nb = len(dual.basis)
    D = dual.D

    def evaluate(y, need_hess):
        A = dual._A_of_x(y)
        lam, V = np.linalg.eigh(A)
        w = np.exp(-(lam - lam[0]) / tau)
        Z = w.sum()
        p = w / Z
        val = float(dual.trBrho @ y) + lam[0] - tau * math.log(Z)
        S = np.nonzero(p > 1e-18)[0]
        VS = V[:, S]
        # diagonal elements f^a_ll for l in S
        g = np.einsum("nl,nl->n", VS[dual.Fc] * p[S], VS[dual.Fr].conj())
        fbar = np.bincount(dual.Fa, weights=np.real(dual.Fv * g), minlength=nb)
        grad = dual.trBrho - fbar
        if not need_hess:
            return val, grad, None, (lam, V, p)
        # Hessian from the most populated states only (it only steers the steps)
        S = S[:HESS_STATES]
        VS = V[:, S]
        # f^a_{S, all} = (F_a V_S)^+ V
        Y = np.empty((D, nb * len(S)), dtype=V.dtype)
        for a in range(nb):
            Y[:, a * len(S):(a + 1) * len(S)] = dual.Fmats[a] @ VS
        Fm = (Y.conj().T @ V).reshape(nb, len(S), D)   # Fm[a, l, m] = conj((F_a V_S)_{.,l}) . V_m
        lS = lam[S][:, None]
        dl = lS - lam[None, :]
        pS = p[S][:, None]
        with np.errstate(divide="ignore", invalid="ignore"):
            K = (pS - p[None, :]) / dl
        deg = np.abs(dl) < 1e-12 * max(1.0, abs(lam[0]))
        K = np.where(deg, -np.broadcast_to(pS, K.shape) / tau, K)
        wgt = np.full(K.shape, 2.0)
        wgt[:, S] = 1.0
        K = K * wgt
        Fflat = Fm.reshape(nb, -1)
        H = np.real((Fflat * K.reshape(-1)) @ Fflat.conj().T) + np.outer(fbar, fbar) / tau
        return val, grad, (H + H.T) / 2, (lam, V, p)

    val, grad, H, spec = evaluate(x, True)
    it = 0
    for it in range(1, maxit + 1):
        ev, U = np.linalg.eigh(-H)
        cut = 1e-12 * max(ev.max(), 1e-300)
        inv = np.where(ev > cut, 1 / np.where(ev > cut, ev, 1), 0.0)
        step = U @ (inv * (U.T @ grad))
        dec = float(grad @ step)
        if dec <= tol * max(1.0, abs(val)):
            break
        a = 1.0
        while a > 1e-10:
            v2, g2, _, _ = evaluate(x + a * step, False)
            if v2 >= val + 0.25 * a * dec:
                break
            a /= 2
        if a <= 1e-10:
            break
        x = x + a * step
        val, grad, H, spec = evaluate(x, True)
    return x, val, it, spec


def _solve_eig(dual, scale, taus=None):
    """Damped Newton on the soft minimum of the spectrum at decreasing temperatures."""
    taus = taus or [10.0 ** (-j) for j in range(2, 10)]
    x = np.zeros(len(dual.basis))
    its = []
    spec = None
    for tau in taus:
        x, val, it, spec = _newton_stage(dual, x, tau * scale)
        its.append(it)
    lam, V, p = spec
    keep = p > 1e-14
    return dual.W_of(x), (V[:, keep], p[keep]), {"newton_iterations": its}


def _solve_sdp(dual):
    import cvxpy as cp
    r, D, N = dual.r, dual.D, dual.N
    A0 = dual.A0.toarray()
    if dual.real:
        A0 = A0.real
        W = cp.Variable((r, r), symmetric=True)
    else:
        W = cp.Variable((r, r), hermitian=True)
    t = cp.Variable()
    expr = A0 - t * np.eye(D)
    for i in range(r):
        for j in range(r):
            Eij = dual.E[i][j].toarray()
            if dual.real:
                Eij = Eij.real
            expr = expr - W[i, j] * (Eij / N)
    expr = (expr + expr.H) / 2
    con = expr >> 0
    rho = dual.rho.real if dual.real else dual.rho
    obj = cp.trace(W @ rho) if dual.real else cp.real(cp.trace(W @ rho))
    trW = cp.trace(W) if dual.real else cp.real(cp.trace(W))
    prob = cp.Problem(cp.Maximize(t + obj), [con, trW == 0])
    prob.solve(solver=cp.CLARABEL)
    if W.value is None:
        raise RuntimeError(f"SDP solver failed: {prob.status}")
    Gam = con.dual_value
    return np.array(W.value, dtype=complex), Gam, prob.value


def _round_dyadic_hermitian(W, bits):
    scale = max(1.0, float(np.max(np.abs(W))))
    q = 2.0 ** (bits - math.ceil(math.log2(scale)))
    Wr = np.round(np.real(W) * q) / q
    Wi = np.round(np.imag(W) * q) / q
    Wr = np.triu(Wr) + np.triu(Wr, 1).T
    Wi = np.triu(Wi, 1) - np.triu(Wi, 1).T
    return Wr + 1j * Wi if np.any(Wi) else Wr.astype(float)


def _float_down(x: Fraction) -> float:
    f = float(x)
    if Fraction(f) > x:
        f = np.nextafter(f, -np.inf)
    return float(f)


def _solve_and_certify(A0, fock, rho, modes, checker, kind, N, method, extra_info):
    t0 = time.time()
    d = rho.shape[0]
    rho_sub = ((rho + rho.conj().T) / 2)[np.ix_(modes, modes)]
    A0 = sp.csr_matrix(A0)
    real = bool(np.all(np.imag(rho_sub) == 0)) and (
        not np.iscomplexobj(A0.data) or not np.any(np.imag(A0.data)))
    dual = _Dual(A0, fock, rho_sub if not real else rho_sub.real.astype(complex), real)
    D = dual.D
    if method is None:
        method = "sdp" if D <= SDP_MAX else "eig"
    scale = max(1.0, float(abs(dual.A0).sum(axis=1).max()))
    info = {"D": D, "method": method, "support_modes": modes, "real": bool(real)}
    primal = None
    if D == 1:
        W = np.zeros((len(modes), len(modes)))
    elif method == "sdp":
        W, Gam, val = _solve_sdp(dual)
        info["sdp_value"] = float(val)
        if Gam is not None:
            Gam = np.asarray(Gam)
            Gam = (Gam + Gam.conj().T) / 2
            ev, U = np.linalg.eigh(Gam)
            ev = np.clip(ev, 0, None)
            primal = (U, ev / ev.sum())
    elif method == "eig":
        W, primal, it_info = _solve_eig(dual, scale)
        info.update(it_info)
    else:
        raise ValueError(f"unknown method {method!r}")
    t_solve = time.time() - t0
    # primal estimate (numerical)
    if primal is not None:
        V, p = primal
        keep = p > 1e-14
        V, p = V[:, keep], p[keep]
        gam = fock.marginal(V, p)
        en = float(np.real(np.sum(p * np.sum(V.conj() * (dual.A0 @ V), axis=0))))
        info["primal_estimate"] = en
        info["primal_marginal_error"] = float(np.max(np.abs(gam - rho_sub)))
    # round, recompute lambda_low, certify
    W = W - np.trace(W) / W.shape[0] * np.eye(W.shape[0])
    Wd = _round_dyadic_hermitian(W, WITNESS_BITS)
    lam = dual.lam_low(Wd)
    info["lambda_low_float"] = lam
    info["float_value"] = float(np.real(np.trace(Wd @ rho_sub))) + lam
    margin = 1e-9 * scale + 1e-12
    res = None
    for attempt in range(1, 4):
        e = Fraction(math.floor((lam - margin) * 2 ** 50), 2 ** 50)
        res = checker(Wd, e)
        if res["ok"]:
            break
        margin *= 100
    info["checker_attempts"] = attempt
    t_total = time.time() - t0
    info.update({"margin": margin, "time_solve": t_solve, "time_total": t_total,
                 "checker": res["info"]})
    Wfull = np.zeros((d, d), dtype=Wd.dtype)
    Wfull[np.ix_(modes, modes)] = Wd
    if not res["ok"]:
        info["e_attempted"] = str(e)
        return {"lower": info["float_value"], "certified": False, "witness_W": Wfull,
                "dual_matrix": None, "N": N, "kind": kind, "info": info}
    e_cert = res["e_cert"]
    info["e_cert"] = str(e_cert)
    info["lower_exact"] = str(res["lower"])
    dual_matrix = (dual.A(Wd) - float(e_cert) * sp.identity(D)).toarray()
    return {"lower": _float_down(res["lower"]), "certified": True, "witness_W": Wfull,
            "dual_matrix": dual_matrix, "N": N, "kind": kind, "info": {**info, **extra_info}}


# ============================================================================ public interface

def level_bound(cost, rho, N, kind="pol", method=None):
    """Certified lower bound on L_N^pol(f; rho) (node bo-lift) for the polynomial cost
    f(P) = Tr(K P^{(x)k}), cost = (k, K).

    Returns dict(lower, certified, witness_W, dual_matrix, N, kind, info):
      lower       float; a certified lower bound on L_N^pol (hence on the roof) when certified;
      witness_W   the one-body field W (d x d; zero outside the support modes);
      dual_matrix H_N - dGamma(W)/N - e_cert I on Sym^N V (normalised occupation basis), proved
                  positive semidefinite in exact arithmetic by certify.py;
      info        D, method, timings, the exact e_cert and bound (as fractions), and a numerical
                  primal estimate (an approximately feasible Gamma: its energy and marginal error).
    """
    if kind != "pol":
        raise ValueError("level_bound computes kind='pol'; use formation_level for L_N^S")
    if callable(cost) or not isinstance(cost, tuple) or len(cost) != 2:
        raise TypeError("level_bound needs a polynomial cost (k, K); general callables have no "
                        "level L_N^pol")
    k, K = cost
    k = _int_param(k, "k", 1)
    N = _int_param(N, "N", 1)
    rho, modes = _check_rho(rho)
    d = rho.shape[0]
    K = np.asarray(K)
    if K.shape != (d ** k, d ** k):
        raise ValueError(f"K must have shape {(d ** k, d ** k)}, got {K.shape}")
    if not np.all(np.isfinite(K)):
        raise ValueError("K has non-finite entries")
    if np.max(np.abs(K - K.conj().T)) > 1e-12 * max(1.0, float(np.max(np.abs(K)))):
        raise ValueError("K is not Hermitian")
    if N < k:
        raise ValueError(f"need N >= k (N={N}, k={k})")
    r = len(modes)
    D = _dim_sym(r, N)
    if D > D_MAX:
        raise ValueError(f"dim Sym^N V = {D} exceeds the validated range D_MAX = {D_MAX}")
    words = list(product(modes, repeat=k))
    flat = [sum(w[j] * d ** (k - 1 - j) for j in range(k)) for w in words]
    Ks = (K + K.conj().T) / 2
    Ks = Ks[np.ix_(flat, flat)]
    fock = Fock(r, N, k)
    H = fock.kbody(Ks, k)
    if np.all(np.imag(Ks) == 0):
        H = H.real.tocsr()

    def checker(Wd, e):
        return certify.certify_pol(k, K, rho, Wd, e, N)

    return _solve_and_certify(H, fock, rho, modes, checker, "pol", N, method, {"k": k})


def formation_level(rho, dA, dB, N, method=None):
    """Certified lower bound on L_N^S(rho) (nodes bo-formation, bo-schur), hence on E_F(rho).

    rho is a state on A (x) B (product basis |i a>, index i*dB + a).  Same return dict as
    level_bound, with kind = "S" and dual_matrix = M_N - dGamma(W)/N - e_cert I."""
    dA = _int_param(dA, "dA", 1)
    dB = _int_param(dB, "dB", 1)
    N = _int_param(N, "N", 1)
    rho, modes = _check_rho(rho)
    if rho.shape[0] != dA * dB:
        raise ValueError(f"rho must have shape {(dA * dB, dA * dB)}, got {rho.shape}")
    if min(dA, dB) > 3:
        raise ValueError("min(dA, dB) > 3 is outside the validated range")
    r = len(modes)
    D = _dim_sym(r, N)
    if D > D_MAX:
        raise ValueError(f"dim Sym^N V = {D} exceeds the validated range D_MAX = {D_MAX}")
    if _dim_sym(dA * dB, N) > 40 * D_MAX:
        raise ValueError("the full Sym^N(A (x) B) is too large for the block construction")
    t0 = time.time()
    M = schur_yield_matrix(dA, dB, N, modes)
    t_M = time.time() - t0
    fock = Fock(r, N, 1)

    def checker(Wd, e):
        return certify.certify_formation(rho, dA, dB, Wd, e, N)

    return _solve_and_certify(sp.csr_matrix(M), fock, rho, modes, checker, "S", N, method,
                              {"dA": dA, "dB": dB, "time_M": t_M})
