"""Geometric curve solver for the rebit convex roof.

Question:
    Compute the rebit convex roof R_f(m) as the lower boundary of the convex
    hull of the 3D space curve theta -> (cos theta, sin theta, f(theta)) using
    only chord (2-atom) and triangle (3-atom) geometry with coarse global
    search, continuous angle refinement, and rigorous supporting-plane
    certification (no convex-hull library, no LP/SDP/general optimiser).

Command (smoke check):
    bin/light -- .venv/bin/python src/rebit-neon/solver.py
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Sequence

import numpy as np
from scipy.optimize import brentq

from costs import BENCHMARK_COSTS, TWO_PI, CostFunction
from verify import Plane, VerificationResult, verify_supporting_plane

GOLDEN_RATIO = 0.5 * (math.sqrt(5.0) - 1.0)
BOUNDARY_TOL = 1e-12
STRICT_BOUNDARY_EPS = 1e-15
WEIGHT_DROP_TOL = 1e-9


@dataclass(frozen=True)
class RoofSolution:
    """Result of solving for R_f(m) at a single Bloch number m = z + i*x."""

    m: complex
    roof: float
    err_est: float
    atoms: tuple[tuple[float, float], ...]  # sorted (angle in [0, 2*pi), weight)
    plane: Plane | None
    verification: VerificationResult | None
    regime: str  # 'boundary', 'chord', or 'triangle'


def _wrap_angle(theta: float) -> float:
    """Wrap an angle strictly into [0, 2*pi)."""
    val = math.fmod(theta, TWO_PI)
    if val < 0.0:
        val += TWO_PI
    if val >= TWO_PI or abs(val - TWO_PI) < 1e-15:
        val = 0.0
    return val


def _clean_atoms(
    angles: Sequence[float],
    weights: Sequence[float],
    drop_tol: float = WEIGHT_DROP_TOL,
) -> tuple[tuple[float, float], ...]:
    """Wrap angles into [0, 2*pi), merge near-duplicates, drop tiny weights, normalize."""
    pairs = [(_wrap_angle(float(th)), float(w)) for th, w in zip(angles, weights) if w > drop_tol]
    if not pairs:
        # Fallback: keep largest weight
        idx = int(np.argmax(weights))
        pairs = [(_wrap_angle(float(angles[idx])), 1.0)]

    pairs.sort(key=lambda pair: pair[0])

    # Merge any atoms that are numerically identical on the circle (within 1e-9 rad).
    merged: list[tuple[float, float]] = []
    for th, w in pairs:
        if merged and abs(th - merged[-1][0]) < 1e-9:
            th0, w0 = merged[-1]
            wt = w0 + w
            merged[-1] = ((th0 * w0 + th * w) / wt, wt)
        else:
            merged.append((th, w))
    # Also check wrap-around merge between last (near 2*pi) and first (near 0).
    if len(merged) >= 2 and (TWO_PI - merged[-1][0] + merged[0][0]) < 1e-9:
        th0, w0 = merged[0]
        th1, w1 = merged.pop()
        wt = w0 + w1
        # Circular mean near 0
        avg = _wrap_angle((th0 * w0 + (th1 - TWO_PI) * w1) / wt)
        merged[0] = (avg, wt)
        merged.sort(key=lambda pair: pair[0])

    total_w = sum(w for _, w in merged)
    return tuple((_wrap_angle(th), w / total_w) for th, w in merged)


def _chord_geometry(
    z0: float, x0: float, alpha: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """For chord direction angle(s) alpha in [0, pi), compute endpoints and weights.

    Returns (theta1, theta2, p1, p2, d, q) where:
      - e^{i*theta1}, e^{i*theta2} are the intersections of m + t*e^{i*alpha} with S^1
      - p1 * e^{i*theta1} + p2 * e^{i*theta2} = m, p1 + p2 = 1, p1, p2 > 0
      - d = Im(m * e^{-i*alpha}), q = sqrt(1 - d^2).
    """
    al = np.asarray(alpha, dtype=np.float64)
    c = np.cos(al)
    s = np.sin(al)
    s0 = z0 * c + x0 * s
    d = x0 * c - z0 * s
    d_clip = np.clip(d, -1.0, 1.0)
    q = np.sqrt(np.maximum(1e-30, 1.0 - d_clip * d_clip))
    beta = np.arcsin(d_clip)
    th1 = np.mod(al + beta, TWO_PI)
    th2 = np.mod(al + math.pi - beta, TWO_PI)
    ratio = s0 / q
    p1 = np.clip(0.5 + 0.5 * ratio, 0.0, 1.0)
    p2 = np.clip(0.5 - 0.5 * ratio, 0.0, 1.0)
    return th1, th2, p1, p2, d_clip, q


def _chord_height_and_deriv(
    cost: CostFunction, z0: float, x0: float, alpha: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """Evaluate chord height H(alpha) and derivative H'(alpha)."""
    th1, th2, p1, p2, d, q = _chord_geometry(z0, x0, alpha)
    f1 = cost.f(th1)
    f2 = cost.f(th2)
    df1 = cost.df(th1)
    df2 = cost.df(th2)
    H = p1 * f1 + p2 * f2
    dH = 2.0 * p1 * p2 * (df1 + df2 + (d / q) * (f1 - f2))
    return H, dH


