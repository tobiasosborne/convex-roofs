"""make_entropy_roof: the entropy roof depends on x alone; its profile F(|x|).

Question: what is the roof of f(θ) = h₂((1 + cos θ)/2), the entropy of a Z measurement on the pure
rebit P(θ)? θ and π − θ have the same cost, so the roof is straight and level over every chord
x = const that joins them: the roof is a function F(|x|) of x alone. Left: the disc cut into those
level chords (one pair θ, π − θ picked out). Right, at the same height x as each chord: a bar whose
length is the roof on that chord, so the bars' ends trace the profile F(|x|).

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_entropy_roof.py
Reads:  runs/rebit/core/pictures/ent.json: tiling.chords (exact chords) and states[] (m, roof,
        atoms). The profile is drawn from the closed form F(x) = h₂((1 + √(1 − x²))/2), the cost at
        the chord's end; the script checks it against every state's roof in the data (≤ 1e-9).
Writes: rebit/figures/entropy-roof.svg. Deterministic.
"""
from __future__ import annotations

import numpy as np

import figkit as K

GAP = 2 * np.pi / 40
PICK = (0.0, 0.6)          # the state whose chord and atoms are picked out (one of the data states)


def h2(p):
    p = np.clip(p, 1e-300, 1)
    q = np.clip(1 - p, 1e-300, 1)
    return -(p * np.log2(p) + q * np.log2(q))


def F(x):
    return h2((1 + np.sqrt(np.clip(1 - np.asarray(x, float) ** 2, 0, 1))) / 2)


