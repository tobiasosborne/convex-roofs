#!/usr/bin/env python3
"""The consistency sheet: the same subject in print, on the web, in a figure and in a film frame.

Question: does the active direction read as one system across media?

Command (from the repo root, after the print, figure, web and film builds):
    .venv/bin/python design/specimens/consistency.py [--direction journal]
Output: design/specimens/consistency-<direction>.png. Top row: the node page in print, the same
node on the web (light) and (dark). Bottom row: the redrawn figure, two film frames, and the identity.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
DESIGN = HERE.parent
FONT = DESIGN / "fonts" / "librefranklin" / "LibreFranklin-Regular.otf"


def load(p: Path, h: int, crop_ratio: float | None = None) -> Image.Image:
    if not p.exists():
        im = Image.new("RGB", (int(h * 0.8), h), (236, 236, 236))
        ImageDraw.Draw(im).text((16, 16), f"missing: {p.name}", fill=(80, 80, 80), font=ImageFont.truetype(str(FONT), 22))
        return im
    im = Image.open(p).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    im = Image.alpha_composite(bg, im).convert("RGB")
    if crop_ratio and im.height > im.width * crop_ratio:
        im = im.crop((0, 0, im.width, int(im.width * crop_ratio)))
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--direction")
    a = ap.parse_args()
    d = a.direction or json.loads((DESIGN / "tokens" / "out" / "tokens.json").read_text())["direction"]
    S = HERE / d
    H = 900
    top = [("print: node page", load(S / "png" / "nodes-2.png", H)),
           ("web: node page, light", load(HERE / "html" / d / "shots" / "node-light-1280.png", H, 1.25)),
           ("web: node page, dark", load(HERE / "html" / d / "shots" / "node-dark-1280.png", H, 1.25)),
           ("web: phone width", load(HERE / "html" / d / "shots" / "node-light-390.png", H, 2.0))]
    h2 = 520
    bottom = [("figure", load(S / "figures" / "fluctuations.png", h2)),
              ("film: title card", load(HERE / "video" / f"sample-{d}-t003.5.png", h2)),
              ("film: build with lower third", load(HERE / "video" / f"sample-{d}-t012.4.png", h2))]
    gap, pad = 40, 60
    W = max(sum(i.width for _, i in top), sum(i.width for _, i in bottom)) + gap * 4 + pad * 2
    Ht = pad + 50 + H + gap + 50 + h2 + pad + 120
    sheet = Image.new("RGB", (W, Ht), (246, 245, 241))
    dr = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(str(FONT), 28)
    for y0, row, hh in ((pad, top, H), (pad + 50 + H + gap, bottom, h2)):
        x = pad
        for name, im in row:
            dr.text((x, y0), name, fill=(70, 70, 70), font=f)
            sheet.paste(im, (x, y0 + 44))
            dr.rectangle((x - 1, y0 + 43, x + im.width, y0 + 44 + im.height), outline=(205, 203, 198))
            x += im.width + gap
    lock = DESIGN / "identity" / f"lockup-{d}.svg"
    dr.text((pad, Ht - pad - 40), f"direction: {d} — {lock.name} is the identity; one token file drives every panel",
            fill=(70, 70, 70), font=f)
    out = HERE / f"consistency-{d}.png"
    sheet.save(out, optimize=True)
    print("wrote", out, sheet.size)
    return 0


if __name__ == "__main__":
    sys.exit(main())
