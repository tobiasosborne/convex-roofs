"""Attempts to break statements of qb-hull on random and on special configurations (floating point, seed 11).

Command (independent parts): nice -n 10 bin/light -- .venv/bin/python -B src/qubit/hull/attack.py PART
Writes runs/qubit/hull/attack-PART.json. PART is one of
zeros     Statement 3: has a random H(zeta, conj zeta) of degrees (b,c) ever more than b^2+c^2 zeros?
jets      Statement 5: value and gradient at 5 points from degree 4: least singular value, for points in general
          position, with four on a circle, and with all five on a circle (there it must vanish); 4 points on a circle
          from degrees 4 and 3. Close points make the value small for a trivial reason, so only samples with spacing
          above 0.2 are used. Also the rank in degree 3 at five zeros of |H|^2, degrees (2,1).
ten       Statement 6(d): g10 + eps v for random quartics v. Every tetrahedron that the cut of the ten points
          predicts is solved for by Newton and its plane is tested on a grid of 40000 points.
partners  Statement 1(b): the last plane at p touches at a second point q. Is it the last plane at q?
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull

from hull import Cost, fibonacci, frame, named, random_coefficients, random_cost, solve_contacts

rng = np.random.default_rng(11)


def zeros(b, c, coef, starts=3000):
    """Zeros of sum coef[i,j] zeta^i conj(zeta)^j by Newton in the plane, many starts at once."""
    z = np.tan(np.arccos(1 - 2 * rng.random(starts)) / 2) * np.exp(2j * np.pi * rng.random(starts))
    i, j = np.arange(b + 1), np.arange(c + 1)
    for _ in range(80):
        p, q = z[:, None] ** i, np.conj(z)[:, None] ** j
        dp = np.c_[np.zeros(len(z)), i[1:] * p[:, :-1]]
        dq = np.c_[np.zeros(len(z)), j[1:] * q[:, :-1]]
        v, dz, dw = (np.einsum("ni,ij,nj->n", x, coef, y) for x, y in ((p, q), (dp, q), (p, dq)))
        det = np.abs(dz) ** 2 - np.abs(dw) ** 2
        s = -(np.conj(dz) * v - dw * np.conj(v)) / np.where(np.abs(det) < 1e-14, 1e-14, det)
        z = z + s * np.minimum(1, 0.5 * (1 + np.abs(z)) / (np.abs(s) + 1e-300))
    p, q = z[:, None] ** i, np.conj(z)[:, None] ** j
    r = np.abs(np.einsum("ni,ij,nj->n", p, coef, q)) / (1 + np.abs(z) ** 2) ** ((b + c) / 2)
    out = []
    for w in z[r < 1e-11]:
        if all(abs(w - u) > 1e-6 * (1 + abs(w)) for u in out):
            out.append(w)
    return out


def jets(points, degree):
    """Rows: value and two tangential derivatives at each point, on the monomials with z-degree 0 or 1."""
    e = [(i, j, k) for k in (0, 1) for i in range(degree + 1) for j in range(degree + 1) if i + j + k <= degree]
    rows = []
    for p in points:
        f = np.array([p[0] ** i * p[1] ** j * p[2] ** k for i, j, k in e])
        g = np.array([[i * p[0] ** max(i - 1, 0) * p[1] ** j * p[2] ** k, j * p[0] ** i * p[1] ** max(j - 1, 0) * p[2] ** k,
                       k * p[0] ** i * p[1] ** j] for i, j, k in e]).T
        u = np.linalg.svd(p[None])[2][1:]
        rows += [f, *(u @ g)]
    return np.array(rows)


def points(n, on_circle):
    """n points of the sphere, the first on_circle of them on one circle, no two closer than 0.2."""
    while True:
        q = draw(n, on_circle)
        if min(np.linalg.norm(q[i] - q[j]) for i in range(n) for j in range(i)) > 0.2:
            return q


def draw(n, on_circle):
    q = rng.normal(size=(n, 3))
    q /= np.linalg.norm(q, axis=1)[:, None]
    s = rng.uniform(-0.8, 0.8)
    a = 2 * np.pi * rng.random(on_circle)
    r = np.sqrt(1 - s * s)
    q[:on_circle] = np.c_[r * np.cos(a), r * np.sin(a), np.full(on_circle, s)]
    return q @ np.linalg.qr(rng.normal(size=(3, 3)))[0]


def part_zeros():
    res = {}
    for (b, c), tries in {(2, 1): 300, (3, 1): 100, (2, 2): 100, (3, 2): 40}.items():
        n = [len(zeros(b, c, rng.normal(size=(b + 1, c + 1)) + 1j * rng.normal(size=(b + 1, c + 1)), 400))
             for _ in range(tries)]
        res[f"{b},{c}"] = {"bound": b * b + c * c, "tries": tries, "largest_seen": max(n),
                           "histogram": {str(k): n.count(k) for k in sorted(set(n))}}
    return res


def part_jets():
    def sv(n, k, d):
        return [np.linalg.svd(jets(points(n, k), d), compute_uv=False)[3 * n - 1] for _ in range(2000)]
    res = {"degree 4, 5 points: least": min(sv(5, 0, 4)), "degree 4, 5 points, 4 on a circle: least": min(sv(5, 4, 4)),
           "degree 4, 5 on a circle: largest": max(sv(5, 5, 4)), "degree 4, 4 on a circle: least": min(sv(4, 4, 4)),
           "degree 3, 4 on a circle: largest": max(sv(4, 4, 3))}
    rank = []
    while len(rank) < 20:
        z = zeros(2, 1, rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2)), 300)
        if len(z) == 5:
            z = np.array(z)
            d = 1 + np.abs(z) ** 2
            s = np.linalg.svd(jets(np.c_[2 * z.real / d, 2 * z.imag / d, (2 - d) / d], 3), compute_uv=False)
            rank.append(int((s > 1e-8 * s[0]).sum()))
    res["degree 3, rank at five zeros of |H|^2"] = {str(k): rank.count(k) for k in set(rank)}
    return res


def part_ten():
    r = np.array([0, *[-0.5] * 3, *[-(13 ** .5 - 1) / 4] * 3, *[(13 ** .5 + 1) / 4] * 3])
    a = np.r_[0, np.tile(2 * np.pi * np.arange(3) / 3, 3)]
    ten = np.c_[2 * r * np.cos(a), 2 * r * np.sin(a), 1 - r * r] / (1 + r * r)[:, None]
    base = named("ten")
    grid = fibonacci(40000)
    eps, rows = 1e-6, []
    for _ in range(12):
        v = random_coefficients(4, rng)
        cv = Cost(v)
        h = ConvexHull(np.c_[ten, cv(ten)])
        low = h.equations[:, 3] < -1e-12
        c = {tuple(e): x for e, x in zip(base.exps.tolist(), base.c)}
        for e, x in v.items():
            c[e] = c.get(e, 0) + eps * x
        cost = Cost(c)
        vals = cost(grid)
        good, worst, moved = 0, np.inf, 0
        for t, eq in zip(h.simplices[low], h.equations[low]):
            pts, a0, b0, err = solve_contacts(cost, ten[t], -eps * eq[:3] / eq[3])
            gap = (vals - grid @ b0 - a0).min()
            step = np.linalg.norm(pts - ten[t], axis=1).max()
            worst, moved = min(worst, gap), max(moved, step)
            good += err < 1e-12 and gap > -1e-13 and step < 0.05
        rows.append({"predicted": int(low.sum()), "found": int(good), "lowest_gap_on_grid": worst, "largest_move": moved})
    return {"eps": eps, "costs": rows, "all_found": all(x["predicted"] == x["found"] for x in rows)}


def last_plane(cost, p, grid, vals):
    f, g = cost(p[None])[0], cost.grad(p)[0]
    g = g - (g @ p) * p
    def quotient(n):
        return (f + n @ g - cost(n)) / (1 - n @ p)
    far = np.flatnonzero(1 - grid @ p > 0.02)
    best = (-np.inf, None)
    q = (f + grid[far] @ g - vals[far]) / (1 - grid[far] @ p)
    for i in far[np.argsort(-q)[:6]]:
        e, c = frame(grid[i]), grid[i]
        def at(s):
            n = c + e @ s
            return n / np.linalg.norm(n)
        o = minimize(lambda s: -quotient(at(s)[None])[0], np.zeros(2), method="Nelder-Mead", options={"xatol": 1e-9, "fatol": 1e-14, "maxiter": 400})
        if -o.fun > best[0]:
            best = (-o.fun, at(o.x))
    return best[0], best[1], g + best[0] * p


def part_partners():
    grid = fibonacci(4000)
    diff, near = [], 0
    for seed in range(6):
        cost = random_cost(3 + seed % 2, 100 + seed)
        vals = cost(grid)
        for p in fibonacci(25) @ np.linalg.qr(rng.normal(size=(3, 3)))[0]:
            _, q, b = last_plane(cost, p, grid, vals)
            if np.linalg.norm(p - q) < 0.35:      # partner at p itself or nearly so: not decided by this search
                near += 1
                continue
            _, _, b2 = last_plane(cost, q, grid, vals)
            diff.append(float(np.linalg.norm(b - b2)))
    return {"points_with_a_partner": len(diff), "points_set_aside": near, "largest_difference_of_slopes": max(diff)}


if __name__ == "__main__":
    part = sys.argv[1]
    res = {"status": "numerical", "code": "src/qubit/hull/attack.py", "seed": 11,
           "base_commit": subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip(),
           part: {"zeros": part_zeros, "jets": part_jets, "ten": part_ten, "partners": part_partners}[part]()}
    Path(f"runs/qubit/hull/attack-{part}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
