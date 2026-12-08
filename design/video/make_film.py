#!/usr/bin/env python3
"""Make the sample film: assemble the page, mix its sound from the cue list, render, caption.

Question: does one cue list drive pictures, sound and captions so that they cannot drift apart?

Command (from the repo root; a light job, about 3 minutes):
    bin/light -- .venv/bin/python design/video/make_film.py [--direction journal] [--stills-only]
A new film: copy film.html and sample/cues.json, edit the scenes and the timeline, then
    bin/light -- .venv/bin/python design/video/make_film.py --page my/film.html --cues my/cues.json --name my-film
Outputs: design/specimens/video/sample-<direction>.mp4 (H.264, AAC, open captions),
         sample-<direction>.vtt, sample-<direction>.wav and review stills sample-<direction>-tNN.N.png.
The page is assembled in scratch/design/film/<direction>/ from design/video/film.html, the
direction's tokens.css and fonts, the lockup, and the cue list design/video/sample/cues.json.
The sound is placed from the WAVs of design/sound/out/ (made by design/sound/render.py).
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

DESIGN = Path(__file__).resolve().parents[1]
REPO = DESIGN.parent
SOUND = DESIGN / "sound"
sys.path.insert(0, str(SOUND))


def vtt(caps) -> str:
    def ts(s):
        return f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:06.3f}"
    return "WEBVTT\n\n" + "\n".join(f"{i + 1}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n" for i, c in enumerate(caps))


def mix_audio(cues: dict, tok: dict, out: Path) -> bool:
    """Place each event's sound at its time over the bed; normalise to the video loudness token."""
    from scipy.io import wavfile
    import synth  # design/sound/synth.py: loudness_normalise, write_wav

    sr = tok["audio"]["sample_rate"]
    lib = SOUND / "out"
    names = cues.get("sounds", {})

    def load(kind: str, k: int = 0):
        stem = names.get(kind, kind)
        if isinstance(stem, list):
            stem = stem[min(k, len(stem) - 1)]
        p = lib / f"{stem}.wav"
        if not p.exists():
            print("missing sound:", p)
            return None
        rate, x = wavfile.read(p)
        if rate != sr:
            raise ValueError(f"{p}: {rate} Hz, expected {sr}")
        x = x.astype(np.float64)
        if np.issubdtype(x.dtype, np.integer) or np.abs(x).max() > 1.5:
            x /= 2 ** 31 if x.max() > 2 ** 24 else 2 ** 23
        return x if x.ndim == 2 else np.stack([x, x], 1)

    n = int(cues["duration"] * sr)
    y = np.zeros((n, 2))
    bed = load("bed")
    if bed is not None:
        b0, b1 = int(cues["bed"]["from"] * sr), int(cues["bed"]["to"] * sr)
        reps = int(np.ceil((b1 - b0) / len(bed)))
        seg = np.concatenate([bed] * reps)[: b1 - b0] * 10 ** (cues["bed"]["level_db"] / 20)
        fade = int(1.0 * sr)
        seg[:fade] *= np.linspace(0, 1, fade)[:, None]
        seg[-fade:] *= np.linspace(1, 0, fade)[:, None]
        y[b0:b1] += seg
    count: dict = {}
    for e in cues["events"]:
        if not e.get("sound"):
            continue
        k = count.get(e["sound"], 0)
        count[e["sound"]] = k + 1
        x = load(e["sound"], k)
        if x is None:
            continue
        i = int(e["t"] * sr)
        m = min(len(x), n - i)
        y[i:i + m] += x[:m]
    fade = int(0.8 * sr)
    y[-fade:] *= np.linspace(1, 0, fade)[:, None]
    assert sr == synth.SR, "synth.py and the tokens disagree on the sample rate"
    y, _ = synth.loudness_normalise(y, tok["audio"]["lufs_video"], tok["audio"]["true_peak_db"])
    synth.write_wav(out, y, tok["audio"]["bit_depth"])
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--direction", default=None)
    ap.add_argument("--stills-only", action="store_true")
    ap.add_argument("--page", type=Path, default=DESIGN / "video" / "film.html", help="the film page (a copy of film.html)")
    ap.add_argument("--cues", type=Path, default=DESIGN / "video" / "sample" / "cues.json", help="its timeline")
    ap.add_argument("--name", default="sample", help="output name: design/specimens/video/<name>-<direction>.mp4")
    a = ap.parse_args()
    tokdir = DESIGN / "tokens" / "out" / (a.direction or "")
    tok = json.loads((tokdir / "tokens.json").read_text())
    d = tok["direction"]
    cues = json.loads(a.cues.read_text())
    times = {e["id"]: e["t"] for e in cues["events"]}
    for cp in cues["captions"]:              # captions are tied to events, so they move with them
        if "event" in cp:
            cp["start"] = round(times[cp["event"]] + cp.get("offset", 0.0), 3)
            cp["end"] = round(cp["start"] + cp["dur"], 3)
    hold = float(tok["motion"]["hold"].rstrip("s"))
    build = float(tok["motion"]["build"].rstrip("s"))
    trans = float(tok["motion"]["transition"].rstrip("s"))
    for cut, last in cues.get("holds", {}).items():   # a finished frame stays still for motion.hold
        still = times[cut] - trans - (times[last] + build)
        if still < hold - 1e-6:
            print(f"timeline: only {still:.2f} s still before '{cut}' (after '{last}'); motion.hold is {hold} s")
            return 1

    work = REPO / "scratch" / "design" / "film" / d
    if work.exists():
        shutil.rmtree(work)
    (work / "fonts").mkdir(parents=True)
    shutil.copy(a.page, work / "film.html")
    css = (tokdir / "tokens.css").read_text()
    (work / "tokens.css").write_text(css)
    for f in set(re.findall(r'url\("fonts/([^"]+)"\)', css)):
        shutil.copy(DESIGN / "fonts" / "web" / f, work / "fonts" / f)
    (work / "tokens.js").write_text("window.ROOFS_TOKENS = " + json.dumps(tok) + ";\n")
    (work / "cues.js").write_text("window.ROOFS_CUES = " + json.dumps(cues) + ";\n")
    shutil.copy(DESIGN / "identity" / f"lockup-{d}.svg", work / "lockup.svg")

    out = DESIGN / "specimens" / "video"
    out.mkdir(parents=True, exist_ok=True)
    stem = out / f"{a.name}-{d}"
    stem.with_suffix(".vtt").write_text(vtt(cues["captions"]))
    stills = "0.5,3.5,9.4,12.4,18.9,23.5"
    cmd = [sys.executable, str(DESIGN / "video" / "render.py"), str(work / "film.html"),
           "--duration", str(cues["duration"]), "--out", str(stem.with_suffix(".mp4")),
           "--stills", stills, "--tokens", str(tokdir / "tokens.json")]
    # captions are burned in (open); the same text ships beside the film as a WebVTT sidecar, not as an
    # MP4 track, because MP4 players turn a muxed text track on by default and would show it twice
    if a.stills_only:
        cmd += ["--stills-only"]
    else:
        wav = stem.with_suffix(".wav")
        if mix_audio(cues, tok, wav):
            cmd += ["--audio", str(wav)]
    return subprocess.run(cmd).returncode


if __name__ == "__main__":
    sys.exit(main())
