#!/usr/bin/env python3
"""The identity: a wordmark per direction and one device, as plain SVG paths.

Question: what small, honest mark can stand for the project on a title page, a web header, a
video card and a browser tab?

The device is a picture of the idea itself: a curve with two wells (a function on pure states,
in ink) and its convex roof (the largest convex function below it, in the accent), which touches
the curve at the bottom of each well and bridges the hump between them. The roof is computed here,
not drawn by hand. The wordmark is the project name set in the direction's face, turned into
outlines with fontTools, so the SVG needs no font. (Outlines of OFL/GUST faces in a logo are output
of the font, not a copy of it.)

Command (from the repo root):
    .venv/bin/python design/identity/make.py
Outputs: design/identity/{device,device-mono,favicon}.svg, wordmark-<direction>.svg,
lockup-<direction>.svg, and preview.png (needs ImageMagick `convert`).
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parent
FONTS = DESIGN / "fonts"
OUT = DESIGN / "tokens" / "out"
NAME = "Convex roofs"

# direction -> (font file, small caps?, tracking in em, case)
FACES = {
    "journal": ("newcomputermodern/NewCM10-Book.otf", True, 0.14, None),
    "series": ("leaguespartan/LeagueSpartan-SemiBold.otf", False, 0.01, "lower"),
    "layers": ("baskervillef/BaskervilleF-Italic.otf", False, 0.02, None),
}


# ------------------------------------------------------------------ the device
def roof_points(n: int = 400):
    """A two-well curve f on [0, 1] and its lower convex envelope (the 1-D convex roof)."""
    x = np.linspace(0, 1, n)
    u = (x - 0.5) * 0.84            # the arms stop at the height of the hump
    f = (u**2 - 0.30**2) ** 2 + 0.0012 * u  # a slightly tilted double well
    # lower hull (Andrew's monotone chain)
    hull: list[int] = []
    for i in range(n):
        while len(hull) >= 2:
            a, b = hull[-2], hull[-1]
            if (x[b] - x[a]) * (f[i] - f[a]) - (f[b] - f[a]) * (x[i] - x[a]) <= 0:
                hull.pop()
            else:
                break
        hull.append(i)
    roof = np.interp(x, x[hull], f[hull])
    return x, f, roof


def device_svg(size=64, ink="#1b1a18", accent="#b0301f", stroke=2.2, pad=6, ink_ratio=0.55) -> str:
    x, f, roof = roof_points()
    w = size - 2 * pad
    lo, hi = min(roof.min(), f.min()), f.max()

    def pts(y, xs=None):  # the curve fills the square's width and 60 % of its height, centred
        xs, y = (x[::4], y[::4]) if xs is None else (xs, y)
        return " ".join(f"{pad + xi * w:.2f},{pad + w * 0.2 + (hi - yi) / (hi - lo) * w * 0.6:.2f}" for xi, yi in zip(xs, y))
    def pts_bridge():  # only where the roof leaves the curve: the straight bridge between the wells
        k = np.where(f - roof > 1e-12)[0]
        i, j = k[0] - 1, k[-1] + 1
        return " ".join(pts(np.array([roof[i], roof[j]]), np.array([x[i], x[j]])).split())

    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">'
            f'<title>{NAME}</title>'
            f'<polyline points="{pts(f)}" fill="none" stroke="{ink}" stroke-width="{stroke * ink_ratio:.2f}" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<polyline points="{pts_bridge()}" fill="none" stroke="{accent}" stroke-width="{stroke:.2f}" stroke-linecap="round"/>'
            "</svg>\n")


# ---------------------------------------------------------------- the wordmark
def smcp_map(font: TTFont) -> dict:
    """The font's own small-capital substitutions (GSUB 'smcp', single substitutions)."""
    m: dict = {}
    if "GSUB" not in font:
        return m
    g = font["GSUB"].table
    for fr in g.FeatureList.FeatureRecord:
        if fr.FeatureTag != "smcp":
            continue
        for li in fr.Feature.LookupListIndex:
            for st in g.LookupList.Lookup[li].SubTable:
                st = getattr(st, "ExtSubTable", st)
                if hasattr(st, "mapping"):
                    m.update(st.mapping)
    return m


