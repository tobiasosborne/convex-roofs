#!/usr/bin/env python3
"""Put the three directions side by side on the same content.

Question: on the same title page, dictionary page, proof page, figure and web page, which
direction reads best?

Command (from the repo root, after build_print.py, design/figures/redraw.py and design/web/build.py):
    .venv/bin/python design/specimens/compare.py
Output: design/specimens/comparison.png and comparison.pdf. One row per direction; the columns are
the dictionary's title page, its second page, the node page with the structured proof, the redrawn
figure and the web node page (light). A missing piece is left blank and named on the sheet.
"""
from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parent
DIRS = ["journal", "series", "layers"]
COLS = [("title page", "png/dictionary-1.png"), ("dictionary", "png/dictionary-2.png"),
        ("structured proof", "png/nodes-2.png"), ("figure", "figures/annealing.png"),
        ("web page", "../html/{d}/shots/node-light-1280.png")]
H = 820          # height of each tile in px
GAP = 36
FONT = DESIGN / "fonts" / "librefranklin" / "LibreFranklin-Regular.otf"


def tile(path: Path, h: int) -> Image.Image | None:
    if not path.exists():
        return None
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    im = Image.alpha_composite(bg, im).convert("RGB")
    if im.height > im.width * 1.6:          # a long web screenshot: keep its first screen
        im = im.crop((0, 0, im.width, int(im.width * 1.1)))
    w = int(im.width * h / im.height)
    if w > 1.6 * h:                          # a wide figure: fit to width instead
        w = int(1.6 * h)
        im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
        canvas = Image.new("RGB", (w, h), "white")
        canvas.paste(im, (0, (h - im.height) // 2))
        return canvas
    return im.resize((w, h), Image.LANCZOS)


def main() -> int:
    f_big = ImageFont.truetype(str(FONT), 38)
    f_small = ImageFont.truetype(str(FONT), 26)
    rows = []
    for d in DIRS:
        tiles = []
        for name, rel in COLS:
            p = HERE / d / rel.format(d=d)
            t = tile(p, H)
            if t is None:
                t = Image.new("RGB", (int(H * 0.7), H), (238, 238, 238))
                ImageDraw.Draw(t).text((20, 20), f"{name}: not built", fill=(90, 90, 90), font=f_small)
            tiles.append(t)
        rows.append(tiles)
    widths = [max(r[i].width for r in rows) for i in range(len(COLS))]
    W = 260 + sum(widths) + GAP * len(COLS)
    Ht = 90 + len(DIRS) * (H + GAP)
    sheet = Image.new("RGB", (W, Ht), (250, 250, 248))
    dr = ImageDraw.Draw(sheet)
    x = 260
    for (name, _), w in zip(COLS, widths):
        dr.text((x, 30), name, fill=(60, 60, 60), font=f_small)
        x += w + GAP
    for j, (d, tiles) in enumerate(zip(DIRS, rows)):
        y = 90 + j * (H + GAP)
        dr.text((30, y), d, fill=(20, 20, 20), font=f_big)
        x = 260
        for t, w in zip(tiles, widths):
            sheet.paste(t, (x, y))
            dr.rectangle((x - 1, y - 1, x + t.width, y + t.height), outline=(210, 210, 205))
            x += w + GAP
    sheet.save(HERE / "comparison.png", optimize=True)
    sheet.convert("RGB").save(HERE / "comparison.pdf", resolution=110)
    print("wrote", HERE / "comparison.png", sheet.size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