def main():
    pic = K.picture("ent")
    for s in pic["states"]:
        assert abs(F(abs(s["m"][1])) - s["roof"]) < 1e-9, s["m"]
    st = next(s for s in pic["states"] if s["m"] == list(PICK))
    ink, ink2, ink3, acc, rule = (K.C[k] for k in ("ink", "ink_2", "ink_3", "accent", "rule"))

    W = K.W_WORKING
    r = 66.0
    cx, cy = 14 + r, 26 + r
    H = cy + r + 34
    x0 = cx + r + 46                      # the profile: F = 0 at x0, F = 1 at x1
    x1 = W - 20
    Xp = lambda Fv: x0 + (x1 - x0) * Fv
    Yp = lambda x: cy - r * x
    xy = lambda t, rad=r: (cx + rad * np.cos(t), cy - rad * np.sin(t))
    body = []

    # ---- the disc and its level chords; the bars at the same heights
    body += K.compass(cx, cy, r, axes=True, labels=True, theta_arrow=True)
    chords = K.even_chords([(a, b) for a, b, ok in pic["tiling"]["chords"]], GAP)
    for a, b in chords:
        x = np.sin(a)
        body.append(K.line([xy(a), xy(b)], acc, w=0.45, op=0.9))
        body.append(K.line([(Xp(0), Yp(x)), (Xp(F(abs(x))), Yp(x))], acc, w=0.45, op=0.9))
    body.append(K.line([xy(t) for t in np.linspace(0, 2 * np.pi, 241)], ink3, w=K.AXIS, close=True))

    # ---- the profile and its axes
    body.append(K.line([(Xp(0), Yp(-1)), (Xp(0), Yp(1))], ink3, w=K.AXIS))
    body.append(K.line([(Xp(0), Yp(-1) + 6), (Xp(1), Yp(-1) + 6)], ink3, w=K.AXIS))
    for v in (0, 0.5, 1):
        body.append(K.line([(Xp(v), Yp(-1) + 6), (Xp(v), Yp(-1) + 8.5)], ink3, w=K.AXIS))
        body.append(K.text(Xp(v), Yp(-1) + 17, [(f"{v:g}", "up")], size=K.TICK_PT, fill=ink2, anchor="middle"))
    body.append(K.text(Xp(1) + 4, Yp(-1) + 26, [("roof", "sans")], size=K.TICK_PT, fill=ink2, anchor="end"))
    for v in (-1, 0, 1):
        body.append(K.line([(Xp(0) - 2.5, Yp(v)), (Xp(0), Yp(v))], ink3, w=K.AXIS))
        body.append(K.text(Xp(0) - 4.5, Yp(v) + 2.5, [(f"{v:g}".replace("-", "−"), "up")], size=K.TICK_PT, fill=ink2, anchor="end"))
    body.append(K.text(Xp(0) - 4.5, Yp(1) - 7, [("x", "math")], size=K.TICK_PT + 0.5, fill=ink2, anchor="end"))
    for v in (-1, 1):                                  # dotted level guides at x = ±1
        body.append(K.line([(cx, Yp(v)), (Xp(0) - 7, Yp(v))], rule, w=K.HAIR, dash="0.8 2"))
    xs = np.linspace(-1, 1, 801)
    body.append(K.line([(Xp(F(abs(x))), Yp(x)) for x in xs], acc, w=K.DATA))
    body.append(K.text(Xp(F(0.6)) + 7, Yp(-0.6) + 2.5, [("F", "math"), ("(|", "up"), ("x", "math"), ("|)", "up")],
                       fill=acc, anchor="start", weight=600))

    # ---- one pair θ, π − θ: its chord, its atoms, its state, its bar
    (ta, pa), (tb, pb) = st["atoms"]
    xm = st["m"][1]
    body.append(K.line([xy(ta), xy(tb)], ink, w=1.0))
    body.append(K.line([(Xp(0), Yp(xm)), (Xp(st["roof"]), Yp(xm))], ink, w=1.0))
    for t in (ta, tb):
        body.append(K.atom(*xy(t)))
    lx, ly = xy(ta, r + 7)
    body.append(K.text(lx, ly, [("θ", "math")], size=K.TICK_PT + 0.5, fill=ink))
    lx, ly = xy(tb, r + 7)
    body.append(K.text(lx, ly, [("π − ", "up"), ("θ", "math")], size=K.TICK_PT + 0.5, fill=ink, anchor="end"))
    # all data states: rings on the disc and on the profile (equal x, equal roof)
    for s in pic["states"]:
        z, x = s["m"]
        body.append(K.state(cx + r * z, cy - r * x, r=1.9))
        body.append(K.state(Xp(s["roof"]), Yp(x), r=1.9))
    body.append(K.text(Xp(st["roof"]) + 5, Yp(xm) + 2.5,
                       [("F", "math"), (f"({xm:g}) = ", "up"), (f"{st['roof']:.3f}", "up")], size=K.TICK_PT, fill=ink))
    xs_ = [s["m"][1] for s in pic["states"]]
    xq = next((x for x in xs_ if x != 0 and xs_.count(x) == 2), None)   # two states, one x
    if xq is not None:
        zq = [s for s in pic["states"] if s["m"][1] == xq]
        assert abs(zq[0]["roof"] - zq[1]["roof"]) < 1e-9
        px, py = Xp(zq[0]["roof"]), Yp(xq)
        tx, ty = Xp(0.3), Yp(0.27)
        body.append(K.line([(px + 2, py - 2), (tx - 2, ty + 2)], ink3, w=K.HAIR))
        body.append(K.text(tx, ty, [("two states with ", "sans"), ("x", "math"), (f" = {xq:g}: one roof", "up")],
                           size=K.TICK_PT, fill=ink2))
    body.append(K.text(cx, cy + r + 26, [("level chords ", "sans"), ("x", "math"), (" = const", "up")],
                       size=K.LABEL_PT, fill=ink2, anchor="middle"))
    body.append(K.text(6, 11, [("cost ", "sans"), ("h", "math"), ("2", "sub"), ("((1 + cos ", "up"), ("θ", "math"),
                                (")/2)", "up"), (": the roof depends on ", "sans"), ("x", "math"), (" alone", "sans")], fill=ink))
    svg = K.svg(W, H, body, "The entropy roof",
                "Left: the disc of states cut into level chords x = const (vermilion); one chord joining θ and "
                "π − θ in black with its two pure states. Right, at the same heights: bars whose length is the "
                "roof on each chord; their ends trace the profile F(|x|), 0 at x = 0 and 1 at x = ±1. Rings: "
                "the states of the data, on the disc and at their roof value; two with x = 0.1 have the same roof.")
    K.write("entropy-roof", svg)


if __name__ == "__main__":
    main()
