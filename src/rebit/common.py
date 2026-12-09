"""Shared pieces of the three methods: witnesses, lower bounds, ensembles, Newton polish.

Question: given an affine witness y(θ) = a + Re(conj(b) e^{iθ}) = a + bx cos θ + by sin θ, what is
e = min_θ (f - y), and hence the lower bound a + Re(conj(b) m) + e on R_f(m) (weak duality: for any
ensemble Σ p_i f(θ_i) ≥ Σ p_i (y(θ_i) + e) = y(m) + e)?  And: given an approximate optimal
ensemble, solve the optimality equations to machine precision.

Command: imported by sdp.py, lp.py, hull.py.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy.optimize import minimize_scalar

TWO_PI = 2 * np.pi
BOUNDARY = 1e-14      # |m| ≥ 1 - BOUNDARY counts as a pure state


def on_circle(m):
    return abs(m) >= 1 - BOUNDARY


@dataclass
class Result:
    """What a method returns for one (cost, m).

    value  : the method's value for R_f(m) (an upper bound when it comes from an ensemble)
    upper  : cost of the returned ensemble (a feasible point), or nan
    lower  : a + Re(conj b m) + min(f - y) for the returned witness, or nan
    angles, weights : the ensemble (weights ≥ 0, sum 1, mean m up to `mean_err`)
    a, b   : the witness y = a + Re(conj(b) e^{iθ}) (b complex), or nan
    info   : method-specific notes
    """
    method: str
    m: complex
    value: float
    upper: float = np.nan
    lower: float = np.nan
    angles: np.ndarray = field(default_factory=lambda: np.zeros(0))
    weights: np.ndarray = field(default_factory=lambda: np.zeros(0))
    a: float = np.nan
    b: complex = complex(np.nan)
    mean_err: float = 0.0
    info: dict = field(default_factory=dict)

    @property
    def gap(self):
        return self.upper - self.lower


def wrap(th):
    """Angles into [0, 2π) (np.mod can return 2π for tiny negative input)."""
    t = np.mod(th, TWO_PI)
    return np.where(t >= TWO_PI, 0.0, t)


def ensemble_cost(cost, angles, weights):
    return float(np.dot(weights, cost.f(angles))) if len(angles) else np.nan


def mean_error(angles, weights, m):
    return abs(complex(np.dot(weights, np.exp(1j * np.asarray(angles)))) - m) + abs(np.sum(weights) - 1)


def min_circle(g, n=4096, refine=6):
    """Global minimum of a function g on the circle: grid of n points, then Brent on the
    `refine` lowest grid-local minima.  Returns (min value, minimiser)."""
    th = TWO_PI * np.arange(n) / n
    v = g(th)
    loc = np.flatnonzero((v <= np.roll(v, 1)) & (v <= np.roll(v, -1)))
    loc = loc[np.argsort(v[loc])][:refine]
    best, arg = v[loc[0]], th[loc[0]]
    h = TWO_PI / n
    for i in loc:
        r = minimize_scalar(lambda t: float(g(np.array([t]))[0]), bounds=(th[i] - h, th[i] + h),
                            method="bounded", options={"xatol": 1e-14})
        if r.fun < best:
            best, arg = r.fun, r.x
    return float(best), float(wrap(arg))


def witness_gap(cost, a, b):
    """e = min_θ (f - a - Re(conj(b) e^{iθ})) and its minimiser."""
    bx, by = b.real, b.imag
    return min_circle(lambda t: cost.f(t) - a - bx * np.cos(t) - by * np.sin(t))


def lower_bound(cost, a, b, m):
    e, _ = witness_gap(cost, a, b)
    return a + (np.conj(b) * m).real + e, e


def caratheodory(angles, weights, tol=1e-13):
    """Reduce an ensemble to at most 3 atoms with the same mean (and no larger cost if it is
    optimal: every atom then lies on the contact set, so the cost is unchanged)."""
    th, p = np.array(angles, float), np.array(weights, float)
    keep = p > tol
    th, p = th[keep], p[keep]
    while len(p) > 3:
        A = np.vstack([np.ones_like(th), np.cos(th), np.sin(th)])
        v = np.linalg.svd(A)[2][-1]
        if not np.any(v < 0):
            v = -v
        neg = v < 0
        t = np.min(p[neg] / -v[neg])
        p = p + t * v
        keep = p > tol
        th, p = th[keep], p[keep]
    p = p / p.sum()
    order = np.argsort(wrap(th))
    return wrap(th[order]), p[order]


def cluster_atoms(angles, weights, tol=1e-6):
    """Merge atoms closer than tol (on the circle): weighted mean angle, summed weight."""
    th, p = wrap(np.asarray(angles, float)), np.asarray(weights, float)
    order = np.argsort(th)
    th, p = th[order], p[order]
    groups = []
    for t, w in zip(th, p):
        if groups and (t - groups[-1][-1][0]) < tol:
            groups[-1].append((t, w))
        else:
            groups.append([(t, w)])
    if len(groups) > 1 and (groups[0][0][0] + TWO_PI - groups[-1][-1][0]) < tol:
        groups[0] = [(t - TWO_PI, w) for t, w in groups.pop()] + groups[0]
    out_t, out_p = [], []
    for g in groups:
        tt, ww = np.array(g).T
        W = ww.sum()
        out_t.append(np.dot(tt, ww) / W if W > 0 else tt.mean())
        out_p.append(W)
    return wrap(np.array(out_t)), np.array(out_p)


def kkt_polish(cost, m, angles, weights, a=None, b=None, iters=40):
    """Newton (Gauss-Newton with least squares) on the optimality equations
        Σ p_i = 1, Σ p_i e^{iθ_i} = m,  f(θ_i) = y(θ_i),  f'(θ_i) = y'(θ_i),
    unknowns θ_i, p_i, a, bx, by (2n + 3 of each).  Returns (angles, weights, a, b, ok)."""
    th = np.array(angles, float)
    p = np.array(weights, float)
    n = len(th)
    if a is None or not np.isfinite(a) or not np.isfinite(b):
        # y from f(θ_i) = y(θ_i), f'(θ_i) = y'(θ_i) in least squares (linear in a, bx, by)
        M = np.vstack([np.c_[np.ones(n), np.cos(th), np.sin(th)],
                       np.c_[np.zeros(n), -np.sin(th), np.cos(th)]])
        rhs = np.r_[cost.f(th), cost.df(th)]
        a, bx, by = np.linalg.lstsq(M, rhs, rcond=None)[0]
    else:
        bx, by = b.real, b.imag
    x = np.r_[th, p, a, bx, by]

    def F(x):
        th, p, (a, bx, by) = x[:n], x[n:2 * n], x[2 * n:]
        c, s = np.cos(th), np.sin(th)
        return np.r_[p.sum() - 1, p @ c - m.real, p @ s - m.imag,
                     cost.f(th) - a - bx * c - by * s,
                     cost.df(th) + bx * s - by * c]

    def J(x):
        th, p, (a, bx, by) = x[:n], x[n:2 * n], x[2 * n:]
        c, s = np.cos(th), np.sin(th)
        Jm = np.zeros((2 * n + 3, 2 * n + 3))
        Jm[0, n:2 * n] = 1
        Jm[1, :n], Jm[1, n:2 * n] = -p * s, c
        Jm[2, :n], Jm[2, n:2 * n] = p * c, s
        r = np.arange(n)
        d1 = cost.df(th) + bx * s - by * c
        d2 = cost.d2f(th) + bx * c + by * s
        Jm[3 + r, r] = d1
        Jm[3 + r, 2 * n], Jm[3 + r, 2 * n + 1], Jm[3 + r, 2 * n + 2] = -1, -c, -s
        Jm[3 + n + r, r] = d2
        Jm[3 + n + r, 2 * n + 1], Jm[3 + n + r, 2 * n + 2] = s, -c
        return Jm

    best = (np.inf, x)
    for _ in range(iters):
        r = F(x)
        nr = np.linalg.norm(r)
        if nr < best[0]:
            best = (nr, x.copy())
        if nr < 1e-15:
            break
        Jx = J(x)
        if not np.all(np.isfinite(Jx)):
            break
        step = np.linalg.lstsq(Jx, -r, rcond=1e-13)[0]
        if not np.all(np.isfinite(step)) or np.linalg.norm(step[:n], np.inf) > 0.2:
            break
        x = x + step
    nr, x = best
    th, p, (a, bx, by) = x[:n], x[n:2 * n], x[2 * n:]
    ok = nr < 1e-11 and np.all(p > -1e-13)
    return wrap(th), np.clip(p, 0, None), float(a), complex(bx, by), bool(ok)


def _subsets(p):
    """Supports to try in the Newton polish: the atoms of weight > 1e-9, > 1e-4, then pairs
    and triples by decreasing weight (a spurious root of the kernel vector is dropped)."""
    from itertools import combinations
    idx = np.argsort(-p)
    out = [idx[p[idx] > 1e-9], idx[p[idx] > 1e-4]]
    for r in (3, 2):
        out += [np.array(c) for c in combinations(idx[:5], r)]
    seen, res = set(), []
    for s in out:
        key = tuple(sorted(s.tolist()))
        if key and key not in seen:
            seen.add(key)
            res.append(np.array(key))
    return res


def finish(res: Result, cost, m, polish=True):
    """Common ending: optionally polish the ensemble with Newton, reduce it to ≤ 3 atoms, and
    compute upper = its cost, lower = the witness bound.  Keeps whichever is better."""
    if polish and len(res.angles) and not on_circle(m):
        th, p = cluster_atoms(res.angles, res.weights)
        u_old = ensemble_cost(cost, res.angles, res.weights) \
            if mean_error(res.angles, res.weights, m) < 1e-12 else np.inf
        for sub in _subsets(p):
            th2, p2, a2, b2, ok = kkt_polish(cost, m, th[sub], p[sub] / p[sub].sum(),
                                             res.a, res.b)
            if ok and mean_error(th2, p2, m) < 1e-12 and ensemble_cost(cost, th2, p2) <= u_old + 1e-9:
                res.angles, res.weights, res.a, res.b = th2, p2, a2, b2
                res.info["polished"] = True
                break
        res.info.setdefault("polished", False)
    if len(res.angles):
        res.angles, res.weights = caratheodory(res.angles, res.weights)
        res.mean_err = mean_error(res.angles, res.weights, m)
        # an ensemble is an upper bound only if its mean is m
        res.upper = ensemble_cost(cost, res.angles, res.weights) if res.mean_err < 1e-11 else np.nan
    if np.isfinite(res.a) and np.isfinite(res.b):
        res.lower, e = lower_bound(cost, res.a, res.b, m)
        res.info["e"] = e
    return res


def fejer_riesz(t_hat):
    """Given (t̂_0, …, t̂_k) of a trigonometric polynomial t ≥ 0 on the circle, return the
    coefficients (q_0, …, q_k) of an algebraic polynomial q with |q(e^{iθ})|² = t(θ)
    (Fejér–Riesz; the roots chosen are those in the closed unit disc)."""
    t_hat = np.asarray(t_hat, complex)
    k = len(t_hat) - 1
    # p(w) = w^k t(w) = Σ_{ℓ=-k}^{k} t̂_ℓ w^{ℓ+k}; numpy wants highest power first
    full = np.r_[np.conj(t_hat[:0:-1]), t_hat]          # t̂_{-k}..t̂_k
    roots = np.roots(full[::-1])
    # roots on the circle are double; numerically they split into a pair at distance ~1e-8.
    # Pair the near-circle roots by angle and replace each pair by one root on the circle.
    near = np.abs(np.abs(roots) - 1) < 1e-4
    rc = roots[near][np.argsort(np.angle(roots[near]))]
    snapped = []
    if len(rc) % 2 == 0 and len(rc):
        # pairs are neighbours in angle; try both phases of the cyclic pairing, keep the tighter
        d0 = sum(abs(rc[i] - rc[i + 1]) for i in range(0, len(rc), 2))
        rr = np.roll(rc, 1)
        d1 = sum(abs(rr[i] - rr[i + 1]) for i in range(0, len(rr), 2))
        rc = rc if d0 <= d1 else rr
        snapped = [np.exp(1j * np.angle(rc[i] + rc[i + 1])) for i in range(0, len(rc), 2)]
    else:
        snapped = list(rc[np.abs(rc) <= 1])
    off = roots[~near]
    off = off[np.abs(off) < 1]
    roots = np.r_[np.array(snapped, complex), off]
    roots = roots[np.argsort(np.abs(roots))][:k]
    q = np.poly(roots)[::-1] if len(roots) else np.ones(1)   # q_0..q_deg, monic
    th = TWO_PI * np.arange(64) / 64
    t = np.real(np.exp(1j * np.multiply.outer(th, np.arange(-k, k + 1))) @ full)
    qv = np.exp(1j * np.multiply.outer(th, np.arange(len(q)))) @ q
    scale = np.sqrt(max(np.dot(t, np.abs(qv) ** 2) / np.dot(np.abs(qv) ** 2, np.abs(qv) ** 2), 0))
    q = np.r_[q * scale, np.zeros(k + 1 - len(q))]
    return q


def witness_poly_hat(cost, a, b, e):
    """Fourier coefficients (t̂_0..t̂_k) of t = f - y - e for a trigonometric-polynomial cost."""
    t = np.array(cost.fourier, complex).copy()
    k = len(t) - 1
    if k < 1:
        t = np.r_[t, 0]
    t[0] -= a + e
    t[1] -= np.conj(b) / 2
    return t
