"""rebit: the convex roof of a cost on the circle of real qubit states (wave 4, core).

    import sys; sys.path.insert(0, "src"); import rebit
    rebit.roof("c3", 0.35 + 0.2j)            # R_f(m), best of the methods
    rebit.solve("c3", 0.35 + 0.2j)           # dict: value, bracket, ensemble, witness, per method
    rebit.ensemble("c3", m), rebit.witness("c3", m), rebit.tiling("c3"), rebit.curve("c3")

Conventions: explore/rebit/rebit.md §1.  See src/rebit/README.md.
"""
from __future__ import annotations

import warnings

import numpy as np

from .common import on_circle, Result, cluster_atoms, kkt_polish, mean_error, ensemble_cost, caratheodory, fejer_riesz, witness_gap, witness_poly_hat, TWO_PI
from .costs import COSTS, KEYS, Cost, Entropy, TrigPoly, check_m, get_cost
from .hull import solve_hull, tiling as _tiling
from .lp import solve_lp
from .sdp import solve_sdp

METHODS = {"sdp": solve_sdp, "lp": solve_lp, "hull": solve_hull}


def solve_method(cost, m, method, **kw) -> Result:
    """One method's Result ('sdp', 'lp' or 'hull')."""
    cost, m = get_cost(cost), check_m(m)
    if method not in METHODS:
        raise ValueError(f"unknown method {method!r}; known: {', '.join(METHODS)}")
    return METHODS[method](cost, m, **kw)


def _clean(cost, m, th, p, value):
    """The reported ensemble: atoms of the LP or hull that sit a hair apart (two samples on one
    contact point) are merged and the result put back on the optimality equations by Newton; kept
    only if its mean is m to 1e-12 and its cost is the value to 1e-12.  Else merged at 1e-7."""
    if not on_circle(m) and len(th) > 1:
        tc, pc = cluster_atoms(th, p, tol=1e-4)
        if len(tc) < len(th):
            t2, p2, _, _, ok = kkt_polish(cost, m, tc, pc)
            if ok and mean_error(t2, p2, m) < 1e-12 and abs(ensemble_cost(cost, t2, p2) - value) < 1e-12:
                return caratheodory(t2, p2)
    return cluster_atoms(th, p, tol=1e-7)


def solve(cost, m, methods=None):
    """All applicable methods and the best value.

    Returns a dict: value (smallest upper bound = cost of a real ensemble), lower (largest witness
    lower bound), err_est (value - lower, plus rounding), angles/weights (the ensemble attaining
    value, ≤ 3 atoms), a/b (the witness of the best lower bound), by_method {name: Result}."""
    cost, m = get_cost(cost), check_m(m)
    if methods is None:
        methods = ["lp", "hull"] if cost.fourier is None else ["sdp", "lp", "hull"]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")      # cvxpy "may be inaccurate": the bracket checks it
        rs = {k: solve_method(cost, m, k) for k in methods}
    ups = {k: r.upper for k, r in rs.items() if np.isfinite(r.upper) and r.mean_err < 1e-11}
    if on_circle(m):   # m is an extreme point of the disc: the only ensemble is the atom at arg m
        phi = float(np.angle(m)) % TWO_PI
        rs["boundary"] = Result("boundary", m, float(cost.f(np.array([phi]))[0]),
                                upper=float(cost.f(np.array([phi]))[0]),
                                angles=np.array([phi]), weights=np.array([1.0]))
        ups = {"boundary": rs["boundary"].upper}
    best = min(ups, key=ups.get)
    lows = {k: r.lower for k, r in rs.items() if np.isfinite(r.lower)}
    if on_circle(m):
        lows = {"boundary": ups[best]}
    lo_k = max(lows, key=lows.get)
    rb, rl = rs[best], rs.get(lo_k)
    ang, wts = _clean(cost, m, rb.angles, rb.weights, ups[best])
    value = ups[best]
    scale = 1 + abs(value)
    err = max(value - lows[lo_k], 0.0) + 1e-14 * scale + rb.mean_err * 10 * scale
    return {
        "cost": cost.key, "m": m, "value": value, "lower": lows[lo_k], "err_est": err,
        "best_method": best, "lower_method": lo_k,
        "angles": ang, "weights": wts,
        "a": rl.a if rl is not None else np.nan, "b": rl.b if rl is not None else np.nan,
        "spread": (max(ups.values()) - min(ups.values())) if len(ups) > 1 else 0.0,
        "by_method": {k: r for k, r in rs.items() if k != "boundary"},
    }


def roof(cost, m, method="best"):
    """R_f(m): the best value ('best'), or one method's value ('sdp', 'lp', 'hull')."""
    if method == "best":
        return solve(cost, m)["value"]
    return solve_method(cost, m, method).value


def ensemble(cost, m):
    """An optimal real ensemble of m: (angles, weights), at most 3 atoms."""
    s = solve(cost, m)
    return s["angles"], s["weights"]


def witness(cost, m, n=720):
    """The dual witness at m: dict a, b (y = a + Re(conj(b) e^{iθ})), e = min(f - y),
    the curve t = f - y - e sampled at n angles, and for a polynomial cost the Fourier
    coefficients of t and a q with t = |q(e^{iθ})|² (Fejér–Riesz)."""
    cost = get_cost(cost)
    s = solve(cost, m)
    a, b = s["a"], s["b"]
    out = {"a": a, "b": b}
    if not (np.isfinite(a) and np.isfinite(b)):
        return out
    e, _ = witness_gap(cost, a, b)
    th = TWO_PI * np.arange(n) / n
    out.update(e=e, theta=th, t=cost.f(th) - a - b.real * np.cos(th) - b.imag * np.sin(th) - e)
    if cost.fourier is not None:
        th_ = witness_poly_hat(cost, a, b, e)
        out.update(t_hat=th_, q=fejer_riesz(th_))
    return out


def tiling(cost, N=720):
    """The disc cut into chords and flat polygons (see hull.tiling)."""
    return _tiling(get_cost(cost), N=N)


def curve(cost, n=720):
    """The sampled space curve: θ, f(θ) at n equally spaced angles."""
    th = TWO_PI * np.arange(n) / n
    return th, get_cost(cost).f(th)


__all__ = ["COSTS", "KEYS", "Cost", "TrigPoly", "Entropy", "get_cost", "check_m", "roof",
           "solve", "solve_method", "ensemble", "witness", "tiling", "curve", "Result"]
