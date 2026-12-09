"""Rigorous lower-supporting-plane verifier on the unit circle.

Question:
    Given a cost function f(theta) and a candidate affine plane
    y(theta) = a + b_z cos(theta) + b_x sin(theta) on the unit circle, compute
    a rigorous lower bound on min_{theta in [0, 2*pi)} (f(theta) - y(theta))
    and locate the worst violating angle using adaptive interval branch-and-bound.

Command (smoke check):
    bin/light -- .venv/bin/python src/rebit-neon/verify.py
"""

from __future__ import annotations

from dataclasses import dataclass
import math

import numpy as np

from costs import BENCHMARK_COSTS, TWO_PI, CostFunction


@dataclass(frozen=True)
class Plane:
    """Affine function y(theta) = a + b_z * cos(theta) + b_x * sin(theta)."""

    a: float
    b_z: float
    b_x: float

    def eval_circle(self, theta: np.ndarray) -> np.ndarray:
        th = np.asarray(theta, dtype=np.float64)
        return self.a + self.b_z * np.cos(th) + self.b_x * np.sin(th)

    def deriv_circle(self, theta: np.ndarray) -> np.ndarray:
        th = np.asarray(theta, dtype=np.float64)
        return -self.b_z * np.sin(th) + self.b_x * np.cos(th)

    def eval_point(self, z: float, x: float) -> float:
        return self.a + self.b_z * z + self.b_x * x

    @property
    def b_norm(self) -> float:
        return math.hypot(self.b_z, self.b_x)


@dataclass(frozen=True)
class VerificationResult:
    """Result of certifying min_{theta in [0, 2*pi)} (f(theta) - y(theta))."""

    lower_bound: float
    upper_bound: float
    argmin_theta: float
    rounds: int
    total_intervals_checked: int
    converged: bool


def _interval_lower_bounds(
    cost: CostFunction,
    plane: Plane,
    u: np.ndarray,
    v: np.ndarray,
    gu: np.ndarray,
    gv: np.ndarray,
) -> np.ndarray:
    """Compute rigorous lower bounds on min_{theta in [u, v]} (f(theta) - y(theta))."""
    b_norm = plane.b_norm
    d2_lo = cost.d2f_lower_on_interval(u, v) - b_norm
    d2_hi = cost.d2f_upper_on_interval(u, v) + b_norm

    lb = np.full_like(u, -np.inf, dtype=np.float64)
    h = v - u

    # Branch 1: proved convex on [u, v] (d2g >= 0).
    conv_mask = d2_lo >= 0.0
    if np.any(conv_mask):
        uc = u[conv_mask]
        vc = v[conv_mask]
        hc = h[conv_mask]
        guc = gu[conv_mask]
        gvc = gv[conv_mask]
        dgu = cost.df(uc) - plane.deriv_circle(uc)
        dgv = cost.df(vc) - plane.deriv_circle(vc)

        lbc = np.minimum(guc, gvc)
        # If dgu >= 0, convex function increases from u -> exact min is g(u).
        inc = dgu >= 0.0
        lbc = np.where(inc, guc, lbc)
        # If dgv <= 0, convex function decreases to v -> exact min is g(v).
        dec = (~inc) & (dgv <= 0.0)
        lbc = np.where(dec, gvc, lbc)
        # Interior minimum: tangent intersection lower bound.
        mid = (~inc) & (~dec)
        if np.any(mid):
            denom = dgu[mid] - dgv[mid]  # strictly < 0
            # Intersection t - u = (g(v) - g(u) - g'(v) * h) / (g'(u) - g'(v))
            dt = (gvc[mid] - guc[mid] - dgv[mid] * hc[mid]) / denom
            dt = np.clip(dt, 0.0, hc[mid])
            val_u = guc[mid] + dgu[mid] * dt
            val_v = gvc[mid] + dgv[mid] * (dt - hc[mid])
            # Taking min of the two tangent values guarantees validity even with fp roundoff.
            lbc_mid = np.minimum(val_u, val_v)
            lbc[mid] = np.minimum(lbc[mid], lbc_mid)
        lb[conv_mask] = lbc

    # Branch 2: finite curvature upper bound K = max(0, d2g_hi).
    quad_mask = (~conv_mask) & np.isfinite(d2_hi)
    if np.any(quad_mask):
        hq = h[quad_mask]
        guq = gu[quad_mask]
        gvq = gv[quad_mask]
        K = np.maximum(0.0, d2_hi[quad_mask])
        lbq = np.minimum(guq, gvq)
        pos_k = (K > 0.0) & (hq > 0.0)
        if np.any(pos_k):
            kp = K[pos_k]
            hp = hq[pos_k]
            gup = guq[pos_k]
            gvp = gvq[pos_k]
            slope = (gvp - gup) / hp
            s_star = 0.5 * hp - slope / kp
            interior = (s_star > 0.0) & (s_star < hp)
            q_min = np.minimum(gup, gvp)
            if np.any(interior):
                # q(s*) = g(u) - 0.5 * K * s*^2  (wait: check formula!)
                # q(s) = g(u) + (slope - 0.5*K*h)*s + 0.5*K*s^2
                # At s* = -(slope - 0.5*K*h)/K = 0.5*h - slope/K:
                # q(s*) = g(u) - 0.5*K*s*^2.
                q_int = gup[interior] - 0.5 * kp[interior] * (s_star[interior] ** 2)
                q_min[interior] = np.minimum(q_min[interior], q_int)
            lbq[pos_k] = q_min
        lb[quad_mask] = lbq

    return lb


