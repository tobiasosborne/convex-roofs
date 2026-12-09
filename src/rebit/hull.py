"""Method (c): the lower convex hull of the sampled space curve θ ↦ (cos θ, sin θ, f(θ)),
and the tiling of the disc it induces.

Question: R_f is the lower boundary of the convex hull of the curve.  For a finite sample the hull
is a polytope (Qhull); its lower boundary at a point (x, y) of the disc is the maximum, over the
lower facets, of the facet's plane z = α + β x + γ y.  The sampled polytope lies inside the true
hull, so its value is an upper bound; it is a real ensemble (the facet's corners).  To reach full
precision the hull is recomputed on samples concentrated near the corners of the best facets,
`rounds` times (each round 20 times finer).

The tiling: lower facets of a sampled hull (N_t points), merged where coplanar; a merged piece
whose corners form ≥ 3 groups of neighbouring samples is a flat polygon (3 or more atoms), one with
2 groups is a strip of chords (2 atoms).  Chords and polygon corners are then refined exactly:
a chord from θ to θ' is a ruling exactly when det[P(θ')-P(θ), P'(θ), P'(θ')] = 0
(P = (cos, sin, f): a plane is tangent to the curve at both ends); the corners of a flat polygon
solve f(θ_i) = y(θ_i), f'(θ_i) = y'(θ_i) for one affine y.

Command: imported (rebit.solve(cost, m, method="hull"), rebit.tiling(cost)); tests in test/rebit/.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import brentq
from scipy.spatial import ConvexHull

from .common import on_circle, TWO_PI, Result, finish, wrap

_GLOBAL = {}


def _curve(cost, th):
    return np.c_[np.cos(th), np.sin(th), cost.f(th)]


def lower_facets(cost, th):
    """Lower facets of the hull of the sampled curve: (planes (α, β, γ) with z = α + βx + γy,
    simplices as indices into th)."""
    P = _curve(cost, th)
    H = ConvexHull(P)
    eq = H.equations                       # n·p + d ≤ 0 inside; outward normal n
    low = eq[:, 2] < -1e-12
    nx, ny, nz, d = eq[low].T
    planes = np.c_[-d / nz, -nx / nz, -ny / nz]
    return planes, H.simplices[low]


def _global(cost, N):
    key = (id(cost), N)
    if key not in _GLOBAL:
        th = TWO_PI * np.arange(N) / N
        _GLOBAL[key] = (th,) + lower_facets(cost, th)
    return _GLOBAL[key]


def _bary(th3, m):
    A = np.vstack([np.ones(3), np.cos(th3), np.sin(th3)])
    return np.linalg.solve(A, [1.0, m.real, m.imag])


def _locate(th, planes, simp, m):
    """Barycentric coordinates of m in every lower facet's projected triangle (rows), and the
    facets' plane values at m.  The lower boundary at m is the value of a facet containing m.
    (The maximum over all planes is not used: for a nearly flat sample, side facets can be
    nearly vertical and their planes meaningless away from the facet.)"""
    T = th[simp]                                            # (F, 3)
    A = np.stack([np.ones_like(T), np.cos(T), np.sin(T)], axis=1)   # (F, 3, 3)
    B = np.full((len(T), 3), np.nan)
    ok = np.abs(np.linalg.det(A)) > 1e-300
    B[ok] = np.linalg.solve(A[ok], np.broadcast_to([1.0, m.real, m.imag], (ok.sum(), 3))[..., None])[..., 0]
    v = planes[:, 0] + planes[:, 1] * m.real + planes[:, 2] * m.imag
    return B, v


def solve_hull(cost, m, N=4800, rounds=5, near=8, half=60, factor=20) -> Result:
    if on_circle(m):
        phi = wrap(np.angle(m))
        r = Result("hull", m, float(cost.f(np.array([phi]))[0]), angles=np.array([phi]),
                   weights=np.array([1.0]), info={"boundary": True})
        r.upper = r.value
        return r
    th, planes, simp = _global(cost, N)
    h = TWO_PI / N
    hist = []
    for rnd in range(rounds + 1):
        B, v = _locate(th, planes, simp, m)
        minb = np.nan_to_num(B.min(axis=1), nan=-np.inf)
        inside = np.flatnonzero(minb >= -1e-12)
        if len(inside) == 0:
            inside = np.array([np.argmax(minb)])
        best = inside[np.argmin(v[inside])] if len(inside) > 1 else inside[0]
        hist.append(float(v[best]))
        corners, wts, plane = th[simp[best]], B[best], planes[best]
        if rnd == rounds:
            break
        nearby = np.argsort(-minb)[:near]                 # facets around m
        cen = np.unique(np.round(wrap(th[simp[nearby]].ravel()), 13))
        hn = h / factor
        loc = np.concatenate([c + hn * np.arange(-half, half + 1) for c in cen])
        th_loc = np.unique(wrap(np.round(wrap(np.r_[loc, corners]), 15)))
        try:
            planes_n, simp_n = lower_facets(cost, th_loc)
        except Exception:      # degenerate local sample: stop refining
            break
        th, planes, simp, h = th_loc, planes_n, simp_n, hn
    al, be, ga = plane
    res = Result("hull", m, hist[-1], angles=corners, weights=np.clip(wts, 0, None),
                 a=float(al), b=complex(be, ga), info={"history": hist, "final_h": h})
    res = finish(res, cost, m, polish=False)
    res.value = res.upper
    return res


# ---------------------------------------------------------------- tiling


def _groups(idx, N):
    """Split sample indices into groups of cyclically consecutive indices."""
    s = sorted(set(int(i) for i in idx))
    groups = [[s[0]]]
    for i in s[1:]:
        if i - groups[-1][-1] <= 1:
            groups[-1].append(i)
        else:
            groups.append([i])
    if len(groups) > 1 and groups[0][0] == 0 and groups[-1][-1] == N - 1:
        groups[0] = groups.pop() + groups[0]
    return groups


def _refine_chord(cost, t0, t1, h):
    """The exact partner of t0 near t1: det[P(t)-P(t0), P'(t0), P'(t)] = 0."""
    P0 = np.r_[np.cos(t0), np.sin(t0), cost.f(np.array([t0]))[0]]
    T0 = np.r_[-np.sin(t0), np.cos(t0), cost.df(np.array([t0]))[0]]

    def g(t):
        P = np.r_[np.cos(t), np.sin(t), cost.f(np.array([t]))[0]]
        T = np.r_[-np.sin(t), np.cos(t), cost.df(np.array([t]))[0]]
        return np.linalg.det(np.vstack([P - P0, T0, T]))

    for w in (1.5, 3, 6):
        lo, hi = t1 - w * h, t1 + w * h
        if g(lo) * g(hi) < 0:
            return wrap(brentq(g, lo, hi, xtol=1e-15)), True
    return wrap(t1), False


def _refine_face(cost, corners, iters=40):
    """Exact corners of a flat polygon: one affine y with f = y, f' = y' at every corner."""
    th = np.array(corners, float)
    n = len(th)
    M = np.vstack([np.c_[np.ones(n), np.cos(th), np.sin(th)],
                   np.c_[np.zeros(n), -np.sin(th), np.cos(th)]])
    abc = np.linalg.lstsq(M, np.r_[cost.f(th), cost.df(th)], rcond=None)[0]
    x = np.r_[th, abc]
    for _ in range(iters):
        th, (a, bx, by) = x[:n], x[n:]
        c, s = np.cos(th), np.sin(th)
        F = np.r_[cost.f(th) - a - bx * c - by * s, cost.df(th) + bx * s - by * c]
        if np.linalg.norm(F) < 1e-14:
            break
        J = np.zeros((2 * n, n + 3))
        r = np.arange(n)
        J[r, r] = cost.df(th) + bx * s - by * c
        J[r, n:] = np.c_[-np.ones(n), -c, -s]
        J[n + r, r] = cost.d2f(th) + bx * c + by * s
        J[n + r, n + 1], J[n + r, n + 2] = s, -c
        step = np.linalg.lstsq(J, -F, rcond=1e-13)[0]
        if not np.all(np.isfinite(step)):
            break
        x = x + step
    th, (a, bx, by) = x[:n], x[n:]
    c, s = np.cos(th), np.sin(th)
    F = np.r_[cost.f(th) - a - bx * c - by * s, cost.df(th) + bx * s - by * c]
    ok = bool(np.linalg.norm(F) < 1e-10)
    return wrap(th), (float(a), complex(bx, by)), ok


def tiling(cost, N=720, tol=1e-9, refine=True):
    """The disc cut into chords and flat polygons.

    Returns dict with
      faces  : list of {corners: [θ...] (increasing), witness: [a, bx, by], refined: bool}
      chords : list of [θ, θ'] (θ a sample angle, θ' its exact partner when refined)
      N      : number of samples.
    """
    th = TWO_PI * np.arange(N) / N
    planes, simp = lower_facets(cost, th)
    nf = len(simp)
    # union-find over facets sharing an edge with (nearly) the same plane
    parent = list(range(nf))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    edges = {}
    for f, s in enumerate(simp):
        for e in ((s[0], s[1]), (s[1], s[2]), (s[0], s[2])):
            edges.setdefault(tuple(sorted(e)), []).append(f)
    scale = 1 + np.abs(planes).max()
    for e, fs in edges.items():
        if len(fs) == 2:
            f1, f2 = fs
            if np.max(np.abs(planes[f1] - planes[f2])) < tol * scale:
                parent[find(f1)] = find(f2)
    groups = {}
    for f in range(nf):
        groups.setdefault(find(f), []).append(f)
    faces, chords = [], set()
    h = TWO_PI / N
    for fs in groups.values():
        cnt = {}
        for f in fs:
            s = simp[f]
            for e in ((s[0], s[1]), (s[1], s[2]), (s[0], s[2])):
                e = tuple(sorted(e))
                cnt[e] = cnt.get(e, 0) + 1
        boundary = [e for e, c in cnt.items() if c == 1]
        verts = np.unique(simp[fs].ravel())
        gr = _groups(verts, N)
        long_edges = [e for e in boundary if min(abs(e[0] - e[1]), N - abs(e[0] - e[1])) > 1]
        if len(gr) >= 3:
            corners = [np.angle(np.mean(np.exp(1j * th[g]))) for g in gr]
            wit, ok = None, False
            if refine:
                corners, wit, ok = _refine_face(cost, corners)
            corners = np.sort(wrap(np.array(corners)))
            faces.append({"corners": corners.tolist(), "refined": ok,
                          "witness": None if wit is None else
                          [wit[0], wit[1].real, wit[1].imag]})
        for e in long_edges:
            chords.add(e)
    out = []
    for i, j in sorted(chords):
        t0, t1 = th[i], th[j]
        ok = False
        if refine:
            t1, ok = _refine_chord(cost, t0, t1, h)
        out.append([float(t0), float(t1), bool(ok)])
    return {"N": N, "faces": faces, "chords": out}
