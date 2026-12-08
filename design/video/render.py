#!/usr/bin/env python3
"""Render an HTML film page to MP4, frame by frame, in headless Chrome.

Question: how is a film made from the same tokens, faces and figures as the print and web pages?
Answer: a film is an HTML page that exposes `window.roofsFrame(t)` (t in seconds) and sets
`document.body.dataset.ready = "1"` when its fonts are loaded. This script sets each frame's t,
screenshots it, and encodes with ffmpeg, muxing an audio file if one is given.

Command (from the repo root; light job):
    bin/light -- .venv/bin/python design/video/render.py design/video/sample/film.html \
        --duration 24 --audio design/video/sample/film.wav --out design/specimens/video/sample.mp4
    add --stills 0,6,12,18,23.9 to also write review stills (PNG) next to the MP4.
Frames are deterministic: the page draws from t alone, never from the wall clock.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", type=Path)
    ap.add_argument("--duration", type=float, required=True)
    ap.add_argument("--audio", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--stills", default="")
    ap.add_argument("--subtitles", type=Path, help="WebVTT file to mux as a soft caption track")
    ap.add_argument("--tokens", type=Path, default=ROOT / "tokens" / "out" / "tokens.json")
    ap.add_argument("--stills-only", action="store_true", help="write the review stills, no film")
    a = ap.parse_args()
    tok = json.loads(a.tokens.read_text())
    fps, w, h = tok["video"]["fps"], tok["video"]["width"], tok["video"]["height"]
    from playwright.sync_api import sync_playwright

    a.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix="roofs-film-"))
    n = 0 if a.stills_only else int(round(a.duration * fps))
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--font-render-hinting=none"])
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        errors: list[str] = []
        pg.on("pageerror", lambda e: errors.append(f"page error: {e}"))
        pg.on("console", lambda m: m.type == "error" and errors.append(f"console: {m.text}"))
        pg.on("requestfailed", lambda r: errors.append(f"missing file: {r.url}"))
        pg.goto(a.page.resolve().as_uri())
        try:
            pg.wait_for_function("document.body && document.body.dataset.ready === '1'", timeout=30000)
        except Exception:
            print("the page never became ready:", *errors or ["(no error reported; is window.roofsFrame defined?)"], sep="\n  ")
            b.close()
            return 1
        if errors:
            print("warnings while loading:", *errors, sep="\n  ")
        for i in range(n):
            t = i / fps
            pg.evaluate(f"window.roofsFrame({t!r})")
            pg.screenshot(path=str(tmp / f"f{i:05d}.png"))
        for s in [x for x in a.stills.split(",") if x.strip()]:
            t = float(s)
            pg.evaluate(f"window.roofsFrame({t!r})")
            pg.screenshot(path=str(a.out.with_name(f"{a.out.stem}-t{t:05.1f}.png")))
        b.close()
    if a.stills_only:
        shutil.rmtree(tmp)
        print("wrote stills")
        return 0
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(tmp / "f%05d.png")]
    if a.audio:
        cmd += ["-i", str(a.audio)]
    if a.subtitles:
        cmd += ["-i", str(a.subtitles)]
    cmd += ["-map", "0:v"]
    if a.audio:
        cmd += ["-map", "1:a", "-c:a", "aac", "-b:a", "192k"]
    if a.subtitles:
        # a selectable track, off by default: the film already carries open captions
        cmd += ["-map", f"{2 if a.audio else 1}:s", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng",
                "-disposition:s:0", "0", "-default_mode", "infer_no_subs"]
    cmd += ["-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
            "-threads", "2", "-movflags", "+faststart", "-t", str(a.duration), str(a.out)]
    subprocess.run(cmd, check=True)
    shutil.rmtree(tmp)
    print(f"wrote {a.out} ({n} frames at {fps} fps)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
