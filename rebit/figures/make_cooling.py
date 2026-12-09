"""make_cooling: the cheapest spread sharpens onto atoms as it cools, and picks one of the tied mixtures.

Question: give every way of mixing the state m a small bonus τ for spreading out (relative entropy
to the uniform spread). How does the cheapest spread look as τ falls, and where does it end up when
many mixtures tie for the roof? Cost cos 4θ at m = 0.35 + 0.2i, inside the flat square of its roof
(corners at θ = π/4, 3π/4, 5π/4, 7π/4, the minima f = −1): at τ = 0 every mixture of the four corners
with mean m costs the roof, −1, so the mixtures tie along a segment whose ends are the two
three-corner mixtures. Cooling picks one: w = ¼(1 + s√2 z)(1 + t√2 x) at the corner (s, t)/√2
(node rb-analysis, the proof of Statement 4, final step).

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_cooling.py
Reads:  runs/rebit/rb-analysis/cooling.json: mean, theta (720 angles), tau (12 temperatures),
        series.c4[k].density (relative to dθ/2π) and mean_cost.
        The tied mixtures and the selected weights are computed here from m (not data), and checked
        against the data: the probability of each quarter of the circle at the coldest τ equals the
        selected weight to 1e-3, every density integrates to 1 with mean m.
Writes: rebit/figures/cooling.svg. Deterministic.
"""
from __future__ import annotations

import json

import numpy as np

import figkit as K

DATA = K.REPO / "runs/rebit/rb-analysis/cooling.json"
SHOW = (0, 4, 8, 11)          # indices into tau: 1, 0.081, 0.0066, 0.001
PCAP = 1000.0                 # the page's scale: band length ∝ log(1 + p), full at p = 1000