def _golden_section_min(
    fn, a: float, b: float, n_iter: int = 64
) -> tuple[float, float]:
    """Minimize scalar function fn on [a, b] via golden-section search."""
    x1 = b - GOLDEN_RATIO * (b - a)
    x2 = a + GOLDEN_RATIO * (b - a)
    f1 = float(fn(x1))
    f2 = float(fn(x2))
    for _ in range(n_iter):
        if b - a <= 1e-15 * (1.0 + abs(a) + abs(b)):
            break
        if f1 < f2:
            b = x2
            x2 = x1
            f2 = f1
            x1 = b - GOLDEN_RATIO * (b - a)
            f1 = float(fn(x1))
        else:
            a = x1
            x1 = x2
            f1 = f2
            x2 = a + GOLDEN_RATIO * (b - a)
            f2 = float(fn(x2))
    if f1 <= f2:
        return x1, f1
    return x2, f2


def _bitangent_plane_from_chord(cost: CostFunction, th1: float, th2: float) -> Plane:
    """Build the plane y(theta) = a + b_z cos(theta) + b_x sin(theta) bitangent at (th1, th2)."""
    # Choose half-difference delta in (0, pi) so sin(delta) > 0.
    diff = (th1 - th2) % TWO_PI
    if diff < 1e-14 or (TWO_PI - diff) < 1e-14:
        raise ValueError("Chord endpoints are coincident")
    delta = 0.5 * diff
    th0 = th2 + delta  # so th1 == th0 + delta, th2 == th0 - delta (mod 2*pi)
    f1 = float(cost.f(np.array(th1)))
    f2 = float(cost.f(np.array(th2)))
    df1 = float(cost.df(np.array(th1)))
    df2 = float(cost.df(np.array(th2)))

    sin_d = math.sin(delta)
    cos_d = math.cos(delta)
    b2_rot = (f1 - f2) / (2.0 * sin_d)
    b1_rot = (df2 - df1) / (2.0 * sin_d)
    a = 0.5 * (f1 + f2) - b1_rot * cos_d

    c0 = math.cos(th0)
    s0 = math.sin(th0)
    b_z = b1_rot * c0 - b2_rot * s0
    b_x = b1_rot * s0 + b2_rot * c0
    return Plane(a=a, b_z=b_z, b_x=b_x)


