"""Cost functions on the unit circle for the rebit convex roof.

Question:
    Define the five benchmark cost functions f(theta) on the unit circle
    (sq, c3, c4, q4, ent) together with their exact derivatives and rigorous
    second-derivative bounds on intervals, without using any closed formula
    for their convex roofs.

Command (smoke check):
    bin/light -- .venv/bin/python src/rebit-neon/costs.py
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Callable

import numpy as np

TWO_PI = 2.0 * math.pi
LN2 = math.log(2.0)
INV_LN2 = 1.0 / LN2


@dataclass(frozen=True)
class CostFunction:
    """A C^1 real cost function on the circle S^1 = R / (2*pi*Z).

    Attributes:
        key: Short identifier (e.g. 'sq', 'c3', 'c4', 'q4', 'ent').
        description: Human-readable mathematical expression.
        f: Vectorized evaluator f(theta).
        df: Vectorized first derivative f'(theta).
        d2f: Vectorized second derivative f''(theta) (may return +inf at
            isolated convex cusps such as theta in {0, pi} for 'ent').
        d2f_upper_on_interval: Given arrays (a, b) with a < b, returns an
            array of rigorous upper bounds on sup_{theta in [a, b]} f''(theta)
            (may be +inf if an interval contains a +inf cusp).
        d2f_lower_on_interval: Given arrays (a, b) with a < b, returns an
            array of rigorous lower bounds on inf_{theta in [a, b]} f''(theta).
        special_angles: Tuple of angles in [0, 2*pi) where f'' is singular or
            that should always be included as grid boundaries in verification.
    """

    key: str
    description: str
    f: Callable[[np.ndarray], np.ndarray]
    df: Callable[[np.ndarray], np.ndarray]
    d2f: Callable[[np.ndarray], np.ndarray]
    d2f_upper_on_interval: Callable[[np.ndarray, np.ndarray], np.ndarray]
    d2f_lower_on_interval: Callable[[np.ndarray, np.ndarray], np.ndarray]
    special_angles: tuple[float, ...] = ()


def make_trig_poly_cost(
    key: str,
    description: str,
    a0: float,
    cos_coeffs: dict[int, float],
    sin_coeffs: dict[int, float],
) -> CostFunction:
    """Construct a CostFunction for a finite trigonometric polynomial.

    f(theta) = a0 + sum_{n >= 1} (a_n cos(n theta) + b_n sin(n theta)).
    """
    freqs = sorted(set(cos_coeffs.keys()) | set(sin_coeffs.keys()))
    for n in freqs:
        if not isinstance(n, int) or n < 1:
            raise ValueError(f"Fourier frequency must be a positive integer, got {n!r}")

    ns = np.array(freqs, dtype=np.float64)
    a_arr = np.array([cos_coeffs.get(n, 0.0) for n in freqs], dtype=np.float64)
    b_arr = np.array([sin_coeffs.get(n, 0.0) for n in freqs], dtype=np.float64)

    # Rigorous uniform bound on |f''(theta)|: sum_n n^2 * sqrt(a_n^2 + b_n^2).
    m2_bound = float(np.sum((ns ** 2) * np.hypot(a_arr, b_arr)))

    def f(theta: np.ndarray) -> np.ndarray:
        th = np.asarray(theta, dtype=np.float64)
        out = np.full_like(th, a0, dtype=np.float64)
        for n, an, bn in zip(freqs, a_arr, b_arr):
            nt = n * th
            if an != 0.0:
                out = out + an * np.cos(nt)
            if bn != 0.0:
                out = out + bn * np.sin(nt)
        return out

    def df(theta: np.ndarray) -> np.ndarray:
        th = np.asarray(theta, dtype=np.float64)
        out = np.zeros_like(th, dtype=np.float64)
        for n, an, bn in zip(freqs, a_arr, b_arr):
            nt = n * th
            if an != 0.0:
                out = out - (n * an) * np.sin(nt)
            if bn != 0.0:
                out = out + (n * bn) * np.cos(nt)
        return out

    def d2f(theta: np.ndarray) -> np.ndarray:
        th = np.asarray(theta, dtype=np.float64)
        out = np.zeros_like(th, dtype=np.float64)
        for n, an, bn in zip(freqs, a_arr, b_arr):
            nt = n * th
            n2 = float(n * n)
            if an != 0.0:
                out = out - (n2 * an) * np.cos(nt)
            if bn != 0.0:
                out = out - (n2 * bn) * np.sin(nt)
        return out

    def d2f_upper(a: np.ndarray, b: np.ndarray) -> np.ndarray:
        return np.full(np.broadcast(a, b).shape, m2_bound, dtype=np.float64)

    def d2f_lower(a: np.ndarray, b: np.ndarray) -> np.ndarray:
        return np.full(np.broadcast(a, b).shape, -m2_bound, dtype=np.float64)

    return CostFunction(
        key=key,
        description=description,
        f=f,
        df=df,
        d2f=d2f,
        d2f_upper_on_interval=d2f_upper,
        d2f_lower_on_interval=d2f_lower,
        special_angles=(),
    )


def _ent_f(theta: np.ndarray) -> np.ndarray:
    """h_2((1 + cos theta)/2) = h_2(cos^2(theta/2)), cancellation-free."""
    th = np.asarray(theta, dtype=np.float64)
    half = 0.5 * th
    c2 = np.cos(half) ** 2
    s2 = np.sin(half) ** 2
    out = np.zeros_like(th, dtype=np.float64)
    # Use log2 on strictly positive entries; 0 * log2(0) = 0.
    mc = c2 > 0.0
    ms = s2 > 0.0
    out[mc] -= c2[mc] * np.log2(c2[mc])
    out[ms] -= s2[ms] * np.log2(s2[ms])
    return out


def _ent_df(theta: np.ndarray) -> np.ndarray:
    """f'(theta) = -sin(theta) * log2(|tan(theta/2)|), continuous at 0 and pi."""
    th = np.asarray(theta, dtype=np.float64)
    half = 0.5 * th
    c = np.cos(half)
    s = np.sin(half)
    ac = np.abs(c)
    as_ = np.abs(s)
    out = np.zeros_like(th, dtype=np.float64)
    # Only nonzero where both |c| > 0 and |s| > 0; at 0 and pi the limit is 0.
    mask = (ac > 0.0) & (as_ > 0.0)
    if np.any(mask):
        # 2 * c * s * log2(|c| / |s|) = -sin(theta) * log2(|tan(theta/2)|)
        out[mask] = 2.0 * c[mask] * s[mask] * (np.log2(ac[mask]) - np.log2(as_[mask]))
    return out


