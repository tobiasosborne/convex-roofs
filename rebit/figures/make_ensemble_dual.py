"""make_ensemble_dual: one state, its optimal ensemble, and the polynomial that proves it optimal.

Question: why is the ensemble optimal? The dual witness y(θ) = a + Re(conj(b) e^{iθ}) is a plane
under the curve; t = f − y − e = |q|² ≥ 0 is a nonnegative trigonometric polynomial, and it is
zero exactly at the atoms of the optimal ensemble. Left: the disc, the state m, its three atoms
(small rings, weights printed) joined to m, and t wrapped round the circle (radius 1 + κ·t), touching the
circle at the atoms. Right: the same t over the angle, touching zero at the same three angles.

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_ensemble_dual.py
Reads:  runs/rebit/core/pictures/q4.json → states[m = 0.35 + 0.2i]: atoms, witness, t_on_circle
        (t at θ = 2πi/720), t_at_atoms; tiling.faces (the flat triangle containing m).
Writes: rebit/figures/ensemble-dual.svg. Deterministic.
"""
from __future__ import annotations

import numpy as np

import figkit as K

KEY, M = "q4", (0.35, 0.2)


def main():
    pic = K.picture(KEY)
    st = next(s for s in pic["states"] if s["m"] == list(M))
    atoms = np.array(st["atoms"])                       # [[θ, p]]
    t = np.array(st["t_on_circle"])
    th = 2 * np.pi * np.arange(len(t)) / len(t)
    th_c, t_c = np.r_[th, 2 * np.pi], np.r_[t, t[0]]
    ink, ink2, ink3, acc, blue, rule = (K.C[k] for k in ("ink", "ink_2", "ink_3", "accent", "blue", "rule"))

    W = K.W_WORKING
    r = 62.0                       # disc radius, pt
    kappa = 0.22                   # radial scale of the wrapped t (t ≤ max t)
    tmax = t.max()
    Rw = r * (1 + kappa)           # outer reach of the wrap at t = max ... scaled below
    sc = kappa * r / tmax * 1.6    # pt per unit of t, wrapped
    reach = r + sc * tmax
    cx, cy = reach + 10, reach + 6
    H = 2 * reach + 12
    body = []
    xy = lambda a, rad=r: (cx + rad * np.cos(a), cy - rad * np.sin(a))

    # the flat face of the roof that contains m (its corners are the atoms)
    face = min(pic["tiling"]["faces"], key=lambda F: np.abs(np.sort(F["corners"])[:, None] - np.sort(atoms[:, 0])).min(axis=0).sum())
    body.append(K.poly([xy(a) for a in face["corners"]], acc, op=0.10, stroke=acc, w=0.8))
    # frame: θ = 0 tick and the direction of θ (the weights tie each atom to its zero on the right)
    body += K.compass(cx, cy, r, axes=False, labels=True)
    # circle of pure states
    body.append(K.line([xy(a) for a in th_c], ink3, w=K.AXIS))
    # the ensemble: atoms joined to m
    mx, my = cx + r * M[0], cy - r * M[1]
    for a, p in atoms:
        body.append(K.line([(mx, my), xy(a)], ink2, w=0.6))
    ring = lambda x, y: K.circle(x, y, 2.1, fill=K.C["paper"], stroke=ink, w=0.8)
    for a, p in atoms:
        body.append(ring(*xy(a)))
    # t wrapped: radius r + sc·t, drawn over the rings so the touching shows
    body.append(K.line([xy(a, r + sc * v) for a, v in zip(th_c, t_c)], blue, w=1.0))
    body.append(K.state(mx, my))
    body.append(K.text(mx + 4, my + 9, [("m", "math")], size=9, fill=ink))
    W3 = K.wfmt(atoms[:, 1])
    assert sum(float(w) for w in W3) == 1.0 or abs(sum(float(w) for w in W3) - 1) < 1e-12
    for (a, p), s in zip(atoms, W3):
        x, y = xy(a, r + 13)
        body.append(K.text(x, y + 2.5, s, size=K.TICK_PT, fill=ink, anchor="middle"))

    # ---- right: t over the angle
    x0 = 2 * reach + 40
    x1 = W - 6
    yb = cy + r * 0.62                 # zero line, level with the lowest atom
    ytop = 22
    vs = (yb - ytop) / tmax
    X = lambda a: x0 + (x1 - x0) * a / (2 * np.pi)
    Y = lambda v: yb - vs * v
    body.append(K.line([(x0, yb), (x1, yb)], ink2, w=0.7))          # the zero line, firm
    body.append(K.text(x0 - 4, yb + 2.5, [("0", "up")], size=K.TICK_PT, fill=ink2, anchor="end"))
    for k, lab in [(0, "0"), (2, "2π")]:
        a = k * np.pi
        body.append(K.line([(X(a), yb), (X(a), yb + 2.5)], ink3, w=K.AXIS))
        body.append(K.text(X(a), yb + 11, [(lab, "up")], size=K.TICK_PT, fill=ink2, anchor="middle"))
    body.append(K.text(x1, yb + 21, [("θ", "math")], size=8, anchor="end"))
    for (a, p), s in zip(atoms, W3):
        body.append(ring(X(a), yb))
        body.append(K.text(X(a), yb + 11, s, size=K.TICK_PT, fill=ink, anchor="middle"))
    curve = [(X(a), Y(v)) for a, v in zip(th_c, t_c)]
    body.append(K.line(curve, blue, w=1.0))
    # the formula on the curve, at its highest point
    j = int(np.argmax(np.where((th > 1.5) & (th < 4.5), t, -1)))
    body.append(K.text(X(th[j]), Y(t[j]) - 7,
                       [("f", "math"), (" − ", "up"), ("y", "math"), (" − ", "up"), ("e", "math"),
                        (" = |", "up"), ("q", "math"), ("|²", "up")], size=8.5, fill=blue, anchor="middle"))

    svg = K.svg(W, H, body, "Ensemble and dual polynomial",
                "Left: the disc of states with the flat triangle of the roof that contains m = 0.35 + 0.2i, "
                "the three atoms of the optimal ensemble (small rings, weights printed) "
                "joined to m, and the dual polynomial t = f − y − e wrapped round the circle, touching it at "
                "the atoms. Right: t over the angle θ, touching zero at the same three angles.")
    K.write("ensemble-dual", svg)


if __name__ == "__main__":
    main()
