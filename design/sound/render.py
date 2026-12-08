#!/usr/bin/env python3
"""Render the whole sound palette of the convex-roofs design package.

    cd /home/tobias/Projects/convex-roofs
    bin/light -- .venv/bin/python design/sound/render.py

Writes design/sound/out/*.wav (48 kHz, 24 bit, stereo) and *.png (spectrograms, sheet.png).
Every sound is synthesised from the numbers in design/sound/RECIPES.md; nothing is sampled.
Every partial is an integer multiple of F0 = 120 Hz (the dial tone's modulation rate, sound.md 1.1).
Deterministic: all random numbers come from seeded generators.
"""
from __future__ import annotations

import html
import re
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from scipy.signal import istft, stft

sys.path.insert(0, str(Path(__file__).resolve().parent))
import synth as S  # noqa: E402
from synth import F0, SR, UNIT, db, lock_phase, raised, smoothstep  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
REFS = HERE.parents[0] / "refs" / "sound"

TRIAD = {4: 0.5, 5: 1.0, 6: 0.5}   # 480, 600, 720 Hz at the relative amplitudes of 100 % AM of 600 Hz by 120 Hz


def _t(n: int) -> np.ndarray:
    return np.arange(n) / SR


def _lr(mono: np.ndarray) -> np.ndarray:
    return np.stack([mono, mono], axis=1)


# =============================================================================== 1. signature