def verify_supporting_plane(
    cost: CostFunction,
    plane: Plane,
    *,
    n_init: int = 512,
    cert_tol: float = 1e-13,
    max_rounds: int = 45,
    max_active: int = 8192,
    stop_if_violation_below: float | None = None,
) -> VerificationResult:
    """Compute a rigorous lower bound on min_{theta in [0, 2*pi)} (f(theta) - y(theta)).

    Uses adaptive interval branch-and-bound with exact interval bounds on f''(theta).
    If stop_if_violation_below is provided (negative float), stops early once a point
    with g(theta) < stop_if_violation_below is found.
    """
    if n_init < 8:
        raise ValueError(f"n_init must be >= 8, got {n_init}")
    if cert_tol <= 0.0:
        raise ValueError(f"cert_tol must be > 0, got {cert_tol}")

    # Build initial partition of [0, 2*pi], ensuring all special_angles are exact nodes.
    nodes = np.linspace(0.0, TWO_PI, n_init + 1, dtype=np.float64)
    if cost.special_angles:
        extra = [a % TWO_PI for a in cost.special_angles]
        nodes = np.unique(np.concatenate([nodes, np.array(extra, dtype=np.float64)]))
    u = nodes[:-1].copy()
    v = nodes[1:].copy()

    gu = cost.f(u) - plane.eval_circle(u)
    gv = cost.f(v) - plane.eval_circle(v)

    idx_u = int(np.argmin(gu))
    idx_v = int(np.argmin(gv))
    if gu[idx_u] <= gv[idx_v]:
        ub = float(gu[idx_u])
        argmin_theta = float(u[idx_u])
    else:
        ub = float(gv[idx_v])
        argmin_theta = float(v[idx_v])

    discarded_lb = math.inf
    total_checked = 0
    rounds = 0
    converged = False

    for rounds in range(1, max_rounds + 1):
        total_checked += len(u)
        lb = _interval_lower_bounds(cost, plane, u, v, gu, gv)
        current_min_lb = float(np.min(lb))
        global_lb = min(discarded_lb, current_min_lb)

        if stop_if_violation_below is not None and ub < stop_if_violation_below:
            return VerificationResult(
                lower_bound=global_lb,
                upper_bound=ub,
                argmin_theta=argmin_theta % TWO_PI,
                rounds=rounds,
                total_intervals_checked=total_checked,
                converged=False,
            )

        if ub - global_lb <= cert_tol:
            converged = True
            return VerificationResult(
                lower_bound=global_lb,
                upper_bound=ub,
                argmin_theta=argmin_theta % TWO_PI,
                rounds=rounds,
                total_intervals_checked=total_checked,
                converged=True,
            )

        # Keep only intervals that could contain a value below (ub - cert_tol).
        keep = lb < (ub - cert_tol)
        if np.any(~keep):
            discarded_lb = min(discarded_lb, float(np.min(lb[~keep])))
        if not np.any(keep):
            converged = True
            return VerificationResult(
                lower_bound=discarded_lb,
                upper_bound=ub,
                argmin_theta=argmin_theta % TWO_PI,
                rounds=rounds,
                total_intervals_checked=total_checked,
                converged=True,
            )

        u_k = u[keep]
        v_k = v[keep]
        gu_k = gu[keep]
        gv_k = gv[keep]

        # Guard against excessive active intervals (e.g., flat degeneracy).
        if len(u_k) * 2 > max_active:
            # Keep the worst intervals and account for the rest in discarded_lb.
            order = np.argsort(lb[keep])
            take = order[: max_active // 2]
            drop = order[max_active // 2 :]
            if len(drop) > 0:
                discarded_lb = min(discarded_lb, float(np.min(lb[keep][drop])))
            u_k = u_k[take]
            v_k = v_k[take]
            gu_k = gu_k[take]
            gv_k = gv_k[take]

        mid = 0.5 * (u_k + v_k)
        # Stop if intervals have hit floating-point resolution.
        if np.all((mid == u_k) | (mid == v_k)):
            return VerificationResult(
                lower_bound=min(discarded_lb, float(np.min(lb[keep]))),
                upper_bound=ub,
                argmin_theta=argmin_theta % TWO_PI,
                rounds=rounds,
                total_intervals_checked=total_checked,
                converged=(ub - min(discarded_lb, float(np.min(lb[keep]))) <= 10.0 * cert_tol),
            )

        gmid = cost.f(mid) - plane.eval_circle(mid)
        m_idx = int(np.argmin(gmid))
        if gmid[m_idx] < ub:
            ub = float(gmid[m_idx])
            argmin_theta = float(mid[m_idx])

        u = np.concatenate([u_k, mid])
        v = np.concatenate([mid, v_k])
        gu = np.concatenate([gu_k, gmid])
        gv = np.concatenate([gmid, gv_k])

    lb = _interval_lower_bounds(cost, plane, u, v, gu, gv)
    global_lb = min(discarded_lb, float(np.min(lb)))
    return VerificationResult(
        lower_bound=global_lb,
        upper_bound=ub,
        argmin_theta=argmin_theta % TWO_PI,
        rounds=rounds,
        total_intervals_checked=total_checked,
        converged=(ub - global_lb <= cert_tol),
    )


if __name__ == "__main__":
    # Smoke test: check exact supporting planes for sq, c3, c4, ent.
    checks = [
        ("sq", Plane(a=0.0, b_z=0.0, b_x=0.0)),
        ("c3", Plane(a=-1.0, b_z=0.0, b_x=0.0)),
        ("c4", Plane(a=-1.0, b_z=0.0, b_x=0.0)),
        ("ent", Plane(a=0.0, b_z=0.0, b_x=0.0)),
    ]
    for key, pl in checks:
        res = verify_supporting_plane(BENCHMARK_COSTS[key], pl)
        print(
            f"{key:4s}: lb={res.lower_bound:+.3e}, ub={res.upper_bound:+.3e}, "
            f"argmin={res.argmin_theta:.6f}, rounds={res.rounds}, "
            f"checked={res.total_intervals_checked}, conv={res.converged}"
        )
