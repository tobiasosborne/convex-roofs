"""Synthesis primitives for the convex-roofs sound palette. Nothing is sampled: every sound is
computed here from numbers stated in design/sound/RECIPES.md and design/research/sound.md.

Imported by design/sound/render.py. numpy + scipy; WAV writing with the standard library.

The one idea the primitives serve: every partial is an integer multiple of F0 = 120 Hz, and a tone
that starts a little out of tune is *locked* into exact ratio by `lock_phase`, which makes the phase
of every partial exactly 2*pi*n*F0*t from the lock time onwards (all partials in phase, the
waveform exactly periodic at 120 Hz).
"""
from __future__ import annotations

import json
import wave
from pathlib import Path

import numpy as np
from scipy.signal import lfilter, resample_poly

ROOT = Path(__file__).resolve().parents[1]
TOKENS = json.loads((ROOT / "tokens" / "out" / "tokens.json").read_text())
SR = int(TOKENS["audio"]["sample_rate"])
BITS = int(TOKENS["audio"]["bit_depth"])
TRUE_PEAK_DB = float(TOKENS["audio"]["true_peak_db"])

F0 = 120.0            # the series every partial is a multiple of (sound.md 1.1: dial tone modulated at 120 cps)
BAUD = 45.45          # 60-speed teletype (sound.md 2.2, second-hand)
UNIT = 1.0 / BAUD     # one code element = 22.0 ms


def t_axis(dur: float) -> np.ndarray:
    return np.arange(int(round(dur * SR))) / SR


def smoothstep(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3 - 2 * x)


def db(x: float) -> float:
    """dB -> amplitude ratio."""
    return 10 ** (x / 20)


# ----------------------------------------------------------------------------- envelopes

def env(dur: float, attack: float = 0.004, release: float = 0.03, decay: float | None = None,
        curve: float = 1.0) -> np.ndarray:
    """Attack (raised-cosine), optional exponential decay (time constant `decay` s), release
    (raised-cosine) at the end. Times in seconds."""
    t = t_axis(dur)
    e = np.ones_like(t)
    na = max(1, min(len(t), int(round(attack * SR))))
    nr = max(1, min(len(t), int(round(release * SR))))
    e[:na] *= 0.5 - 0.5 * np.cos(np.pi * np.arange(na) / na)
    if decay:
        e *= np.exp(-t / decay) ** curve
    e[-nr:] *= 0.5 + 0.5 * np.cos(np.pi * np.arange(nr) / nr)
    return e


def raised(t: np.ndarray, t0: float, rise: float) -> np.ndarray:
    """Raised-cosine step from 0 to 1 starting at t0, taking `rise` seconds."""
    x = np.clip((t - t0) / rise, 0, 1)
    return 0.5 - 0.5 * np.cos(np.pi * x)


def tail_fade(y: np.ndarray, fade: float) -> np.ndarray:
    """Raised-cosine fade over the last `fade` s (no cut-off end)."""
    n = min(len(y), int(round(fade * SR)))
    out = y.copy()
    w = 0.5 + 0.5 * np.cos(np.pi * np.arange(n) / n)
    out[-n:] = out[-n:] * (w if y.ndim == 1 else w[:, None])
    return out


# ----------------------------------------------------------------------------- oscillators

def partials(dur: float, freqs, amps=None, decays=None, phases=None) -> np.ndarray:
    """Additive tone. `decays` are per-partial exponential time constants (s) or None.
    Phases default to zero (all partials in phase); pass `phases` for anything else."""
    t = t_axis(dur)
    freqs = list(freqs)
    amps = list(amps) if amps is not None else [1.0] * len(freqs)
    decays = list(decays) if decays is not None else [None] * len(freqs)
    phases = list(phases) if phases is not None else [0.0] * len(freqs)
    y = np.zeros_like(t)
    for f, a, d, ph in zip(freqs, amps, decays, phases):
        if f >= SR / 2:
            continue
        p = a * np.sin(2 * np.pi * f * t + ph)
        if d:
            p = p * np.exp(-t / d)
        y += p
    return y


