"""make_ensembles: one state, three ways of mixing it from pure states.

Question: what is "an ensemble" of a rebit state? The state m = z + ix (a point of the disc) is the
mean of many different probability measures on the circle of pure states P(θ): two pure states on a
chord through m, three pure states round it, or a continuous spread. The roof chooses the cheapest
of all of them; this figure shows only that there are many.

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_ensembles.py
Reads:  runs/rebit/core/pictures/q4.json → states[0].m (the state used by ensemble-dual).
        The ensembles are not data: their angles are chosen here (THETA_2, THETA_3) and their
        weights solved from Σ p = 1, Σ p e^{iθ} = m; the spread is the Poisson density
        (1 − |m|²) / (2π |e^{iθ} − m|²), whose mean is exactly m. Each is checked below.
Writes: rebit/figures/ensembles.svg. Deterministic.
"""
from __future__ import annotations

import numpy as np

import figkit as K

THETA_2 = 2.10            # first end of the chord through m (the other end is solved)
THETA_3 = (0.60, 2.30, 4.90)
DENS_LABEL_AT = -1.05       # where on the comb its name "density" is put


def chord_through(m, a):
    """The other end b of the chord from e^{ia} through m, and the weights (p_a, p_b)."""
    u = m - np.exp(1j * a)
    u /= abs(u)
    w0 = np.exp(1j * a)
    s = -2 * np.real(np.conj(w0) * u)             # |w0 + s u| = 1, s > 0
    w1 = w0 + s * u
    pb = abs(m - w0) / abs(w1 - w0)
    return np.angle(w1) % (2 * np.pi), (1 - pb, pb)


def three_weights(m, th):
    A = np.array([np.ones(3), np.cos(th), np.sin(th)])
    return np.linalg.solve(A, [1.0, m.real, m.imag])


def main():
    st = K.picture("q4")["states"][0]
    m = complex(*st["m"])
    ink, ink2, ink3 = K.C["ink"], K.C["ink_2"], K.C["ink_3"]

    b, (pa, pb) = chord_through(m, THETA_2)
    E2 = (np.array([THETA_2, b]), np.array([pa, pb]))
    th3 = np.array(THETA_3)
    E3 = (th3, three_weights(m, th3))
    for th, p in (E2, E3):
        assert (p > 0).all() and abs(p.sum() - 1) < 1e-12 and abs((p * np.exp(1j * th)).sum() - m) < 1e-12
    n = 2000
    thc = 2 * np.pi * (np.arange(n) + 0.5) / n
    dens = (1 - abs(m) ** 2) / (2 * np.pi * abs(np.exp(1j * thc) - m) ** 2)
    assert abs(dens.sum() * 2 * np.pi / n - 1) < 1e-9
    assert abs((dens * np.exp(1j * thc)).sum() * 2 * np.pi / n - m) < 1e-9

    W = K.W_WORKING
    r = 40.0
    gap = (W - 6 * r) / 3
    cy = r + 22
    H = 2 * r + 54
    body = []
    names = ["two pure states", "three pure states", "a continuous spread"]
    for k in range(3):
        cx = gap / 2 + r + k * (2 * r + gap)
        xy = lambda t, rad=r: (cx + rad * np.cos(t), cy - rad * np.sin(t))
        mx, my = cx + r * m.real, cy - r * m.imag
        body += K.compass(cx, cy, r, labels=(k == 0), theta_arrow=(k == 0))
        if k == 0:
            body.append(K.line([xy(t) for t in np.linspace(0, 2 * np.pi, 241)], ink3, w=K.AXIS, close=True))
        if k < 2:
            th, p = (E2, E3)[k]
            if k == 0:
                body.append(K.line([xy(th[0]), xy(th[1])], ink2, w=0.6))
            else:
                for t in th:
                    body.append(K.line([(mx, my), xy(t)], ink2, w=0.6))
            body.append(K.line([xy(t) for t in np.linspace(0, 2 * np.pi, 241)], ink3, w=K.AXIS, close=True) if k else "")
            for t, s in zip(th, K.wfmt(p)):
                body.append(K.atom(*xy(t)))
                x, y = xy(t, r + 12)
                body.append(K.text(x, y + 2.5, s, size=K.TICK_PT, fill=ink, anchor="middle"))
        else:
            # the spread: a comb of radial hairlines outside the circle, length ∝ density (every 10th
            # sample drawn), named "density" in the figure with a leader to the comb
            sc = 14.0 / dens.max()
            for t, d in zip(thc[::10], dens[::10]):
                body.append(K.line([xy(t), xy(t, r + sc * d)], ink, w=0.3))
            body.append(K.line([xy(t) for t in np.linspace(0, 2 * np.pi, 241)], ink3, w=K.AXIS, close=True))
            ta = DENS_LABEL_AT
            da = (1 - abs(m) ** 2) / (2 * np.pi * abs(np.exp(1j * ta) - m) ** 2)
            body.append(K.line([xy(ta, r + sc * da + 1.2), xy(ta, r + sc * da + 6)], ink3, w=K.HAIR))
            lx, ly = xy(ta, r + sc * da + 8)
            body.append(K.text(lx, ly + 5, "density", size=K.TICK_PT, fill=ink, anchor="middle"))
        body.append(K.state(mx, my))
        if k == 0:
            body.append(K.text(mx + 3, my - 5, [("m", "math")], size=9, fill=ink))
        body.append(K.text(cx, cy + r + 25, names[k], size=K.LABEL_PT + 0.5, fill=ink, anchor="middle"))
    body.append(K.text(W / 2, 11, [("one state ", "sans"), ("m", "math"), (" = 0.35 + 0.2", "up"), ("i", "math"),
                                    (", three ways to mix it", "sans")], size=K.LABEL_PT + 0.5, fill=ink2, anchor="middle"))
    svg = K.svg(W, H, [b for b in body if b], "One state, three ensembles",
                "Three copies of the disc of states, each with the same state m = 0.35 + 0.2i (ring). Left: "
                "two pure states on a chord through m, with their weights. Middle: three pure states round m, "
                "with their weights. Right: a continuous spread of pure states, drawn as a comb whose length is "
                "the density. Each has mean m.")
    K.write("ensembles", svg)


if __name__ == "__main__":
    main()