def _solve_best_chord(
    cost: CostFunction,
    z0: float,
    x0: float,
    n_alpha: int = 512,
) -> tuple[float, tuple[float, float], tuple[float, float], Plane]:
    """Global search + local refinement over all chords through m = (z0, x0)."""
    alphas = np.linspace(0.0, math.pi, n_alpha, endpoint=False, dtype=np.float64)
    step = math.pi / n_alpha
    H_vals, dH_vals = _chord_height_and_deriv(cost, z0, x0, alphas)

    # Collect candidate brackets: all discrete local minima of H and upward crossings of dH.
    prev_H = np.roll(H_vals, 1)
    next_H = np.roll(H_vals, -1)
    is_local_min = (H_vals <= prev_H) & (H_vals <= next_H)
    next_dH = np.roll(dH_vals, -1)
    is_up_cross = (dH_vals <= 0.0) & (next_dH >= 0.0)

    cand_indices = np.where(is_local_min | is_up_cross)[0]
    if len(cand_indices) == 0:
        cand_indices = np.array([int(np.argmin(H_vals))])

    def scalar_H(al: float) -> float:
        h, _ = _chord_height_and_deriv(cost, z0, x0, np.array(al, dtype=np.float64))
        return float(h)

    def scalar_dH(al: float) -> float:
        _, dh = _chord_height_and_deriv(cost, z0, x0, np.array(al, dtype=np.float64))
        return float(dh)

    best_H = math.inf
    best_alpha = float(alphas[int(np.argmin(H_vals))])

    for idx in cand_indices:
        al_c = float(alphas[idx])
        al_l = al_c - step
        al_r = al_c + step

        # First try exact root finding on H'(alpha) = 0 on the sub-brackets.
        refined: list[float] = []
        dh_l = scalar_dH(al_l)
        dh_c = float(dH_vals[idx])
        dh_r = scalar_dH(al_r)

        if dh_l <= 0.0 <= dh_c:
            try:
                refined.append(float(brentq(scalar_dH, al_l, al_c, xtol=1e-14, rtol=1e-14)))
            except ValueError:
                pass
        if dh_c <= 0.0 <= dh_r:
            try:
                refined.append(float(brentq(scalar_dH, al_c, al_r, xtol=1e-14, rtol=1e-14)))
            except ValueError:
                pass

        for al_r_cand in refined:
            h_cand = scalar_H(al_r_cand)
            if h_cand < best_H:
                best_H = h_cand
                best_alpha = al_r_cand

        # Also run golden-section search on [al_l, al_r] as a derivative-free safeguard.
        al_gs, h_gs = _golden_section_min(scalar_H, al_l, al_r, n_iter=60)
        if h_gs < best_H:
            best_H = h_gs
            best_alpha = al_gs

    best_alpha = best_alpha % math.pi
    th1, th2, p1, p2, _, _ = _chord_geometry(z0, x0, np.array(best_alpha, dtype=np.float64))
    t1, t2 = _wrap_angle(float(th1)), _wrap_angle(float(th2))
    w1, w2 = float(p1), float(p2)
    plane = _bitangent_plane_from_chord(cost, t1, t2)
    h_final = w1 * float(cost.f(np.array(t1))) + w2 * float(cost.f(np.array(t2)))
    return h_final, (t1, t2), (w1, w2), plane


def _triangle_barycentric(
    z0: float, x0: float, th: tuple[float, float, float]
) -> tuple[tuple[float, float, float], float]:
    """Return barycentric weights (p1, p2, p3) of m=(z0, x0) and signed 2*area A."""
    z1, x1 = math.cos(th[0]), math.sin(th[0])
    z2, x2 = math.cos(th[1]), math.sin(th[1])
    z3, x3 = math.cos(th[2]), math.sin(th[2])

    a23 = (z2 - z0) * (x3 - x0) - (x2 - x0) * (z3 - z0)
    a31 = (z3 - z0) * (x1 - x0) - (x3 - x0) * (z1 - z0)
    a12 = (z1 - z0) * (x2 - x0) - (x1 - x0) * (z2 - z0)
    area2 = a23 + a31 + a12
    if abs(area2) < 1e-15:
        return (-1.0, -1.0, -1.0), area2
    return (a23 / area2, a31 / area2, a12 / area2), area2


