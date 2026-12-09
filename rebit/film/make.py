#!/usr/bin/env python3
"""make: build the film "The roof on a circle" from its page, its cue list and its data.

Question: does one cue list drive the pictures and the captions of the rebit film so that they
cannot drift apart, does every finished frame hold for motion.hold before each cut, and is every
frame a pure function of t and of data computed from src/rebit and runs/rebit?

Command (repo root; a light job, about 15 minutes for the whole film):
    bin/light -- .venv/bin/python rebit/film/make.py              # everything
    bin/light -- .venv/bin/python rebit/film/make.py --stills-only  # checks, captions and stills only
    bin/light -- .venv/bin/python rebit/film/make.py --at 40.5,88  # single frames into scratch/rebit-film/
    bin/light -- .venv/bin/python rebit/film/make.py --check  # the frame check on all frames, no render (~2 min)
Steps: (1) rebit/film/export_data.py writes rebit/film/data/film.json; (2) the page is staged in
scratch/rebit-film/page/ (film.html, the series tokens and fonts, cues.js, data.js); (3) the timeline
is checked (holds ≥ motion.hold before every cut, captions inside their scene and never two at
once, at most 20 characters a second, 15 while two elements arrive); (4) frames are rendered in headless Chrome, one per 1/30 s, each read back by window.roofsCheck (in scene 1 the weights on screen add to 1 within rounding, no negative gap in scene 4,
rings on the bar's chord in scene 6, no label crossed by a line or under the caption plate, caption
rates measured on the frames), and encoded with ffmpeg.
Outputs: print/out/rebit-film.mp4 (1920 × 1080, 30 fps, H.264, silent), print/out/rebit-film-small.mp4
(1280 × 720, under 12 MB), print/out/rebit-film.vtt and rebit/film/rebit-film.vtt (the captions,
also burned in), rebit/film/stills/NN-<scene>.png (each scene at its finished frame, the last
frame before its wipe starts). Copied from design/video/make_film.py and render.py (not edited).
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
FILM = REPO / "rebit" / "film"
DESIGN = REPO / "design"
WORK = REPO / "scratch" / "rebit-film"
OUT = REPO / "print" / "out"
SMALL_LIMIT = 12 * 1024 * 1024
RATE, BUSY_RATE, ONSET = 20, 15, 0.3     # characters a second; the same limits are measured on the frames
# mid-scene stills (time, name) beside the finished frames: the moments a reader without motion would miss
MID_STILLS = [(14.0, "01a-s1-one-state"), (17.0, "01b-s1-two"), (21.0, "01c-s1-three"), (65.0, "03a-s3-crossed"),
              (85.0, "04a-s4-descent"), (117.7, "06a-s6-slide"), (135.0, "07a-s7-rescaled"), (145.0, "07b-s7-checkerboard")]


def vtt(caps) -> str:
    def ts(s):
        return f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{s % 60:06.3f}"
    return "WEBVTT\n\n" + "\n".join(f"{i + 1}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n" for i, c in enumerate(caps))


def timeline(cues, tok):
    """Resolve caption times; check holds and captions. Returns (cues, problems, report lines)."""
    hold = float(tok["motion"]["hold"].rstrip("s"))
    build = float(tok["motion"]["build"].rstrip("s"))
    trans = float(tok["motion"]["transition"].rstrip("s"))
    times = {e["id"]: e for e in cues["events"]}
    for cp in cues["captions"]:
        e = times[cp["event"]]
        cp["start"] = round(e["t"] + cp.get("offset", 0.0), 3)
        cp["end"] = round(cp["start"] + cp["dur"], 3)
    cuts = [s["t"] for s in cues["scenes"]] + [cues["duration"]]
    problems, report = [], []
    for i, sc in enumerate(cues["scenes"]):
        t0, t1 = cuts[i], cuts[i + 1]
        evs = [e for e in cues["events"] if t0 <= e["t"] < t1]
        done = max(e["t"] + max(build, e.get("dur", 0.0)) for e in evs)
        end_still = t1 - trans if i + 1 < len(cues["scenes"]) else t1 - 1.0   # the end card fades over its last second
        still = end_still - done
        report.append(f"{sc['id']:6s} {t0:6.1f}–{t1:6.1f}  finished at {done:6.1f}, still for {still:4.1f} s")
        if still < hold - 1e-6:
            problems.append(f"scene {sc['id']}: only {still:.2f} s still before the cut (motion.hold is {hold} s)")
        sc["still_at"] = round(end_still - 1 / 30, 4)
    caps = sorted(cues["captions"], key=lambda c: c["start"])
    for a, b in zip(caps, caps[1:]):
        if b["start"] < a["end"] - 1e-6:
            problems.append(f"captions overlap at {b['start']}: '{a['text'][:30]}…' and '{b['text'][:30]}…'")
    for c in caps:
        k = max(i for i, t in enumerate(cuts[:-1]) if t <= c["start"])
        lim = cuts[k + 1] - trans
        if c["end"] > lim + 1e-6:
            problems.append(f"caption at {c['start']} runs into the wipe at {lim}")
        # reading time: the caption's length less ONSET (the eye finds the plate); while two or more
        # elements arrive under one caption the viewer must also look, so the limit drops to BUSY_RATE
        arrivals = sum(1 for e in cues["events"] if c["start"] <= e["t"] < c["end"] and e["id"] not in {s["id"] for s in cues["scenes"]})
        lim_rate = BUSY_RATE if arrivals >= 2 else RATE
        rate = len(c["text"]) / (c["dur"] - ONSET)
        if rate > lim_rate:
            problems.append(f"caption at {c['start']} asks {rate:.1f} characters a second (at most {lim_rate}, {arrivals} arrivals)")
    return cues, problems, report


def stage(cues, tok, tokdir):
    page = WORK / "page"
    if page.exists():
        shutil.rmtree(page)
    (page / "fonts").mkdir(parents=True)
    shutil.copy(FILM / "film.html", page / "film.html")
    css = (tokdir / "tokens.css").read_text()
    (page / "tokens.css").write_text(css)
    for f in set(re.findall(r'url\("fonts/([^"]+)"\)', css)):
        shutil.copy(DESIGN / "fonts" / "web" / f, page / "fonts" / f)
    (page / "tokens.js").write_text("window.ROOFS_TOKENS = " + json.dumps(tok) + ";\n")
    (page / "cues.js").write_text("window.ROOFS_CUES = " + json.dumps(cues, ensure_ascii=False) + ";\n")
    data = (FILM / "data" / "film.json").read_text()
    (page / "data.js").write_text("window.FILM_DATA = " + data + ";\n")
    return page / "film.html"


def frame_report(seen, caps_seen, fps):
    """Problems found by window.roofsCheck over the frames, first time of each; caption rates measured
    on the frames (the time a caption is actually on screen)."""
    out = [f"t = {t0:7.3f}–{t1:7.3f} ({n} frames): {msg}" for msg, (t0, t1, n) in sorted(seen.items(), key=lambda kv: kv[1][0])]
    for text, n in caps_seen.items():
        rate = len(text) / (n / fps - ONSET)
        if rate > RATE:
            out.append(f"caption '{text[:40]}…' on screen {n / fps:.2f} s: {rate:.1f} characters a second")
    return out


def render(page, tok, frames_dir, times, stills, shoot=True):
    """Screenshot window.roofsFrame(t) for each t in `times` into frames_dir/f%05d.png (not with
    shoot=False), run the frame check on each, and screenshot each (t, path) of `stills`."""
    from playwright.sync_api import sync_playwright
    w, h = tok["video"]["width"], tok["video"]["height"]
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", args=["--force-color-profile=srgb", "--font-render-hinting=none"])
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        errors: list[str] = []
        pg.on("pageerror", lambda e: errors.append(f"page error: {e}"))
        pg.on("console", lambda m: m.type == "error" and errors.append(f"console: {m.text}"))
        pg.on("requestfailed", lambda r: errors.append(f"missing file: {r.url}"))
        pg.goto(page.resolve().as_uri())
        try:
            pg.wait_for_function("document.body && document.body.dataset.ready === '1'", timeout=30000)
        except Exception:
            print("the page never became ready:", *errors or ["(no error reported)"], sep="\n  ")
            b.close()
            return 1
        seen: dict[str, tuple] = {}
        caps_seen: dict[str, int] = {}
        for i, t in enumerate(times):
            pg.evaluate(f"window.roofsFrame({t!r})")
            r = pg.evaluate("window.roofsCheck()")
            for msg in r["problems"]:
                t0, _, k = seen.get(msg, (t, t, 0))
                seen[msg] = (t0, t, k + 1)
            if r["caption"]:
                caps_seen[r["caption"]] = caps_seen.get(r["caption"], 0) + 1
            if shoot:
                pg.screenshot(path=str(frames_dir / f"f{i:05d}.png"))
            if i % 600 == 0:
                print(f"  frame {i} / {len(times)}", flush=True)
        bad = frame_report(seen, caps_seen, tok["video"]["fps"]) if times else []
        if times:
            print(f"frame check: {len(times)} frames, {len(caps_seen)} captions measured, {len(bad)} problems", *bad, sep="\n  ")
            (WORK / "frame-check.txt").write_text("\n".join(bad) + "\n")
        for t, path in stills:
            pg.evaluate(f"window.roofsFrame({t!r})")
            pg.screenshot(path=str(path))
        b.close()
        if errors:
            print("errors in the page:", *errors, sep="\n  ")
            return 1
        if times and bad:
            print("the frames are refused (see above)")
            return 1
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--stills-only", action="store_true")
    ap.add_argument("--at", default="", help="comma-separated times: render just these frames into scratch/rebit-film/")
    ap.add_argument("--no-data", action="store_true", help="do not rerun export_data.py")
    ap.add_argument("--check", action="store_true", help="run the frame check on every frame, without rendering")
    a = ap.parse_args()

    tokdir = DESIGN / "tokens" / "out" / "series"
    tok = json.loads((tokdir / "tokens.json").read_text())
    fps = tok["video"]["fps"]
    if not a.no_data:
        subprocess.run([sys.executable, str(FILM / "export_data.py")], check=True)
    cues, problems, report = timeline(json.loads((FILM / "cues.json").read_text()), tok)
    print("timeline:", *report, sep="\n  ")
    if problems:
        print("the timeline is refused:", *problems, sep="\n  ")
        return 1
    page = stage(cues, tok, tokdir)
    text = vtt(cues["captions"])
    (FILM / "rebit-film.vtt").write_text(text)

    if a.at:
        ts = [float(x) for x in a.at.split(",") if x.strip()]
        st = [(t, WORK / f"at-{t:06.2f}.png") for t in ts]
        return render(page, tok, WORK, [], st)

    stills_dir = FILM / "stills"
    stills = [(sc["still_at"], stills_dir / f"{i:02d}-{sc['id']}.png") for i, sc in enumerate(cues["scenes"])]
    stills += [(t, stills_dir / f"{name}.png") for t, name in MID_STILLS]
    n = int(round(cues["duration"] * fps))
    if a.check:      # writes no stills, so it leaves the saved ones alone
        return render(page, tok, WORK, [i / fps for i in range(n)], [], shoot=False)
    stills_dir.mkdir(exist_ok=True)      # the modes below write new stills: clear the old ones first
    for old in stills_dir.glob("*.png"):
        old.unlink()
    if a.stills_only:
        rc = render(page, tok, WORK, [], stills)
        print("wrote", len(stills), "stills into", stills_dir.relative_to(REPO))
        return rc

    tmp = Path(tempfile.mkdtemp(prefix="rebit-film-", dir=WORK))
    rc = render(page, tok, tmp, [i / fps for i in range(n)], stills)
    if rc:
        return rc
    OUT.mkdir(parents=True, exist_ok=True)
    master, small = OUT / "rebit-film.mp4", OUT / "rebit-film-small.mp4"
    enc = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(tmp / "f%05d.png")]
    subprocess.run(enc + ["-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-threads", "2",
                          "-movflags", "+faststart", "-t", str(cues["duration"]), str(master)], check=True)
    for crf in (26, 29, 32, 35):
        subprocess.run(enc + ["-vf", "scale=1280:720:flags=lanczos", "-c:v", "libx264", "-crf", str(crf), "-preset", "slow",
                              "-tune", "animation", "-pix_fmt", "yuv420p", "-threads", "2", "-movflags", "+faststart",
                              "-t", str(cues["duration"]), str(small)], check=True)
        if small.stat().st_size < SMALL_LIMIT:
            break
    (OUT / "rebit-film.vtt").write_text(text)
    shutil.rmtree(tmp)
    mb = lambda p: p.stat().st_size / 1024 / 1024  # noqa: E731
    print(f"wrote {master.relative_to(REPO)} ({n} frames, {mb(master):.1f} MB), {small.relative_to(REPO)} "
          f"({mb(small):.1f} MB, crf {crf}), rebit-film.vtt, {len(stills)} stills")
    return 0


if __name__ == "__main__":
    sys.exit(main())
