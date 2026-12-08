"""A net of rays with a proved covering radius (node co-grid).

Question: build a finite set of rays of C^r (coefficients in an orthogonal basis of the support V)
every ray of which lies within a proved distance h of some net ray, in the dictionary's distance
dist(P,Q) = sqrt(1 - Tr PQ).

Construction (the "box-chart net", parameter M >= 1, cell side delta = 1/M).
For a ray z pick a coordinate j with |z_j| largest and rescale so that z_j = 1; the other
coordinates w_i (i != j) then lie in the closed unit disc.  Cover the unit disc of C = R^2 by the
squares of side delta centred at ((2a+1-2M) + i(2b+1-2M)) / (2M), a, b = 0..2M-1, keeping the
squares that meet the disc.  Net rays of chart j: u_j = 1 and u_i a kept centre for i != j
(stored multiplied by 2M, so all coordinates are Gaussian integers).

Proof of the radius.  The squared distance of u to the complex line through u' is
|u|^2 - |<u',u>|^2/|u'|^2 <= |u - u'|^2, and dist(u,u')^2 equals that squared distance divided by
|u|^2.  Here |u| >= 1 and each complex coordinate differs by at most delta/sqrt 2, so
    dist <= |u - u'| <= delta * sqrt((r - 1)/2).
If the basis of V is orthogonal with squared norms n_1..n_r (not 1), the same argument in the
metric of the Gram matrix gives  dist <= sqrt(n_max/n_min) * delta * sqrt((r-1)/2).
`covering_h2_bound` returns the exact rational square of this bound.

Number of rays: r * K^(r-1) with K the number of kept squares (K ~ pi M^2).

Checks: test/co-grid/test_net.py: the count formula, Gaussian-integer entries, the radius bound
against the distance of 10^4 random rays to the net (numerical; no ray may exceed the bound), and
against brute-force maximisation over cells for r = 2.
Command: bin/light -- .venv/bin/pytest test/co-grid/test_net.py
"""
from __future__ import annotations

import math
from fractions import Fraction

import numpy as np


def disc_cells(M: int) -> np.ndarray:
    """Gaussian-integer numerators (scale 2M) of centres of the kept squares (a complex array)."""
    if M < 1:
        raise ValueError("M must be >= 1")
    two_m = 2 * M
    out = []
    odd = np.arange(1 - two_m, two_m, 2)  # 2a+1-2M, a = 0..2M-1
    for x in odd:
        # nearest point of [x-1, x+1] (scaled units) to 0
        nx = 0 if (x - 1) <= 0 <= (x + 1) else min(abs(x - 1), abs(x + 1))
        for y in odd:
            ny = 0 if (y - 1) <= 0 <= (y + 1) else min(abs(y - 1), abs(y + 1))
            if nx * nx + ny * ny <= two_m * two_m:
                out.append(complex(int(x), int(y)))
    return np.array(out, dtype=complex)


def net_size(r: int, M: int) -> int:
    return r * len(disc_cells(M)) ** (r - 1)


def box_net(r: int, M: int) -> np.ndarray:
    """All net rays as an (n, r) complex array of Gaussian integers (scale 2M).

    Chart j has u_j = 2M.  Duplicates across charts are kept (they are harmless for the LP and
    for the bound).
    """
    if r < 2:
        raise ValueError("box_net needs r >= 2")
    cells = disc_cells(M)
    k = len(cells)
    n_chart = k ** (r - 1)
    rays = np.empty((r * n_chart, r), dtype=complex)
    # all (r-1)-tuples of cells
    idx = np.indices((k,) * (r - 1)).reshape(r - 1, -1).T  # (n_chart, r-1)
    others = cells[idx]  # (n_chart, r-1)
    for j in range(r):
        block = rays[j * n_chart : (j + 1) * n_chart]
        cols = [c for c in range(r) if c != j]
        block[:, j] = 2 * M
        block[:, cols] = others
    return rays


def covering_h2_bound(r: int, M: int, n_ratio: Fraction = Fraction(1)) -> Fraction:
    """Exact rational upper bound on h^2: (n_max/n_min) * (r-1) / (2 M^2)."""
    return Fraction(n_ratio) * Fraction(r - 1, 2 * M * M)


def choose_M(r: int, h: float, n_ratio: float = 1.0) -> int:
    """Least M with sqrt(covering_h2_bound) <= h."""
    m = max(1, math.ceil(math.sqrt(n_ratio * (r - 1) / 2.0) / h))
    while covering_h2_bound(r, m, Fraction(n_ratio)) > Fraction(h) ** 2:
        m += 1
    while m > 1 and covering_h2_bound(r, m - 1, Fraction(n_ratio)) <= Fraction(h) ** 2:
        m -= 1
    return m


def M_for_budget(r: int, n_rays: int) -> int:
    """Largest M whose net has at most n_rays rays (at least 1)."""
    m = 1
    while net_size(r, m + 1) <= n_rays:
        m += 1
        if m > 4096:
            break
    return m


def nearest_dist(net_unit: np.ndarray, z: np.ndarray) -> np.ndarray:
    """Numerical distances of unit rays z (n, r) to the nearest unit net ray (numerical helper)."""
    best = np.full(len(z), np.inf)
    for s in range(0, len(net_unit), 4096):
        ov = np.abs(z.conj() @ net_unit[s : s + 4096].T) ** 2
        d = np.sqrt(np.clip(1 - ov.max(axis=1), 0, None))
        best = np.minimum(best, d)
    return best


__all__ = [
    "disc_cells",
    "net_size",
    "box_net",
    "covering_h2_bound",
    "choose_M",
    "M_for_budget",
    "nearest_dist",
]

