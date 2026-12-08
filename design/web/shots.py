#!/usr/bin/env python3
"""Screenshot every web page in every direction, and run the checks a picture cannot show.

Question: do the pages look right and behave in light and dark, at 1280 and 390 pixels wide?

Command (from the repo root):
    bin/light -- .venv/bin/python design/web/shots.py [--direction journal] [--page node] [--only-checks]
Writes design/specimens/html/<d>/shots/<page>-<light|dark>-<1280|390>.png and prints, per page:
  - any request that is not a local file (there must be none)
  - console errors
  - whether the page scrolls sideways (only a table's own frame may)
  - which face a few sample elements really use (fonts must load, not fall back)
Needs Playwright in .venv and Chrome (channel "chrome").
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "design" / "specimens" / "html"
DIRECTIONS = ["journal", "series", "layers"]
PAGES = ["index", "node", "dag", "article", "figure"]
SIZES = [(1280, 900), (390, 844)]

# What to ask the browser about faces: element selector -> the family we expect to see in use.
FACE_PROBES = {
    "body": "Roofs Serif",
    ".runhead": None,
    "math": "Roofs Math",
    "figure svg text": None,
}

PROBE_JS = """
async () => {
  await document.fonts.ready;
  const out = {};
  out.fonts = [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.weight + ' ' + f.style);
  out.failed = [...document.fonts].filter(f => f.status === 'error').map(f => f.family + ' ' + f.weight + ' ' + f.style);
  const root = document.documentElement;
  out.overflowX = root.scrollWidth - root.clientWidth;
  out.theme = getComputedStyle(root).colorScheme;
  const fam = sel => { const e = document.querySelector(sel); return e ? getComputedStyle(e).fontFamily : null; };
  out.body = fam('.body > p');
  out.math = fam('math');
  out.svgText = fam('figure svg text');
  const p = document.querySelector('.body > p');
  if (p) {
    const w = p.getBoundingClientRect().width;
    const cs = getComputedStyle(p);
    const c = document.createElement('canvas').getContext('2d');
    c.font = cs.fontStyle + ' ' + cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
    const sample = 'abcdefghijklmnopqrstuvwxyz ';
    const per = c.measureText('the quick brown fox jumps over the lazy dog and runs away from a small yellow cat ').width / 'the quick brown fox jumps over the lazy dog and runs away from a small yellow cat '.length;
    out.measureChars = Math.round(w / per);
    out.measurePx = Math.round(w);
  }
  return out;
}
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--direction", choices=DIRECTIONS)
    ap.add_argument("--page", choices=PAGES)
    ap.add_argument("--only-checks", action="store_true", help="skip the PNGs")
    ap.add_argument("--full", action="store_true", default=True)
    a = ap.parse_args()
    dirs = [a.direction] if a.direction else DIRECTIONS
    pages = [a.page] if a.page else PAGES
    bad = 0
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel="chrome")
        for d in dirs:
            (OUT / d / "shots").mkdir(parents=True, exist_ok=True)
            for pg in pages:
                for scheme in ("light", "dark"):
                    for (w, h) in SIZES:
                        ctx = browser.new_context(viewport={"width": w, "height": h}, color_scheme=scheme,
                                                  device_scale_factor=1, java_script_enabled=True)
                        page = ctx.new_page()
                        remote, errors = [], []
                        page.on("request", lambda r: remote.append(r.url) if not r.url.startswith(("file:", "data:")) else None)
                        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
                        page.on("pageerror", lambda e: errors.append(str(e)))
                        page.goto((OUT / d / f"{pg}.html").as_uri())
                        info = page.evaluate(PROBE_JS)
                        if not a.only_checks:
                            page.screenshot(path=str(OUT / d / "shots" / f"{pg}-{scheme}-{w}.png"), full_page=True)
                        flag = []
                        if remote:
                            flag.append(f"REMOTE {remote}")
                        if errors:
                            flag.append(f"ERRORS {errors}")
                        if info["failed"]:
                            flag.append(f"FONT FAILED {info['failed']}")
                        if info["overflowX"] > 0:
                            flag.append(f"SIDEWAYS SCROLL +{info['overflowX']}px")
                        bad += bool(flag)
                        if scheme == "light" and w == 1280:
                            print(f"{d}/{pg}: measure {info.get('measurePx')}px ≈ {info.get('measureChars')} chars; "
                                  f"body={info.get('body')}; math={info.get('math')}; svg={info.get('svgText')}")
                        if flag:
                            print(f"  {d}/{pg} {scheme} {w}: " + "; ".join(flag))
                        ctx.close()
        browser.close()
    print("checks:", "problems above" if bad else "all clean")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