def _plane_from_triangle(cost: CostFunction, th: tuple[float, float, float]) -> Plane | None:
    """Solve the 3x3 system for the plane interpolating f at (th1, th2, th3)."""
    th_arr = np.array(th, dtype=np.float64)
    mat = np.column_stack([np.ones(3, dtype=np.float64), np.cos(th_arr), np.sin(th_arr)])
    rhs = cost.f(th_arr)
    det = float(np.linalg.det(mat))
    if abs(det) < 1e-14:
        return None
    coeffs = np.linalg.solve(mat, rhs)
    return Plane(a=float(coeffs[0]), b_z=float(coeffs[1]), b_x=float(coeffs[2]))


def _swap_vertex_into_triangle(
    cost: CostFunction,
    z0: float,
    x0: float,
    th: tuple[float, float, float],
    th_new: float,
) -> tuple[tuple[float, float, float], tuple[float, float, float], float] | None:
    """Replace one vertex of th with th_new so m stays inside and height decreases."""
    th_new = _wrap_angle(th_new)
    f_vals = [float(cost.f(np.array(t))) for t in th]
    f_new = float(cost.f(np.array(th_new)))

    candidates = [
        ((th_new, th[1], th[2]), (f_new, f_vals[1], f_vals[2])),
        ((th[0], th_new, th[2]), (f_vals[0], f_new, f_vals[2])),
        ((th[0], th[1], th_new), (f_vals[0], f_vals[1], f_new)),
    ]

    best: tuple[tuple[float, float, float], tuple[float, float, float], float, float] | None = None
    for cand_th, cand_f in candidates:
        weights, area2 = _triangle_barycentric(z0, x0, cand_th)
        if abs(area2) < 1e-14:
            continue
        min_w = min(weights)
        if min_w < -1e-12:
            continue
        w_clamped = tuple(max(0.0, w) for w in weights)
        sw = sum(w_clamped)
        w_norm = (w_clamped[0] / sw, w_clamped[1] / sw, w_clamped[2] / sw)
        height = w_norm[0] * cand_f[0] + w_norm[1] * cand_f[1] + w_norm[2] * cand_f[2]
        if best is None or height < best[2] - 1e-14 or (
            abs(height - best[2]) <= 1e-14 and min_w > best[3]
        ):
            best = (cand_th, w_norm, height, min_w)

    if best is None:
        return None
    return best[0], best[1], best[2]


def _coarse_triangle_search(
    cost: CostFunction,
    z0: float,
    x0: float,
    n_grid: int = 1009,
    max_swaps: int = 200,
) -> tuple[tuple[float, float, float], tuple[float, float, float], float]:
    """Exact global search over all triangles on a G-point circle via geometric swapping."""
    phi = np.linspace(0.0, TWO_PI, n_grid, endpoint=False, dtype=np.float64)
    cos_phi = np.cos(phi)
    sin_phi = np.sin(phi)
    f_phi = cost.f(phi)

    # Initial triangle: 3 grid points spaced ~120 deg as seen from m = (z0, x0).
    psi = np.arctan2(sin_phi - x0, cos_phi - z0)
    targets = (0.0, TWO_PI / 3.0, -TWO_PI / 3.0)
    idx_list = []
    for tgt in targets:
        ang_dist = np.abs(np.arctan2(np.sin(psi - tgt), np.cos(psi - tgt)))
        idx_list.append(int(np.argmin(ang_dist)))
    tri_idx = (idx_list[0], idx_list[1], idx_list[2])
    tri_th = (float(phi[tri_idx[0]]), float(phi[tri_idx[1]]), float(phi[tri_idx[2]]))
    weights, _ = _triangle_barycentric(z0, x0, tri_th)
    height = (
        weights[0] * float(f_phi[tri_idx[0]])
        + weights[1] * float(f_phi[tri_idx[1]])
        + weights[2] * float(f_phi[tri_idx[2]])
    )

    visited: set[tuple[int, int, int]] = {tuple(sorted(tri_idx))}

    for _ in range(max_swaps):
        plane = _plane_from_triangle(cost, tri_th)
        if plane is None:
            break
        residuals = f_phi - (plane.a + plane.b_z * cos_phi + plane.b_x * sin_phi)
        j_best = int(np.argmin(residuals))
        if residuals[j_best] >= -1e-13:
            break

        # Evaluate the 3 vertex swaps directly with grid indices.
        best_swap = None
        for slot in range(3):
            cand_idx = list(tri_idx)
            cand_idx[slot] = j_best
            if len(set(cand_idx)) < 3:
                continue
            key = tuple(sorted(cand_idx))
            if key in visited:
                continue
            cand_th = (float(phi[cand_idx[0]]), float(phi[cand_idx[1]]), float(phi[cand_idx[2]]))
            w_cand, area2 = _triangle_barycentric(z0, x0, cand_th)
            if abs(area2) < 1e-14 or min(w_cand) < -1e-12:
                continue
            w_clamped = tuple(max(0.0, w) for w in w_cand)
            sw = sum(w_clamped)
            w_norm = (w_clamped[0] / sw, w_clamped[1] / sw, w_clamped[2] / sw)
            h_cand = (
                w_norm[0] * float(f_phi[cand_idx[0]])
                + w_norm[1] * float(f_phi[cand_idx[1]])
                + w_norm[2] * float(f_phi[cand_idx[2]])
            )
            if best_swap is None or h_cand < best_swap[3] - 1e-14 or (
                abs(h_cand - best_swap[3]) <= 1e-14 and min(w_cand) > best_swap[4]
            ):
                best_swap = (tuple(cand_idx), cand_th, w_norm, h_cand, min(w_cand))

        if best_swap is None:
            break

        tri_idx, tri_th, weights, height, _ = best_swap
        visited.add(tuple(sorted(tri_idx)))

    return tri_th, weights, height


