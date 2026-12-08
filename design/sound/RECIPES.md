# Sound recipes

Nine files, all synthesised by `render.py` from the numbers below. Nothing is sampled. Source keys and evidence
tags (**sourced**, **second-hand**, **inferred**) are those of `design/research/sound.md` ("sound.md"); the
section numbers given are the real ones in that file (the orchestrator's brief quoted §1.2 for the dial tone and
§1.5 for the MF pairs; they are §1.1 and §1.4).

## The identity in four lines

1. **Pitch: the 120 Hz series.** Every *settled* partial of every sound is an integer multiple of **F0 = 120 Hz**.
   The exceptions are deliberate and listed here: the detuned starts of signature, section and end (±1 %, pulled
   onto the series by the lock); the glide of the transition; the bed's voices, which drift by 0.05–0.2 Hz around
   their partials; and the 440/520 Hz sidebands of ui-notify (40 Hz modulation, not on the 120 Hz series). (240, 360,
   480, 600, 720, 840, 960, 1080, 1200, 1320, 1440 …). Source: the c. 1956 Bell dial tone was "600 cps modulated by
   120 cps" [att-1956-nodd ¶3.101, sound.md §1.1, **sourced**]. Full amplitude modulation of 600 Hz by 120 Hz has
   energy at 480, 600 and 720 Hz at relative amplitude ½ : 1 : ½, i.e. 4 : 5 : 6, a just major triad above a
   fundamental (120 Hz) that is not itself present, which is why the ear hears the tone as "low-pitched" [¶3.101]
   (sound.md computes the sidebands, §1.1 last bullet; the modulation depth is **not** stated in the source). **That
   the dial tone was a *full-depth* AM tone, and so exactly this triad, is our inference**; we use it because it
   makes the sounds a single harmonic object.
2. **Why not A440 and twelve-tone equal temperament.** (a) The source numbers are not in it: 480 Hz lies 51 cents
   above B♭4 (466.16 Hz), 600 Hz 37 cents above D5 (587.33 Hz), 720 Hz 53 cents above F5 (698.46 Hz) (computed);
   the sourced material would have to be bent. (b) Equal temperament's major third (400 cents) is 14 cents sharp of the 5 : 4 third (386
   cents); against a 120 Hz series it would beat, and the "comes in phase" gesture needs *exact* integer ratios.
   (c) With every partial a multiple of 120 Hz, every sum, difference and intermodulation product of any two of
   them (the soft saturation, the room, the 40 Hz and 120 Hz modulations) also lands on the series, so the palette
   cannot go out of tune with itself. The token `audio.pitch_a4_hz = 440` stays in `tokens.json` for anyone mixing
   with ordinary music; nothing here uses it. A440 is a different member of the period (ASA 1936, ISO R 16 1955,
   sound.md §5), not the one chosen. If music is ever laid under the bed it should be tuned to the series or kept
   unpitched.
3. **Rhythm: the teletype clock.** 45.45 baud, 22.0 ms per element; a character is 1 start (space) + 5 data +
   1.42 stop (mark) = 7.42 elements = 163.2 ms [sound.md §2.2: Wikipedia "Teleprinter" and a 1983 ham-radio
   article, **second-hand**; the 1957 *Teletype Story* gives only the start/stop structure; no Teletype primary
   gives the numbers]. Used as the grid of the signature (the code of "R") and of the interface cues (multiples
   of 22 ms).
4. **Cue vocabulary: MF signalling pairs as timbre recipes.** KP = 1100 + 1700 Hz, ST = 1500 + 1700 Hz
   [att-1956-nodd ¶3.86, Table 4, sound.md §1.4, **sourced**]. Both are odd harmonics of 100 Hz, not of 120 Hz, so
   they are not used as frequencies; their *ratios* are kept (KP 11 : 17 = 1.545; ST 15 : 17 = 1.133) and
   transposed onto the 120 Hz series by the nearest small-integer partials (below).

