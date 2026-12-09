"""The best ensemble with exactly two atoms (for the seed's claim that 2 atoms can be strictly
worse than 3 inside the flat triangle of cos 3θ, explore/rebit/rebit.md §3).

Question: V_2(m) = min { p f(θ_1) + (1-p) f(θ_2) : p e^{iθ_1} + (1-p) e^{iθ_2} = m }.
Every two-atom ensemble of m is a chord through m: for θ_1 the line from e^{iθ_1} through m meets
the circle again at e^{iθ_2}, and p = |e^{iθ_2} - m| / |e^{iθ_2} - e^{iθ_1}|.  So V_2 is a
minimum over one angle; dense grid then Brent.  For |m| = 1 it is f(arg m).

Command: imported by src/rebit/run_table.py (FINDINGS data) and test/rebit/test_core.py.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import minimize_scalar

from .common import TWO_PI
from .costs import check_m, get_cost


def chord_cost(cost, m, t1):
    t1 = np.asarray(t1, float)
    z1 = np.exp(1j * t1)
    d = m - z1
    # second intersection of z1 + s d with |z| = 1: s = -2 Re(conj(z1) d)/|d|²
    s = -2 * np.real(np.conj(z1) * d) / np.abs(d) ** 2
    z2 = z1 + s * d
    p = np.abs(z2 - m) / np.abs(z2 - z1)
    return p * cost.f(t1) + (1 - p) * cost.f(np.angle(z2)), np.mod(np.angle(z2), TWO_PI), p


def best_two_atoms(cost, m, n=20000):
    """(V_2(m), θ_1, θ_2, p) for |m| < 1."""
    cost, m = get_cost(cost), check_m(m)
    if abs(m) >= 1:
        return float(cost.f(np.array([np.angle(m)]))[0]), np.angle(m), np.angle(m), 1.0
    th = TWO_PI * np.arange(n) / n
    v = chord_cost(cost, m, th)[0]
    i = int(np.argmin(v))
    h = TWO_PI / n
    r = minimize_scalar(lambda t: float(chord_cost(cost, m, np.array([t]))[0][0]),
                        bounds=(th[i] - h, th[i] + h), method="bounded", options={"xatol": 1e-14})
    t1 = r.x if r.fun < v[i] else th[i]
    val, t2, p = chord_cost(cost, m, np.array([t1]))
    return float(val[0]), float(np.mod(t1, TWO_PI)), float(t2[0]), float(p[0])
