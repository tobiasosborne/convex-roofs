"""Bosons in occupation numbers, spins, nearest condensates. Shared by the checks of nodes bk-urns and bk-chords.

Question: none by itself; it supplies matrices. Floating point (double precision) throughout.
Used by nearest.py, costs.py, chords.py in this directory. Tests: test/bk-urns/.
"""
import itertools, math
import numpy as np

PAULI = (np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex))


class Bosons:
    """N bosons with one-particle space C^d: occupation basis, averages, condensates."""

    def __init__(self, d, N):
        if not (isinstance(d, int) and isinstance(N, int) and d >= 2 and N >= 1):
            raise ValueError("need integers d >= 2, N >= 1")
        self.d, self.N = d, N
        self.occ = [o for o in itertools.product(range(N, -1, -1), repeat=d) if sum(o) == N]
        self.index = {o: i for i, o in enumerate(self.occ)}
        self.dim = len(self.occ)
        self.O = np.array(self.occ)
        self.mult = np.array([math.sqrt(math.factorial(N) / math.prod(math.factorial(k) for k in o)) for o in self.occ])

    def avg(self, A):
        """The average (A_1 + ... + A_N)/N on the symmetric space."""
        A = np.asarray(A, complex); M = np.zeros((self.dim, self.dim), complex)
        for o in self.occ:
            for k in range(self.d):
                if o[k]:
                    for i in range(self.d):
                        p = list(o); p[k] -= 1; p[i] += 1
                        M[self.index[tuple(p)], self.index[o]] += A[i, k] * math.sqrt(o[k] * p[i])
        return M / self.N

    def condensate(self, u):
        """u (x) ... (x) u; u may be an array of shape (..., d)."""
        u = np.asarray(u, complex)
        return self.mult * np.prod(u[..., None, :] ** self.O, axis=-1)

    def density(self, G):
        d = self.d; R = np.zeros((d, d), complex)
        for i in range(d):
            for k in range(d):
                E = np.zeros((d, d)); E[k, i] = 1
                R[i, k] = np.trace(G @ self.avg(E))
        return R

    def nearest(self, Psi, rng, starts=60, steps=400):
        """A unit u with |<u^N|Psi>| as large as found (many starts, shifted fixed-point ascent), and Phi = Psi/<u^N|Psi>
        normalised so that <Phi|u^N> = 1. A local search: the maximum is not certified."""
        d, N = self.d, self.N
        U = rng.normal(size=(starts, d)) + 1j * rng.normal(size=(starts, d)); U /= np.linalg.norm(U, axis=1)[:, None]
        # partial derivatives in conj(u): <e_i (x) u^{N-1}|Psi> N = d/d conj(u_i) of sum mult * conj(u)^occ * Psi
        c = self.mult * Psi; O = self.O
        for _ in range(steps):
            P = np.conj(U)[:, None, :] ** O
            val = np.prod(P, axis=-1) @ c
            grad = np.empty_like(U)
            for i in range(d):
                Oi = O.copy(); Oi[:, i] = np.maximum(Oi[:, i] - 1, 0)
                grad[:, i] = np.prod(np.conj(U)[:, None, :] ** Oi, axis=-1) @ (c * O[:, i]) / N
            V = grad * np.conj(val)[:, None] / np.maximum(abs(val), 1e-300)[:, None] + 0.5 * np.abs(val).max() * U
            V /= np.linalg.norm(V, axis=1)[:, None]
            if np.abs(V - U).max() < 1e-15: break
            U = V
        val = np.conj(self.condensate(U)) @ Psi
        k = int(np.argmax(abs(val))); u = U[k]
        return u, Psi / val[k]

    def random_pure(self, rng):
        g = rng.normal(size=self.dim) + 1j * rng.normal(size=self.dim); g /= np.linalg.norm(g)
        return np.outer(g, g.conj())


def random_hermitian(d, rng):
    A = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)); return (A + A.conj().T) / 2


def herm_basis(d):
    """Orthonormal basis of the Hermitian d x d matrices for tr XY."""
    B = [np.eye(d, dtype=complex) / math.sqrt(d)]
    for i in range(d):
        for k in range(i):
            M = np.zeros((d, d), complex); M[i, k] = M[k, i] = 1 / math.sqrt(2); B.append(M)
            M = np.zeros((d, d), complex); M[i, k] = 1j / math.sqrt(2); M[k, i] = -1j / math.sqrt(2); B.append(M)
    for k in range(1, d):
        v = np.zeros(d); v[:k] = 1; v[k] = -k; B.append(np.diag(v / np.linalg.norm(v)).astype(complex))
    return B


def spin(N):
    """Jx, Jy, Jz of the total spin N/2, in the basis where Jx is diagonal with entries N/2, ..., -N/2 and Jy is real."""
    if N < 1: raise ValueError("need N >= 1")
    j = N / 2; m = j - np.arange(N + 1)
    up = np.zeros((N + 1, N + 1))
    for i in range(N): up[i, i + 1] = math.sqrt(j * (j + 1) - m[i + 1] * (m[i + 1] + 1))
    return np.diag(m).astype(complex), ((up + up.T) / 2).astype(complex), (up - up.T) / 2j


def funcm(phi, A):
    w, V = np.linalg.eigh(A); return (V * phi(w)) @ V.conj().T


def mean(G, A):
    return float(np.real(np.trace(G @ A)))
