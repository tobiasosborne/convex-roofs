"""Method (a): the Toeplitz semidefinite programme of size k+1 (explore/rebit/rebit.md §2, Thm A).

Question: for a trigonometric polynomial f of degree k and |m| ≤ 1, compute
    R_f(m) = min { f̂_0 + 2 Re Σ_{ℓ=1}^k f̂_ℓ c_ℓ : c_0 = 1, c_1 = m, 𝕋_k(c) ⪰ 0 }
and its dual
    max { a + Re(conj(b) m) : f - a - Re(conj(b) e^{iθ}) = |q(e^{iθ})|², Q = Gram(q) ⪰ 0 },
read the optimal atoms off the kernel of 𝕋_k(c*) (roots of a kernel vector on the circle), the
weights from the moments, then polish atoms and witness with Newton (common.kkt_polish).

Command: imported (rebit.solve(cost, m, method="sdp")); tests in test/rebit/.
"""
from __future__ import annotations

import cvxpy as cp
import numpy as np

from .common import Result, finish, lower_bound, wrap

_CACHE = {}


def _problems(cost):
    key = tuple(np.round(cost.fourier, 17))
    if key in _CACHE:
        return _CACHE[key]
    fh = cost.fourier
    k = cost.degree
    mpar = cp.Parameter(complex=True)
    # primal: X = 𝕋_k(c), Hermitian, Toeplitz, unit diagonal, X[0,1] = m
    X = cp.Variable((k + 1, k + 1), hermitian=True)
    cons = [X >> 0, X[0, 1] == mpar]
    cons += [X[j, j] == 1 for j in range(k + 1)]
    cons += [X[j, j + d] == X[0, d] for d in range(1, k + 1) for j in range(1, k + 1 - d)]
    obj = fh[0].real + 2 * cp.real(sum(fh[l] * X[0, l] for l in range(1, k + 1)))
    primal = cp.Problem(cp.Minimize(obj), cons)
    # dual: Q Gram matrix of q, Σ_l Q[l+ℓ, l] = t̂_ℓ, t̂_0 = f̂_0 - a, t̂_1 = f̂_1 - conj(b)/2
    Q = cp.Variable((k + 1, k + 1), hermitian=True)
    a = cp.Variable()
    b = cp.Variable(complex=True)
    dcons = [Q >> 0, cp.trace(Q) == fh[0].real - a]
    for l in range(1, k + 1):
        diag = sum(Q[j + l, j] for j in range(k + 1 - l))
        dcons.append(diag == (fh[l] - cp.conj(b) / 2 if l == 1 else fh[l]))
    dual = cp.Problem(cp.Maximize(a + cp.real(cp.conj(b) * mpar)), dcons)
    _CACHE[key] = (mpar, X, primal, a, b, Q, dual)
    return _CACHE[key]


def atoms_from_toeplitz(T, rel=1e-7):
    """Atoms and weights of the measure whose moment matrix is T = 𝕋_k(c) ⪰ 0, singular.

    r = numerical rank; the (r+1)×(r+1) leading block is singular with a one-dimensional kernel
    v, and the atoms are the roots of v(w) = Σ v_j w^j (all on the circle in exact arithmetic).
    Weights by least squares from c_ℓ = Σ p_i e^{iℓθ_i}, ℓ = 0..k."""
    k = T.shape[0] - 1
    ev = np.linalg.eigvalsh(T)
    r = int(np.sum(ev > rel * max(ev[-1], 1e-300)))
    r = min(max(r, 1), k)
    w, V = np.linalg.eigh(T[: r + 1, : r + 1])
    v = V[:, 0]
    roots = np.roots(v[::-1])
    th = wrap(np.angle(roots))
    c = T[0, :]
    A = np.exp(1j * np.outer(np.arange(k + 1), th))
    Ar = np.vstack([A.real, A.imag])
    p = np.linalg.lstsq(Ar, np.r_[c.real, c.imag], rcond=None)[0]
    p = np.clip(p, 0, None)
    p = p / p.sum() if p.sum() > 0 else np.full(len(p), 1 / len(p))
    return th, p, {"rank": r, "eigs": ev.tolist(), "root_moduli": np.abs(roots).tolist(),
                   "kernel": v.tolist()}


def solve_sdp(cost, m, eps=1e-10, polish=True) -> Result:
    if cost.fourier is None:
        raise ValueError(f"method 'sdp' needs a trigonometric polynomial; {cost.key} is not one "
                         "(use 'lp' or 'hull', or a truncation built with rebit.TrigPoly)")
    if cost.degree < 2:   # affine cost: the roof is the harmonic (= affine) extension
        fh = cost.fourier
        val = fh[0].real + (2 * fh[1] * m).real if cost.degree == 1 else fh[0].real
        b = 2 * np.conj(fh[1]) if cost.degree == 1 else 0j
        r = Result("sdp", m, val, a=fh[0].real, b=complex(b))
        r.upper = r.lower = val
        return r
    mpar, X, primal, a, b, Q, dual = _problems(cost)
    mpar.value = m
    opts = dict(solver=cp.CLARABEL, tol_gap_abs=eps, tol_gap_rel=eps, tol_feas=eps)
    primal.solve(**opts)
    dual.solve(**opts)
    T = X.value
    th, p, info = atoms_from_toeplitz(T)
    info.update(primal=float(primal.value), dual=float(dual.value),
                status=(primal.status, dual.status))
    res = Result("sdp", m, float(primal.value), angles=th, weights=p,
                 a=float(a.value), b=complex(b.value), info=info)
    ad, bd = res.a, res.b
    res = finish(res, cost, m, polish=polish)
    lo2, _ = lower_bound(cost, ad, bd, m)          # the dual SDP's own witness
    res.info["lower_dual_sdp"] = lo2
    res.lower = max(res.lower, lo2) if np.isfinite(res.lower) else lo2
    res.value = res.upper if np.isfinite(res.upper) else res.value
    res.info["Q"] = Q.value
    return res
