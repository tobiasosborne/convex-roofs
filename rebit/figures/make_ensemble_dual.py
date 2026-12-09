"""make_ensemble_dual: one state, its optimal ensemble, and the polynomial that proves it optimal.

Question: why is the ensemble optimal? The dual witness y(θ) = a + Re(conj(b) e^{iθ}) is a plane
under the curve; t = f − y − e = |q|² ≥ 0 is a nonnegative trigonometric polynomial, and it is
zero exactly at the atoms of the optimal ensemble. Left: the disc, the state m, its three atoms
(dot area ∝ weight) joined to m, and t wrapped round the circle (radius 1 + κ·t), touching the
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
    body.append(K.poly([xy(a) for a in face["corners"]], K.C["tint"], stroke=acc, w=0.8))
    # circle of pure states
    body.append(K.line([xy(a) for a in th_c], ink3, w=K.AXIS))
    # t wrapped: radius r + sc·t
    body.append(K.line([xy(a, r + sc * v) for a, v in zip(th_c, t_c)], blue, w=1.0))
    # the ensemble: atoms joined to m
    mx, my = cx + r * M[0], cy - r * M[1]
    for a, p in atoms:
        body.append(K.line([(mx, my), xy(a)], ink2, w=0.6))
    dot = lambda p: 2.0 + 5.2 * np.sqrt(p)              # area ∝ weight
    for a, p in atoms:
        x, y = xy(a)
        body.append(K.circle(x, y, dot(p), fill=ink))
    body.append(K.circle(mx, my, 2.2, fill=K.C["paper"], stroke=ink, w=0.9))
    body.append(K.text(mx + 4, my + 9, [("m", "math")], size=9, fill=ink))
    # weights on the atoms, outside the wrap
    for a, p in atoms:
        x, y = xy(a, r + 13)
        body.append(K.text(x, y + 2.5, f"{p:.2f}", size=K.TICK_PT, fill=ink, anchor="middle"))

    # ---- right: t over the angle
    x0 = 2 * reach + 40
    x1 = W - 4
    yb = cy + r * 0.62                 # zero line, level with the lowest atom
    ytop = 22
    vs = (yb - ytop) / tmax
    X = lambda a: x0 + (x1 - x0) * a / (2 * np.pi)
    Y = lambda v: yb - vs * v
    body.append(K.line([(x0, yb), (x1, yb)], ink3, w=K.AXIS))
    for k, lab in enumerate(["0", "π/2", "π", "3π/2", "2π"]):
        a = k * np.pi / 2
        body.append(K.line([(X(a), yb), (X(a), yb + 2.5)], ink3, w=K.AXIS))
        parts = [(lab, "up")] if lab == "0" else [(lab.replace("π", ""), "up"), ("π", "math")] if False else [(lab, "up")]
        body.append(K.text(X(a), yb + 11, parts, size=K.TICK_PT, anchor="middle"))
    body.append(K.text(x1, yb + 21, [("θ", "math")], size=8, anchor="end"))
    # the atoms on the axis: same dots, and a hairline up to the curve's touching point
    curve = [(X(a), Y(v)) for a, v in zip(th_c, t_c)]
    body.append(K.line(curve, K.C["paper"], w=3.0))
    for a, p in atoms:
        body.append(K.circle(X(a), yb, dot(p), fill=ink))
    body.append(K.line(curve, blue, w=1.0))
    # the formula on the curve, at its highest point
    j = int(np.argmax(np.where((th > 1.5) & (th < 4.5), t, -1)))
    body.append(K.text(X(th[j]), Y(t[j]) - 7,
                       [("f", "math"), (" − ", "up"), ("y", "math"), (" − ", "up"), ("e", "math"),
                        (" = |", "up"), ("q", "math"), ("|²", "up")], size=8.5, fill=blue, anchor="middle"))

    svg = K.svg(W, H, body, "Ensemble and dual polynomial",
                "Left: the disc of states with the flat triangle of the roof that contains m = 0.35 + 0.2i, "
                "the three atoms of the optimal ensemble (dot area proportional to weight, weights printed) "
                "joined to m, and the dual polynomial t = f − y − e wrapped round the circle, touching it at "
                "the atoms. Right: t over the angle θ, touching zero at the same three angles.")
    K.write("ensemble-dual", svg)


if __name__ == "__main__":
    main()