def wordmark(direction: str, color: str, height: float = 40.0) -> tuple[str, float, float]:
    """SVG path data for the name; returns (svg body, width, height) in px at cap height `height`."""
    file, sc, track, case = FACES[direction]
    font = TTFont(str(FONTS / file))
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    upm = font["head"].unitsPerEm
    sub = smcp_map(font) if sc else {}
    text = NAME.lower() if case == "lower" else NAME
    capH = getattr(font["OS/2"], "sCapHeight", 0) or 700 * upm / 1000
    s = height / capH
    pen = SVGPathPen(gs)
    xpos = 0.0
    hmtx = font["hmtx"]
    for ch in text:
        gname = cmap[ord(ch)]
        if sc and ch.islower():
            gname = sub.get(gname, gname)
        if ch != " ":
            gs[gname].draw(TransformPen(pen, (s, 0, 0, -s, xpos, height)))
        xpos += hmtx[gname][0] * s + track * upm * s
    xpos -= track * upm * s
    bp = BoundsPen(gs)
    desc = 0.25 * height if direction != "journal" else 0.05 * height
    body = f'<path d="{pen.getCommands()}" fill="{color}"/>'
    return body, xpos, height + desc


def write(direction: str) -> None:
    T = json.loads((OUT / direction / "tokens.json").read_text())
    ink, accent = T["color"]["light"]["ink"], T["color"]["light"]["accent"]
    body, w, h = wordmark(direction, ink)
    (HERE / f"wordmark-{direction}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}">'
        f'<title>{NAME}</title>{body}</svg>\n')
    # lockup: device left, name right, device height = 1.6 cap heights, gap = 0.6 cap height
    dev = device_svg(64, ink, accent)
    inner = dev.split(">", 1)[1].rsplit("</svg>", 1)[0].replace(f"<title>{NAME}</title>", "")
    dh = 40 * 1.6
    gap = 24
    W = dh + gap + w
    (HERE / f"lockup-{direction}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {-(dh - 40) / 2:.1f} {W:.1f} {dh:.1f}" width="{W:.0f}" height="{dh:.0f}">'
        f'<title>{NAME}</title><g transform="translate(0,{-(dh - 40) / 2:.1f}) scale({dh / 64:.4f})">{inner}</g>'
        f'<g transform="translate({dh + gap:.1f},0)">{body}</g></svg>\n')


def main() -> int:
    T = json.loads((OUT / "journal" / "tokens.json").read_text())
    ink, accent = T["color"]["light"]["ink"], T["color"]["light"]["accent"]
    (HERE / "device.svg").write_text(device_svg(64, ink, accent))
    (HERE / "device-mono.svg").write_text(device_svg(64, "currentColor", "currentColor"))
    # favicon: same device, heavier strokes so it survives 16 px; follows the dark scheme
    dk = T["color"]["dark"]
    # at 16 px the arms must hold: heavier ink, a lighter bridge than the large device
    fav = device_svg(32, ink, accent, stroke=2.8, pad=2, ink_ratio=0.85).replace(
        f"<title>{NAME}</title>",
        f"<title>{NAME}</title><style>@media (prefers-color-scheme: dark){{polyline:first-of-type{{stroke:{dk['ink']}}}"
        f"polyline:last-of-type{{stroke:{dk['accent']}}}}}</style>")
    (HERE / "favicon.svg").write_text(fav)
    for d in FACES:
        write(d)
    try:
        files = ["device.svg"] + [f"lockup-{d}.svg" for d in FACES]
        subprocess.run(["convert", "-background", "white", "-density", "150"] + [str(HERE / f) for f in files]
                       + ["-gravity", "northwest", "-splice", "40x30", "-append", str(DESIGN / "specimens" / "identity-preview.png")],
                       check=True)
    except (OSError, subprocess.CalledProcessError) as e:
        print("preview skipped:", e)
    print("ok identity")
    return 0


if __name__ == "__main__":
    sys.exit(main())
