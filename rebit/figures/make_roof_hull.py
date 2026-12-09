"""make_roof_hull: the curve (cos θ, sin θ, f(θ)) on its cylinder and its lower convex hull, the roof,
seen from below.

Question: what does the roof of a cost on the circle look like as a surface? It is the lower convex
hull of the space curve (cos θ, sin θ, f(θ)): the surface you see from below, made of straight
rulings and flat pieces, held up from below by planes that stay under the curve. Shown for
f = cos 3θ: one flat triangle at height −1 and three ruled pieces. Beside it, the same roof seen
from straight above as a map of the disc of states (the tiling), with the bearing of the view.

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_roof_hull.py [--az A --el E]
Reads:  runs/rebit/core/pictures/c3.json (tiling: the flat face and the exact chords) and the cost
        c3 of src/rebit (the curve, the Qhull lower hull for the membrane, and rebit.witness for
        the supporting plane at m = Z0 on the chord z = Z0).
Writes: rebit/figures/roof-hull.svg. Deterministic (no random numbers).
"""
from __future__ import annotations

import argparse

import numpy as np

import figkit as K
import rebit

KEY, Z0 = "c3", 0.7          # the cost, and the chord z = Z0 picked out with its supporting plane
GAP = 2 * np.pi / 34         # spacing of the drawn rulings along the circle


def hidden_mask(R, X, steps=260, reach=4.0):
    """True where the point X is hidden by the membrane from the camera: the ray toward the camera
    crosses the roof surface (a change of sign of height − roof inside the cylinder)."""
    X = np.atleast_2d(X)
    dirv = R.cam.copy()
    dirv[2] /= R.zs
    h = np.zeros(len(X), bool)
    prev = np.full(len(X), np.nan)
    for t in np.linspace(0.004, reach, steps):
        Q = X + t * dirv
        inside = Q[:, 0] ** 2 + Q[:, 1] ** 2 < 1 - 1e-6
        g = np.full(len(X), np.nan)
        if inside.any():
            g[inside] = Q[inside, 2] - R.roof(Q[inside, :2])
        sg = np.sign(np.where(np.abs(g) < 1e-7, np.nan, g))
        h |= inside & ~np.isnan(prev) & ~np.isnan(sg) & (sg != prev)
        prev = np.where(np.isnan(sg), prev, sg)
        prev = np.where(inside, prev, np.nan)
    return h


