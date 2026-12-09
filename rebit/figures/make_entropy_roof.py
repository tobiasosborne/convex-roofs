"""make_entropy_roof: the entropy cost on the circle and its roof F(|x|) over the disc.

Question: what is the roof of f(θ) = h₂((1 + cos θ)/2), the entropy of a Z measurement on the
pure rebit P(θ)? Its chords are vertical (x = const) and level, so the roof is F(|x|): the
entanglement of formation of the real two-qubit states on span{|00⟩, |11⟩} (the rebit's Bloch
number m = z + ix; x is the coherence between 00 and 11).

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_entropy_roof.py
Reads:  runs/rebit/core/pictures/ent.json (exact chords) and the cost `ent` of src/rebit.
Writes: rebit/figures/entropy-roof.svg. Deterministic. Drawing code shared with make_roof_hull.py.
"""
from __future__ import annotations

import numpy as np

import figkit as K
from make_roof_hull import draw


def main():
    body, W, H, at, R, pic, floor = draw("ent", az=-8.0, el=33.0, zs=0.8, floor_gap=0.5,
                                         every_floor=4, every_roof=4, pad_r=20, pad_b=16, pad_t=20)
    ink, acc = K.C["ink"], K.C["accent"]
    # the cost on the circle: at its top, θ = π/2 (f = 1)
    x, y = at([0.0, -1.0, 1.0])
    body.append(K.text(6, 16, [("cost ", "sans"), ("h", "math"), ("2", "sub"), ("((1 + cos ", "up"),
                                       ("θ", "math"), (")/2)", "up"), (" on the circle", "sans")], fill=ink))
    # the roof: on the level ruling at x = 0.55, beside the curve
    xx = 0.62
    zz = np.sqrt(1 - xx ** 2)
    Fx = float(R.roof(np.array([[0.0, xx]]))[0])
    x, y = at([0.0, -xx, Fx])
    body.append(K.text(x, y + 2.5, [("roof ", "sans"), ("F", "math"), ("(|", "up"), ("x", "math"), ("|)", "up")],
                       fill=acc, anchor="middle", weight=600))
    # the zero ridge: F = 0 on the z axis (x = 0), the product states' line
    x, y = at([1.0, 0.0, 0.0])
    body.append(K.text(x + 10, y + 4, [("F", "math"), (" = 0 on the ", "sans"), ("z", "math"), (" axis", "sans")]))
    x, y = at([np.cos(-0.35), np.sin(-0.35), floor])
    body.append(K.text(x + 6, y + 8, [("the disc: level chords, ", "sans"), ("x", "math"), (" = const", "up")]))
    svg = K.svg(W, H, body, "The entropy roof",
                "The entropy cost on the circle, the space curve (cos θ, sin θ, h₂((1+cos θ)/2)), and its "
                "roof, ruled by level chords x = const, so that the roof is F(|x|); below it the disc "
                "cut into those vertical chords.")
    K.write("entropy-roof", svg)


if __name__ == "__main__":
    main()
