"""Second variation of the two-copy Rényi cost at a product of one-copy minimisers (node mc-renyi).

Question: is Ψ0 = e_01 ⊗ e_01 (a product of two one-copy minimisers, cost 2 bits for every p) a
local minimum of Ψ ↦ S_p(A1A2)_Ψ on the unit sphere of V ⊗ V, V = Λ²(C^d), and for which p does
it stop being one?

Exact second-order expansion (order p > 1).  Write M0 for Alice's matrix of Ψ0 (σ0 = M0 M0† is
1/4 times the projector P_S onto a 4-dimensional subspace S of Alice's leg, P_K = 1 - P_S), and X
for a unit tangent vector (X ⊥ Ψ0, X ⊥ iΨ0) with Alice matrix M_X.  Along Ψ(ε) = (Ψ0 + εX)/√(1+ε²)
    σ(ε) = σ0 + ε Δ1 + ε² (M_X M_X† - σ0) + O(ε³),   Δ1 = M_X M0† + M0 M_X†,   (Δ1)_KK = 0.
For f(x) = x^p, p > 1, the kernel block of σ(ε) has eigenvalues O(ε²), contributing O(ε^{2p}) =
o(ε²) to Tr σ^p, so (Daleckii–Krein, with first divided differences f'[1])
    d²/dε² Tr σ^p |_0 = 2 Tr f'(σ0)(M_X M_X† - σ0) + Σ_ij f'[1](λ_i, λ_j) |(Δ1)_ij|²
                      = p 4^{1-p} [ A(X) + (p - 1) B(X) ],
    A(X) = -2 ‖P_K M_X P_K^B‖²,   B(X) = 4 ‖P_S Δ1 P_S‖²,
P_K^B the projector onto the kernel of M0 on Bob's leg.  The first derivative vanishes.  Hence
    d²/dε² S_p = - p [A(X) + (p - 1) B(X)] / ((p - 1) ln 2).
The cost is locally stable along X iff A + (p-1) B <= 0.  `hessian_matrices` returns the real
symmetric matrices of A and B on the real tangent space; the Hessian of S_p is
    H_p = -p (A + (p-1) B) / ((p-1) ln 2).
The loss of stability is at p_loc = 1 + min { -A(X)/B(X) : B(X) > 0 } (a generalised eigenvalue).

For p <= 1 this expansion does not apply: a fixed unit normal opens a Schmidt probability at quadratic order and raises
the cost by order ε^{2p} (p < 1) or ε² log(1/ε²) (p = 1), faster than any quadratic.
"""
from __future__ import annotations

import math

import numpy as np
from scipy.linalg import eigh, null_space

from core import alice_matrix, check_d, product, singlet_pair, to_tensor


def tangent_basis(d):
    """Orthonormal real basis of the tangent space at Ψ0 (real dim 2k² - 2), as complex coefficient
    vectors in the basis e_i ⊗ e_j of V ⊗ V (Ψ0 is the coefficient vector with a 1 at (0, 0))."""
    k = d * (d - 1) // 2
    m = k * k
    # real coordinates (Re C, Im C); Ψ0 = (1 at index 0 of Re), iΨ0 = (1 at index 0 of Im)
    basis = []
    for i in range(2 * m):
        if i in (0, m):
            continue
        v = np.zeros(2 * m)
        v[i] = 1.0
        basis.append(v)
    return np.array(basis)


def _alice(x, d):
    k = d * (d - 1) // 2
    m = k * k
    C = x[:m] + 1j * x[m:]
    return alice_matrix(to_tensor(C, d, 2), d, 2)