def signature() -> np.ndarray:
    """Noise in the telephone band narrows onto 480/600/720 Hz; the triad, still slightly out of tune,
    is keyed with the ITA2 code of "R" at 45.45 baud; it settles into exact 4:5:6 (in phase, left and
    right identical) and is released with the higher partials decaying first."""
    D = 3.05
    n = int(round(D * SR))
    t = _t(n)
    tR = 1.05                 # start bit of the "R" character
    t_lock = 2.05             # tuning reaches exact 4:5:6, phases aligned
    t_rel = 2.10              # release begins; each partial decays at its own rate

    # --- the noise: telephone band 300-3400 Hz, pink-tilted, contracting onto the three partials
    rng = np.random.default_rng(1937)
    sigma_a, sigma_b, narrow_time = 3000.0, 12.0, 1.0
    noise = []
    for ch in range(2):
        x = rng.standard_normal(n)
        f, tt, Z = stft(x, fs=SR, nperseg=4096, noverlap=3072, window="hann")
        sig = sigma_a * (sigma_b / sigma_a) ** smoothstep(tt / narrow_time)
        mask = np.zeros(Z.shape)
        for k in TRIAD:
            mask = np.maximum(mask, np.exp(-0.5 * ((f[:, None] - k * F0) / sig[None, :]) ** 2))
        fs = np.maximum(f, 20.0)
        band = 1 / np.sqrt(1 + (300 / fs) ** 4) / np.sqrt(1 + (fs / 3400) ** 4)
        tilt = (500 / fs) ** 0.5                       # -3 dB/octave: soft, not scratchy
        _, y = istft(Z * mask * band[:, None] * tilt[:, None], fs=SR, nperseg=4096, noverlap=3072, window="hann")
        y = np.pad(y, (0, max(0, n - len(y))))[:n]
        noise.append(y)
    noise = np.stack(noise, axis=1)
    noise_gain = raised(t, 0.0, 0.20) * (1 - raised(t, 0.75, 0.40))
    ref = np.sqrt(np.mean(np.sum([a ** 2 for a in TRIAD.values()]) / 2))   # rms of the full triad
    # scale so the loudest part of the noise sits 16 dB under the full triad
    frame = int(0.2 * SR)
    peak_rms = max(np.sqrt(np.mean((noise[i:i + frame] * noise_gain[i:i + frame, None]) ** 2))
                   for i in range(0, n - frame, frame // 2))
    noise = noise * noise_gain[:, None] * (ref * db(-16) / peak_rms)

    # --- the keyed triad
    idle = db(-20) * smoothstep((t - 0.30) / 0.65)                # the line is "marking", quietly
    rise = smoothstep((t - (tR + 0.6 * UNIT)) / UNIT)              # hidden inside the 2-unit silence
    level = idle + (1 - idle) * rise
    gate = S.ita2_gate("R", tR, n, edge=0.005)
    offsets = {4: +0.010, 5: -0.008, 6: +0.006}                    # +-1 % : about 15-17 cents
    taus = {4: 0.60, 5: 0.42, 6: 0.30, 8: 0.16, 10: 0.10, 2: 0.60, 3: 0.55}
    after = np.maximum(t - t_rel, 0)
    tone = np.zeros((n, 2))
    pans = {4: -0.35, 5: 0.0, 6: 0.35, 2: -0.15, 3: 0.15, 8: 0.30, 10: -0.30}
    sides = (1.0, -0.7)                                            # the right channel is detuned the other way
    for k, a in {**TRIAD, 8: 0.22, 10: 0.12, 2: 0.30, 3: 0.40}.items():
        if k in TRIAD:
            e = level * gate
            off = offsets[k]
        elif k in (8, 10):                                          # "shine": arrives with the lock, leaves first
            e = smoothstep((t - 1.30) / 0.5) * gate
            off = 0.0
        else:                                                       # low support completes the series after the lock
            e = smoothstep((t - 1.40) / 0.6) * gate
            off = 0.0
        e = e * a * np.exp(-after / taus[k])
        # the voices start spread across the stereo field and draw to the centre as they lock, so
        # that after t_lock the chord is one centred, in-phase object (left = right)
        p = pans[k] * (1 - smoothstep((t - 1.30) / (t_lock - 1.30)))
        th = (p + 1) * np.pi / 4
        gl, gr = np.cos(th), np.sin(th)
        for ch, gch in ((0, gl), (1, gr)):
            ph = lock_phase(k * F0, n, off * sides[ch], t0=0.30, t_lock=t_lock)
            tone[:, ch] += gch * np.sqrt(2) * e * np.sin(ph) * 0.9
    y = tone + noise
    y = S.tail_fade(S.soft(y, 0.9), 0.40)     # release before the room, so nothing is cut
    y = S.room(y, wet_db=-19, rt60=0.45, tail=0.30)
    return S.tail_fade(y, 0.25)


# =============================================================================== 2/3. KP and ST cues

def _tone(freqs_amps, n, env_fn, offset=0.0, t0=0.0, t_lock=0.2, tau=None):
    """Sum of locked partials sharing an envelope; `freqs_amps` = {harmonic number: amplitude}."""
    y = np.zeros(n)
    for k, a in freqs_amps.items():
        y += a * np.sin(lock_phase(k * F0, n, offset, t0, t_lock))
    t = _t(n)
    return y * env_fn(t) * (np.exp(-t / tau) if tau else 1.0)


def section() -> np.ndarray:
    """MF 'KP' (1100 + 1700 Hz, ratio 11:17 = 1.545) transposed onto the series as partials 7 and 11
    (840 + 1320 Hz, ratio 1.571). Starts 3 % flat and is lifted into tune in 180 ms: opening."""
    n = int(round(0.64 * SR))
    lo = _tone({7: 1.0, 14: db(-22)}, n, lambda t: raised(t, 0, 0.035), offset=-0.030, t_lock=0.18, tau=0.32)
    hi = _tone({11: 1.0}, n, lambda t: raised(t, 0.03, 0.070), offset=-0.030, t_lock=0.18, tau=0.22)
    root = _tone({4: db(-8), 2: db(-13)}, n, lambda t: raised(t, 0, 0.060), tau=0.50)
    y = S.tail_fade(S.soft(S.lowpass(0.55 * lo + 0.55 * hi + root, 3200), 1.0), 0.25)
    y = S.room(y, wet_db=-21, rt60=0.30, tail=0.22)
    return S.tail_fade(y, 0.20)


def end() -> np.ndarray:
    """MF 'ST' (1500 + 1700 Hz, ratio 15:17 = 1.133) transposed onto the series as partials 8 and 9
    (960 + 1080 Hz, ratio 1.125): neighbours, so they beat at exactly 120 Hz (the buzz of the dial
    tone). Starts 3 % sharp and sinks into tune; the buzz dies first and the home triad 4:5:6 remains."""
    n = int(round(0.64 * SR))
    pair = _tone({8: 1.0, 9: 1.0}, n, lambda t: raised(t, 0, 0.018), offset=+0.030, t_lock=0.18, tau=0.15)
    triad = {k: a * db(-9) for k, a in TRIAD.items()}
    home = _tone(triad, n, lambda t: raised(t, 0.02, 0.050), tau=0.42)
    y = S.tail_fade(S.soft(S.lowpass(0.5 * pair + home, 3200), 1.0), 0.25)
    y = S.room(y, wet_db=-21, rt60=0.30, tail=0.22)
    return S.tail_fade(y, 0.22)


# =============================================================================== 4. transition

def transition() -> np.ndarray:
    """Three voices move up one step of the series together: 3:4:5 (360 480 600) -> 4:5:6 (480 600 720),
    the top voice going 5 -> 6. A raised-cosine glide of 260 ms; the destination is the signature chord."""
    n = int(round(0.42 * SR))
    t = _t(n)
    g0, g1 = 0.06, 0.32
    s = smoothstep((t - g0) / (g1 - g0))
    y = np.zeros(n)
    for k, a in ((3, 0.9), (4, 1.0), (5, 0.9)):
        f = F0 * (k + s)                                   # k -> k+1 in the series
        ph = 2 * np.pi * np.cumsum(f) / SR
        y += a * (np.sin(ph) + db(-16) * np.sin(2 * ph))
    y *= raised(t, 0, 0.07)
    y = S.tail_fade(S.soft(S.lowpass(y * 0.4, 3000), 1.0), 0.20)
    y = S.room(y, wet_db=-21, rt60=0.30, tail=0.14)
    return S.tail_fade(y, 0.20)


# =============================================================================== 5. interface cues

def _burst(freqs, n, tau, attack=0.004, amps=None):
    t = _t(n)
    y = np.zeros(n)
    for i, f in enumerate(freqs):
        a = 1.0 if amps is None else amps[i]
        y += a * np.sin(2 * np.pi * f * t) * np.exp(-t / (tau / (1 + 0.5 * i)))
    return y * raised(t, 0, attack)


def ui_tap() -> np.ndarray:
    """One 22 ms code element of the triad, with a short ring-off: 480/600/720 + 1440 Hz."""
    n = int(round(0.058 * SR))
    y = _burst([480, 600, 720, 1440], n, 0.016, 0.003, [0.5, 1.0, 0.5, 0.18])
    y = S.tail_fade(S.soft(y, 1.0), 0.020)
    return _lr(y)


def ui_confirm() -> np.ndarray:
    """Rising 4:5:6 arpeggio, 480 -> 600 -> 720 Hz, one note every four code elements (88 ms)."""
    n = int(round(0.298 * SR))
    y = np.zeros(n)
    for i, k in enumerate((4, 5, 6)):
        nn = n - int(round(4 * i * UNIT * SR))
        note = _burst([k * F0, 2 * k * F0], nn, 0.065 if i < 2 else 0.080, 0.004, [1.0, db(-14)])
        S.place(y, note, 4 * i * UNIT, 1.0)
    y = S.tail_fade(S.soft(S.lowpass(y, 3000), 1.0), 0.050)
    return _lr(y)


def ui_error() -> np.ndarray:
    """Two pulses in the line-busy cadence (0.5 s on : 0.5 s off = 1 : 1, scaled by 1/6 -> 83 ms on,
    83 ms off, 83 ms on). 'Low tone' recipe (carrier AM 120 Hz, 100 %) on 360 Hz, then the second
    pulse a step lower on 240 Hz: falling = failing."""
    pulse = 0.5 / 6
    n = int(round((3 * pulse + 0.015) * SR))
    y = np.zeros(n)
    for i, carrier in enumerate((3 * F0, 2 * F0)):
        m = int(round(pulse * SR))
        p = S.am(carrier, F0, 1.0, pulse)
        p *= S.env(pulse, attack=0.006, release=0.022)
        S.place(y, p, 2 * i * pulse, 1.0)
    y = S.tail_fade(S.soft(S.lowpass(y, 1800), 1.2), 0.012)
    return _lr(y)


def ui_notify() -> np.ndarray:
    """The 1956 ringback recipe (carrier modulated at 40 Hz: 420 cps / 40 cps), carrier retuned to
    480 Hz; 60 % depth so it shimmers rather than buzzes. Sidebands 440/520 Hz are 11x and 13x 40 Hz."""
    dur = 0.285
    y = S.am(480, 40, 0.6, dur) + db(-12) * S.am(960, 40, 0.6, dur)
    y *= S.env(dur, attack=0.018, release=0.090)
    y = S.soft(S.lowpass(y, 3000), 1.0)
    return _lr(y)


# =============================================================================== 6. bed

def bed() -> np.ndarray:
    """60 s seamless loop on the 120 Hz series. Every partial is a pair of voices detuned by +-k/60 Hz
    (integer k), so after 60 s each has completed a whole number of cycles: the loop closes exactly.
    Amplitudes drift by independent LFOs of 0.05-0.2 Hz (k/60 Hz, k = 3..12); a slow 'brightness'
    LFO tilts the upper partials; a slight phase drift imitates an analogue oscillator. At t = 30 s
    every voice crosses zero together: the whole bed passes through one moment of exact phase."""
    D = 60.0
    n = int(D * SR)
    t = _t(n)
    rng = np.random.default_rng(1948)
    # harmonic number: level in dB (a saw-like 1/n lean with a hump at 3-5; little above 960 Hz)
    levels = {1: -26, 2: -9, 3: -7, 4: -6, 5: -8, 6: -10, 7: -18, 8: -19, 9: -28, 10: -32}
    out = np.zeros((n, 2))
    bright = np.sin(2 * np.pi * 7 / D * t + rng.uniform(0, 2 * np.pi))          # 0.117 Hz
    for k, lv in levels.items():
        a0 = db(lv)
        kd = rng.integers(3, 13)                  # detune k/60 Hz  (0.05 - 0.2 Hz)
        delta = kd / D
        ka, kb = rng.choice(np.arange(3, 13), 2, replace=False)
        pa, pb = rng.uniform(0, 2 * np.pi, 2)
        drift = (3.5 * np.sin(2 * np.pi * ka / D * t + pa) + 2.0 * np.sin(2 * np.pi * kb / D * t + pb))
        tilt = 0.5 * (k - 4) * bright             # dB: upper partials breathe more
        amp = a0 * 10 ** ((drift + tilt) / 20)
        kp = int(rng.integers(3, 13))
        pm = 1.5 * np.sin(2 * np.pi * kp / D * (t - 30.0))                       # zero at t = 30 s
        for s, side in ((+1, 0), (-1, 1)):
            f = k * F0 + s * delta
            ph = 2 * np.pi * f * (t - 30.0) + pm * s + (2 * np.pi * k * F0 * 30.0)
            v = amp * np.sin(ph)
            # voice A leans left on even partials, right on odd (and vice versa for B)
            lean = (side + k) % 2
            out[:, 0] += v * (1.0 if lean == 0 else 0.45)
            out[:, 1] += v * (0.45 if lean == 0 else 1.0)
    out = S.soft(out * 1.3, 1.0)
    out = S.circ_filter(out, lo=60.0, hi=1800.0, order=3)
    return out


# =============================================================================== pipeline

TARGETS = {   # name: (builder, LUFS target, loop-measured?)
    "signature": (signature, -16.0, True),
    "section": (section, -20.0, True),
    "end": (end, -20.0, True),
    "transition": (transition, -20.0, True),
    "ui-tap": (ui_tap, -26.0, True),
    "ui-confirm": (ui_confirm, -23.0, True),
    "ui-error": (ui_error, -23.0, True),
    "ui-notify": (ui_notify, -24.0, True),
    "bed": (bed, -24.0, False),
}
FAMILY = ["signature", "section", "end", "transition", "ui-tap", "ui-confirm", "ui-error", "ui-notify"]


def verify_ita2() -> None:
    """Check the letter table in synth.py against the saved Wikipedia page (secondary source)."""
    page = REFS / "wikipedia-baudot-code.html"
    if not page.exists():  # design/refs/ is git-ignored: on a fresh checkout the check is skipped
        print("ITA2 check skipped: design/refs/sound/wikipedia-baudot-code.html not present (git-ignored reference)")
        return
    txt = html.unescape(re.sub(r"<[^>]+>", " ", page.read_text(encoding="utf8")))
    txt = re.sub(r"\s+", " ", txt)
    i = txt.find("000·00 00·000 0 Null")
    rows = re.findall(r"([01]{3})·([01]{2}) [01]{2}·[01]{3} \d (\S+)", txt[i:i + 3000])
    page_codes = {ch: a + b for a, b, ch in rows if len(ch) == 1 and ch.isalpha() and ch.isascii()}
    bad = {c: (page_codes.get(c), S._ITA2_PRINTED[c]) for c in S._ITA2_PRINTED if page_codes.get(c) != S._ITA2_PRINTED[c]}
    assert not bad, f"ITA2 table differs from the saved page: {bad}"
    print(f"ITA2 table matches {page.name} for {len(S._ITA2_PRINTED)} letters; R = {S.ita2('R')} (palindrome)")


def band_shares(y: np.ndarray) -> tuple[float, float, float]:
    m = y.mean(axis=1) if y.ndim == 2 else y
    P = np.abs(np.fft.rfft(m)) ** 2
    f = np.fft.rfftfreq(len(m), 1 / SR)
    tot = P.sum()
    return tuple(float(10 * np.log10(max(P[(f >= a) & (f < b)].sum() / tot, 1e-12))) for a, b in
                 ((0, 1000), (1000, 4000), (4000, SR / 2)))


def spectrogram(wav: Path, png: Path, dur: float) -> None:
    w = int(min(1400, 200 + 330 * (dur + 0.2)))
    flt = (f"[0:a]pan=mono|c0=0.5*c0+0.5*c1,adelay=100,apad=pad_dur=0.1,"
           f"showspectrumpic=s={w}x300:legend=1:scale=log:fscale=log:start=60:stop=16000:drange=100:limit=0")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-lavfi", flt, str(png)], check=True)


def sheet(names: list[str], sizes: dict[str, tuple[int, int]]) -> None:
    from PIL import Image, ImageDraw, ImageFont
    import matplotlib
    font = ImageFont.truetype(str(Path(matplotlib.get_data_path()) / "fonts/ttf/DejaVuSans.ttf"), 18)
    W, pad = 1500, 14
    x = y = pad
    row_h = 0
    placed = []
    for nm in names:
        im = Image.open(OUT / f"{nm}.png").convert("RGB")
        if im.width > W - 2 * pad:                      # the long members are scaled to the sheet width
            im = im.resize((W - 2 * pad, round(im.height * (W - 2 * pad) / im.width)), Image.LANCZOS)
        if x + im.width > W - pad and x > pad:
            x, y, row_h = pad, y + row_h + 30 + pad, 0
        placed.append((nm, im, x, y + 26))
        x += im.width + pad
        row_h = max(row_h, im.height + 0)
    H = y + row_h + 30 + pad
    canvas = Image.new("RGB", (W, H), (18, 18, 20))
    d = ImageDraw.Draw(canvas)
    for nm, im, px, py in placed:
        canvas.paste(im, (px, py))
        d.text((px, py - 24), f"{nm}.wav", fill=(235, 230, 220), font=font)
    canvas.save(OUT / "sheet.png")


def main() -> None:
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg not found")
    OUT.mkdir(parents=True, exist_ok=True)
    verify_ita2()
    results = {}
    rendered = {}
    for name, (fn, target, loop) in TARGETS.items():
        y = fn()
        y, lufs_v, tp = S.normalise(y, target, loop=loop)
        S.write_wav(OUT / f"{name}.wav", y)
        rendered[name] = y
        results[name] = (len(y) / SR, target, lufs_v, tp, y.shape[1], band_shares(y))
    # the family in sequence, 0.6 s apart, bed excluded
    gap = S.silence(0.6, 2)
    fam = np.concatenate([np.concatenate([rendered[nm], gap]) for nm in FAMILY])
    S.write_wav(OUT / "family.wav", fam)
    results["family"] = (len(fam) / SR, None, S.lufs(fam), S.true_peak_db(fam), 2, band_shares(fam))
    # spectrograms and the sheet
    for nm in FAMILY + ["bed", "family"]:
        spectrogram(OUT / f"{nm}.wav", OUT / f"{nm}.png", results[nm][0] if nm != "bed" else 12.0)
    sheet(FAMILY + ["bed"], {})
    print(f"{'file':<12}{'dur s':>7}{'target':>8}{'LUFS':>8}{'dBTP':>8}   <1k / 1-4k / >4k dB")
    for nm, (d, tg, l, tp, ch, bs) in results.items():
        print(f"{nm:<12}{d:7.2f}{'' if tg is None else format(tg, '8.1f'):>8}{l:8.1f}{tp:8.2f}   "
              f"{bs[0]:6.1f} {bs[1]:6.1f} {bs[2]:6.1f}")


if __name__ == "__main__":
    main()
