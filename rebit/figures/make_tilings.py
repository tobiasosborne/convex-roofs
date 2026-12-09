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

COSTS = [  # key, name drawn under the disc (None: the formula from the data's label)
    ("sq", [[("cos²", "up"), ("θ", "math")]]),
    ("c3", [[("cos 3", "up"), ("θ", "math")]]),
    ("c4", [[("cos 4", "up"), ("θ", "math")]]),
    ("q4", None),
    ("ent", [[("h", "math"), ("2", "sub"), ("((1 + cos ", "up"), ("θ", "math"), (")/2)", "up")],
             [("the entropy of a ", "sans"), ("Z", "math"), (" measurement", "sans")]]),
]
GAP = 2 * np.pi / 44   # drawn chords: one end at least this far (along the circle) from the last


def formula_lines(label, per=(3, 2, 2)):
    """The cost's label (e.g. '0.1cosθ+0.4cos2θ-…') as lines of typeset terms."""
    import re
    terms = re.findall(r"([+-]?)([0-9.]*)(cos|sin)([0-9]*)θ", label)
    out, i = [], 0
    for n in per:
        parts = []
        for sign, c, fn, k in terms[i:i + n]:
            sg = {"": "", "+": " + ", "-": " − "}[sign] if parts or i else ("−" if sign == "-" else "")
            parts += [(f"{sg}{c} {fn} {k}", "up"), ("θ", "math")]
        i += n
        if parts:
            out.append(parts)
    assert i >= len(terms)
    return out


def disc(cx, cy, r, key, name):
    pic = K.picture(key)
    acc, ink = K.C["accent"], K.C["ink"]
    out = []
    xy = lambda t: (cx + r * np.cos(t), cy - r * np.sin(t))   # m = z + i x: z right, x up
    for a, b in K.even_chords([(a, b) for a, b, ok in pic["tiling"]["chords"]], GAP):
        out.append(K.line([xy(a), xy(b)], acc, w=0.45, op=0.9))
    out += K.compass(cx, cy, r, axes=False, labels=False, theta_arrow=False)
    th = np.linspace(0, 2 * np.pi, 241)
    out.append(K.line([xy(t) for t in th], K.C["ink_3"], w=K.AXIS, close=True))
    for face in pic["tiling"]["faces"]:                      # flat pieces: outline only, no chords
        cs = np.array(face["corners"])
        out.append(K.poly([xy(t) for t in cs], "none", stroke=acc, w=0.9))
        for t in cs:
            out.append(K.atom(*xy(t), r=1.8))
    lines = name or formula_lines(pic["cost"]["label"])
    for i, parts in enumerate(lines):
        big = (i == 0 and name is not None)
        out.append(K.text(cx, cy + r + 13 + 9 * i, parts, size=(K.LABEL_PT + 0.5) if big else K.TICK_PT - 0.5,
                          fill=ink if big else K.C["ink_2"], anchor="middle"))
    return out


def key(cx, cy, r):
    """The sixth place: how to read a disc (axes z and x, θ = 0 and the direction of θ)."""
    out = K.compass(cx, cy, r, axes=True, labels=True, theta_arrow=True)
    th = np.linspace(0, 2 * np.pi, 241)
    xy = lambda t, rad=r: (cx + rad * np.cos(t), cy - rad * np.sin(t))
    out.append(K.line([xy(t) for t in th], K.C["ink_3"], w=K.AXIS, close=True))
    out.append(K.text(cx, cy + r + 13, [("the disc of states, ", "sans"), ("m", "math"), (" = ", "up"), ("z", "math"),
                                         (" + ", "up"), ("i", "math"), ("x", "math")], size=K.TICK_PT, fill=K.C["ink_2"], anchor="middle"))
    return out


def main():
    W = K.W_WORKING
    gap = 16
    r = (W - 2 * gap - 18) / 6
    row1 = 2 * r + 24
    row2 = 2 * r + 42
    top = 8
    H = top + row1 + row2
    body = []
    cx = [9 + r + i * (2 * r + gap) for i in range(3)]
    for i, (k, name) in enumerate(COSTS[:3]):
        body += disc(cx[i], top + r, r, k, name)
    for i, (k, name) in enumerate(COSTS[3:]):
        body += disc(cx[i], top + row1 + r, r, k, name)
    body += key(cx[2] - 8, top + row1 + r, r * 0.7)
    svg = K.svg(W, H, body, "How the roof cuts the disc",
                "Five discs of states at one scale, and a key. Thin vermilion lines are chords over which the "
                "roof is straight; outlined polygons are flat pieces of the roof, their corners (dots) on the "
                "circle. cos²θ: chords z = const. cos 3θ: a flat triangle. cos 4θ: a flat square. The "
                "quartic: two flat triangles. Entropy: chords x = const. The key shows the axes z, x, θ = 0 and the direction of θ.")
    K.write("tilings", svg)


if __name__ == "__main__":
    main()