def backed(R, X, steps=400, reach=4.0):
    """True where the roof lies behind the point X as seen from the camera: the ray from X away
    from the camera meets the roof (height − roof turns ≥ 0) before it leaves the cylinder. A point
    of a plane under the curve passes exactly when it is seen against the roof's underside."""
    X = np.atleast_2d(X)
    dirv = -R.cam.copy()
    dirv[2] /= R.zs
    hit = np.zeros(len(X), bool)
    gone = np.zeros(len(X), bool)
    for t in np.linspace(0.002, reach, steps):
        Q = X + t * dirv
        inside = Q[:, 0] ** 2 + Q[:, 1] ** 2 < 1
        live = ~hit & ~gone
        gone |= live & ~inside
        k = live & inside
        if k.any():
            hit[k] |= Q[k, 2] >= R.roof(Q[k, :2])
    return hit


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--az", type=float, default=-45.0)
    ap.add_argument("--el", type=float, default=-20.0)
    ap.add_argument("--zs", type=float, default=0.62)
    a = ap.parse_args()

    pic = K.picture(KEY)
    R = K.Roof3D(KEY, n=720, az=a.az, el=a.el, zs=a.zs)
    f = lambda t: R.cost.f(np.atleast_1d(np.asarray(t, float)))
    ink, ink2, ink3, acc, paper, rule = (K.C[k] for k in ("ink", "ink_2", "ink_3", "accent", "paper", "rule"))

    # the supporting plane along the chord z = Z0 (a dual witness of src/rebit)
    w = rebit.witness(KEY, complex(Z0, 0.0))
    A, B = w["a"], complex(w["b"])
    plane = lambda z, x: A + B.real * z + B.imag * x
    t0 = np.arccos(Z0)
    assert abs(plane(Z0, np.sin(t0)) - f(t0)[0]) < 1e-9 and w["e"] > -1e-9

    # ---- screen frame
    th = np.linspace(0, 2 * np.pi, 1441)
    curve = np.c_[np.cos(th), np.sin(th), f(th)]
    dz = 0.11                                       # the strip of the plane: |z − Z0| ≤ dz
    # boundary of the strip on the disc, counter-clockwise: lower arc, line z = Z0+dz, upper arc, line z = Z0-dz
    ta, tb = np.arccos(Z0 - dz), np.arccos(Z0 + dz)
    bd = np.r_[[[np.cos(t), np.sin(t)] for t in np.linspace(-ta, -tb, 24)],
               [[np.cos(t), np.sin(t)] for t in np.linspace(tb, ta, 24)]]
    sheet = np.c_[bd, plane(bd[:, 0], bd[:, 1])]

    proj_all = np.r_[R.proj(curve), R.proj(sheet)]
    W = K.W_WORKING
    pad_l, pad_t, pad_b = 8, 34, 10
    W3 = W * 0.60                                    # the surface; the map takes the rest
    sx0, sx1 = proj_all[:, 0].min(), proj_all[:, 0].max()
    sy0, sy1 = proj_all[:, 1].min(), proj_all[:, 1].max()
    s = (W3 - pad_l) / (sx1 - sx0)
    H = (sy1 - sy0) * s + pad_t + pad_b

    def scr(X):
        p = R.proj(np.atleast_2d(X))
        return np.c_[pad_l + (p[:, 0] - sx0) * s, pad_t + (sy1 - p[:, 1]) * s], p[:, 2]

    body = []

    # ---- the membrane: three flat tones. Underside of the ruled pieces, their top side where the
    # view runs over the rim, and the flat face. Painter's order, paper first to hide what is behind.
    n = len(R.th)
    nrm = R.planes[:, :3] * np.array([1, 1, 1 / R.zs])
    nrm /= np.linalg.norm(nrm, axis=1)[:, None]
    under = (nrm @ R.cam) > 0                         # outward (downward) normal faces the camera
    def adjacent(t):
        d = np.abs(np.subtract.outer(t, t)) % n
        return ((d == 1) | (d == n - 1)).any()
    items = []
    for tri, u in zip(R.tris, under):
        Q, dep = scr(R.P[tri])
        flat = not adjacent(tri)
        op = 0.30 if flat else (0.17 if u else 0.07)
        items.append((dep.mean(), Q, op))
    items.sort(key=lambda x: -x[0])
    # runs of equal tone in painter's order: paper under each facet (hides what is behind), then the
    # run's facets in solid accent inside a group of the run's opacity, so no seams show
    i = 0
    while i < len(items):
        j = i
        while j < len(items) and items[j][2] == items[i][2]:
            j += 1
        ds = [K.path_d(Q, True) for _, Q, _ in items[i:j]]
        body += [f'<path d="{d}" fill="{paper}" stroke="{paper}" stroke-width="0.5"/>' for d in ds]
        body.append(f'<g opacity="{items[i][2]:.2f}">' + "".join(
            f'<path d="{d}" fill="{acc}" stroke="{acc}" stroke-width="0.5"/>' for d in ds) + "</g>")
        i = j

    # ---- rulings: evenly spaced exact chords, visible parts only
    chords = K.even_chords([(t0_, t1_) for t0_, t1_, ok in pic["tiling"]["chords"]], GAP)
    for c0, c1 in chords:
        u = np.linspace(0, 1, 40)[:, None]
        p0 = np.array([np.cos(c0), np.sin(c0), f(c0)[0]])
        p1 = np.array([np.cos(c1), np.sin(c1), f(c1)[0]])
        X = p0 + u * (p1 - p0)
        hid = hidden_mask(R, X)
        Q, _ = scr(X)
        for v, i0, i1 in K.split_runs(hid):
            if not v and i1 - i0 > 1:
                body.append(K.line(Q[i0:i1], acc, w=0.45, op=0.85))
    face = pic["tiling"]["faces"][0]
    cs = np.array(face["corners"])
    FQ, _ = scr(np.c_[np.cos(cs), np.sin(cs), f(cs)])
    body.append(K.poly(FQ, "none", stroke=acc, w=0.9))

    # ---- the supporting plane: a strip of it, under the roof, touching it along the chord z = Z0.
    # Only the part seen against the roof's underside is drawn (`backed`: from such a point the roof
    # lies behind, away from the camera); row by row in z it is one interval of x, all but a sliver
    # at the far rim. Seen from below that part is in front of the roof, so it is drawn opaque, after
    # the rulings and the hidden curve, which it covers; the chord, on plane and roof, runs on top.
    rows = []
    for z in np.linspace(Z0 - dz, Z0 + dz, 45):
        xs = np.linspace(-1, 1, 801) * np.sqrt(1 - z * z) * (1 - 1e-9)
        ok = backed(R, np.c_[np.full_like(xs, z), xs, plane(z, xs)])
        i0, i1 = np.flatnonzero(ok)[[0, -1]]
        assert ok[i0:i1 + 1].all(), "the backed part of a row is not one interval"
        rows.append((z, xs[i0], xs[i1]))
    rz, rlo, rhi = (np.array(v) for v in zip(*rows))
    bd2 = np.r_[np.c_[rz, rlo], np.c_[rz, rhi][::-1]]
    SQ, _ = scr(np.c_[bd2, plane(bd2[:, 0], bd2[:, 1])])
    ch = np.array([[Z0, -np.sin(t0), f(t0)[0]], [Z0, np.sin(t0), f(t0)[0]]])
    CQ, _ = scr(ch)
    # ---- the curve: solid where seen, dashed where the roof hides it
    hid = hidden_mask(R, curve)
    Q, _ = scr(curve)
    runs = [(v, Q[max(i0 - 1, 0):i1 + 1]) for v, i0, i1 in K.split_runs(hid) if i1 - max(i0 - 1, 0) >= 1]
    body += [K.line(seg, ink3, w=0.45, dash="1.2 1.8") for v, seg in runs if v]
    body.append(K.poly(SQ, paper))
    body.append(K.poly(SQ, ink, op=0.10, stroke=ink3, w=0.4))
    body.append(K.line(CQ, ink, w=1.1))
    body += [K.line(seg, ink, w=K.DATA) for v, seg in runs if not v]
    for c in cs:
        body.append(K.atom(*scr([np.cos(c), np.sin(c), f(c)[0]])[0][0]))

    # ---- labels on the surface
    at = lambda X: scr(np.array(X, float))[0][0]
    x, y = at([1, 0, 1])
    body.append(K.line([(x + 2, y - 1), (x + 9, y - 6)], ink3, w=K.AXIS))
    body.append(K.text(x + 11, y - 5, [("θ", "math"), (" = 0,  ", "up"), ("f", "math"), (" = 1", "up")], size=K.TICK_PT, fill=ink2))
    fx, fy = FQ.mean(axis=0)
    body.append(K.text(fx, fy + 6, [("flat face, ", "sans"), ("f", "math"), (" = −1", "up")], fill=acc, anchor="middle", weight=600))
    body.append(K.text(6, 11, [("the curve (cos ", "sans"), ("θ", "math"), (", sin ", "sans"), ("θ", "math"),
                                (", cos 3", "sans"), ("θ", "math"), (") and its roof, seen from below", "sans")], fill=ink))
    # "roof" on the membrane's edge, at a point of the left ruled piece
    lx, ly = at([np.cos(3.75), np.sin(3.75), f(3.75)[0]])
    body.append(K.text(lx + 6, ly + 3, "roof", fill=acc, weight=600))
    # the plane's label, outside the surface, with a leader to the strip
    ex, ey = (CQ[0] + CQ[1]) / 2                     # the leader ends on the chord, at its midpoint
    tx, ty = W3 + 6, H - 30
    body.append(K.line([(ex, ey), (tx - 3, ty - 4)], ink3, w=K.HAIR))
    body.append(K.text(tx, ty, [("a plane under the curve", "sans")], size=K.TICK_PT, fill=ink2))
    body.append(K.text(tx, ty + 9, [("touches the roof along ", "sans"), ("z", "math"), (" = 0.7", "up")], size=K.TICK_PT, fill=ink2))

    # ---- the map: the same roof from straight above, as the tiling of the disc
    r = (W - W3) / 2 - 24
    mx0, my0 = W3 + (W - W3) / 2 - 4, pad_t + r + 14
    xy = lambda t, rad=r: (mx0 + rad * np.cos(t), my0 - rad * np.sin(t))
    body += K.compass(mx0, my0, r, labels=True, theta_arrow=False)
    for c0, c1 in chords:
        body.append(K.line([xy(c0), xy(c1)], acc, w=0.45, op=0.85))
    body.append(K.poly([xy(c) for c in cs], "none", stroke=acc, w=0.9))
    body.append(K.line([(mx0 + r * Z0, my0 - r * np.sin(t0)), (mx0 + r * Z0, my0 + r * np.sin(t0))], ink, w=1.1))
    body.append(K.line([xy(t) for t in np.linspace(0, 2 * np.pi, 241)], ink3, w=K.AXIS, close=True))
    for c in cs:
        body.append(K.atom(*xy(c)))
    # the bearing of the view: an arrow from outside the disc toward its centre
    b = np.radians(a.az)
    p_out, p_in = xy(b, r + 17), xy(b, r + 6)
    body.append(K.line([p_out, p_in], ink2, w=K.AXIS))
    d = np.subtract(p_in, p_out); d /= np.hypot(*d); nn = np.array([-d[1], d[0]])
    tip = np.array(p_in)
    body.append(K.line([tuple(tip - 2.6 * d + 1.3 * nn), tuple(tip), tuple(tip - 2.6 * d - 1.3 * nn)], ink2, w=K.AXIS))
    lx, ly = xy(b, r + 18)
    body.append(K.text(lx - 4, ly + 9, "the view", size=K.TICK_PT, fill=ink2, anchor="middle"))
    body.append(K.text(mx0, my0 - r - 9, "from above: the tiling", size=K.TICK_PT, fill=ink2, anchor="middle"))

    svg = K.svg(W, H, body, "The roof as a surface",
                "Left: the space curve (cos θ, sin θ, cos 3θ) and its lower convex hull, the roof, seen from "
                "below at a low angle: three ruled pieces and one flat triangle at height −1, and a strip of a "
                "plane under the curve touching the roof along the chord z = 0.7. Right: the disc of states "
                "seen from above, cut by the same chords and the triangle, with the chord z = 0.7 and the "
                "bearing of the view.")
    K.write("roof-hull", svg)


if __name__ == "__main__":
    main()
