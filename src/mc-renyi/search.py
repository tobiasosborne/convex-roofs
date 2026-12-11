"""Numerical search for the least Rényi cost on V^{⊗n}, V = Λ²(C^d) (node mc-renyi).

Question: m_n(p, d) = min over unit Ψ in V^{⊗n} of S_p(A^n)_Ψ.  Each iterate represents an explicit vector. The returned objective uses the numerical eigenvalue cutoff and floating-point arithmetic. The exported witness bounds come from the analytic vectors. Supply a nonzero real vector of length 2*k**n.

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

from core import (NEAR_ONE, alice_matrix, check_d, check_n, check_p, from_tensor, to_tensor,
                  schmidt_probs, renyi)

EIG_FLOOR = 1e-14


def objective(x, d, n, p):
    d = check_d(d)
    n = check_n(n, d)
    p = check_p(p)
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
        # c_i = (w_i^{p-1}/Σw^p - 1)/(1-p), computed without cancellation (see module docstring);
        # eigenvectors with w_i = 0 do not contribute (u_i† M = 0 there).
        pos = w > EIG_FLOOR * w[-1]
        wpos = w[pos] / w[pos].sum()
        val = renyi(wpos, p)
        s = p - 1
        lw = np.log(wpos)
        if abs(s) < NEAR_ONE:
            E = np.expm1(s * lw) / s                    # (w^{s} - 1)/s
            A = float((wpos * E).sum())                 # (Σw^p - 1)/s
            c = -(E - A) / (1 + s * A)
        else:
            lm = lw.max()
            r = np.exp(s * (lw - lm))                   # (w/w_max)^{p-1}
            Z = float((wpos * r).sum())                 # Σ w^p / w_max^{p-1}
            c = (r / Z - 1) / (1 - p)
        Up = U[:, pos]
        GM = p * ((Up * c) @ (Up.conj().T @ M)) / (math.log(2) * N)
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