def _circ_dist(a: float, b: float) -> float:
    d = abs((a - b) % TWO_PI)
    return min(d, TWO_PI - d)


def _local_min_residual(
    cost: CostFunction, plane: Plane, theta0: float, max_radius: float
) -> float:
    """Find local minimum of g(theta) = f(theta) - y(theta) near theta0."""
    def g(th: float) -> float:
        t = np.array(th, dtype=np.float64)
        return float(cost.f(t) - plane.eval_circle(t))

    def dg(th: float) -> float:
        t = np.array(th, dtype=np.float64)
        return float(cost.df(t) - plane.deriv_circle(t))

    dg0 = dg(theta0)
    if abs(dg0) < 1e-15:
        return _wrap_angle(theta0)

    # March in the descent direction to bracket a sign change of g'.
    direction = -1.0 if dg0 > 0.0 else 1.0
    step = min(1e-4, 0.1 * max_radius)
    prev_t = theta0
    prev_dg = dg0
    dist = 0.0
    bracket = None
    while dist < max_radius:
        next_dist = min(max_radius, dist + step)
        curr_t = theta0 + direction * next_dist
        curr_dg = dg(curr_t)
        if prev_dg * curr_dg <= 0.0:
            bracket = (min(prev_t, curr_t), max(prev_t, curr_t))
            break
        prev_t, prev_dg = curr_t, curr_dg
        dist = next_dist
        step *= 2.0

    best_t = theta0
    best_val = g(theta0)
    if bracket is not None:
        a, b = bracket
        try:
            root = float(brentq(dg, a, b, xtol=1e-15, rtol=1e-14))
            val = g(root)
            if val < best_val:
                best_t, best_val = root, val
        except ValueError:
            pass
        t_gs, v_gs = _golden_section_min(g, a, b, n_iter=60)
        if v_gs < best_val:
            best_t, best_val = t_gs, v_gs
    else:
        # Fallback: golden section on [theta0 - max_radius, theta0 + max_radius]
        t_gs, v_gs = _golden_section_min(g, theta0 - max_radius, theta0 + max_radius, n_iter=60)
        if v_gs < best_val:
            best_t, best_val = t_gs, v_gs

    return _wrap_angle(best_t)


