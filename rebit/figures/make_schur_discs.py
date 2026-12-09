"""make_schur_discs: every way of mixing one state is a list of points, each free in a disc.

Question: what does the set of all ensembles of one rebit state look like? Fix m = γ₁ inside the
disc. An ensemble of mean m is named by its list of next choices γ₂, γ₃, …, each a point of a
closed unit disc (node rb-schur, Statements 1 and 2): the same discs whatever m is. A choice on the
rim ends the list, and the ensemble then has exactly that many pure states. Choosing the centre
every time gives the Poisson (Brownian exit) ensemble (Statement 3). The figure draws three
ensembles of m = 0.35 + 0.2i, each beside its first three free choices.

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_schur_discs.py
Reads:  runs/rebit/rb-schur/nested-discs.json (m; for each ensemble its locations, weights and the
        levels n = 2, 3, 4 with centre, radius, moment, gamma and the stopping flag).
        The density drawn for the Poisson ensembles is the Poisson kernel of rb-schur Statement 3 at
        the data's locations, mixed with the data's weights. Checked below: weights add to 1 and
        their mean is m; each gamma = (moment − centre) / radius; the moments of the drawn
        ensemble agree with the data's moments; the last gamma of the four-atom ensemble is
        (−1)³ times the product of its atoms (rb-schur, equation eq-last-parameter).
Writes: rebit/figures/schur-discs.svg. Deterministic.
"""
from __future__ import annotations

import json

import numpy as np

import figkit as K

DATA = K.REPO / "runs/rebit/rb-schur/nested-discs.json"
NAMES = {"Poisson ensemble": "the Poisson spread",
         "Two Poisson peaks": "two Poisson peaks",
         "Four pure states": "four pure states"}


def cx_(v):
    return complex(v[0], v[1])


def poisson(a, th):
    """Poisson kernel at the point a of the disc, density relative to dθ."""
    return (1 - abs(a) ** 2) / (2 * np.pi * abs(np.exp(1j * th) - a) ** 2)


def check(d):
    m = cx_(d["m"])
    fine = 2 * np.pi * (np.arange(200000) + 0.5) / 200000
    for e in d["ensembles"]:
        loc = np.array([cx_(v) for v in e["locations"]])
        w = np.array(e["weights"])
        assert abs(w.sum() - 1) < 1e-12 and abs((w * loc).sum() - m) < 1e-12, e["name"]
        for lv in e["levels"]:
            g = (cx_(lv["moment"]) - cx_(lv["centre"])) / lv["radius"]
            assert abs(g - cx_(lv["gamma"])) < 1e-9, (e["name"], lv["n"])
            n = lv["n"]
            if e["support_type"] == "circle atoms":
                c = (w * loc ** n).sum()
            else:   # a Poisson kernel at a has moments a^n (rb-schur Statement 3)
                c = (w * loc ** n).sum()
                dens = sum(wk * poisson(a, fine) for wk, a in zip(w, loc))
                cq = (dens * np.exp(1j * n * fine)).sum() * 2 * np.pi / len(fine)
                assert abs(cq - c) < 1e-6, (e["name"], n, abs(cq - c))
            assert abs(c - cx_(lv["moment"])) < 1e-12, (e["name"], n)
        if e["support_type"] == "circle atoms":
            assert e["levels"][-1]["terminates"] and len(loc) == e["levels"][-1]["n"]
            last = cx_(e["levels"][-1]["gamma"])
            assert abs(last - (-1) ** (len(loc) - 1) * np.prod(loc)) < 1e-12
            assert abs(abs(last) - 1) < 1e-12
        else:
            assert not any(lv["terminates"] for lv in e["levels"])


