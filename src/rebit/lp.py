"""Method (b): the linear programme over atoms on a grid of G angles, refined near the atoms.

Question: min Σ_j p_j f(θ_j) over p ≥ 0 with Σ p_j = 1, Σ p_j e^{iθ_j} = m, θ_j on a grid.
Each value is an upper bound on R_f(m) (it is a real ensemble).  After the first solve on the
uniform grid of G angles, each support cluster is replaced by a local grid `width` times finer,
and the LP is solved again; `rounds` times.  The LP's dual variables are a witness (a, bx, by),
which gives a lower bound a + Re(conj(b) m) + min(f - y).

Command: imported (rebit.solve(cost, m, method="lp")); tests in test/rebit/.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import linprog

from .common import on_circle, TWO_PI, Result, cluster_atoms, finish, wrap

_HIGHS = dict(primal_feasibility_tolerance=1e-10, dual_feasibility_tolerance=1e-10)


def _lp(cost, th, m):
    A = np.vstack([np.ones_like(th), np.cos(th), np.sin(th)])
    for method, opts in (("highs-ds", _HIGHS), ("highs-ds", {}), ("highs-ipm", _HIGHS)):
        # tight tolerances first; HiGHS sometimes ends in status "unknown" with them near |m| = 1
        r = linprog(cost.f(th), A_eq=A, b_eq=[1.0, m.real, m.imag], bounds=(0, None),
                    method=method, options=opts)
        if r.status == 0:
            break
    else:
        return None
    a, bx, by = r.eqlin.marginals
    return r.x, float(a), complex(bx, by), float(r.fun)


def _exact_mean(th, p, m):
    """Correct the LP weights (feasible to the solver's 1e-10) so that Σp = 1 and Σ p e^{iθ} = m
    hold to rounding: least-norm correction on the support; kept only if all weights stay ≥ 0."""
    A = np.vstack([np.ones_like(th), np.cos(th), np.sin(th)])
    d = np.linalg.lstsq(A, np.r_[1.0, m.real, m.imag] - A @ p, rcond=None)[0]
    q = p + d
    return q if np.all(q >= 0) else p / p.sum()


def solve_lp(cost, m, G=2000, rounds=6, factor=20, half=40) -> Result:
    if on_circle(m):   # only the atom at arg m has mean m (|m| = 1 is an extreme point)
        phi = wrap(np.angle(m))
        r = Result("lp", m, float(cost.f(np.array([phi]))[0]), angles=np.array([phi]),
                   weights=np.array([1.0]), info={"boundary": True})
        r.upper = r.value
        return r
    coarse = TWO_PI * np.arange(G) / G
    th, h = coarse, TWO_PI / G
    out = _lp(cost, th, m)
    if out is None:
        raise RuntimeError(f"LP failed on the coarse grid for {cost.key} at m = {m}")
    hist = [out[3]]
    for _ in range(rounds):
        x, a, b, val = out
        sup = x > 1e-13
        cen, _ = cluster_atoms(th[sup], x[sup], tol=3 * h)
        hn = h / factor * 2
        loc = np.concatenate([c + hn * np.arange(-half, half + 1) for c in cen])
        # the coarse grid stays (an atom of small weight can appear late); the old support
        # keeps the previous solution feasible
        th_new = np.unique(np.r_[coarse, wrap(loc), th[sup]])
        new = _lp(cost, th_new, m)
        if new is None:
            break
        th, h, out = th_new, hn, new
        hist.append(out[3])
    x, a, b, val = out
    sup = x > 1e-13
    th_s, p = th[sup], _exact_mean(th[sup], x[sup], m)
    res = Result("lp", m, val, angles=th_s, weights=p, a=a, b=b,
                 info={"history": hist, "final_h": h})
    res = finish(res, cost, m, polish=False)
    res.value = res.upper
    return res