def _refine_triangle(
    cost: CostFunction,
    z0: float,
    x0: float,
    th_init: tuple[float, float, float],
    max_iter: int = 30,
) -> tuple[tuple[float, float, float], tuple[float, float, float], float, Plane | None]:
    """Quadratically convergent tritangent refinement of a triangle containing m."""
    th = tuple(_wrap_angle(t) for t in th_init)
    weights, _ = _triangle_barycentric(z0, x0, th)
    f_cur = [float(cost.f(np.array(t))) for t in th]
    height = sum(w * fv for w, fv in zip(weights, f_cur))
    plane = _plane_from_triangle(cost, th)

    for _ in range(max_iter):
        plane = _plane_from_triangle(cost, th)
        if plane is None:
            break

        # Compute minimum separation between vertices so local searches don't collide.
        seps = [
            _circ_dist(th[0], th[1]),
            _circ_dist(th[1], th[2]),
            _circ_dist(th[2], th[0]),
        ]
        min_sep = min(seps)
        if min_sep < 1e-8:
            break
        max_rad = min(0.25, 0.4 * min_sep)

        new_th = tuple(_local_min_residual(cost, plane, th[k], max_rad) for k in range(3))
        move = max(_circ_dist(th[k], new_th[k]) for k in range(3))

        # Check if m stays inside the refined triangle.
        w_new, area2 = _triangle_barycentric(z0, x0, new_th)
        accepted = False
        if abs(area2) > 1e-14 and min(w_new) >= -1e-12:
            w_clamped = tuple(max(0.0, w) for w in w_new)
            sw = sum(w_clamped)
            w_norm = (w_clamped[0] / sw, w_clamped[1] / sw, w_clamped[2] / sw)
            f_new = [float(cost.f(np.array(t))) for t in new_th]
            h_new = sum(w * fv for w, fv in zip(w_norm, f_new))
            if h_new <= height + 1e-15:
                th = new_th
                weights = w_norm
                height = h_new
                accepted = True
        if not accepted:
            # Try damped steps toward new_th along the shortest circular arc.
            deltas = [
                math.atan2(math.sin(new_th[k] - th[k]), math.cos(new_th[k] - th[k]))
                for k in range(3)
            ]
            lam = 0.5
            for _ in range(12):
                cand = tuple(_wrap_angle(th[k] + lam * deltas[k]) for k in range(3))
                w_c, area2 = _triangle_barycentric(z0, x0, cand)
                if abs(area2) > 1e-14 and min(w_c) >= -1e-12:
                    w_clamped = tuple(max(0.0, w) for w in w_c)
                    sw = sum(w_clamped)
                    w_norm = (w_clamped[0] / sw, w_clamped[1] / sw, w_clamped[2] / sw)
                    f_c = [float(cost.f(np.array(t))) for t in cand]
                    h_c = sum(w * fv for w, fv in zip(w_norm, f_c))
                    if h_c <= height + 1e-15:
                        th = cand
                        weights = w_norm
                        height = h_c
                        accepted = True
                        break
                lam *= 0.5
        if not accepted or move < 1e-14:
            break

    plane = _plane_from_triangle(cost, th)
    return th, weights, height, plane