def am(carrier_hz: float, mod_hz: float, depth: float, dur: float) -> np.ndarray:
    """Amplitude modulation: (1 + m cos 2π f_m t) sin 2π f_c t / (1 + m). With m = 1 the spectrum is
    f_c and f_c ± f_m at relative amplitudes 1, 1/2, 1/2 (all in sine phase)."""
    t = t_axis(dur)
    return (1 + depth * np.cos(2 * np.pi * mod_hz * t)) * np.sin(2 * np.pi * carrier_hz * t) / (1 + depth)


def lock_phase(freq: float, n: int, offset: float = 0.0, t0: float = 0.0, t_lock: float = 0.0,
               start: float = 0.0) -> np.ndarray:
    """Phase (radians) of a partial at `freq` Hz that starts detuned by the relative amount `offset`
    (0.01 = 1 %) until `t0`, then is pulled onto exact pitch, reaching it at `t_lock`; `start` shifts
    the whole axis (sample 0 is time `start`). From t_lock on, the phase is exactly 2π·freq·t: every
    partial built this way is then in phase with every other (waveform exactly periodic if the
    freqs are integer multiples of a common F0). The phase before the lock is chosen so that the
    pull is continuous in frequency (no phase jump)."""
    t = start + np.arange(n) / SR
    if t_lock <= t0:
        eps = np.zeros(n)
    else:
        eps = offset * (1 - smoothstep((t - t0) / (t_lock - t0))) ** 2
    tail = np.cumsum(eps[::-1])[::-1] / SR       # ∫_t^∞ eps ds
    return 2 * np.pi * freq * (t - tail)


def soft(y: np.ndarray, drive: float = 1.5) -> np.ndarray:
    """Soft saturation (tanh), level-compensated at small signals. Because every partial is on the
    120 Hz series, all intermodulation products also fall on it."""
    return np.tanh(drive * y) / drive


def circ_filter(y: np.ndarray, lo: float | None = None, hi: float | None = None, order: int = 2) -> np.ndarray:
    """Zero-phase band limiting in the FFT domain over the whole buffer. Treats the buffer as
    periodic, so a seamless loop stays seamless. Butterworth-shaped magnitudes."""
    n = y.shape[0]
    Y = np.fft.rfft(y, axis=0)
    f = np.fft.rfftfreq(n, 1 / SR)
    g = np.ones_like(f)
    if hi:
        g *= 1 / np.sqrt(1 + (f / hi) ** (2 * order))
    if lo:
        with np.errstate(divide="ignore", invalid="ignore"):
            hp = 1 / np.sqrt(1 + (lo / np.maximum(f, 1e-9)) ** (2 * order))
        g *= hp
    Y = Y * (g if y.ndim == 1 else g[:, None])
    return np.fft.irfft(Y, n, axis=0)


def lowpass(y: np.ndarray, cutoff: float) -> np.ndarray:
    """One-pole low-pass (6 dB/octave): the gentle roll-off of a telephone receiver, not a brick wall."""
    a = np.exp(-2 * np.pi * cutoff / SR)
    return lfilter([1 - a], [1, -a], y, axis=0)


def highpass(y: np.ndarray, cutoff: float) -> np.ndarray:
    return y - lowpass(y, cutoff)


# ----------------------------------------------------------------------------- ITA2 / teletype

# ITA2 letter-shift code, as printed in Wikipedia "Baudot code" (secondary; design/refs/sound/
# wikipedia-baudot-code.html), column "ITA2 standard", "LSB on right; code elements 543·21".
# 1 = mark, 0 = space. Element 1 (rightmost) is sent first, after the start (space) element.
_ITA2_PRINTED = {
    "A": "00011", "B": "11001", "C": "01110", "D": "01001", "E": "00001", "F": "01101", "G": "11010",
    "H": "10100", "I": "00110", "J": "01011", "K": "01111", "L": "10010", "M": "11100", "N": "01100",
    "O": "11000", "P": "10110", "Q": "10111", "R": "01010", "S": "00101", "T": "10000", "U": "00111",
    "V": "11110", "W": "10011", "X": "11101", "Y": "10101", "Z": "10001",
}


