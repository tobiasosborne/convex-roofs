"""make_boson_matrix: why N bosons pay less than any mixture of condensates, and by how much.

Question: for the cost cos²θ (measured on the bosons by Z⊗Z averaged over pairs) at the state
m = 0, what does the bosons' cheapest N-particle state look like next to the cheapest mixture of
condensates, and how does the bosons' least cost (the level) approach the roof as N grows? In the
rescaled circular basis of node rb-bosons, a mixture of condensates is a matrix constant along each
diagonal (Statement 1); the bosons' minimiser at m = 0 is the checkerboard of Statement 4, which is
not; its cost is −1/(N−1) for even N and −1/N for odd N, against the roof 0.

Command (repo root): bin/light -- .venv/bin/python rebit/figures/make_boson_matrix.py
Reads:  runs/rebit/rb-bosons/exact.json: matrices[N].checkerboard (the bosons' G, exact), .energy
        (the level, exact), .roof_moments (c_0..c_N of the roof mixture; its matrix is c_{l−j});
        runs/rebit/rb-bosons/levels.json: levels with cost "sq", r = 0 (the level at m = 0 for
        N = 2..12, 16, 20, 24, 32, 48, by semidefinite programming) and the roof there.
Checks: every SDP level agrees with −1/(N−1) or −1/N (Statement 4) to the file's tolerance, and
        with exact.json at N = 2, 3, 4; both matrices have trace condition Σ b_{N,j} G_jj = 1.
Writes: rebit/figures/boson-matrix.svg. Deterministic.
"""
from __future__ import annotations

import json
import re
from fractions import Fraction
from math import comb

import numpy as np

import figkit as K

EXACT = K.REPO / "runs/rebit/rb-bosons/exact.json"
LEVELS = K.REPO / "runs/rebit/rb-bosons/levels.json"
NS = (2, 3, 4)