def hessian_matrices(d):
    d = check_d(d)
    if d < 3:
        raise ValueError("d >= 3 needed (for d = 2 the tangent space of V ⊗ V is the phase only)")
    k = d * (d - 1) // 2
    m = k * k
    x0 = np.zeros(2 * m)
    x0[0] = 1.0
    M0 = _alice(x0, d)
    sigma0 = M0 @ M0.conj().T
    w, U = np.linalg.eigh(sigma0)
    PS = U[:, w > 1e-12] @ U[:, w > 1e-12].conj().T
    PK = np.eye(d * d) - PS
    wb, Ub = np.linalg.eigh(M0.conj().T @ M0)
    PKB = Ub[:, wb < 1e-12] @ Ub[:, wb < 1e-12].conj().T
    TB = tangent_basis(d)
    Ms = [_alice(t, d) for t in TB]
    nb = len(Ms)

    def bil_A(X, Y):
        return -2 * np.real(np.vdot(PK @ X @ PKB, PK @ Y @ PKB))

    def D1(X):
        return X @ M0.conj().T + M0 @ X.conj().T

    D1s = [PS @ D1(X) @ PS for X in Ms]
    A = np.zeros((nb, nb))
    B = np.zeros((nb, nb))
    PKXs = [PK @ X @ PKB for X in Ms]
    for i in range(nb):
        for j in range(i, nb):
            A[i, j] = A[j, i] = -2 * np.real(np.vdot(PKXs[i], PKXs[j]))
            B[i, j] = B[j, i] = 4 * np.real(np.vdot(D1s[i], D1s[j]))
    return A, B, TB


def hessian_Sp(d, p, AB=None):
    """Hessian of S_p (bits) at Ψ0 on the real tangent space, p > 1."""
    if not p > 1:
        raise ValueError("the quadratic expansion holds for p > 1 only")
    A, B, _ = AB if AB is not None else hessian_matrices(d)
    if p == math.inf:
        raise ValueError("p = inf: use the exact two-copy minimum instead")
    return -p * (A + (p - 1) * B) / ((p - 1) * math.log(2))


def stability_threshold(d, AB=None):
    """p_loc = 1 + min{-A(X)/B(X) : B(X) > 0}, together with the zero-mode count.

    Computed as the least generalised eigenvalue of the pencil (-A, B) on the subspace where B
    is positive definite, after removing the common kernel of A and B (directions that change
    neither term: the symmetry orbit and the flat directions)."""
    A, B, _ = AB if AB is not None else hessian_matrices(d)
    # directions with B = 0: there the form is A <= 0, always stable (A is negative semidefinite).
    wB, UB = np.linalg.eigh(B)
    tol = 1e-10 * max(1.0, wB.max())
    R = UB[:, wB > tol]
    # on range(B): minimise -A/B.  But a vector with a component in ker(B) can lower -A/B only by
    # adding -A >= 0 to the numerator, so the minimum is attained on range(B) after projecting A.
    # Exact statement: min over X of (-A(X))/B(X) where B(X) = B(X_R).  Since -A >= 0 we need
    # min over X_K of -A(X_R + X_K): the Schur complement of -A on ker(B).
    if R.shape[1] == 0:
        return math.inf, np.array([])
    K = UB[:, wB <= tol]
    nA = -A
    if K.shape[1]:
        AKK = K.T @ nA @ K
        AKR = K.T @ nA @ R
        ARR = R.T @ nA @ R
        # minimise over X_K: ARR - AKR^T AKK^+ AKR
        Sch = ARR - AKR.T @ np.linalg.pinv(AKK, rcond=1e-10) @ AKR
    else:
        Sch = R.T @ nA @ R
    BR = R.T @ B @ R
    ev = eigh(Sch, BR, eigvals_only=True)
    return 1 + ev.min(), ev


def fd_hessian_check(d, p, X, h=1e-4):
    """Finite-difference second derivative of S_p along the unit tangent vector X (real coords)."""
    from core import renyi, schmidt_probs
    k = d * (d - 1) // 2
    m = k * k
    x0 = np.zeros(2 * m)
    x0[0] = 1.0

    def f(eps):
        x = (x0 + eps * X) / math.sqrt(1 + eps * eps)
        T = to_tensor(x[:m] + 1j * x[m:], d, 2)
        return renyi(schmidt_probs(T, d, 2), p)

    return (f(h) - 2 * f(0) + f(-h)) / (h * h)


# ---------------------------------------------------------------------------------------------
# The other branch: the trial vector


