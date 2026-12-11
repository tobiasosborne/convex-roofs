"""Rényi costs on n copies of the antisymmetric subspace (node mc-renyi).

Question: for V = Λ²(C^d) ⊂ C^d ⊗ C^d and a pure state Ψ of V^{⊗n} (a two-leg ladder of
n rungs A_j B_j), what is the Rényi entropy of order p of Alice's leg A_1…A_n, and how small
can it be?  This module holds the exact objects; `search.py` minimises, `bounds.py` bounds.

Conventions (binding, from waves/wave-06.md): entropies in bits; tensor index order of a
vector of V^{⊗n} is (a_1, b_1, a_2, b_2, …, a_n, b_n); Alice's leg is (a_1, …, a_n).

Domain: integer d >= 2, integer n >= 1 with d**(2n) <= 2**22, order p in (0, inf]
(p = 1 is the von Neumann entropy, p = inf is -log2 of the largest eigenvalue).  Everything
outside raises ValueError.
"""
from __future__ import annotations

import itertools
import math

import numpy as np

MAX_ENTRIES = 2 ** 22


def check_d(d):
    if not isinstance(d, (int, np.integer)) or d < 2:
        raise ValueError(f"d must be an integer >= 2, got {d!r}")
    return int(d)


def check_n(n, d):
    if not isinstance(n, (int, np.integer)) or n < 1:
        raise ValueError(f"n must be an integer >= 1, got {n!r}")
    if d ** (2 * n) > MAX_ENTRIES:
        raise ValueError(f"d**(2n) = {d ** (2 * n)} exceeds the size limit {MAX_ENTRIES}")
    return int(n)


def check_p(p):
    if isinstance(p, str) and p in ("inf", "infinity"):
        return math.inf
    try:
        p = float(p)
    except (TypeError, ValueError):
        raise ValueError(f"p must be a number in (0, inf], got {p!r}")
    if not (p > 0) or math.isnan(p):
        raise ValueError(f"p must be in (0, inf], got {p!r}")
    return p


def pairs(d):
    """The index pairs (a, b), a < b, labelling the basis of Λ²(C^d)."""
    return [(a, b) for a in range(d) for b in range(a + 1, d)]


def embedding(d):
    """d² × k real matrix E whose columns e_ab = (|ab> - |ba>)/√2 are an orthonormal basis of V."""
    d = check_d(d)
    P = pairs(d)
    E = np.zeros((d * d, len(P)))
    for j, (a, b) in enumerate(P):
        E[a * d + b, j] = 1 / math.sqrt(2)
        E[b * d + a, j] = -1 / math.sqrt(2)
    return E


def antisym_projector(d):
    """P_a = (I - F)/2 on C^d ⊗ C^d, F the swap."""
    d = check_d(d)
    F = np.zeros((d * d, d * d))
    for a in range(d):
        for b in range(d):
            F[a * d + b, b * d + a] = 1
    return (np.eye(d * d) - F) / 2


def to_tensor(C, d, n):
    """Coefficients C (shape k^n, in the basis e_ab ⊗ … ⊗ e_ab) → tensor of shape (d,)*2n."""
    E = embedding(d)
    k = E.shape[1]
    T = np.asarray(C).reshape((k,) * n)
    for j in range(n):
        # contract axis j (a coefficient index) with E, put the (d*d) index at the end
        T = np.tensordot(T, E, axes=([0], [1]))
    return T.reshape((d,) * (2 * n))


def from_tensor(T, d, n):
    """Adjoint of to_tensor: tensor of shape (d,)*2n → coefficients of shape (k,)*n."""
    E = embedding(d)
    X = np.asarray(T).reshape((d * d,) * n)
    for j in range(n):
        X = np.tensordot(X, E, axes=([0], [0]))
    return X


def alice_matrix(T, d, n):
    """The d^n × d^n matrix M[(a_1…a_n), (b_1…b_n)] of a ladder tensor; σ_A = M M†."""
    axes = [2 * j for j in range(n)] + [2 * j + 1 for j in range(n)]
    return np.transpose(T, axes).reshape(d ** n, d ** n)


