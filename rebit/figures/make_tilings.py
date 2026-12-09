"""make_tilings: the disc of states cut into chords and flat polygons, for the five example costs.

Question: how does the roof cut the disc? Over each chord the roof is straight (the two ends are
the ensemble), over each flat polygon it is a plane (any state inside mixes the corners). Seen
side by side at one scale for cos²θ, cos 3θ, cos 4θ, a generic quartic and the entropy cost.

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_tilings.py
Reads:  runs/rebit/core/pictures/{sq,c3,c4,q4,ent}.json (tiling.chords: exact chords;
        tiling.faces: flat polygons with corners refined by Newton).
Writes: rebit/figures/tilings.svg. Deterministic.
"""
from __future__ import annotations

import numpy as np

import figkit as K

COSTS = [  # key, name drawn under the disc
    ("sq", [("cos²", "up"), ("θ", "math")]),
    ("c3", [("cos 3", "up"), ("θ", "math")]),
    ("c4", [("cos 4", "up"), ("θ", "math")]),
    ("q4", [("a quartic", "sans")]),
    ("ent", [("entropy ", "sans"), ("h", "math"), ("2", "sub"), ("((1 + cos ", "up"), ("θ", "math"), (")/2)", "up")]),
]
EVERY = 3          # draw every third chord (of 360 per cost): about 120 per disc


def disc(cx, cy, r, key, name):
    pic = K.picture(key)
    acc = K.C["accent"]
    out = []
    xy = lambda t: (cx + r * np.cos(t), cy - r * np.sin(t))   # m = z + i x: z right, x up
    chords = sorted((min(a, b), max(a, b)) for a, b, ok in pic["tiling"]["chords"])
    seen = []
    for i, (a, b) in enumerate(chords):
        if i % EVERY:
            continue
        out.append(K.line([xy(a), xy(b)], acc, w=0.3, op=0.9))
    for face in pic["tiling"]["faces"]:
        cs = np.array(face["corners"])
        P = [xy(t) for t in cs]
        out.append(K.poly(P, K.C["tint"], stroke=acc, w=0.8))
        for t in cs:
            x, y = xy(t)
            out.append(K.circle(x, y, 1.1, fill=acc))
    th = np.linspace(0, 2 * np.pi, 241)
    out.append(K.line([xy(t) for t in th], K.C["ink_3"], w=K.AXIS, close=True))
    out.append(K.text(cx, cy + r + 12, name, size=K.LABEL_PT + 0.5, fill=K.C["ink"], anchor="middle"))
    return out


def main():
    W = K.W_WORKING
    gap = 14
    r = (W - 2 * gap - 4) / 6
    row = 2 * r + 22
    H = 2 * row + 2
    body = []
    cx = [2 + r + i * (2 * r + gap) for i in range(3)]
    for i, (key, name) in enumerate(COSTS[:3]):
        body += disc(cx[i], 2 + r, r, key, name)
    for i, (key, name) in enumerate(COSTS[3:]):
        body += disc((cx[0] + cx[1]) / 2 + i * (cx[1] - cx[0]), row + 2 + r, r, key, name)
    svg = K.svg(W, H, body, "How the roof cuts the disc",
                "Five discs of states at one scale. Thin lines are chords over which the roof is "
                "straight; tinted polygons are flat pieces of the roof, with corners on the circle. "
                "cos²θ: horizontal chords. cos 3θ: a flat triangle. cos 4θ: a flat square. A quartic: "
                "two flat triangles. Entropy: vertical chords.")
    K.write("tilings", svg)


if __name__ == "__main__":
    main()