def _ent_d2f_from_dist(d: np.ndarray) -> np.ndarray:
    """Exact f''(d) for d in [0, pi/2], strictly decreasing from +inf to -1/ln 2."""
    d_arr = np.asarray(d, dtype=np.float64)
    out = np.full_like(d_arr, np.inf, dtype=np.float64)
    mask = d_arr > 0.0
    if np.any(mask):
        dm = d_arr[mask]
        # At d = pi/2, cos(d) = 0 and tan(d/2) = 1 -> -1/ln(2).
        out[mask] = -np.cos(dm) * np.log2(np.tan(0.5 * dm)) - INV_LN2
    return out


def _ent_dist_to_pi_Z(theta: np.ndarray) -> np.ndarray:
    """Distance from theta to pi*Z, in [0, pi/2]."""
    rem = np.mod(theta, math.pi)
    return np.minimum(rem, math.pi - rem)


def _ent_d2f(theta: np.ndarray) -> np.ndarray:
    """f''(theta) = -cos(theta) * log2(|tan(theta/2)|) - 1/ln(2)."""
    th = np.asarray(theta, dtype=np.float64)
    return _ent_d2f_from_dist(_ent_dist_to_pi_Z(th))


def _ent_interval_dist_bounds(a: np.ndarray, b: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Rigorous (d_min, d_max) of dist(theta, pi*Z) on each interval [a, b]."""
    a_arr, b_arr = np.broadcast_arrays(
        np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
    )
    if np.any(b_arr < a_arr):
        raise ValueError("Interval endpoints must satisfy a <= b")

    da = _ent_dist_to_pi_Z(a_arr)
    db = _ent_dist_to_pi_Z(b_arr)

    # Check whether [a, b] contains a multiple of pi (where dist = 0)
    k_zero = np.ceil(a_arr / math.pi)
    has_zero = (k_zero * math.pi) <= b_arr
    d_min = np.where(has_zero, 0.0, np.minimum(da, db))

    # Check whether [a, b] contains pi/2 + k*pi (where dist = pi/2)
    k_half = np.ceil((a_arr - 0.5 * math.pi) / math.pi)
    has_half = (0.5 * math.pi + k_half * math.pi) <= b_arr
    d_max = np.where(has_half, 0.5 * math.pi, np.maximum(da, db))

    return d_min, d_max


def _ent_d2f_upper(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    d_min, _ = _ent_interval_dist_bounds(a, b)
    return _ent_d2f_from_dist(d_min)


def _ent_d2f_lower(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    _, d_max = _ent_interval_dist_bounds(a, b)
    return _ent_d2f_from_dist(d_max)


def build_benchmark_costs() -> dict[str, CostFunction]:
    """Return the five specification benchmark cost functions."""
    sq = make_trig_poly_cost(
        key="sq",
        description="cos^2(theta) = 1/2 + (1/2) cos(2 theta)",
        a0=0.5,
        cos_coeffs={2: 0.5},
        sin_coeffs={},
    )
    c3 = make_trig_poly_cost(
        key="c3",
        description="cos(3 theta)",
        a0=0.0,
        cos_coeffs={3: 1.0},
        sin_coeffs={},
    )
    c4 = make_trig_poly_cost(
        key="c4",
        description="cos(4 theta)",
        a0=0.0,
        cos_coeffs={4: 1.0},
        sin_coeffs={},
    )
    q4 = make_trig_poly_cost(
        key="q4",
        description=(
            "0.1 cos(t) + 0.4 cos(2t) + 0.3 sin(2t) + 0.5 cos(3t) "
            "- 0.2 sin(3t) + 0.6 cos(4t) + 0.25 sin(4t)"
        ),
        a0=0.0,
        cos_coeffs={1: 0.1, 2: 0.4, 3: 0.5, 4: 0.6},
        sin_coeffs={2: 0.3, 3: -0.2, 4: 0.25},
    )
    ent = CostFunction(
        key="ent",
        description="h_2((1 + cos(theta))/2)",
        f=_ent_f,
        df=_ent_df,
        d2f=_ent_d2f,
        d2f_upper_on_interval=_ent_d2f_upper,
        d2f_lower_on_interval=_ent_d2f_lower,
        special_angles=(0.0, math.pi),
    )
    return {"sq": sq, "c3": c3, "c4": c4, "q4": q4, "ent": ent}


BENCHMARK_COSTS: dict[str, CostFunction] = build_benchmark_costs()


if __name__ == "__main__":
    th = np.linspace(0.0, TWO_PI, 17)
    for k, cost in BENCHMARK_COSTS.items():
        vals = cost.f(th)
        print(f"{k:4s}: min={vals.min():+.6f}, max={vals.max():+.6f} | {cost.description}")
