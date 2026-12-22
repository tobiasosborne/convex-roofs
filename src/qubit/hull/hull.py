"""Which pure states does the lower hull of a polynomial cost on the sphere use?

Library for the node qb-hull. A cost is a real polynomial in (x,y,z) on the unit sphere, held as
{(i,j,k): coefficient}. The code finds the tetrahedra of the hull, follows the families of triangles
that leave their faces, and follows the curves of one-point contacts between the ends of those
families. Everything here is floating point: results are numerical, not certified.
Domain: polynomials of degree 1 to 8 with finite real coefficients, not affine on the sphere (decided exactly).
The searches use absolute tolerances. So tetrahedra, anatomy and roof also refuse a cost whose largest
coefficient that is not affine (Cost.size) lies outside 1e-3 to 1e3: multiply such a cost by a number first.
KNOWN FAULTS, not repaired (reviews/qb-hull.md, round 4, 2026-12-22): do not rely on roof() near the surface of the ball,
where a returned lower end can exceed the roof; nor for costs written with large monomials that cancel on the sphere, where the
values can be grossly wrong; a mean of about 1e-200 crashes; some fractional or huge exponents are accepted.
Tests: nice -n 10 bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/hull
"""
from fractions import Fraction
from math import comb

import numpy as np
from scipy.spatial import ConvexHull


class Cost:
    """Polynomial on the sphere with value, gradient, Hessian and third derivative in R^3."""

    def __init__(self, coeffs):
        for e in coeffs:
            if len(e) != 3 or not all(float(a).is_integer() for a in e):
                raise ValueError("exponents must be three nonnegative integers of total degree 1 to 8")
        items = [(tuple(int(a) for a in e), float(c)) for e, c in coeffs.items() if c != 0]
        if not items or not all(np.isfinite(c) for _, c in items):
            raise ValueError("need finite real coefficients, not all zero")
        self.exps = np.array([e for e, _ in items])
        self.c = np.array([c for _, c in items])
        if self.exps.min() < 0 or not 1 <= self.exps.sum(1).max() <= 8:
            raise ValueError("exponents must be three nonnegative integers of total degree 1 to 8")
        self.degree = int(self.exps.sum(1).max())
        self._tables = {}
        self.size = float(max((abs(c) for e, c in reduced(items).items() if sum(e) > 1), default=0))
        if self.size == 0:
            raise ValueError("the cost is affine on the sphere: the whole sphere is one contact set")

    def _table(self, order):
        if order not in self._tables:
            c = self.c.copy()
            for a in range(3):
                for s in range(order[a]):
                    c = c * np.maximum(self.exps[:, a] - s, 0)
            keep = c != 0
            self._tables[order] = (c[keep], (self.exps[keep] - np.array(order)).T)
        return self._tables[order]

    def _powers(self, n):
        n = np.atleast_2d(n)
        pw = np.ones((self.degree + 1,) + n.T.shape)
        for k in range(1, self.degree + 1):
            pw[k] = pw[k - 1] * n.T
        return pw

    def d(self, n, order=(0, 0, 0), powers=None):
        """Partial derivative of the given order at the rows of n."""
        pw = self._powers(n) if powers is None else powers
        c, (i, j, k) = self._table(tuple(order))
        return c @ (pw[i, 0] * pw[j, 1] * pw[k, 2])

    def __call__(self, n):
        return self.d(n)

    def grad(self, n):
        pw = self._powers(n)
        return np.stack([self.d(n, o, pw) for o in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], -1)

    def hess(self, n):
        pw = self._powers(n)
        xx, yy, zz, xy, xz, yz = (self.d(n, o, pw) for o in
                                  ((2, 0, 0), (0, 2, 0), (0, 0, 2), (1, 1, 0), (1, 0, 1), (0, 1, 1)))
        return np.stack([np.stack([xx, xy, xz], -1), np.stack([xy, yy, yz], -1), np.stack([xz, yz, zz], -1)], -2)


def reduced(items):
    """The same function on the sphere in the basis x^i y^j z^k, k <= 1, by z^2 = 1 - x^2 - y^2.

    Exact: a float is a fraction. The cost is affine on the sphere exactly when all terms of degree 2 or more vanish."""
    out = {}
    for (i, j, k), c in items:
        m = k // 2
        for a in range(m + 1):
            for b in range(m - a + 1):
                e = (i + 2 * a, j + 2 * b, k % 2)
                out[e] = out.get(e, 0) + Fraction(c) * (-1) ** (a + b) * comb(m, a) * comb(m - a, b)
    return out