def schmidt_probs(T, d, n):
    """Eigenvalues of Alice's reduced state, normalised, in decreasing order."""
    M = alice_matrix(T, d, n)
    s = np.linalg.svd(M, compute_uv=False)
    q = s ** 2
    return q / q.sum()


def renyi(q, p):
    """Rényi entropy of order p (bits) of a probability vector q."""
    p = check_p(p)
    q = np.asarray(q, dtype=float)
    # eigenvalues below 1e-13 of the largest are rounding noise of exact zeros (they would
    # otherwise contribute q^p, large for small p); they are dropped.
    q = q[q > 1e-13 * q.max()]
    q = q / q.sum()
    if p == math.inf:
        return -math.log2(q.max())
    if p == 1:
        return float(-(q * np.log2(q)).sum())
    qm = q.max()
    return float((p * math.log2(qm) + math.log2(((q / qm) ** p).sum())) / (1 - p))


def cost(T, d, n, p):
    """f_p(Ψ) = S_p of Alice's leg, for an unnormalised ladder tensor."""
    return renyi(schmidt_probs(T, d, n), p)


# ---------------------------------------------------------------------------------------------
# Special vectors


def singlet_pair(d, a=0, b=1):
    """The vector e_ab of V as a (d, d) tensor: a two-dimensional singlet."""
    d = check_d(d)
    T = np.zeros((d, d))
    T[a, b] = 1 / math.sqrt(2)
    T[b, a] = -1 / math.sqrt(2)
    return T


def product(tensors):
    """Tensor product of rung tensors (each of shape (d, d)) as a ladder tensor."""
    T = tensors[0]
    for X in tensors[1:]:
        T = np.multiply.outer(T, X)
    return T


def trial_vector(d):
    """The vector of the literature on V ⊗ V: (1/√k) Σ_i e_i ⊗ ē_i (Hayden's lemma; Grudka et al.

    eq. (5), with P_{A'B'} = P̄_{AB} = P_a).  Its tensor is P_a[(a1 b1), (a2 b2)] / √k.
    """
    d = check_d(d)
    k = d * (d - 1) // 2
    return (antisym_projector(d) / math.sqrt(k)).reshape(d, d, d, d)


def trial_probs_closed(d):
    """Closed form of the Schmidt probabilities of the trial vector (node, Statement 5):
    (d-1)/(2d) once and 1/(2d(d-1)) with multiplicity d²-1."""
    d = check_d(d)
    return np.array([(d - 1) / (2 * d)] + [1 / (2 * d * (d - 1))] * (d * d - 1))


def trial_cost_closed(d, p):
    return renyi(trial_probs_closed(d), p)


def random_ladder(d, n, rng):
    """A random vector of V^{⊗n} (complex Gaussian coefficients), as a tensor."""
    k = d * (d - 1) // 2
    C = rng.standard_normal(k ** n) + 1j * rng.standard_normal(k ** n)
    C /= np.linalg.norm(C)
    return to_tensor(C, d, n)


def site_entropies(T, d, n, p):
    """S_p(A_j) for each site j, the leg entropy S_p(A^n) and T_p = Σ_j S_p(A_j) - S_p(A^n)."""
    T = T / np.linalg.norm(T)
    out = []
    for j in range(n):
        # reduced state on A_j: contract all other indices
        axes_other = [i for i in range(2 * n) if i != 2 * j]
        X = np.moveaxis(T, 2 * j, 0).reshape(d, -1)
        rho = X @ X.conj().T
        out.append(renyi(np.clip(np.linalg.eigvalsh(rho), 0, None), p))
    leg = cost(T, d, n, p)
    return out, leg, sum(out) - leg


def pair_entropies(T, d, n, p):
    """S_p(A_i A_j) for all pairs i < j (n >= 3), for the description of a binding vector."""
    T = T / np.linalg.norm(T)
    res = {}
    for i, j in itertools.combinations(range(n), 2):
        X = np.moveaxis(T, [2 * i, 2 * j], [0, 1]).reshape(d * d, -1)
        rho = X @ X.conj().T
        res[(i, j)] = renyi(np.clip(np.linalg.eigvalsh(rho), 0, None), p)
    return res