def hessian_at(x, d, p, h=1e-5):
    """Riemannian Hessian of S_p on the unit sphere of V ⊗ V at a critical point x (real
    coordinates), by central differences of the analytic gradient (search.objective).  The cost is
    invariant under x -> c x, so at a critical point its Euclidean gradient vanishes and the
    Riemannian Hessian is the Euclidean one compressed to the tangent space (x and i x removed).
    Numerical: step h, symmetrised."""
    from search import objective
    n = len(x)
    m = n // 2
    Hm = np.zeros((n, n))
    for i in range(n):
        e = np.zeros(n)
        e[i] = h
        Hm[:, i] = (objective(x + e, d, 2, p)[1] - objective(x - e, d, 2, p)[1]) / (2 * h)
    Hm = (Hm + Hm.T) / 2
    ix = np.concatenate([-x[m:], x[:m]])                 # the vector i·x in real coordinates
    Bn = null_space(np.vstack([x, ix]))                 # orthonormal basis of the tangent space
    return Bn.T @ Hm @ Bn


def orbit_tangent(x, d):
    """Orthonormal real basis of the tangent space, at x in V ⊗ V, of its orbit under independent
    unitaries U1 ⊗ U1 on rung 1 and U2 ⊗ U2 on rung 2, projected onto the tangent space of the
    sphere (x and i·x removed).  The orbit is the set of vectors these unitaries reach from x."""
    from core import embedding
    d = check_d(d)
    E = embedding(d)
    k = E.shape[1]
    m = k * k
    C = (x[:m] + 1j * x[m:]).reshape(k, k)
    I = np.eye(d)
    vecs = []
    for a in range(d):
        for b in range(d):
            for kind in ("re", "im", "diag"):
                if kind == "diag" and a != b:
                    continue
                if kind != "diag" and a >= b:
                    continue
                H = np.zeros((d, d), complex)
                if kind == "diag":
                    H[a, a] = 1
                elif kind == "re":
                    H[a, b] = H[b, a] = 1
                else:
                    H[a, b], H[b, a] = -1j, 1j
                G = E.T @ (np.kron(H, I) + np.kron(I, H)) @ E      # generator on V
                for Y in (1j * G @ C, 1j * C @ G.T):
                    vecs.append(np.concatenate([Y.real.ravel(), Y.imag.ravel()]))
    Vm = np.array(vecs).T
    ix = np.concatenate([-x[m:], x[:m]])
    Bx = np.stack([x, ix], axis=1)
    Vm = Vm - Bx @ (Bx.T @ Vm)
    u, sv, _ = np.linalg.svd(Vm, full_matrices=False)
    return u[:, sv > 1e-8 * sv[0]]


def normal_spectrum(x, d, p, h=1e-5):
    """Eigenvalues of the Hessian of S_p at the critical point x on the normal space of its orbit
    (the tangent space of the sphere with the orbit directions projected out), sorted, and the
    dimension of the orbit.  Numerical (central differences of the analytic gradient)."""
    from search import objective
    n = len(x)
    m = n // 2
    Hm = np.zeros((n, n))
    for i in range(n):
        e = np.zeros(n)
        e[i] = h
        Hm[:, i] = (objective(x + e, d, 2, p)[1] - objective(x - e, d, 2, p)[1]) / (2 * h)
    Hm = (Hm + Hm.T) / 2
    O = orbit_tangent(x, d)
    ix = np.concatenate([-x[m:], x[:m]])
    Bn = null_space(np.hstack([np.stack([x, ix], axis=1), O]).T)
    return np.linalg.eigvalsh(Bn.T @ Hm @ Bn), O.shape[1]


def trial_branch_spectrum(d, p, h=1e-5):
    """Hessian eigenvalues at the trial vector on the normal space of its orbit (numerical), and
    the orbit dimension (d² - 1)."""
    from core import trial_vector
    from search import tensor_to_x
    x = tensor_to_x(trial_vector(d), d, 2)
    return normal_spectrum(x, d, p, h)