def check_size(cost):
    if not 1e-3 <= cost.size <= 1e3:
        raise ValueError("the tolerances are absolute: rescale the cost so that its size is between 1e-3 and 1e3")


def fibonacci(count):
    k = np.arange(count) + 0.5
    z = 1 - 2 * k / count
    phi = np.pi * (1 + 5 ** 0.5) * k
    s = np.sqrt(1 - z * z)
    return np.c_[s * np.cos(phi), s * np.sin(phi), z]


def frame(p):
    """Two orthonormal tangent vectors at p, as columns."""
    a = np.eye(3)[np.argmin(np.abs(p))]
    u = a - (a @ p) * p
    u /= np.linalg.norm(u)
    return np.c_[u, np.cross(p, u)]


def tangent_hessian(cost, p, b):
    """Second derivative on the sphere at p of f - b.n (2x2)."""
    e = frame(p)
    g = cost.grad(p)[0] - b
    return e.T @ cost.hess(p)[0] @ e - (g @ p) * np.eye(2)


def minima(cost, b, grid, vals, polish=40):
    """Local minima of f - b.n on the sphere: grid candidates, then Newton. Sorted by value."""
    g = vals - grid @ b
    low = np.argsort(g)[:max(60, len(g) // 40)]
    found = []
    pts = grid[low]
    # candidates: lowest in their neighbourhood of radius h
    h = 4.0 / np.sqrt(len(grid)) * 1.3
    cand = []
    for i, p in zip(low, pts):
        near = pts[np.sum((pts - p) ** 2, 1) < h * h]
        if g[i] <= (cost(near) - near @ b).min() + 1e-15:
            cand.append(p)
    for p in cand:
        for _ in range(polish):
            e = frame(p)
            gr = e.T @ (cost.grad(p)[0] - b)
            w, v = np.linalg.eigh(tangent_hessian(cost, p, b))
            s = -v @ ((v.T @ gr) / np.maximum(np.abs(w), 1e-3))
            s *= min(1, 0.1 / (np.linalg.norm(s) + 1e-300))
            q = p + e @ s
            p = q / np.linalg.norm(q)
            if np.linalg.norm(s) < 1e-14:
                break
        val = cost(p)[0] - p @ b
        if all(np.linalg.norm(p - q) > 1e-5 for q, _ in found):
            found.append((p, val))
    found.sort(key=lambda t: t[1])
    return found


def rival(cost, a, b, known, grid, vals, margin=0.03, clear=0.12):
    """Lowest value of f - a - b.n outside small discs about the known contacts: (value, point)."""
    g = vals - grid @ b - a
    far = np.ones(len(grid), bool)
    for p in known:
        far &= np.sum((grid - p) ** 2, 1) > clear ** 2
    i = np.flatnonzero(far)[np.argmin(g[far])]
    if g[i] > margin * (1 + np.ptp(vals)):
        return g[i], grid[i]
    p = grid[i]
    for _ in range(12):
        e = frame(p)
        w, v = np.linalg.eigh(tangent_hessian(cost, p, b))
        s = -v @ ((v.T @ (e.T @ (cost.grad(p)[0] - b))) / np.maximum(np.abs(w), 1e-3))
        s *= min(1, 0.1 / (np.linalg.norm(s) + 1e-300))
        p = unit(p + e @ s)
        if np.linalg.norm(s) < 1e-10:
            break
    if min(np.linalg.norm(p - q) for q in known) < clear / 2:
        return np.inf, p                              # slid into a known contact
    return cost(p)[0] - a - p @ b, p


def solve_contacts(cost, pts, b, extra=None, steps=30):
    """Newton for an affine function a + b.n touching the cost at all the points.

    Unknowns: tangent moves of the points, a, b. Equations: value and tangent gradient at each point,
    and optionally one linear condition extra = (vector v, number c): v.(points stacked, b) = c.
    Least-norm steps, so with fewer equations than unknowns it returns a nearby solution.
    """
    pts = np.array(pts, float)
    b = np.array(b, float)
    k = len(pts)
    a = np.mean(cost(pts) - pts @ b)
    for _ in range(steps):
        res, jac = [], []
        fr = [frame(p) for p in pts]
        val, gr = cost(pts), cost.grad(pts)
        for i, (p, e) in enumerate(zip(pts, fr)):
            t = e.T @ (gr[i] - b)
            row = np.zeros(2 * k + 4)
            row[2 * i:2 * i + 2] = t
            row[2 * k] = -1
            row[2 * k + 1:] = -p
            res.append(val[i] - a - p @ b)
            jac.append(row)
            m = np.zeros((2, 2 * k + 4))
            m[:, 2 * i:2 * i + 2] = tangent_hessian(cost, p, b)
            m[:, 2 * k + 1:] = -e.T
            res.extend(t)
            jac.extend(m)
        if extra is not None:
            v, c = extra
            row = np.zeros(2 * k + 4)
            for i, e in enumerate(fr):
                row[2 * i:2 * i + 2] = e.T @ v[3 * i:3 * i + 3]
            row[2 * k + 1:] = v[3 * k:]
            res.append(v @ np.r_[pts.ravel(), b] - c)
            jac.append(row)
        s = np.linalg.lstsq(np.array(jac), -np.array(res), rcond=1e-12)[0]
        step = min(1, 0.2 / (np.abs(s).max() + 1e-300))
        s = s * step
        pts = np.array([p + e @ s[2 * i:2 * i + 2] for i, (p, e) in enumerate(zip(pts, fr))])
        pts /= np.linalg.norm(pts, axis=1)[:, None]
        a += s[2 * k]
        b = b + s[2 * k + 1:]
        if np.abs(s).max() < 1e-14:
            break
    return pts, a, b, float(np.abs(res).max())


def sampled_hull(cost, grid):
    """Lower facets of the hull of the sampled graph: vertex indices, slopes."""
    hull = ConvexHull(np.c_[grid, cost(grid)])
    eq = hull.equations
    low = eq[:, 3] < -1e-9
    return hull.simplices[low], -eq[low, :3] / eq[low, 3:4]


def tetrahedra(cost, grid, vals, spread=5.0, tol=1e-9):
    """Flat solids of the hull: contact sets of at least four points not in a plane."""
    check_size(cost)
    sim, slopes = sampled_hull(cost, grid)
    h = np.sqrt(4 * np.pi / len(grid))
    q = grid[sim]
    dist = np.min([np.linalg.norm(q[:, i] - q[:, j], axis=1) for i in range(4) for j in range(i)], axis=0)
    vol = np.abs(np.linalg.det(q[:, 1:] - q[:, :1])) / 6
    out = []
    order = np.argsort(-vol)
    for f in order[dist[order] > spread * h]:
        if any(np.linalg.norm(slopes[f] - t["b"]) < 1e-9 for t in out):
            continue
        t = settle(cost, q[f], slopes[f], grid, vals, tol)
        if t is None or any(np.linalg.norm(t["b"] - s["b"]) < 1e-6 for s in out):
            continue
        out.append(t)
    return out


def settle(cost, pts, b, grid, vals, tol=1e-9):
    pts, a, b, res = solve_contacts(cost, pts, b)
    if res > 1e-11 or min(np.linalg.norm(pts[i] - pts[j]) for i in range(len(pts)) for j in range(i)) < 1e-3:
        return None
    if min(np.linalg.eigvalsh(tangent_hessian(cost, p, b))[0] for p in pts) < 0:
        return None
    m = minima(cost, b, grid, vals)
    if m[0][1] < a - tol:
        return None
    more = [p for p, v in m if v < a + tol and np.min(np.linalg.norm(pts - p, axis=1)) > 1e-4]
    pts = np.array(list(pts) + more)
    if len(pts) < 4 or np.linalg.matrix_rank(pts[1:] - pts[0], 1e-6) < 3:
        return None
    return {"pts": pts, "a": a, "b": b}


def follow_triangles(cost, tri, b, away, grid, vals, step=0.06, limit=1500):
    """Follow the planes with contacts near tri, starting away from the fourth contact `away`.

    Returns ("tetrahedron", slope) when a further contact appears and ("end", p, q, slope) when two of
    the three contacts merge at p, q being the third.
    """
    pts, a, b, _ = solve_contacts(cost, tri, b)
    prev = None
    for it in range(limit):
        tan = kernel(cost, pts, b)
        if prev is None:
            # moving away: the height of f - plane at `away` must grow
            if away is None:                          # start at an end: the closest pair must separate
                v = embed(tan, pts)[:9].reshape(3, 3)
                i, j = min(((i, j) for i in range(3) for j in range(i)),
                           key=lambda t: np.linalg.norm(pts[t[0]] - pts[t[1]]))
                if (pts[i] - pts[j]) @ (v[i] - v[j]) < 0:
                    tan = -tan
            elif -(tan[-4] + away @ tan[-3:]) < 0:
                tan = -tan
        elif embed(tan, pts) @ prev < 0:
            tan = -tan
        gap = min(np.linalg.norm(pts[i] - pts[j]) for i in range(3) for j in range(i))
        h = min(step, 0.15 * gap)
        while True:
            vec = embed(tan, pts)
            old = np.r_[pts.ravel(), b]
            guess = old + h * vec
            gp = guess[:9].reshape(3, 3)
            gp = gp / np.linalg.norm(gp, axis=1)[:, None]
            npts, na, nb, res = solve_contacts(cost, gp, guess[9:], (vec, vec @ guess))
            ok = res < 1e-10 and np.linalg.norm(np.r_[npts.ravel(), nb] - old) < 3 * h
            if ok:
                break
            h /= 2
            if h < 1e-7:
                return ("stuck", gap, b)
        low, extra = rival(cost, na, nb, npts, grid, vals)
        if low < -1e-9:                               # passed a further contact
            t = settle(cost, np.vstack([npts, extra]), nb, grid, vals)
            if t is not None:
                return ("tetrahedron", t)
            return ("lost", gap, nb)
        ngap = min(np.linalg.norm(npts[i] - npts[j]) for i in range(3) for j in range(i))
        prev, pts, a, b = vec, npts, na, nb
        if ngap < 0.02 and (away is not None or it > 5):
            i, j = min(((i, j) for i in range(3) for j in range(i)),
                       key=lambda t: np.linalg.norm(pts[t[0]] - pts[t[1]]))
            p = pts[i] + pts[j]
            return ("end", p / np.linalg.norm(p), pts[3 - i - j], b)
    return ("limit", None, b)


def kernel(cost, pts, b):
    k = len(pts)
    rows = []
    for i, p in enumerate(pts):
        e = frame(p)
        r = np.zeros(2 * k + 4)
        r[2 * k] = -1
        r[2 * k + 1:] = -p
        rows.append(r)
        m = np.zeros((2, 2 * k + 4))
        m[:, 2 * i:2 * i + 2] = tangent_hessian(cost, p, b)
        m[:, 2 * k + 1:] = -e.T
        rows.extend(m)
    v = np.linalg.svd(np.array(rows))[2][-1]
    x = embed(v, pts)
    return v / np.linalg.norm(x)


def embed(v, pts):
    k = len(pts)
    return np.r_[np.concatenate([frame(p) @ v[2 * i:2 * i + 2] for i, p in enumerate(pts)]), v[2 * k + 1:]]


def softest(cost, p):
    """Least tangential curvature of f at p, its direction, and (f''' + f') along it."""
    g = cost.grad(p)[0]
    e = frame(p)
    w, v = np.linalg.eigh(e.T @ cost.hess(p)[0] @ e - (g @ p) * np.eye(2))
    k = e @ v[:, 0]
    # f on the great circle p cos t + k sin t, third derivative by its exact finite Fourier series
    m = 2 * cost.degree + 2
    t = 2 * np.pi * np.arange(m) / m
    c = np.fft.fft(cost(np.outer(np.cos(t), p) + np.outer(np.sin(t), k))) / m
    ell = np.fft.fftfreq(m, 1 / m)
    third = np.real(np.sum(c * ((1j * ell) ** 3 + 1j * ell)))
    return w[0], k, third


def singleton_plane(cost, p):
    """Slope vector of the last plane at p: radial slope u = -(least curvature)."""
    w, _, _ = softest(cost, p)
    g = cost.grad(p)[0]
    # f(p) + g_tan.(n-p) - u (1 - p.n) with u = -w has slope vector g_tan - w p
    return g - (g @ p) * p - w * p


def follow_singletons(cost, p, b, grid, vals, step=0.03, limit=1500, trail=None):
    """Follow f'''+f' = 0 (along the softest direction) from the end of a triangle family. A list trail gets the points."""
    def h(q, k0):
        w, k, t = softest(cost, q)
        return t if k @ k0 > 0 else -t

    def correct(q, k0, along=None):
        for _ in range(8):
            e = frame(q)
            v0 = h(q, k0)
            d = np.array([(h(unit(q + 1e-6 * e[:, i]), k0) - h(unit(q - 1e-6 * e[:, i]), k0)) / 2e-6
                          for i in range(2)])
            s = -v0 * d / (d @ d)
            s *= min(1, 0.02 / (np.linalg.norm(s) + 1e-300))
            q = unit(q + e @ s)
            if np.linalg.norm(s) < 1e-9:
                break
        return q, e @ np.array([-d[1], d[0]]) / np.linalg.norm(d)

    def height(q):
        """min over the sphere of f - (last plane at q), away from q."""
        s = singleton_plane(cost, q)
        return rival(cost, cost(q)[0] - q @ s, s, [q], grid, vals)

    k0 = softest(cost, p)[1]
    p, tan = correct(p, k0)
    q1, q2 = (correct(unit(p + s * 0.02 * tan), k0)[0] for s in (1, -1))
    if height(q1)[0] < height(q2)[0]:
        tan = -tan
    for it in range(limit):
        q, nt = correct(unit(p + step * tan), k0)
        if nt @ tan < 0:
            nt = -nt
        k = softest(cost, q)[1]
        k0 = k if k @ k0 > 0 else -k
        p, tan = q, nt
        if trail is not None:
            trail.append(p)
        v, x = height(p)
        if it > 2 and v < 0:
            return p, x
    return None


def singletons_on_circle(cost, e, grid, vals):
    """Candidate one-point contacts on the great circle through the rows e[0], e[1], without following any curve.

    Where f''' + f' along the softest direction changes sign, the plane with zero curvature there is kept when it
    lies under the cost on the grid (tolerance 1e-9). Returns (p, a, b, softest direction)."""
    def at(a):
        return np.cos(a) * e[0] + np.sin(a) * e[1]
    a, out = np.linspace(0, 2 * np.pi, 181), []
    data = [softest(cost, at(x)) for x in a]
    for i in range(180):
        (_, k0, t0), (_, k1, t1) = data[i], data[i + 1]
        if abs(k0 @ k1) < 0.9 or t0 * t1 * np.sign(k0 @ k1) > 0:
            continue
        lo, hi = a[i], a[i + 1]
        for _ in range(45):
            mid = (lo + hi) / 2
            _, k, t = softest(cost, at(mid))
            if t * np.sign(k @ k0) * t0 > 0:
                lo = mid
            else:
                hi = mid
        p = at(lo)
        b = singleton_plane(cost, p)
        a0 = cost(p[None])[0] - p @ b
        if (vals - grid @ b - a0).min() >= -1e-9:
            out.append((p, a0, b, softest(cost, p)[1]))
    return out


def open_triangle(cost, p, q):
    """Three contacts near the end of a triangle family where two contacts merge at p, q being the third."""
    k = softest(cost, p)[1]
    tri = np.array([unit(p + 0.03 * k), unit(p - 0.03 * k), q])
    return solve_contacts(cost, tri, singleton_plane(cost, p), (np.r_[k, -k, np.zeros(6)], 0.06))


def unit(v):
    return v / np.linalg.norm(v)


def anatomy(cost, count=2000, seed=0, singletons=True):
    """Tetrahedra, triangle families, their ends and the singleton curves joining the ends.

    ends: (merging point, third contact, slope, all three merge?). partner[i] = j when the singleton
    curve that starts at end i stops at end j. Families are followed from
    the faces of the tetrahedra and from the ends that the singleton curves lead to (loose of them)."""
    rot = np.linalg.qr(np.random.default_rng(seed).normal(size=(3, 3)))[0]
    grid = fibonacci(count) @ rot
    vals = cost(grid)
    solids = tetrahedra(cost, grid, vals)
    faces_done, ends, links, trouble, todo = set(), [], [], [], list(range(len(solids)))
    loose, partner, start = 0, {}, 0

    def note(r, s, skip):
        if r[0] == "tetrahedron":
            t = r[1]
            hit = [i for i, o in enumerate(solids) if np.linalg.norm(o["b"] - t["b"]) < 1e-5]
            if not hit:
                solids.append(t)
                todo.append(len(solids) - 1)
                hit = [len(solids) - 1]
            links.append((s, skip, hit[0]))
        elif r[0] == "end":
            ends.append((r[1], r[2], r[3], bool(np.linalg.norm(r[1] - r[2]) < 0.1)))
        else:
            trouble.append((r[0], r[1]))

    def nearest(p, q):
        d = [np.linalg.norm(p - e[0]) + np.linalg.norm(q - e[1]) for e in ends]
        j = int(np.argmin(d))
        return j if d[j] < 0.3 else None

    while todo or (singletons and start < len(ends) and len(ends) < 60):
        if todo:
            s = todo.pop(0)
            pts, b = solids[s]["pts"], solids[s]["b"]
            if len(pts) != 4:
                trouble.append(("corners", len(pts)))
                continue
            for skip in range(4):
                if (s, skip) not in faces_done:
                    faces_done.add((s, skip))
                    note(follow_triangles(cost, np.delete(pts, skip, 0), b, pts[skip], grid, vals), s, skip)
            continue
        i, start = start, start + 1
        r = follow_singletons(cost, ends[i][0], ends[i][2], grid, vals)
        if r is None:
            continue
        j = nearest(*r)
        if j is None:                                 # an end no tetrahedron led to: open a triangle there
            p, q = r
            tri, _, b, res = open_triangle(cost, p, q)
            if res > 1e-10:
                trouble.append(("loose end", res))
                continue
            loose += 1
            ends.append((p, q, b, False))
            j = len(ends) - 1
            note(follow_triangles(cost, tri, b, None, grid, vals), -1, -1)
        partner[i] = j
    return {"solids": solids, "ends": ends, "links": links, "trouble": trouble, "loose": loose,
            "partner": [partner.get(i) for i in range(len(ends))] if singletons else []}


def named(name):
    """Costs of the node. w = x + iy, so Re w^3 = x^3 - 3 x y^2."""
    if name.startswith("wall:"):
        a = float(name[5:])
        return Cost({(2, 0, 0): a, (0, 2, 0): a, (3, 0, 0): -1, (1, 2, 0): 3})
    if name == "ten":                                  # node, Statement 3: ten contacts with the plane 0
        # z^2 (1-z)^2/4 + (9/1024)(1+z)^3(1-z) + (3/32) z (x^3 - 3 x y^2)
        c = {(3, 0, 1): 3 / 32, (1, 2, 1): -9 / 32, (0, 0, 2): 1 / 4, (0, 0, 3): -1 / 2, (0, 0, 4): 1 / 4}
        for k, v in enumerate((1, 2, 0, -2, -1)):       # (1+z)^3 (1-z)
            c[0, 0, k] = c.get((0, 0, k), 0) + 9 / 1024 * v
        return Cost(c)
    return Cost({"xyz": {(1, 1, 1): -1.0},
                 "octahedron": {(4, 0, 0): -1, (0, 4, 0): -1, (0, 0, 4): -1},
                 "cube": {(4, 0, 0): 1, (0, 4, 0): 1, (0, 0, 4): 1}}[name])


def random_cost(degree, seed):
    """Independent normal coefficients on the monomials with z-degree 0 or 1 (a basis on the sphere)."""
    g = np.random.default_rng(seed)
    return Cost(random_coefficients(degree, g))


def random_coefficients(degree, g):
    return {(i, j, k): g.normal() for k in (0, 1) for i in range(degree + 1)
            for j in range(degree + 1)
            if i + j + k <= degree}


def roof(cost, r, grid=None, tol=1e-9, rounds=60):
    """R_f(r) for |r| < 1 by cutting planes: the best affine function under f, with its contacts.

    The linear programme sees finitely many sphere points; after each round the lowest points of the gap are
    added. It starts from 200 points and the two ends of the diameter through r, whose hull contains r.
    Returns (lower, upper, points, weights): the shifted plane and a law on sphere points of mean r.
    """
    from scipy.optimize import linprog
    r = np.asarray(r, float)
    if r.shape != (3,) or not np.linalg.norm(r) < 1:
        raise ValueError("the state must be an interior point of the ball")
    check_size(cost)
    fine = fibonacci(2000) if grid is None else grid
    vals = cost(fine)
    axis = unit(r) if r.any() else np.array([0.0, 0.0, 1.0])
    pts = np.vstack([axis, -axis, fibonacci(200)])
    for _ in range(rounds):
        s = linprog(cost(pts), A_eq=np.vstack([np.ones(len(pts)), pts.T]), b_eq=np.r_[1, r], method="highs")
        if s.status != 0:
            raise RuntimeError(f"the linear programme failed: {s.message}")
        a, b = s.eqlin.marginals[0], s.eqlin.marginals[1:]
        m = minima(cost, b, fine, vals)
        low = m[0][1] - a
        if low > -tol:
            break
        used, pts = pts, np.vstack([pts, [p for p, v in m if v - a < tol]])
    else:
        pts = used
    keep = s.x > 1e-9
    return a + min(low, 0) + b @ r, s.fun, pts[keep], s.x[keep]