def solve_rebit_roof(
    cost: CostFunction,
    m: complex,
    *,
    n_alpha: int = 512,
    n_grid: int = 1009,
    cert_tol: float = 1e-13,
) -> RoofSolution:
    """Compute R_f(m) with an optimal ensemble and rigorous posterior error bound.

    Domain of validity:
        - cost: a valid CostFunction (C^1 on S^1 with valid d^2 f interval bounds).
        - m: finite complex number with |m| <= 1 (tolerance 1e-12 for unit circle roundoff).
    """
    if not (isinstance(m, (int, float, complex, np.number))):
        raise TypeError(f"m must be a complex number, got {type(m).__name__}")
    m_c = complex(m)
    z0, x0 = m_c.real, m_c.imag
    if not (math.isfinite(z0) and math.isfinite(x0)):
        raise ValueError(f"Bloch number m must be finite, got {m_c!r}")
    r = math.hypot(z0, x0)
    if r > 1.0 + BOUNDARY_TOL:
        raise ValueError(f"Bloch number m={m_c!r} lies outside the unit disc (|m|={r:.12g} > 1)")

    # Exact boundary case: |m| == 1.
    if r >= 1.0 - STRICT_BOUNDARY_EPS:
        phi = _wrap_angle(math.atan2(x0, z0))
        val = float(cost.f(np.array(phi, dtype=np.float64)))
        return RoofSolution(
            m=m_c,
            roof=val,
            err_est=0.0,
            atoms=((phi, 1.0),),
            plane=None,
            verification=None,
            regime="boundary",
        )

    # Stage 1a: Global + local search over all chords (2-atom ensembles) through m.
    h_chord, th_chord, w_chord, pl_chord = _solve_best_chord(cost, z0, x0, n_alpha=n_alpha)
    ver_chord = verify_supporting_plane(cost, pl_chord, cert_tol=cert_tol)

    plane_gap_chord = abs(h_chord - pl_chord.eval_point(z0, x0))
    fp_margin_chord = 1e-14 * (1.0 + abs(h_chord) + pl_chord.b_norm)
    err_chord = max(0.0, -ver_chord.lower_bound) + plane_gap_chord + fp_margin_chord

    if ver_chord.lower_bound >= -1e-11:
        return RoofSolution(
            m=m_c,
            roof=h_chord,
            err_est=err_chord,
            atoms=_clean_atoms(th_chord, w_chord),
            plane=pl_chord,
            verification=ver_chord,
            regime="chord",
        )

    # Stage 1b: Global search over triangles (3-atom ensembles) on a G-point circle.
    tri_th, tri_w, tri_h = _coarse_triangle_search(cost, z0, x0, n_grid=n_grid)

    # Stage 2: Continuous tritangent refinement + self-healing verification loop.
    tri_th, tri_w, tri_h, pl_tri = _refine_triangle(cost, z0, x0, tri_th)

    ver_tri: VerificationResult | None = None
    for _ in range(10):
        if pl_tri is None:
            break
        ver_tri = verify_supporting_plane(cost, pl_tri, cert_tol=cert_tol)
        if ver_tri.lower_bound >= -1e-11:
            break
        # Self-heal: insert the worst violating angle discovered by the verifier.
        swapped = _swap_vertex_into_triangle(cost, z0, x0, tri_th, ver_tri.argmin_theta)
        if swapped is None:
            break
        new_th, new_w, new_h = swapped
        if new_h >= tri_h - 1e-15:
            break
        tri_th, tri_w, tri_h, pl_tri = _refine_triangle(cost, z0, x0, new_th)

    # Pick the strictly better certified solution between chord and triangle.
    if pl_tri is not None and ver_tri is not None:
        plane_gap_tri = abs(tri_h - pl_tri.eval_point(z0, x0))
        fp_margin_tri = 1e-14 * (1.0 + abs(tri_h) + pl_tri.b_norm)
        err_tri = max(0.0, -ver_tri.lower_bound) + plane_gap_tri + fp_margin_tri

        if tri_h <= h_chord + 1e-14 or err_tri < err_chord:
            atoms_tri = _clean_atoms(tri_th, tri_w)
            regime = "chord" if len(atoms_tri) == 2 else "triangle"
            return RoofSolution(
                m=m_c,
                roof=tri_h,
                err_est=err_tri,
                atoms=atoms_tri,
                plane=pl_tri,
                verification=ver_tri,
                regime=regime,
            )

    return RoofSolution(
        m=m_c,
        roof=h_chord,
        err_est=err_chord,
        atoms=_clean_atoms(th_chord, w_chord),
        plane=pl_chord,
        verification=ver_chord,
        regime="chord",
    )


if __name__ == "__main__":
    test_points = [0.0 + 0.0j, 0.3 + 0.2j, 0.7 - 0.1j, 0.99 * np.exp(1j * 0.5)]
    for key, cost in BENCHMARK_COSTS.items():
        print(f"=== {key} ===")
        for m in test_points:
            sol = solve_rebit_roof(cost, m)
            atoms_str = ";".join(f"{th:.6f}:{w:.4f}" for th, w in sol.atoms)
            print(
                f"  m=({m.real:+.3f},{m.imag:+.3f}) roof={sol.roof:+.15f} "
                f"err={sol.err_est:.2e} [{sol.regime:8s}] {atoms_str}"
            )
