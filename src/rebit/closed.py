"""Closed formulas of the seed (explore/rebit/rebit.md §5), used ONLY to check the numerics.

Question: do the hand-derived formulas agree with the three methods?
  * quadratic(cost, m): for a cost of degree ≤ 2, R_f(m) = u_f(m) - 2|f̂_2|(1 - |m|²), with
    u_f(m) = f̂_0 + 2 Re(f̂_1 m + f̂_2 m²) the harmonic extension; the optimal chords are all
    parallel (direction fixed by arg f̂_2).
  * flat_face(key, m): for cos 3θ (cos 4θ) the roof is -1 on the triangle (square) spanned by the
    minimum points e^{i(2j+1)π/3} (e^{i(2j+1)π/4}); returns None outside it.
  * entropy(m): for f = h₂((1+cos θ)/2), R_f(m) = F(|Im m|), F(x) = h₂((1 + √(1-x²))/2).
Nothing in src/rebit computes a roof from this file.

Command: imported by test/rebit/test_closed.py and src/rebit/run_table.py (comparison columns
of FINDINGS only).
"""
from __future__ import annotations

import numpy as np
from scipy.special import xlogy

from .costs import check_m, get_cost


def harmonic(cost, m):
    """u_f(m) = f̂_0 + 2 Re Σ_ℓ f̂_ℓ m^ℓ (the cost of the Poisson measure seen from m)."""
    fh = get_cost(cost).fourier
    m = check_m(m)
    return float(fh[0].real + 2 * np.real(sum(fh[l] * m ** l for l in range(1, len(fh)))))


def quadratic(cost, m):
    cost = get_cost(cost)
    if cost.fourier is None or cost.degree > 2:
        raise ValueError("quadratic(): the cost must be a trigonometric polynomial of degree ≤ 2")
    m = check_m(m)
    f2 = cost.fourier[2] if cost.degree == 2 else 0
    return harmonic(cost, m) - 2 * abs(f2) * (1 - abs(m) ** 2)


def quadratic_chord_direction(cost):
    """γ_2 = -conj(f̂_2)/|f̂_2|: every optimal chord joins θ, θ' with e^{i(θ+θ')} = -γ_2... see
    rebit.md §5; returned as the unit complex γ_2."""
    f2 = get_cost(cost).fourier[2]
    return -np.conj(f2) / abs(f2)


def _in_polygon(m, corners):
    z = np.exp(1j * np.asarray(corners))
    n = len(z)
    for i in range(n):
        a, b = z[i], z[(i + 1) % n]
        if np.imag(np.conj(b - a) * (m - a)) < -1e-12:   # corners counter-clockwise
            return False
    return True


FLAT = {"c3": np.pi / 3 * np.array([1, 3, 5]), "c4": np.pi / 4 * np.array([1, 3, 5, 7])}


def flat_face(key, m):
    m = check_m(m)
    if key not in FLAT:
        raise ValueError(f"flat_face(): only {list(FLAT)}")
    return -1.0 if _in_polygon(m, FLAT[key]) else None


def F(x):
    """The rate function F(x) = h₂((1 + √(1 - x²))/2) in bits."""
    x = np.asarray(x, float)
    p = (1 + np.sqrt(np.clip(1 - x * x, 0, 1))) / 2
    return -(xlogy(p, p) + xlogy(1 - p, 1 - p)) / np.log(2)


def entropy(m):
    m = check_m(m)
    return float(F(abs(m.imag)))
