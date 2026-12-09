"""make_roof_hull: the curve (cos θ, sin θ, f(θ)) on its cylinder and its lower convex hull, the roof.

Question: what does the roof of a cost on the circle look like as a surface? It is the lower convex
hull of the space curve (cos θ, sin θ, f(θ)): a membrane stretched across the curve, made of
straight rulings (chords) and flat polygons, and its shadow on the disc of states is the tiling.

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_roof_hull.py [--az A --el E --name N]
Reads:  runs/rebit/core/pictures/q4.json (the tiling: flat faces and exact chords) and the cost q4
        of src/rebit (the curve and the Qhull lower hull used for the shaded membrane).
Writes: rebit/figures/roof-hull.svg. Deterministic (no random numbers).
"""
from __future__ import annotations

import argparse

import numpy as np

import figkit as K

KEY = "q4"


def draw(key, az, el, zs, floor_gap=0.95, every_floor=3, every_roof=6, pad_r=92, pad_b=6, pad_t=8):
    """The roof of one cost as a membrane over its shadow; returns (body, W, H, at) where at maps
    a world point to the page, for the caller's labels."""
    pic = K.picture(key)
    R = K.Roof3D(key, n=1440, az=az, el=el, zs=zs)
    fmin, fmax = R.f.min(), R.f.max()
    floor = fmin - floor_gap                 # the disc of states, drawn as the floor

    # ---- screen frame: everything that is drawn, projected
    th = np.linspace(0, 2 * np.pi, 721)
    ring_floor = np.c_[np.cos(th), np.sin(th), np.full_like(th, floor)]
    curve = np.c_[np.cos(th), np.sin(th), R.cost.f(th)]
    allp = np.r_[R.proj(ring_floor), R.proj(curve)]
    W = K.W_WORKING
    pad_l = 6
    sx0, sx1 = allp[:, 0].min(), allp[:, 0].max()
    sy0, sy1 = allp[:, 1].min(), allp[:, 1].max()
    s = (W - pad_l - pad_r) / (sx1 - sx0)
    H = (sy1 - sy0) * s + pad_t + pad_b

    def scr(X):
        p = R.proj(X)
        return np.c_[pad_l + (p[:, 0] - sx0) * s, pad_t + (sy1 - p[:, 1]) * s], p[:, 2]

    body = []
    ink, ink2, ink3, rule, rule2, acc, tint = (K.C[k] for k in ("ink", "ink_2", "ink_3", "rule", "rule_2", "accent", "tint"))

    # ---- the floor: the disc of states and the tiling (the roof's shadow)
    P, _ = scr(ring_floor)
    chords = [(t0, t1) for t0, t1, ok in pic["tiling"]["chords"]]
    for i, (t0, t1) in enumerate(chords):
        if i % every_floor:
            continue
        Q, _ = scr(np.array([[np.cos(t0), np.sin(t0), floor], [np.cos(t1), np.sin(t1), floor]]))
        body.append(K.line(Q, rule, w=0.3))
    for face in pic["tiling"]["faces"]:
        cs = np.array(face["corners"])
        Q, _ = scr(np.c_[np.cos(cs), np.sin(cs), np.full_like(cs, floor)])
        body.append(K.poly(Q, rule2, stroke=ink3, w=0.45))
    body.append(K.line(P, ink3, w=K.AXIS, close=True))

    # ---- drop lines: the flat faces' corners stand on the circle
    drops = []
    for face in pic["tiling"]["faces"]:
        for c in face["corners"]:
            z = float(R.cost.f(np.array([c]))[0])
            seg = np.c_[np.full(40, np.cos(c)), np.full(40, np.sin(c)), np.linspace(floor, z, 40)]
            drops.append(seg)

    # ---- the membrane: lower facets, painter's order, shaded by a light from the camera side
    light = R.cam * np.array([1, 1, 1]) + np.array([-0.5, 0.6, 0.0])
    L = light / np.linalg.norm(light)
    nrm = R.planes[:, :3] * np.array([1, 1, 1 / R.zs])
    nrm /= np.linalg.norm(nrm, axis=1)[:, None]
    lam = np.abs(nrm @ L)
    tri_scr = []
    for t, l in zip(R.tris, lam):
        Q, dep = scr(R.P[t])
        tri_scr.append((dep.mean(), Q, l))
    tri_scr.sort(key=lambda x: -x[0])         # far first
    lo, hi = lam.min(), lam.max()
    mem = []
    for _, Q, l in tri_scr:
        op = 0.10 + 0.42 * (1 - (l - lo) / (hi - lo + 1e-12))
        # paper first (it hides what is behind), then the accent at the shade's opacity;
        # a hairline of the same paint closes the seams between neighbouring facets
        mem.append(f'<path d="{K.path_d(Q, True)}" fill="{K.C["paper"]}" stroke="{K.C["paper"]}" stroke-width="0.25"/>')
        mem.append(f'<path d="{K.path_d(Q, True)}" fill="{acc}" fill-opacity="{op:.3f}" stroke="{acc}" stroke-opacity="{op:.3f}" stroke-width="0.25"/>')

    # rulings on the membrane: every 6th exact chord, as hairlines
    rul = []
    for i, (t0, t1) in enumerate(chords):
        if i % every_roof:
            continue
        p0 = np.array([np.cos(t0), np.sin(t0), R.cost.f(np.array([t0]))[0]])
        p1 = np.array([np.cos(t1), np.sin(t1), R.cost.f(np.array([t1]))[0]])
        Q, _ = scr(np.array([p0, p1]))
        rul.append(K.line(Q, acc, w=0.3, op=0.75))
    for face in pic["tiling"]["faces"]:
        cs = np.array(face["corners"])
        Q, _ = scr(np.c_[np.cos(cs), np.sin(cs), R.cost.f(cs)])
        rul.append(K.poly(Q, acc, op=0.10, stroke=acc, w=0.8))

    # ---- hidden-line split of a polyline (dashed where the membrane hides it)
    def hidden(X):
        X = np.atleast_2d(X)
        dirv = R.cam.copy()
        dirv[2] /= R.zs
        h = np.zeros(len(X), bool)
        prev = np.full(len(X), np.nan)
        for t in np.linspace(0.004, 4.0, 400):
            Qp = X + t * dirv
            inside = Qp[:, 0] ** 2 + Qp[:, 1] ** 2 < 1 - 1e-6
            g = np.full(len(X), np.nan)
            if inside.any():
                g[inside] = Qp[inside, 2] - R.roof(Qp[inside, :2])
            sg = np.sign(np.where(np.abs(g) < 1e-6, np.nan, g))
            flip = inside & ~np.isnan(prev) & ~np.isnan(sg) & (sg != prev)
            h |= flip
            prev = np.where(np.isnan(sg), prev, sg)
            prev = np.where(inside, prev, np.nan)
        return h

    def draw_split(X, stroke, w, dash_hidden="1.2 1.6", w_hidden=None):
        out = []
        hid = hidden(X)
        Q, _ = scr(X)
        for v, i0, i1 in K.split_runs(hid):
            seg = Q[max(i0 - 1, 0):i1 + 1] if not v else Q[i0:i1 + 1]
            if len(seg) < 2:
                continue
            if v:
                out.append(K.line(seg, stroke, w=w_hidden or w * 0.5, dash=dash_hidden, op=0.8))
            else:
                out.append(K.line(seg, stroke, w=w))
        return out

    for d in drops:
        body += draw_split(d, ink3, 0.45, dash_hidden="0.8 1.4")
    body += mem
    body += rul
    body += draw_split(curve, ink, K.DATA, w_hidden=0.6)

    def at(X):
        Q, _ = scr(np.atleast_2d(np.asarray(X, float)))
        return Q[0]

    return body, W, H, at, R, pic, floor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--az", type=float, default=-62.0)
    ap.add_argument("--el", type=float, default=27.0)
    ap.add_argument("--zs", type=float, default=0.42)
    a = ap.parse_args()
    body, W, H, at, R, pic, floor = draw(KEY, a.az, a.el, a.zs, pad_b=14)
    th = np.linspace(0, 2 * np.pi, 721)
    f = R.cost.f(th)
    j = int(np.argmax(f))
    x, y = at([np.cos(th[j]), np.sin(th[j]), f[j]])
    body.append(K.text(x + 6, y - 2, [("the curve (cos ", "sans"), ("θ", "math"), (", sin ", "sans"),
                                       ("θ", "math"), (", ", "sans"), ("f", "math"), ("(", "up"), ("θ", "math"), ("))", "up")],
                       fill=K.C["ink"]))
    face = max(pic["tiling"]["faces"], key=lambda F: np.ptp(F["corners"]))
    cs = np.array(face["corners"])
    fx, fy = at(np.c_[np.cos(cs), np.sin(cs), R.cost.f(cs)].mean(axis=0))
    body.append(K.text(fx, fy + 2.5, "roof", fill=K.C["accent"], anchor="middle", weight=600))
    x, y = at([np.cos(-0.5), np.sin(-0.5), floor])
    body.append(K.text(x + 6, y + 8, [("its shadow on the disc of states", "sans")]))
    svg = K.svg(W, H, body, "The roof as a surface",
                "The space curve (cos θ, sin θ, f(θ)) of a degree-4 cost, the shaded lower convex hull "
                "spanning it (the roof: straight rulings and two flat triangles), and below it the disc "
                "of states cut by the roof's shadow into chords and two triangles.")
    K.write("roof-hull", svg)


if __name__ == "__main__":
    main()
