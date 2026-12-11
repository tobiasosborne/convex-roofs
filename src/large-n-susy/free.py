"""Saddle point of the one-copy superintegral = free compression (explore/large-n/susy.md, Sec. 1).

For a Hermitian K on Alice (eigenvalues kappa_a with weights p_a, sum 1) and the compression
T_K = W^dag (K (x) 1) W by a Haar isometry of rank fraction t, the saddle point of the
superintegral gives (Sec. 1 of the note)

    g(z) = G_K(w) / t,     z = w - (1 - t) / G_K(w),     G_K(w) = sum_a p_a / (w - kappa_a),

where g is the Cauchy transform of the limiting eigenvalue law of T_K (normalised on V).
Lower edge of the law: z_-(K) = sup over real w < min kappa of z(w).
This file is a library; scripts state their questions and commands.
"""
import math

import numpy as np
from scipy.optimize import minimize, minimize_scalar


def _spec(kappa, weights=None):
    kappa = np.asarray(kappa, dtype=float)
    if weights is None:
        weights = np.full(len(kappa), 1.0 / len(kappa))
    weights = np.asarray(weights, dtype=float)
    if abs(weights.sum() - 1) > 1e-12 or (weights < 0).any():
        raise ValueError('weights must be a probability vector')
    vals, inv = np.unique(np.round(kappa, 14), return_inverse=True)
    w = np.zeros(len(vals))
    np.add.at(w, inv, weights)
    return vals, w


def cauchy_K(w, vals, wts):
    return np.sum(wts / (w - vals))


def lower_edge(kappa, t, weights=None):
    """z_-(K): lower edge of the limiting law of T_K on V (sup of z(w) over w < kappa_min)."""
    if not 0 < t < 1:
        raise ValueError('t must lie in (0,1)')
    vals, wts = _spec(kappa, weights)
    kmin = vals[0]
    scale = max(1.0, float(vals[-1] - vals[0]))

    def negz(s):                       # w = kmin - scale * exp(s)
        w = kmin - scale * math.exp(s)
        G = cauchy_K(w, vals, wts)
        return -(w - (1 - t) / G)

    grid = np.linspace(-30, 8, 400)
    zs = np.array([-negz(s) for s in grid])
    i = int(np.argmax(zs))
    if i == 0:                         # increasing all the way to kmin: edge is kmin
        return float(kmin)
    lo, hi = grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)]
    res = minimize_scalar(negz, bounds=(lo, hi), method='bounded',
                          options={'xatol': 1e-13})
    return float(max(-res.fun, kmin))


def density(x, kappa, t, weights=None):
    """Limiting density of T_K on V at real x (absolutely continuous part)."""
    vals, wts = _spec(kappa, weights)
    # (w - x) G_K(w) = 1 - t, cleared of denominators: polynomial in w
    poly_prod = np.poly(vals)                          # prod (w - kappa_a)
    num = np.zeros(1)
    for a in range(len(vals)):
        others = np.poly(np.delete(vals, a))
        num = np.polyadd(num, wts[a] * others)
    lhs = np.polymul(np.array([1.0, -x]), num)
    eq = np.polysub(lhs, (1 - t) * poly_prod)
    roots = np.roots(eq)
    best = 0.0
    for w in roots:
        if w.imag > 1e-12:
            G = cauchy_K(w, vals, wts)
            if G.imag < 0:
                best = max(best, -G.imag / (t * math.pi))
    return best


def legendre_min(k, t, starts=8, rng=None):
    """min over Hermitian K of [z_-(K) + log2 Tr 2^{-K}] (L1 in the limit), over spectra kappa.

    Returns (value, kappa at the minimum)."""
    rng = np.random.default_rng(0) if rng is None else rng

    def F(y):
        kappa = np.concatenate([[0.0], y])
        logZ = math.log2(np.sum(2.0 ** (-kappa)))
        return lower_edge(kappa, t) + logZ

    best, bk = np.inf, None
    for s in range(starts):
        y0 = rng.uniform(0, 6, k - 1)
        res = minimize(F, y0, method='Nelder-Mead',
                       options={'xatol': 1e-10, 'fatol': 1e-12, 'maxiter': 20000})
        if res.fun < best:
            best, bk = float(res.fun), np.concatenate([[0.0], res.x])
    return best, bk


def compression_upper_edge_projection(s, t):
    """Upper edge x_+ of the law of QPQ for free projections of traces s, t (ambient)."""
    return (math.sqrt((1 - s) * t) + math.sqrt(s * (1 - t))) ** 2
