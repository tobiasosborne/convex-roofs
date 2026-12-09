"""make_schur_discs: every way of mixing one state is a list of points, each free in a disc.

Question: what does the set of all ensembles of one rebit state look like? Fix m = γ₁ inside the
disc. An ensemble of mean m is named by its list of next choices γ₂, γ₃, …, each a point of a
closed unit disc (node rb-schur, Statements 1 and 2): the same discs whatever m is. A choice on the
rim ends the list, and the ensemble then has exactly that many pure states. Choosing the centre
every time gives the Poisson (Brownian exit) ensemble (Statement 3). The figure draws three
ensembles of m = 0.35 + 0.2i, each beside its first three free choices. (For a pure m, |m| = 1,
there is one ensemble and no free choice: the discs are free only for mixed states.)
Drawn at the journal column width (4.30 in), so every label is at its printed size (≥ 7 pt).

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_schur_discs.py
Reads:  runs/rebit/rb-schur/nested-discs.json (m; for each ensemble its locations, weights and the
        levels n = 2, 3, 4 with centre, radius, moment, gamma and the stopping flag).
        The density drawn for the Poisson ensembles is the Poisson kernel of rb-schur Statement 3 at
        the data's locations, mixed with the data's weights, on a logarithmic scale from 1/100 to 100
        times the uniform density (checked: the thinnest tail is still more than 1 pt long). Checked below: weights add to 1 and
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


def band(cx, cy, R, dens_fn, L):
    """A density on the circle as a band outward from the rim: length L·log10(p/P_LO)/log10(P_HI/P_LO),
    p relative to uniform; one scale for every row (P_LO..P_HI), so the tails show as a thin band."""
    th = 2 * np.pi * np.arange(720) / 720
    ln = L * np.clip(np.log10(dens_fn(th) / P_LO) / np.log10(P_HI / P_LO), 0, 1)
    outer = [(cx + (R + l) * np.cos(t), cy - (R + l) * np.sin(t)) for t, l in zip(th, ln)]
    inner = [(cx + R * np.cos(t), cy - R * np.sin(t)) for t in th[::-1]]
    return [f'<path d="{K.path_d(outer, True)} {K.path_d(inner, True)}" fill="{K.C["ink"]}" '
            f'fill-opacity="0.13" fill-rule="evenodd"/>',
            K.line(outer, K.C["ink"], w=0.5, close=True)], ln.min()


def subtext(*a, **k):
    """K.text with every subscript at least the house minimum, 7 pt (K.text sets it at 0.7 of the size)."""
    size = k.get("size", K.LABEL_PT)
    return K.text(*a, **k).replace(f'font-size="{K.f2(size * 0.7)}"', f'font-size="{K.f2(max(7.0, size * 0.7))}"')


P_LO, P_HI = 0.01, 100.0      # the band's scale: density 1/100 to 100 times uniform (logarithmic)
LOUPE = 6.0                   # enlargement of the detail at the rim


def main():
    d = json.loads(DATA.read_text())
    check(d)
    m = cx_(d["m"])
    ink, ink2, ink3, rule = K.C["ink"], K.C["ink_2"], K.C["ink_3"], K.C["rule"]

    W = K.rf.width("column") * K.PT   # the journal column, 4.30 in: labels at their printed size
    R0 = 24.0                 # the disc of states
    L = 14.0                  # longest band (density 100 times uniform)
    r = 18.0                  # each disc of a free choice
    x0 = 50.0                 # centre of the disc of states
    xs = [128.0, 180.0, 232.0]  # centres of the discs of γ₂, γ₃, γ₄
    xe = 259.0                # where the note on how the list goes on starts
    cys = [70.0, 170.0, 262.0]
    H = cys[-1] + R0 + 24
    lab, tick = K.LABEL_PT, K.TICK_PT
    body = []

    # column heads
    body.append(K.text(0, 11, [("the ensemble, mean ", "sans"), ("m", "math")], size=lab, fill=ink2))
    body.append(K.text(xs[1], 11, [("rescaled choices: the same discs for every mixed ", "sans"), ("m", "math")],
                       size=lab, fill=ink2, anchor="middle"))
    body.append(K.text(0, 22, "dotted: the uniform density", size=tick, fill=ink3))
    for k, x in enumerate(xs):
        body.append(subtext(x, 36, [("γ", "math"), (str(k + 2), "sub")], size=9, fill=ink, anchor="middle"))

    gaps = {}
    for i, e in enumerate(d["ensembles"]):
        cy = cys[i]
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
            dens = lambda th, loc=loc, w=w: sum(wk * 2 * np.pi * poisson(a, th) for wk, a in zip(w, loc))
            b, lmin = band(x0, cy, R0, dens, L)
            assert lmin > 1.0, (e["name"], lmin)       # the thinnest tail still shows (≥ 1 pt)
            body += b
            body.append(K.line([xy(t, R0 + L / 2) for t in np.linspace(0, 2 * np.pi, 181)], ink3, w=K.HAIR,
                               close=True, dash="0.5 1.6"))
        body.append(K.line([xy(t) for t in np.linspace(0, 2 * np.pi, 241)], ink3, w=K.AXIS, close=True))
        if e["support_type"] == "circle atoms":
            for t, s in zip(np.angle(loc), K.wfmt(w)):
                body.append(K.atom(*xy(t)))
                c = np.cos(t)
                anc = "start" if c > 0.45 else "end" if c < -0.45 else "middle"
                lx, ly = xy(t, R0 + (4.0 if anc != "middle" else 8.0))
                body.append(K.text(lx, ly + 2.4, s, size=tick, fill=ink, anchor=anc))
        body.append(K.state(mx, my))
        if i == 0:
            body.append(K.text(mx + 3.0, my - 4.0, [("m", "math")], size=8.5, fill=ink))
        body.append(K.text(x0, cy + R0 + 19, NAMES.get(e["name"], e["name"]), size=lab, fill=ink, anchor="middle"))

        # the free choices
        for k, (x, lv) in enumerate(zip(xs, e["levels"])):
            body.append(K.line([(x - r, cy), (x + r, cy)], rule, w=K.HAIR))
            body.append(K.line([(x, cy - r), (x, cy + r)], rule, w=K.HAIR))
            body.append(K.line([(x + r * np.cos(t), cy - r * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 181)],
                               ink3, w=K.AXIS, close=True))
            g = cx_(lv["gamma"])
            body.append(K.atom(x + r * g.real, cy - r * g.imag, r=1.8))
            gaps[(i, k)] = r * (1 - abs(g))

        # an interior choice near the rim: an enlarged detail shows the paper between it and the rim
        g2 = cx_(e["levels"][0]["gamma"])
        if not e["levels"][0]["terminates"] and abs(g2) > 0.85:
            x = xs[0]
            px, py = x + r * g2.real, cy - r * g2.imag
            lr = 12.0                                  # radius of the loupe
            qx, qy = x - 3.0, cy - r - 23.0            # its centre, above the disc
            sr = lr / LOUPE                            # radius of the spot it enlarges
            body.append(K.circle(px, py, sr, stroke=ink2, w=K.HAIR))
            # the two tangents from the spot to the loupe (outer common tangents of two circles)
            dx, dy = qx - px, qy - py
            dd = np.hypot(dx, dy)
            ang = np.arctan2(dy, dx)
            beta = np.arccos((sr - lr) / dd)
            for s in (+1, -1):
                a = ang + s * beta
                body.append(K.line([(px + sr * np.cos(a), py + sr * np.sin(a)),
                                    (qx + lr * np.cos(a), qy + lr * np.sin(a))], ink3, w=K.HAIR))
            body.append(K.circle(qx, qy, lr, fill=K.C["paper"], stroke=ink2, w=K.HAIR))
            # inside: the rim of the γ₂ disc enlarged LOUPE times about the choice
            ccx, ccy = qx + LOUPE * (x - px), qy + LOUPE * (cy - py)
            Rr = LOUPE * r
            phi = np.arctan2(-(py - cy), px - x)
            arc = []
            for t in np.linspace(phi - 0.2, phi + 0.2, 121):
                ax_, ay_ = ccx + Rr * np.cos(t), ccy - Rr * np.sin(t)
                if np.hypot(ax_ - qx, ay_ - qy) <= lr - 0.4:
                    arc.append((ax_, ay_))
            body.append(K.line(arc, ink3, w=K.AXIS))
            body.append(K.atom(qx, qy, r=1.8))
            assert LOUPE * gaps[(i, 0)] - 1.8 > 5.0      # paper between dot and rim in the loupe
            body.append(subtext(qx + lr + 4, qy - 1.5, [("|γ", "math"), ("2", "sub"), ("| = ", "up"),
                                                       (f"{abs(g2):.2f}", "up")], size=tick + 0.5, fill=ink))
            body.append(K.text(qx + lr + 4, qy + 7.5, f"inside; shown {LOUPE:g}× larger", size=tick, fill=ink2))

        # how the list goes on
        last = e["levels"][-1]
        if last["terminates"]:
            g = cx_(last["gamma"])
            x = xs[len(e["levels"]) - 1]
            body.append(subtext(x + r * g.real + 3.5, cy - r * g.imag - 3.5, [("|γ", "math"), (str(last["n"]), "sub"),
                                                                            ("| = 1", "up")],
                               size=tick + 0.5, fill=ink))
            lines = ["on the rim:", "the list stops,", f"{len(loc)} pure states"]
        elif e["support_type"] == "Poisson kernels" and len(loc) == 1:
            lines = ["every choice", "the centre,", "for ever"]
        else:
            lines = ["every choice", "inside,", "for ever"]
        for j, s in enumerate(lines):
            body.append(K.text(xe, cy - 6 + 9 * j, s, size=tick, fill=ink2))

    svg = K.svg(W, H, [b for b in body if b], "Every ensemble of one mixed state, as points in discs",
                "Three ensembles of the state m = 0.35 + 0.2i, one per row: the Poisson spread, two "
                "Poisson peaks (both drawn as a band whose length is the logarithm of the density, the dotted "
                "circle marking the uniform density), and four pure states with their weights. Beside each, its "
                "next three choices gamma 2, 3, 4, each a point of its own unit disc; the discs are the same for "
                "every mixed m. The Poisson spread sits at every centre; the two peaks' first choice is near the "
                "rim but inside it (modulus 0.92, enlarged); the four-atom ensemble ends on the rim at gamma 4.")
    K.write("schur-discs", svg)


if __name__ == "__main__":
    main()