**Meaning of each sonic variable (one meaning for the whole set).** *Pitch*: always a partial of the 120 Hz series,
unused otherwise. *Contour*: direction of progress: rising = open, forward, success (section, transition,
confirm, the tuning-lift of KP); falling = close, failure (end, error, the tuning-sink of ST). *Time*: multiples
of the 22 ms element; the signature's code of "R" is the only literal teletype character. *Envelope*: all onsets
≥ 3 ms (raised-cosine), all ends released (≥ 12 ms), higher partials decay first. *Timbre*: additive partials,
soft saturation (tanh) so no bare sine; noise only in the signature. *Loudness*: hierarchy below. *Space*: UI
cues dry (they happen in the listener's own room); signature, section, end, transition sit in one very small dark
room whose comb delays are k/120 s (reverb colours only the series). *Silence*: UI cues are brief by design; the
bed is wall-to-wall but 24 LUFS and under speech. *Presence*: the signature once per film/page, section/end per
section, cues only on deliberate events; the tap is the quietest, for the most frequent event.

**The one gesture of the family: "lock".** Several sounds start a little out of tune and are brought into exact
ratio: the partial's phase is computed (`synth.lock_phase`) so that from the lock time on it is exactly
2π·n·120·t: all partials are in phase and the waveform is exactly periodic at 120 Hz. Sound that "comes in phase"
as something converges (the owner's phrase) is the family signature: it is a sound that is a number.

## Members

All files 48 kHz, 24-bit PCM (TPDF dither ±1 LSB), stereo (UI cues dual-mono so every file is metered the same
way). Gains are set after the fact to the loudness targets in the table at the end; "dB" below are relative
levels inside a sound.

### signature.wav, 3.35 s (target −16 LUFS)
- **0 – 1.0 s: noise narrowing.** White noise, STFT-filtered (4096-sample Hann window, 75 % overlap) with a
  telephone band 300–3400 Hz (second-order-ish edges) [band: sound.md §1.1 is about line levels, the 300–3400 Hz
  telephone band is general knowledge, **not** from sound.md; stated as our choice], tilted −3 dB/octave (soft,
  not scratchy). A mask of three Gaussians at 480/600/720 Hz contracts from σ = 3000 Hz to 12 Hz over 1.0 s
  (smoothstep), so the band literally closes onto the three partials. Noise gain: raised-cosine rise 0 → 0.2 s,
  fade 0.75 → 1.15 s; loudest noise 16 dB under the full triad. Independent noise left and right.
- **The triad, slightly detuned.** Partials 4, 5, 6 (480, 600, 720 Hz) at ½ : 1 : ½ (the AM spectrum). Detuned
  +1.0 %, −0.8 %, +0.6 % (≈ +17, −14, +10 cents) in the left channel and −0.7 × that in the right, so at the start
  the pairs beat roughly 10 Hz and left and right differ. "Idle line": it fades in under the noise from 0.30 s to
  −20 dB (0.95 s).
- **The code of "R".** ITA2 letter R = 01010 [Wikipedia "Baudot code", saved as
  `refs/sound/wikipedia-baudot-code.html`, **second-hand**; render.py checks all 26 letters of the table in
  `synth.py` against that page]; a palindrome, so the element order does not matter. Teletype elements at
  45.45 baud (22.0 ms): start space 1, data 0 1 0 1 0, stop mark 1.42, i.e. **space 2 units (44 ms) – mark 1 – space 1
  – mark 1 – space 1 – mark 1.42 (31 ms) → held**. Starts at 1.05 s, ends 1.213 s. Mark = tone, space = silence,
  every edge a Hann-smoothed 5 ms (no click). During the first 44 ms of silence the level rises from −20 dB to full,
  hidden in the gap; so the audible figure is "quiet idle tone, a dip, blip, dip, blip, dip, then the full tone".
  The idle line of a teleprinter is "marking"; so the stop element runs straight into the held tone.
- **Settling.** Detuning is pulled to zero from 0.30 s, reaching exact 4:5:6 at **2.05 s** (`lock_phase`,
  smoothstep² pull, phase continuous); over the same span the voices draw in from their stereo places to the
  centre, so from there the chord is centred and in phase (left and right differ only by the small room's
  reflections, about 9 % of the level). It is our full-depth reading of the 1956 dial tone, an inference. Held to 2.10 s.
- **Fill.** Partials 2 and 3 (240, 360 Hz; −10.5 and −8 dB re the 600 Hz partial) bloom 1.40 → 2.0 s; "shine"
  partials 8 and 10 (960, 1200 Hz; −13 and −18 dB) arrive 1.30 → 1.8 s. Light pan: 480 L35, 600 C, 720 R35.
- **Release from 2.10 s**, each partial its own decay: τ = 0.60 s (480), 0.42 (600), 0.30 (720), 0.16 (960),
  0.10 (1200); the support partials 0.60/0.55. Raised-cosine release of the last 0.40 s, then the small room
  (comb delays 3, 4, 5, 6 / 4, 5, 6, 7 × 8.33 ms, RT60 0.45 s, wet −19 dB, 2.5 kHz damping, tail 0.30 s) and a final
  0.25 s fade. Soft saturation drive 0.9.
- *Reason*: the Shannon image: a signal condensing out of noise; the teletype character as the rhythmic mark;
  convergence into phase as the resolution.

### section.wav, 0.86 s (−20 LUFS): the KP recipe
- KP = 1100 + 1700 Hz (ratio 1.545), transposed onto the series as partials **7 + 11 = 840 + 1320 Hz** (ratio
  1.571, 1.7 % from the original ratio; 9 : 14 would be closer but sits at 1080/1680). Equal level for the two
  tones, as in MF (−3 dBm per frequency each, att-1956-nodd ¶3.94 [sound.md §1.4]); the 840 Hz tone carries its
  octave 1680 Hz at −22 dB.
- 840 Hz: attack 35 ms, decay τ = 0.32 s; 1320 Hz enters 30 ms later with a 70 ms attack, τ = 0.22 s (the upper
  tone decays first). Root under them: 480 Hz at −8 dB and 240 Hz at −13 dB, attack 60 ms, τ = 0.50 s.
- **Starts 3 % flat and is lifted into exact tune in 180 ms** (opening, rising contour).
- One-pole low-pass 3.2 kHz, soft saturation (drive 1.0: its difference tones 480 and 360 Hz fall on the series),
  release 0.25 s of the 0.64 s source, then the room (RT60 0.30 s, wet −21 dB, tail 0.22 s), fade 0.20 s.
- *Reason*: wide open interval, no buzz, a bright bloom over a hollow root: "start".

### end.wav, 0.86 s (−20 LUFS): the ST recipe
- ST = 1500 + 1700 Hz (ratio 1.133), transposed as partials **8 + 9 = 960 + 1080 Hz** (1.125). Neighbouring
  partials always beat at exactly F0: this pair has the 120 Hz buzz of the dial tone, the "narrow, closing" interval.
- Pair: attack 18 ms, τ = 0.15 s, **starts 3 % sharp and sinks into tune in 180 ms** (falling contour). Under it
  the home chord 480/600/720 Hz at ½ : 1 : ½, −9 dB, attack 50 ms starting 20 ms late, τ = 0.42 s: the buzz dies,
  the triad stays. Low-pass 3.2 kHz, soft saturation (drive 1.0; 2·960 − 1080 = 840 and 2·1080 − 960 = 1200 are on
  the series), same release and room as the section.
- *Reason*: the same pair of numbers as KP in the opposite direction (narrow where KP is open, falling where KP
  rises, resolving to the signature chord): "end".

### transition.wav, 0.56 s (−20 LUFS)
- Three voices (each with its octave at −16 dB) move up **one step of the series** together: partials
  3 → 4, 4 → 5, 5 → 6 = 360/480/600 → 480/600/720 Hz, i.e. the chord 3 : 4 : 5 becomes 4 : 5 : 6; the top voice goes
  **5 → 6** (600 → 720 Hz). Glide 0.06 → 0.32 s with a smoothstep curve (260 ms), phase integrated, so no steps.
  Attack 70 ms, release 0.20 s, room as the section, tail 0.14 s.
- *Reason*: arrives on the signature chord; quiet and slow enough to lie under a cut. Rising = forward.

### Interface cues (dry, all ≤ 300 ms, stereo = dual mono)
- **ui-tap.wav, 58 ms (−26 LUFS).** One code element: 480, 600, 720 Hz at ½ : 1 : ½ plus 1440 Hz at −15 dB, attack
  3 ms, decay τ = 16 ms (higher partials shorter), release 20 ms. The quietest, for the most frequent event.
- **ui-confirm.wav, 298 ms (−23 LUFS).** Rising arpeggio **480 → 600 → 720 Hz** (4 : 5 : 6), one note every 4
  elements = 88 ms, each note with its octave at −14 dB, attack 4 ms, decay τ = 65 ms (80 ms for the last), release
  50 ms. Soft saturation, low-pass 3 kHz.
- **ui-error.wav, 265 ms (−23 LUFS).** Line-busy cadence [att-1956-nodd Table 3 p. 14, sound.md §1.1: 60 IPM, 0.5 s
  on, 0.5 s off]: pulse : gap : pulse = 1 : 1 : 1, scaled by 1/6 = **83 ms on, 83 ms off, 83 ms on**. "Low tone"
  recipe (100 % AM at 120 Hz) on **360 Hz** (spectrum 240/360/480 Hz = 2 : 3 : 4, hollow) for the first pulse and on
  **240 Hz** (120/240/360 Hz) for the second: falling. Attack 6 ms, release 22 ms, low-pass 1.8 kHz, saturation 1.2.
- **ui-notify.wav, 285 ms (−24 LUFS).** Ringback recipe "420 cps modulated with 40 cps" [¶3.109, sound.md §1.1],
  carrier retuned to **480 Hz**, 40 Hz modulation at 60 % depth (sidebands 440 and 520 Hz = 11 × and 13 × 40 Hz;
  these are *not* on the 120 Hz series, a deliberate exception: the ringback's own 40 Hz modulation); plus 960 Hz at −12 dB modulated alike. Attack
  18 ms, release 90 ms. Reads as a soft pulse (a shimmer), not a buzz.

### bed.wav, 60.00 s (−24 LUFS), seamless loop
- Harmonics 1–10 of 120 Hz, levels (dB): 120: −26, 240: −9, 360: −7, 480: −6, 600: −8, 720: −10, 840: −18, 960: −19,
  1080: −28, 1200: −32. A saw-like lean with a hump at 360–600 Hz; almost nothing at 1–4 kHz (energy shares
  below). **No noise.**
- Each partial is two voices detuned **±k/60 Hz** (k a whole number from 3 to 12, drawn per partial: 0.05–0.2 Hz).
  Since a partial then makes a whole number of cycles in 60 s, the loop closes exactly (checked: the jump
  from the last to the first sample, 0.0077, is smaller than the largest sample step in the file, 0.0133). The two
  voices lean to opposite channels, so the beating moves across the stereo field.
- **Independent drift of partial amplitudes**: two LFOs per partial at k/60 Hz (k = 3…12: 0.05–0.2 Hz), ±3.5 dB and
  ±2 dB, random phases (seeded); a shared "brightness" LFO at 7/60 = 0.117 Hz tilts the partials ±0.5 dB per
  step above the fourth; a slow phase modulation (±1.5 rad at k/60 Hz, ≈ 0.5 cent) gives the pitch of an analogue
  oscillator. Soft saturation (tanh) for warmth, then a zero-phase circular filter 60 Hz – 1.8 kHz (third order),
  which preserves the seamless loop.
- **At t = 30 s every voice passes through zero together**: the whole bed crosses one moment of exact phase, the
  "comes in phase" gesture on a minute-long scale (a quiet moment: its waveform concentrates into a pulse train at
  120 Hz).
- Sits under speech: energy share by band, the whole file: below 200 Hz −22 dB, 200–500 Hz −1.9, 500–1000 Hz −4.8,
  **1–2 kHz −17, 2–4 kHz −34, above 4 kHz −71**.

### family.wav and sheet.png
`family.wav`: signature, section, end, transition, tap, confirm, error, notify, 0.6 s apart (11.34 s, −19.0 LUFS,
−7.7 dBTP), the bed excluded. `*.png`: ffmpeg `showspectrumpic` (log frequency, 60–16 000 Hz, 100 dB range) of each
file, 0.1 s of silence added either side; `sheet.png` all of them on one page.

## Loudness (measured, ITU-R BS.1770 via pyloudnorm; true peak by 4× polyphase oversampling)

Members under a few seconds are measured as a **padded loop** (the member four times with 0.8 s of silence
between), the same recipe for every one, so that they are comparable with each other and exceed the 400 ms meter
block (design skill, `media/sound.md` §4). The signature was also checked with ffmpeg `ebur128`: −15.8 LUFS (padded
loop −16.0); the bed −24.0 LUFS.

| file | length s | target LUFS | measured LUFS | true peak dBTP |
|---|---:|---:|---:|---:|
| signature | 3.35 | −16 | −16.0 | −9.7 |
| section | 0.86 | −20 | −20.0 | −11.8 |
| end | 0.86 | −20 | −20.0 | −9.4 |
| transition | 0.56 | −20 | −20.0 | −10.0 |
| ui-tap | 0.058 | −26 | −26.0 | −7.7 |
| ui-confirm | 0.298 | −23 | −23.0 | −14.6 |
| ui-error | 0.265 | −23 | −23.0 | −12.9 |
| ui-notify | 0.285 | −24 | −24.0 | −16.2 |
| bed | 60.00 | −24 | −24.0 | −21.6 |
| family (no target) | 11.34 | n/a | −19.0 | −7.7 |

All true peaks are far under the −1 dBTP ceiling: the sounds are soft and have low crest factors, so the loudness
targets, not the ceiling, set their levels. A loudness meter reads a 58 ms tick as if it were spread over 400 ms:
its peak is high relative to its LUFS. The hierarchy bed (−24) < ui-tap (−26) ≈ cues (−23…−24) < section/end/
transition (−20) < signature (−16) is the intended one: the bed sits 8 LU under narration at −16.

## What is sourced, what is inferred

- **Sourced** (a fetched primary text): dial tone "600 cps modulated by 120 cps" (att-1956-nodd ¶3.101); ringback
  "420 cps modulated with 40 cps" (¶3.109); busy 0.5 s on / 0.5 s off (Table 3); MF frequencies and KP/ST pairs
  (Table 4, ¶3.86); MF levels −3 dBm per frequency (¶3.94). (All sound.md §1.1, §1.4.)
- **Second-hand** (a fetched secondary source, primary not seen): 45.45 baud, 22.0 ms element, 1 + 5 + 1.42
  elements (Wikipedia "Teleprinter", a 1983 ham-radio article; sound.md §2.2); the ITA2 letter table (Wikipedia
  "Baudot code", saved under `refs/sound/`).
- **Inferred / our choice** (flag in any text that uses the sounds): that the dial tone was 100 % AM, so the
  480/600/720 spectrum and the 4 : 5 : 6 triad; the whole "120 Hz series" tuning; the transposition of KP and ST
  onto partials 7 : 11 and 8 : 9; the 3 : 4 : 5 → 4 : 5 : 6 transition; modulation depth 60 % in the notify tone;
  the 1/6 scaling of the busy cadence; the telephone noise band 300–3400 Hz and its contraction; all envelope times;
  all levels (the sound.md level figures are line levels in dBm/dBa, not playback levels); the lock gesture.
- **Not used**: any recording, any Bell System brand sound (sound.md table row 18), the Touch-Tone pairs (they
  were chosen non-harmonic on purpose, sound.md §1.3), the NBC chimes figure (row 17).

## Regenerate

```
cd /home/tobias/Projects/convex-roofs
bin/light -- .venv/bin/python design/sound/render.py
```

About 20 s. Deterministic (seeded generators): the same files each run. Reads `design/tokens/out/tokens.json`
(`audio.sample_rate`, `bit_depth`, `true_peak_db`), `design/refs/sound/wikipedia-baudot-code.html` (a check, not a
dependency of the sound) and needs `ffmpeg` on the path (spectrograms only). Outputs go to `design/sound/out/`.
Check with `python3 /home/tobias/.claude/skills/design/scripts/perceive.py audio design/sound/out/<file>.wav`.
(perceive reports the bed as "cut off, no attack ramp": correct, a seamless loop has neither.)
