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
arcs      The passage marked with a dagger after Statement 7, degree 5. Rank of the 10 and of the 9 conditions of its
          exceptional cases (i) and (ii). Then planes with one contact of random costs: is the reduced fourth-order
          coefficient positive, and are the 6 equations of rank 6 in their 7 unknowns there?
bound     Statement 3, step 3 and step 6: the inequalities for nu(j), in integers, up to j = 200.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull

from hull import Cost, fibonacci, frame, named, random_coefficients, random_cost, singleton_plane, softest, solve_contacts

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


def taylor(fun, p, u, m=20, rad=0.2):
    """Coefficients c[i, j] of s^i y^j of fun at p, s = n.u, y = n.(p x u): Cauchy's formula on two circles."""
    e = rad * np.exp(2j * np.pi * np.arange(m) / m)
    s, y = np.meshgrid(e, e, indexing="ij")
    n = s[..., None] * u + y[..., None] * np.cross(p, u) + np.sqrt(1 - s * s - y * y)[..., None] * p
    c = np.fft.fft2(fun(n), axes=(0, 1)) / m ** 2
    k = np.arange(6)
    return np.real(c[:6, :6] / (rad ** (k[:, None] + k)).reshape((6, 6) + (1,) * (c.ndim - 2)))


def part_arcs():
    ex = np.array([(i, j, k) for k in (0, 1) for i in range(6) for j in range(6) if i + j + k <= 5])

    def basis(n):
        return n[..., 0, None] ** ex[:, 0] * n[..., 1, None] ** ex[:, 1] * n[..., 2, None] ** ex[:, 2]

    def pair():
        p, u = np.linalg.qr(rng.normal(size=(3, 3)))[0][:2]
        return p, u
    ten, nine = [], []
    for _ in range(500):
        t, al = taylor(basis, *pair()), rng.normal()
        ten.append(np.linalg.svd([t[i, j] for i in range(4) for j in range(4 - i)], compute_uv=False)[9])
        nine.append(np.linalg.svd([t[0, 0], t[1, 0], t[0, 1], t[2, 0], t[1, 1], t[3, 0], 2 * al * t[0, 2] + t[2, 1],
                                   al ** 2 * t[0, 2] + al * t[2, 1] + t[4, 0],
                                   al ** 2 * t[1, 2] + al * t[3, 1] + t[5, 0]], compute_uv=False)[8])
    grid = fibonacci(20000)
    quartic, rank, checked = [], [], 0
    for seed in range(8):
        cost = random_cost(5, 200 + seed)
        c = np.array([x for _, x in sorted(random_coefficients(5, np.random.default_rng(200 + seed)).items())])
        order = np.array(sorted(map(tuple, ex)))
        vals = cost(grid)

        def value(n):
            return (n[..., 0, None] ** order[:, 0] * n[..., 1, None] ** order[:, 1] * n[..., 2, None] ** order[:, 2]) @ c

        def six(x, p, u):
            """The 6 equations near (p, u): x = shift of p (2), angle of u, the affine function (4)."""
            v = np.cross(p, u)
            q = p + x[0] * u + x[1] * v
            q /= np.linalg.norm(q)
            w = np.cos(x[2]) * u + np.sin(x[2]) * v
            w -= (w @ q) * q
            w /= np.linalg.norm(w)
            t = taylor(lambda n: value(n) - x[3] - n @ x[4:], q, w)
            return np.array([t[0, 0], t[1, 0], t[0, 1], t[2, 0], t[1, 1], t[3, 0]])
        for _ in range(12):
            e = np.linalg.qr(rng.normal(size=(3, 3)))[0]
            def at(a):
                return np.cos(a) * e[0] + np.sin(a) * e[1]
            a = np.linspace(0, 2 * np.pi, 181)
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
                if (vals - grid @ b - a0).min() < -1e-9:
                    continue
                _, u, _ = softest(cost, p)
                t = taylor(lambda n: value(n) - a0 - n @ b, p, u)
                quartic.append(t[4, 0] - t[2, 1] ** 2 / (4 * t[0, 2]))
                x0, h = np.r_[0, 0, 0, a0, b], 1e-5
                checked = max(checked, np.abs(six(x0, p, u)).max())
                jac = np.array([(six(x0 + h * d, p, u) - six(x0 - h * d, p, u)) / (2 * h) for d in np.eye(7)])
                rank.append(np.linalg.svd(jac, compute_uv=False)[5])
    return {"degree": 5, "least singular value of the 10 conditions (500 random points)": min(ten),
            "least singular value of the 9 conditions (500 random points)": min(nine), "costs": 8,
            "planes_with_one_contact": len(quartic), "largest_residual_of_the_six_equations": checked,
            "least_reduced_quartic_coefficient": min(quartic), "least_sixth_singular_value": min(rank)}


def part_bound():
    def nu(j):
        return 0 if j == 0 else (j - 1) ** 2 + (j <= 4)
    def pair(b, c):
        n = max(b, c)
        return 1 if min(b, c) == 0 else min(b * b + c * c, 5 * n - 5 if min(b, c) == 1 and n > 1 else b * b + c * c)
    return {"pairs": all(pair(b, j - b) <= nu(j) for j in range(2, 201) for b in range(1, j)),
            "real_factors": all((j - 1) ** 2 <= nu(j) for j in range(1, 201)),
            "sums": all(nu(i) + nu(j) <= nu(i + j) for i in range(1, 201) for j in range(1, 201)),
            "old_bound_fails_to_drop_at_4": pair(3, 1) == nu(4) == 10}


if __name__ == "__main__":
    part = sys.argv[1]
    res = {"status": "exact integers" if part == "bound" else "numerical", "code": "src/qubit/hull/attack.py", "seed": 11,
           "base_commit": subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip(),
           part: {"zeros": part_zeros, "jets": part_jets, "ten": part_ten, "partners": part_partners,
                  "arcs": part_arcs, "bound": part_bound}[part]()}
    Path(f"runs/qubit/hull/attack-{part}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