def ita2(letter: str) -> list[int]:
    """The five data elements of a letter in transmission order (element 1 first)."""
    return [int(c) for c in reversed(_ITA2_PRINTED[letter.upper()])]


def ita2_segments(letter: str, stop_units: float = 1.42) -> list[tuple[int, float]]:
    """[(level, units)] for one character: start (space, 1 unit), five data elements, stop (mark,
    1.42 units) with equal neighbours merged. Level 1 = mark (tone on), 0 = space (tone off)."""
    seq = [(0, 1.0)] + [(b, 1.0) for b in ita2(letter)] + [(1, stop_units)]
    out: list[tuple[int, float]] = []
    for lv, u in seq:
        if out and out[-1][0] == lv:
            out[-1] = (lv, out[-1][1] + u)
        else:
            out.append((lv, u))
    return out


def ita2_gate(letter: str, t_start: float, n: int, edge: float = 0.005, idle: float = 1.0) -> np.ndarray:
    """Gate array of length n samples: `idle` before the character (an idle teletype line is
    'marking'), then the character's elements (space = 0, mark = 1), then 1 after the stop element.
    Every edge is smoothed by a Hann kernel `edge` s wide, so no onset is a click."""
    g = np.full(n, float(idle))
    pos = t_start
    for lv, u in ita2_segments(letter):
        a = int(round(pos * SR))
        b = int(round((pos + u * UNIT) * SR))
        g[a:min(b, n)] = float(lv)
        pos += u * UNIT
    g[int(round(pos * SR)):] = 1.0
    k = max(3, int(round(edge * SR)))
    w = np.hanning(k + 2)[1:-1]
    w /= w.sum()
    pad = np.concatenate([np.full(k, g[0]), g, np.full(k, g[-1])])
    return np.convolve(pad, w, mode="same")[k:-k]


# ----------------------------------------------------------------------------- space

def room(y: np.ndarray, wet_db: float = -20.0, rt60: float = 0.4, tail: float = 0.25,
         delays_units=((3, 4, 5, 6), (4, 5, 6, 7))) -> np.ndarray:
    """A very small, dark room. Four feedback combs per channel whose delays are k/120 s, so the
    comb resonances sit at multiples of 120/k Hz: they reinforce the 120 Hz series and nothing else.
    Two all-pass diffusers, a one-pole damper at 2.5 kHz, no pre-delay. `tail` s of silence are
    appended to let it ring. Input mono or (N, 2); output (N + tail, 2)."""
    if y.ndim == 1:
        y = np.stack([y, y], axis=1)
    pad = np.zeros((int(round(tail * SR)), y.shape[1]))
    x = np.concatenate([y, pad])
    out = np.zeros_like(x)
    for ch in range(2):
        acc = np.zeros(x.shape[0])
        for k in delays_units[ch]:
            d = int(round(k / F0 * SR))
            g = 10 ** (-3 * (d / SR) / rt60)
            a = np.zeros(d + 1)
            a[0], a[-1] = 1.0, -g
            acc += lfilter([1.0], a, x[:, ch])
        acc = lowpass(acc / 4, 2500)
        for dly, g in ((0.0050, 0.6), (0.0017, 0.6)):
            d = int(round(dly * SR))
            b = np.zeros(d + 1)
            a = np.zeros(d + 1)
            b[0], b[-1] = -g, 1.0
            a[0], a[-1] = 1.0, -g
            acc = lfilter(b, a, acc)
        out[:, ch] = acc
    return x + db(wet_db) * out * 4


def place(total: np.ndarray, sig: np.ndarray, at: float, gain: float = 1.0) -> None:
    i = int(round(at * SR))
    n = min(len(sig), len(total) - i)
    if n > 0:
        total[i:i + n] += gain * sig[:n]