def main():
    d = json.loads(DATA.read_text())
    check(d)
    m = cx_(d["m"])
    ink, ink2, ink3, rule = K.C["ink"], K.C["ink_2"], K.C["ink_3"], K.C["rule"]

    W = K.W_WORKING
    R0 = 27.0                 # the disc of states
    r = 19.0                  # each disc of a free choice
    x0 = 54.0                 # centre of the disc of states
    xs = [136.0, 194.0, 252.0]  # centres of the discs of γ₂, γ₃, γ₄
    xe = 284.0                # where each list ends or goes on
    top = 46.0
    row_h = 86.0
    H = top + 3 * row_h - 12
    body = []

    # column heads
    body.append(K.text(x0, 14, [("the ensemble, mean ", "sans"), ("m", "math")], size=K.LABEL_PT, fill=ink2, anchor="middle"))
    body.append(K.text(xs[1], 14, [("its next choices, the same discs for every ", "sans"), ("m", "math")],
                       size=K.LABEL_PT, fill=ink2, anchor="middle"))
    for k, x in enumerate(xs):
        body.append(K.text(x, 30, [("γ", "math"), (str(k + 2), "sub")], size=9, fill=ink, anchor="middle"))
    for x in ((xs[0] + xs[1]) / 2, (xs[1] + xs[2]) / 2, (xs[2] + xe) / 2 + 2):
        body.append(K.text(x, 30, "×", size=9, fill=ink3, anchor="middle"))
    body.append(K.text(xe + 2, 30, "⋯", size=9, fill=ink3))

    for i, e in enumerate(d["ensembles"]):
        cy = top + R0 + 6 + i * row_h
        loc = np.array([cx_(v) for v in e["locations"]])
        w = np.array(e["weights"])
        xy = lambda t, rad=R0: (x0 + rad * np.cos(t), cy - rad * np.sin(t))
        mx, my = x0 + R0 * m.real, cy - R0 * m.imag

        # the disc of states and the ensemble on its rim
        body += K.compass(x0, cy, R0, labels=False, theta_arrow=False)
        if e["support_type"] == "circle atoms":
            for t in np.angle(loc):
                body.append(K.line([(mx, my), xy(t)], ink2, w=0.6))
        else:
            # comb outside the circle: length ∝ the probability in each of 180 equal arcs (exact
            # bin averages of the density, so a narrow peak is not missed between samples)
            nb, sub = 180, 200
            fine = 2 * np.pi * (np.arange(nb * sub) + 0.5) / (nb * sub)
            dens = sum(wk * poisson(a, fine) for wk, a in zip(w, loc))
            binned = dens.reshape(nb, sub).mean(axis=1)
            tb = 2 * np.pi * (np.arange(nb) + 0.5) / nb
            sc = 13.0 / binned.max()
            for t, v in zip(tb, binned):
                if sc * v > 0.25:
                    body.append(K.line([xy(t), xy(t, R0 + sc * v)], ink, w=0.3))
        body.append(K.line([xy(t) for t in np.linspace(0, 2 * np.pi, 241)], ink3, w=K.AXIS, close=True))
        if e["support_type"] == "circle atoms":
            for t, s in zip(np.angle(loc), K.wfmt(w)):
                body.append(K.atom(*xy(t)))
                c = np.cos(t)
                anc = "start" if c > 0.45 else "end" if c < -0.45 else "middle"
                lx, ly = xy(t, R0 + (4.5 if anc != "middle" else 8.5))
                body.append(K.text(lx, ly + 2.4, s, size=K.TICK_PT - 0.5, fill=ink, anchor=anc))
        body.append(K.state(mx, my))
        if i == 0:
            body.append(K.text(mx + 3.2, my - 4.2, [("m", "math")], size=8.5, fill=ink))
        body.append(K.text(x0, cy + R0 + 12.5, NAMES.get(e["name"], e["name"]), size=K.LABEL_PT, fill=ink, anchor="middle"))

        # the free choices
        for k, (x, lv) in enumerate(zip(xs, e["levels"])):
            body.append(K.line([(x - r, cy), (x + r, cy)], rule, w=K.HAIR))
            body.append(K.line([(x, cy - r), (x, cy + r)], rule, w=K.HAIR))
            body.append(K.line([(x + r * np.cos(t), cy - r * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 181)],
                               ink3, w=K.AXIS, close=True))
            g = cx_(lv["gamma"])
            body.append(K.atom(x + r * g.real, cy - r * g.imag, r=2.1))
        # how the list goes on
        last = e["levels"][-1]
        if last["terminates"]:
            body.append(K.text(xe - 4, cy - 2, "on the rim:", size=K.TICK_PT - 0.5, fill=ink2))
            body.append(K.text(xe - 4, cy + 7, f"stops, {len(loc)} atoms", size=K.TICK_PT - 0.5, fill=ink2))
        elif e["support_type"] == "Poisson kernels" and len(loc) == 1:
            body.append(K.text(xe - 4, cy + 2.5, "centres for ever", size=K.TICK_PT - 0.5, fill=ink2))
        else:
            body.append(K.text(xe - 4, cy + 2.5, "inside for ever", size=K.TICK_PT - 0.5, fill=ink2))

    svg = K.svg(W, H, [b for b in body if b], "Every ensemble of one state, as points in discs",
                "Three ensembles of the state m = 0.35 + 0.2i, one per row: the Poisson spread, two "
                "Poisson peaks, and four pure states with their weights. Beside each, its next three "
                "choices gamma 2, 3, 4, each a point of its own unit disc; the discs are the same for "
                "every m. The Poisson spread sits at every centre; the four-atom ensemble ends on the rim "
                "at gamma 4.")
    K.write("schur-discs", svg)


if __name__ == "__main__":
    main()