def main():
    d = json.loads(DATA.read_text())
    th = np.array(d["theta"])
    m = complex(*d["mean"])
    taus = d["tau"]
    ser = d["series"]["c4"]
    for s in ser:
        p = np.array(s["density"])
        assert abs(p.mean() - 1) < 1e-6 and abs((p * np.exp(1j * th)).mean() - m) < 1e-6

    # the four corners, the selected weights and the two ends of the tie
    corners = np.array([np.pi / 4, 3 * np.pi / 4, 5 * np.pi / 4, 7 * np.pi / 4])
    st = np.array([(1, 1), (-1, 1), (-1, -1), (1, -1)])
    z, x = m.real, m.imag
    wsel = 0.25 * (1 + st[:, 0] * np.sqrt(2) * z) * (1 + st[:, 1] * np.sqrt(2) * x)
    flip = st[:, 0] * st[:, 1]                       # the one direction that keeps the mean
    lam = sorted([-wsel[k] / flip[k] for k in range(4)])
    lo = max(v for v in lam if v <= 0)
    hi = min(v for v in lam if v >= 0)
    ends = [wsel + lo * flip, wsel + hi * flip]
    for w in [wsel] + ends:
        assert (w > -1e-15).all() and abs(w.sum() - 1) < 1e-12
        assert abs((w * np.exp(1j * corners)).sum() - m) < 1e-12
    cold = np.array(ser[-1]["density"])
    quarter = [cold[(th >= k * np.pi / 2) & (th < (k + 1) * np.pi / 2)].sum() / len(th) for k in range(4)]
    assert np.max(np.abs(np.array(quarter) - wsel)) < 1e-3, (quarter, wsel)

    ink, ink2, ink3, acc, tint = K.C["ink"], K.C["ink_2"], K.C["ink_3"], K.C["accent"], K.C["tint"]
    W = K.W_WORKING
    r = 25.0
    L = 13.0                    # longest band, at p = PCAP
    pitch = W / 4
    xs = [pitch * (k + 0.5) for k in range(4)]
    cy1 = 16 + r + L
    cy2 = cy1 + r + L + 72
    H = cy2 + r + 24
    body = []

    def disc(cx, cy, theta_key=False):
        out = K.compass(cx, cy, r, labels=theta_key, theta_arrow=theta_key)
        P = [(cx + r * np.cos(t), cy - r * np.sin(t)) for t in corners]
        out.append(K.poly(P, tint, op=0.55, stroke=acc, w=0.8))
        return out

    def rim(cx, cy):
        return K.line([(cx + r * np.cos(t), cy - r * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 241)],
                      ink3, w=K.AXIS, close=True)

    body.append(K.text(0, 9, [("cost cos 4", "sans"), ("θ", "math"), ("  at ", "sans"), ("m", "math"),
                               (" = 0.35 + 0.2", "up"), ("i", "math"), (": the cheapest spread as it cools", "sans")],
                       size=K.LABEL_PT, fill=ink2))
    for k, (cx, i) in enumerate(zip(xs, SHOW)):
        p = np.array(ser[i]["density"])
        body += disc(cx, cy1)
        ln = L * np.minimum(1, np.log1p(p) / np.log1p(PCAP))
        outer = [(cx + (r + l) * np.cos(t), cy1 - (r + l) * np.sin(t)) for t, l in zip(th, ln)]
        inner = [(cx + r * np.cos(t), cy1 - r * np.sin(t)) for t in th[::-1]]
        body.append(f'<path d="{K.path_d(outer, True)} {K.path_d(inner, True)}" fill="{ink}" '
                    f'fill-opacity="0.13" fill-rule="evenodd"/>')
        body.append(K.line(outer, ink, w=0.5, close=True))
        body.append(rim(cx, cy1))
        body.append(K.state(cx + r * m.real, cy1 - r * m.imag, r=2.0))
        t = taus[i]
        ts = f"{t:.3g}"
        body.append(K.text(cx, cy1 + r + L + 3, [("τ", "math"), (f" = {ts}", "up")],
                           size=K.LABEL_PT, fill=ink, anchor="middle"))
    # the arrow of cooling under the row
    ya = cy1 + r + L + 9
    body.append(K.line([(xs[0] - 10, ya), (xs[-1] + 10, ya)], ink3, w=K.HAIR))
    body.append(K.line([(xs[-1] + 7.4, ya - 1.6), (xs[-1] + 10, ya), (xs[-1] + 7.4, ya + 1.6)], ink3, w=K.HAIR))
    body.append(K.text(xs[0] - 13, ya + 2.4, "hot", size=K.TICK_PT - 0.5, fill=ink2, anchor="end"))
    body.append(K.text(xs[-1] + 13, ya + 2.4, "cold", size=K.TICK_PT - 0.5, fill=ink2))

    # row 2: at τ = 0 the tie, and the mixture cooling picks
    body.append(K.text(0, cy2 - r - 16, [("at ", "sans"), ("τ", "math"),
                                         (" = 0 these two cost the same, the roof −1, and so does every mixture between them", "sans")],
                       size=K.LABEL_PT, fill=ink2))
    row2 = [(xs[0], ends[0], "one end of the tie"), (xs[1], ends[1], "the other end"),
            (xs[3], wsel, "cooling picks this one")]
    for cx, w, name in row2:
        body += disc(cx, cy2)
        body.append(rim(cx, cy2))
        mx, my = cx + r * m.real, cy2 - r * m.imag
        for t, wk, s in zip(corners, w, K.wfmt(w)):
            if wk < 1e-12:
                continue
            body.append(K.line([(mx, my), (cx + r * np.cos(t), cy2 - r * np.sin(t))], ink2, w=0.5))
        for t, wk, s in zip(corners, w, K.wfmt(w)):
            if wk < 1e-12:
                continue
            ax, ay = cx + r * np.cos(t), cy2 - r * np.sin(t)
            body.append(K.atom(ax, ay, r=1.8))
            lx, ly = cx + (r + 8) * np.cos(t), cy2 - (r + 8) * np.sin(t)
            body.append(K.text(lx, ly + 2.4, s, size=K.TICK_PT - 1, fill=ink,
                               anchor="start" if np.cos(t) > 0 else "end"))
        body.append(K.state(mx, my, r=2.0))
        body.append(K.text(cx, cy2 + r + 17, name, size=K.TICK_PT - 0.5, fill=ink2, anchor="middle"))

    svg = K.svg(W, H, [b for b in body if b], "Cooling onto the roof's corners",
                "Top row: for the cost cos 4 theta at m = 0.35 + 0.2i, the cheapest spread of pure states at "
                "temperatures 1, 0.081, 0.0066 and 0.001, drawn as a band outward from the circle; it gathers "
                "onto the four corners of the flat square of the roof. Bottom row: at zero temperature many "
                "mixtures of the four corners tie (two ends and one between are shown, weights printed); "
                "cooling picks one, the limit of the top row.")
    K.write("cooling", svg)


if __name__ == "__main__":
    main()