def num(s: str) -> float:
    """An exact entry of exact.json: an integer, a/b or \\frac{a}{b}, with an optional sign."""
    s = s.replace(" ", "")
    m = re.fullmatch(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", s)
    if m:
        v = Fraction(int(m[2]), int(m[3]))
        return float(-v if m[1] else v)
    return float(Fraction(s))


def dot_frac(v: float) -> float:
    """The dot size of the page rebit/web/bosons.html (bosons-app.mjs, dotFrac): area ∝ the entry
    up to 1, then slowly, so the large corners stay in their cell. Returns diameter / cell."""
    return 0.44 * np.sqrt(v) if v <= 1 else 0.44 + 0.4 * np.log10(v) / (np.log10(v) + 1.2)


def matrix(x0, y0, cell, M, colour, tint_op, frame=True):
    """One matrix as dots (area: size of the entry; a paper-coloured hand: its sign), each diagonal
    a band through its dots as wide as the dots it joins (as on the page): a matrix constant along
    its diagonals is a set of straight stripes, any other is beads on a string."""
    n = len(M) - 1
    out = [K.poly([(x0, y0), (x0 + (n + 1) * cell, y0), (x0 + (n + 1) * cell, y0 + (n + 1) * cell),
                   (x0, y0 + (n + 1) * cell)], "none", stroke=K.C["rule"], w=K.HAIR)] if frame else []
    cx = lambda l: x0 + (l + 0.5) * cell
    cy = lambda j: y0 + (j + 0.5) * cell
    rad = lambda j, l: 0.5 * cell * dot_frac(abs(M[j][l]))
    k = np.sqrt(0.5)
    for d in range(-n, n + 1):
        for j in range(max(0, -d), min(n, n - d)):
            r1, r2 = rad(j, j + d), rad(j + 1, j + 1 + d)
            if r1 < 0.3 and r2 < 0.3:
                continue
            ax, ay, bx, by = cx(j + d), cy(j), cx(j + 1 + d), cy(j + 1)
            out.append(K.poly([(ax + r1 * k, ay - r1 * k), (bx + r2 * k, by - r2 * k),
                               (bx - r2 * k, by + r2 * k), (ax - r1 * k, ay + r1 * k)], colour, op=tint_op))
    for j in range(n + 1):
        for l in range(n + 1):
            v = M[j][l]
            r = rad(j, l)
            if r < 0.3:
                continue
            out.append(K.circle(cx(l), cy(j), r, fill=colour))
            if r > 2.4:
                s = 1 if v > 0 else -1
                out.append(K.line([(cx(l), cy(j)), (cx(l) + s * (r - 0.5), cy(j))], K.C["paper"], w=0.9))
    return out


def main():
    ex = json.loads(EXACT.read_text())
    lv = json.loads(LEVELS.read_text())
    tol = lv["tolerance"]
    pts = sorted((x["N"], x["level"], x["roof"]) for x in lv["levels"] if x["cost"] == "sq" and x["r"] == 0.0)
    for N, L, roof in pts:
        exact = -1 / (N - 1) if N % 2 == 0 else -1 / N
        assert abs(L - exact) < tol and abs(roof) < 1e-12, (N, L, exact)
        if str(N) in ex["matrices"]:
            assert abs(L - float(Fraction(ex["matrices"][str(N)]["energy"]))) < tol
    mats = {}
    for N in NS:
        e = ex["matrices"][str(N)]
        G = [[num(s) for s in row] for row in e["checkerboard"]]
        c = [float(v) for v in e["roof_moments"]]
        T = [[c[abs(l - j)] for l in range(N + 1)] for j in range(N + 1)]   # real c: c_{−d} = c_d
        for M in (G, T):
            assert abs(sum(comb(N, j) / 2 ** N * M[j][j] for j in range(N + 1)) - 1) < 1e-12
        mats[N] = (G, T, e["energy"])

    ink, ink2, ink3, acc = K.C["ink"], K.C["ink_2"], K.C["ink_3"], K.C["accent"]
    W = K.W_WORKING
    body = []

    # ---- panel a: the matrices
    cell = 16.0
    lab_w = 74.0
    gap = 22.0
    top = 30.0
    rowgap = 30.0
    xs, x = [], lab_w
    for N in NS:
        xs.append(x)
        x += (N + 1) * cell + gap
    hmax = (max(NS) + 1) * cell
    y_b, y_t = top, top + hmax + rowgap
    body.append(K.text(0, 11, [("a", "sans")], size=K.LABEL_PT + 0.5, fill=ink, weight="600"))
    body.append(K.text(10, 11, [("the cost cos²", "sans"), ("θ", "math"), ("\u00a0\u00a0at ", "sans"), ("m", "math"),
                                 (" = 0, in the basis of the circle", "sans")], size=K.LABEL_PT, fill=ink2))
    kx = W - 128                    # the key: dot area is the entry's size, the hand its sign
    body.append(K.text(kx, 11, "hand: the sign", size=K.TICK_PT - 0.5, fill=ink2))
    body += matrix(kx + 50, 0.5, 16, [[1.0]], ink, 0, frame=False)
    body.append(K.text(kx + 67, 11, "+", size=K.TICK_PT, fill=ink2))
    body += matrix(kx + 76, 0.5, 16, [[-1.0]], ink, 0, frame=False)
    body.append(K.text(kx + 93, 11, "−", size=K.TICK_PT, fill=ink2))
    for x0, N in zip(xs, NS):
        G, T, en = mats[N]
        w = (N + 1) * cell
        body.append(K.text(x0 + w / 2, top - 6, [("N", "math"), (f" = {N}", "up")], size=K.LABEL_PT + 0.5, fill=ink, anchor="middle"))
        yb = y_b + (hmax - w)
        yt = y_t + (hmax - w)
        body += matrix(x0, yb, cell, G, ink, 0.13)
        body += matrix(x0, yt, cell, T, acc, 0.2)
        lev = en.replace("-", "−")
        body.append(K.text(x0 + w / 2, yb + w + 10, f"level {lev}", size=K.TICK_PT, fill=ink, anchor="middle"))
        body.append(K.text(x0 + w / 2, yt + w + 10, "roof 0", size=K.TICK_PT, fill=ink, anchor="middle"))
    yl = y_b + hmax / 2
    body.append(K.text(0, yl - 4, "the bosons’", size=K.LABEL_PT, fill=ink))
    body.append(K.text(0, yl + 5.5, "cheapest state", size=K.LABEL_PT, fill=ink))
    body.append(K.text(0, yl + 15, "not constant along", size=K.TICK_PT - 0.5, fill=ink2))
    body.append(K.text(0, yl + 23, "its diagonals", size=K.TICK_PT - 0.5, fill=ink2))
    yl = y_t + hmax / 2
    body.append(K.text(0, yl - 4, "the cheapest mixture", size=K.LABEL_PT, fill=ink))
    body.append(K.text(0, yl + 5.5, "of condensates", size=K.LABEL_PT, fill=ink))
    body.append(K.text(0, yl + 15, "constant along", size=K.TICK_PT - 0.5, fill=ink2))
    body.append(K.text(0, yl + 23, "every diagonal", size=K.TICK_PT - 0.5, fill=ink2))

    # ---- panel b: the level against 1/N
    yb0 = y_t + hmax + 34
    body.append(K.text(0, yb0, [("b", "sans")], size=K.LABEL_PT + 0.5, fill=ink, weight="600"))
    body.append(K.text(10, yb0, [("the level rises to the roof as ", "sans"), ("N", "math"), (" grows", "sans")],
                       size=K.LABEL_PT, fill=ink2))
    px0, px1 = lab_w, W - 30
    py0, py1 = yb0 + 26, yb0 + 104          # y of level 0 and of level −1
    X = lambda invN: px0 + (px1 - px0) * invN / 0.5
    Y = lambda L: py0 + (py1 - py0) * (-L)
    # axes: 1/N along the top (ticks named by N), level on the left
    body.append(K.line([(px0, py0 - 12), (px1, py0 - 12)], K.C["rule"], w=K.HAIR))
    for N in (2, 3, 4, 6, 8, 12, 24):
        body.append(K.line([(X(1 / N), py0 - 12), (X(1 / N), py0 - 14.5)], ink3, w=K.HAIR))
        body.append(K.text(X(1 / N), py0 - 17, str(N), size=K.TICK_PT - 0.5, fill=ink2, anchor="middle"))
    body.append(K.text(X(0), py0 - 17, "∞", size=K.TICK_PT - 0.5, fill=ink2, anchor="middle"))
    body.append(K.text(px0 - 8, py0 - 17, [("N", "math")], size=K.TICK_PT, fill=ink2, anchor="end"))
    body.append(K.line([(px0 - 3, py0), (px0 - 3, py1)], K.C["rule"], w=K.HAIR))
    for L, s in ((0, "0"), (-1 / 3, "−1/3"), (-1, "−1")):
        body.append(K.line([(px0 - 5.5, Y(L)), (px0 - 3, Y(L))], ink3, w=K.HAIR))
        body.append(K.text(px0 - 8, Y(L) + 2.4, s, size=K.TICK_PT - 0.5, fill=ink2, anchor="end"))
    # the roof
    body.append(K.line([(X(0), Y(0)), (X(0.5), Y(0))], acc, w=1.1))
    body.append(K.text(X(0.5), Y(0) - 3.5, "roof", size=K.TICK_PT, fill=ink, anchor="end"))
    # the levels
    P = [(X(1 / N), Y(L)) for N, L, _ in pts]
    body.append(K.line(P, ink2, w=0.6))
    for (N, L, _), (x, y) in zip(pts, P):
        body.append(K.atom(x, y, r=1.7))
    x2, y2 = P[0]
    body.append(K.text(x2 - 5, y2 + 2.5, [("level, ", "sans"), ("N", "math"), (" = 2", "up")], size=K.TICK_PT, fill=ink, anchor="end"))
    body.append(K.text(X(1 / 3) - 2, Y(-1 / 3) + 10, [("N", "math"), (" = 3 and 4: the same level", "sans")],
                       size=K.TICK_PT - 0.5, fill=ink2, anchor="end"))
    H = py1 + 10

    svg = K.svg(W, H, [b for b in body if b], "Bosons against mixtures of condensates",
                "Panel a: for the cost cos squared theta at m = 0 and N = 2, 3, 4, the bosons' cheapest state "
                "(black dots, a checkerboard whose main diagonal is not constant) above the cheapest mixture of "
                "condensates (vermilion, constant along each diagonal); dot area is the size of each entry, a "
                "hand its sign. Panel b: the bosons' least cost against 1/N, rising from −1 at N = 2 toward the "
                "roof 0.")
    K.write("boson-matrix", svg)


if __name__ == "__main__":
    main()
