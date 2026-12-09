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
        selected weight to 1e-3, every density integrates to 1 with mean m. Also computed: where the
        selected mixture lies on the segment of tied mixtures (the fraction of the way from the first
        end, printed), and the upper right quarter's mass at the coldest τ (printed, and equal to three
        decimals to the selected weight of that corner, which is asserted).
Drawn at the journal column width (4.30 in), so every label is at its printed size (≥ 7 pt).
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

    frac_sel = (0 - lo) / (hi - lo)                  # where cooling's choice lies on the tie, from ends[0]
    assert np.allclose(ends[0] + frac_sel * (ends[1] - ends[0]), wsel)
    q_ur = quarter[0]                                # the cold mass of the upper right quarter

    ink, ink2, ink3, acc, tint = K.C["ink"], K.C["ink_2"], K.C["ink_3"], K.C["accent"], K.C["tint"]
    W = K.rf.width("column") * K.PT   # the journal column, 4.30 in: labels at their printed size
    lab, tick = K.LABEL_PT, K.TICK_PT
    r = 21.0
    L = 12.0                    # longest band, at p = PCAP
    xs = [38.0, 111.0, 184.0, 257.0]
    cy1 = 18 + r + L
    cy2 = cy1 + r + L + 62
    body = []

    def disc(cx, cy, theta_key=False):
        out = K.compass(cx, cy, r, labels=theta_key, theta_arrow=theta_key)
        P = [(cx + r * np.cos(t), cy - r * np.sin(t)) for t in corners]
        out.append(K.poly(P, tint, op=0.55, stroke=acc, w=0.8))
        return out

    def rim(cx, cy):
        return K.line([(cx + r * np.cos(t), cy - r * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 241)],
                      ink3, w=K.AXIS, close=True)

    body.append(K.text(0, 9, [("cost cos 4", "sans"), ("θ", "math"), ("\u00a0\u00a0at ", "sans"), ("m", "math"),
                               (" = 0.35 + 0.2", "up"), ("i", "math"), (": the cheapest spread as it cools", "sans")],
                       size=lab, fill=ink2))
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
        body.append(K.text(cx, cy1 + r + L + 4, [("τ", "math"), (f" = {t:.3g}", "up")],
                           size=lab, fill=ink, anchor="middle"))
        if k == len(xs) - 1:        # the mass of the upper right quarter (an arc marks it), repeated at its atom below
            ra = r + L + 2.5
            body.append(K.line([(cx + ra * np.cos(a), cy1 - ra * np.sin(a)) for a in np.linspace(0.06, np.pi / 2 - 0.06, 40)],
                               ink3, w=K.HAIR))
            for a in (0.06, np.pi / 2 - 0.06):
                body.append(K.line([(cx + (ra - 1.8) * np.cos(a), cy1 - (ra - 1.8) * np.sin(a)),
                                    (cx + (ra + 1.8) * np.cos(a), cy1 - (ra + 1.8) * np.sin(a))], ink3, w=K.HAIR))
            body.append(K.text(cx + (ra + 2) * 0.707, cy1 - (ra + 2) * 0.707 - 1, f"{q_ur:.3f}",
                               size=tick, fill=ink, weight="600"))
    # the arrow of cooling under the row
    ya = cy1 + r + L + 11
    body.append(K.line([(xs[0] - 10, ya), (xs[-1] + 10, ya)], ink3, w=K.HAIR))
    body.append(K.line([(xs[-1] + 7.4, ya - 1.6), (xs[-1] + 10, ya), (xs[-1] + 7.4, ya + 1.6)], ink3, w=K.HAIR))
    body.append(K.text(xs[0] - 13, ya + 2.4, "hot", size=tick, fill=ink2, anchor="end"))
    body.append(K.text(xs[-1] + 13, ya + 2.4, "cold", size=tick, fill=ink2))

    # row 2: at τ = 0 the tie, and the mixture cooling picks
    body.append(K.text(0, cy2 - r - 15, [("at ", "sans"), ("τ", "math"), (" = 0 every mixture of the corners with mean ", "sans"),
                                         ("m", "math"), (" costs the roof, −1", "sans")], size=lab, fill=ink2))
    row2 = [(xs[0], ends[0], "one end"), (xs[1], ends[1], "the other end"), (xs[3], wsel, "cooling’s choice")]
    for j, (cx, w, name) in enumerate(row2):
        body += disc(cx, cy2)
        body.append(rim(cx, cy2))
        mx, my = cx + r * m.real, cy2 - r * m.imag
        for t, wk in zip(corners, w):
            if wk > 1e-12:
                body.append(K.line([(mx, my), (cx + r * np.cos(t), cy2 - r * np.sin(t))], ink2, w=0.5))
        for kk, (t, wk, s_) in enumerate(zip(corners, w, K.wfmt(w))):
            if wk < 1e-12:
                continue
            body.append(K.atom(cx + r * np.cos(t), cy2 - r * np.sin(t), r=1.8))
            up = np.sin(t) > 0             # weights above the upper corners, below the lower ones
            bold = "600" if (j == 2 and kk == 0) else None
            body.append(K.text(cx + r * np.cos(t), cy2 - r * np.sin(t) + (-6.5 if up else 12.2), s_, size=tick,
                               fill=ink, anchor="middle", weight=bold))
        body.append(K.state(mx, my, r=2.0))
        body.append(K.text(cx, cy2 + r + 17, name, size=tick, fill=ink2, anchor="middle"))
    assert K.wfmt(wsel)[0] == f"{q_ur:.3f}"

    # the line of tied mixtures from one end to the other, and where cooling's choice lies on it
    ys = cy2 + r + 28
    body.append(K.line([(xs[0], ys), (xs[1], ys)], ink, w=0.9))
    for x_ in (xs[0], xs[1]):
        body.append(K.line([(x_, ys - 2.5), (x_, ys + 2.5)], ink, w=0.9))
    body.append(K.text(xs[1] + 7, ys + 2.5, "between them: all the tied mixtures", size=tick, fill=ink2))
    xm = xs[0] + frac_sel * (xs[1] - xs[0])
    # leader: from the mark, below the line, to the label of cooling's choice
    yd = ys + 12
    body.append(K.line([(xm, ys), (xm, yd), (xs[3], yd), (xs[3], cy2 + r + 21)], ink3, w=K.AXIS))
    body.append(K.line([(xs[3] - 1.8, cy2 + r + 23.6), (xs[3], cy2 + r + 21), (xs[3] + 1.8, cy2 + r + 23.6)],
                       ink3, w=K.AXIS))
    body.append(K.circle(xm, ys, 2.1, fill=K.C["paper"], stroke=ink, w=0.9))
    body.append(K.text(xs[0] - 8, yd + 10, f"cooling’s choice lies {100 * frac_sel:.1f} % of the way from one end to the other",
                       size=tick, fill=ink2))
    H = yd + 15

    svg = K.svg(W, H, [b for b in body if b], "Cooling onto the roof's corners",
                "Top row: for the cost cos 4 theta at m = 0.35 + 0.2i, the cheapest spread of pure states at "
                "temperatures 1, 0.081, 0.0066 and 0.001, drawn as a band outward from the circle; it gathers "
                "onto the four corners of the flat square of the roof; the mass of its upper right quarter at the "
                "coldest temperature is printed. Bottom row: at zero temperature every mixture of the four "
                "corners on a segment ties; its two ends are shown with weights, the segment is drawn below "
                "them with a mark where cooling's choice lies, and a leader to that choice, under the coldest "
                "spread, whose upper right weight repeats the quarter's mass.")
    K.write("cooling", svg)


if __name__ == "__main__":
    main()