def silence(dur: float, channels: int = 1) -> np.ndarray:
    n = int(round(dur * SR))
    return np.zeros(n) if channels == 1 else np.zeros((n, channels))


def stereo(mono: np.ndarray, pan: float = 0.0) -> np.ndarray:
    """Constant-power pan, pan in [-1, 1]."""
    th = (pan + 1) * np.pi / 4
    return np.stack([mono * np.cos(th), mono * np.sin(th)], axis=1)


def pan_gains(pan: float) -> tuple[float, float]:
    th = (pan + 1) * np.pi / 4
    return float(np.cos(th)), float(np.sin(th))


# ----------------------------------------------------------------------------- measurement

def true_peak_db(y: np.ndarray) -> float:
    """True peak (dBTP): 4x oversampled sample peak (polyphase), the ITU-R BS.1770 method."""
    yy = y if y.ndim == 2 else y[:, None]
    up = resample_poly(yy, 4, 1, axis=0)
    return 20 * np.log10(max(np.max(np.abs(up)), 1e-12))


def _meter():
    import pyloudnorm as pyln
    return pyln.Meter(SR)


def lufs(y: np.ndarray) -> float:
    yy = y if y.ndim == 2 else y[:, None]
    return float(_meter().integrated_loudness(yy))


def lufs_loop(y: np.ndarray, reps: int = 4, gap: float = 0.8) -> float:
    """Integrated loudness of `y` repeated `reps` times with `gap` s of silence between: the
    'padded loop' measurement for sounds shorter than the 400 ms meter block (design skill,
    media/sound.md section 4). The same recipe is used for every non-loop member, so members are
    comparable to each other."""
    yy = y if y.ndim == 2 else y[:, None]
    unit = np.concatenate([yy, np.zeros((int(round(gap * SR)), yy.shape[1]))])
    return lufs(np.tile(unit, (reps, 1)))


def normalise(y: np.ndarray, target_lufs: float, loop: bool = True) -> tuple[np.ndarray, float, float]:
    """Scale to a target integrated loudness (measured as a padded loop if `loop`), never beyond
    the true-peak ceiling (a further gain reduction, no limiter: dynamics are kept).
    Returns (signal, measured LUFS, true peak dBTP)."""
    meas = lufs_loop if loop else lufs
    out = y
    for _ in range(3):          # the meter's absolute gate (-70 LUFS) makes the first estimate slightly off
        out = out * db(target_lufs - meas(out))
    tp = true_peak_db(out)
    if tp > TRUE_PEAK_DB:
        out = out * db(TRUE_PEAK_DB - tp)
    return out, float(meas(out)), float(true_peak_db(out))


def loudness_normalise(y: np.ndarray, target_lufs: float, true_peak_db_: float = TRUE_PEAK_DB):
    """Kept for compatibility with the first version of this module."""
    out, l, _ = normalise(y, target_lufs, loop=len(y) < SR)
    return out, l


# ----------------------------------------------------------------------------- output

def write_wav(path: Path, y: np.ndarray, bits: int = BITS, seed: int = 1948) -> None:
    """24-bit PCM with TPDF dither at ±1 LSB (so quiet tails fade smoothly instead of truncating)."""
    y = np.asarray(y, dtype=np.float64)
    if y.ndim == 1:
        y = y[:, None]
    scale = 2 ** (bits - 1) - 1
    rng = np.random.default_rng(seed)
    d = (rng.random(y.shape) - rng.random(y.shape)) / scale
    v = np.clip(np.round((np.clip(y, -1, 1) + d) * scale), -scale, scale).astype("<i4")
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(y.shape[1])
        w.setsampwidth(bits // 8)
        w.setframerate(SR)
        if bits == 16:
            data = v.astype("<i2").tobytes()
        else:
            data = v.view(np.uint8).reshape(-1, 4)[:, :3].tobytes()
        w.writeframes(data)
