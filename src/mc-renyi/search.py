"""Numerical search for the least Rényi cost on V^{⊗n}, V = Λ²(C^d) (node mc-renyi).

Question: m_n(p, d) = min over unit Ψ in V^{⊗n} of S_p(A^n)_Ψ.  Every value returned is the cost
of an explicit vector, hence an upper bound on m_n (numerical: floating point, L-BFGS, stated
seeds).  It is never a lower bound.

The objective is computed from the coefficients C in the orthonormal basis e_ab ⊗ … ⊗ e_ab of
V^{⊗n}, so every iterate lies in V^{⊗n} exactly (no penalty).  Gradient: with σ = M M†,
N = Tr σ, ρ = σ/N, the derivative of S_p in the direction of conj(M) is
    p (ρ^{p-1} - Tr ρ^p) M / ((1-p) ln2 · N · Tr ρ^p)          (p ≠ 1, finite)
    -(log2 ρ - Tr ρ log2 ρ) M / N                                (p = 1)
    -(u u† - λ) M / (λ ln2 · N)                                  (p = ∞, u the top eigenvector).
"""
from __future__ import annotations

import math

import numpy as np
from scipy.optimize import minimize

from core import (alice_matrix, check_d, check_n, check_p, from_tensor, to_tensor,
                  schmidt_probs, renyi)

EIG_FLOOR = 1e-14


def objective(x, d, n, p):
    k = d * (d - 1) // 2
    m = k ** n
    C = x[:m] + 1j * x[m:]
    T = to_tensor(C, d, n)
    M = alice_matrix(T, d, n)
    sigma = M @ M.conj().T
    N = float(np.real(np.trace(sigma)))
    w, U = np.linalg.eigh(sigma / N)
    w = np.clip(w, 0, None)
    if p == math.inf:
        lam = w[-1]
        u = U[:, -1:]
        val = -math.log2(lam)
        GM = -(u @ (u.conj().T @ M) - lam * M) / (lam * math.log(2) * N)
    elif p == 1:
        pos = w > EIG_FLOOR
        val = float(-(w[pos] * np.log2(w[pos])).sum())
        L = np.where(pos, np.log2(np.where(pos, w, 1)), 0.0)
        Lop = (U * L) @ U.conj().T
        GM = -(Lop @ M + val * M) / N
    else:
        pos = w > EIG_FLOOR
        tr = float((w[pos] ** p).sum())
        val = math.log2(tr) / (1 - p)
        wp = np.where(pos, np.where(pos, w, 1) ** (p - 1), 0.0)
        Rop = (U * wp) @ U.conj().T
        GM = p * (Rop @ M - tr * M) / ((1 - p) * math.log(2) * N * tr)
    # back to the tensor and the coefficients
    axes = [2 * j for j in range(n)] + [2 * j + 1 for j in range(n)]
    GT = GM.reshape((d,) * (2 * n))
    GT = np.transpose(GT, np.argsort(axes))
    GC = from_tensor(GT, d, n).reshape(-1)
    grad = np.concatenate([2 * GC.real, 2 * GC.imag])
    return val, grad


def minimise(d, n, p, x0, maxiter=3000, gtol=1e-10):
    d = check_d(d)
    n = check_n(n, d)
    p = check_p(p)
    res = minimize(objective, x0, args=(d, n, p), jac=True, method="L-BFGS-B",
                   options={"maxiter": maxiter, "gtol": gtol, "ftol": 1e-15})
    x = res.x / np.linalg.norm(res.x)
    val, _ = objective(x, d, n, p)
    return val, x


def coeffs_to_tensor(x, d, n):
    k = d * (d - 1) // 2
    m = k ** n
    return to_tensor(x[:m] + 1j * x[m:], d, n)


def tensor_to_x(T, d, n):
    C = from_tensor(T, d, n).reshape(-1)
    x = np.concatenate([C.real, C.imag])
    return x / np.linalg.norm(x)


def search(d, n, p, starts, seed, extra_starts=(), maxiter=3000):
    """Least cost found over `starts` random starts (seeded) plus explicit starting tensors.

    Returns (best value, best x, list of all final values)."""
    d = check_d(d)
    n = check_n(n, d)
    p = check_p(p)
    rng = np.random.default_rng(seed)
    k = d * (d - 1) // 2
    m = k ** n
    xs = [tensor_to_x(T, d, n) for T in extra_starts]
    for _ in range(starts):
        x = rng.standard_normal(2 * m)
        xs.append(x / np.linalg.norm(x))
    best, bestx, vals = math.inf, None, []
    for x0 in xs:
        v, x = minimise(d, n, p, x0, maxiter=maxiter)
        vals.append(v)
        if v < best:
            best, bestx = v, x
    return best, bestx, vals


def cost_of_x(x, d, n, p):
    return renyi(schmidt_probs(coeffs_to_tensor(x, d, n), d, n), p)
