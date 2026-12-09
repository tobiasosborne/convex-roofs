# `rebit/film/`: the film "The roof on a circle" (v1)

2 min 46 s, 1920 × 1080 at 30 fps, silent, open captions. Script: `SCRIPT.md` (Muse). Built as the
house builds films (`design/video/`, DESIGN.md §§10–11): one page that draws itself from the time
`t`, one cue list, frames rendered deterministically in headless Chrome, encoded with `ffmpeg`.

## Remake everything (repo root, about 15 minutes)

```sh
bin/light -- .venv/bin/python rebit/film/make.py
```

`--stills-only` writes only the checks, the captions and the stills (under a minute);
`--at 40.5,88` writes single frames into `scratch/rebit-film/` for looking.

| file | what it is |
|---|---|
| `export_data.py` | writes `data/film.json`: every shape and numeral of the film, from `src/rebit` and `runs/rebit` (header gives question and command; every number the film shows is asserted there) |
| `film.html` | the page: `window.roofsFrame(t)` draws scene, wipe and caption from `t` and the data alone; no result is typed in it |
| `cues.json` | the one timeline: scenes (cuts), events (one element each, over `build` or its own `dur`), captions tied to events |
| `make.py` | runs the exporter, stages the page with the `series` tokens and fonts in `scratch/rebit-film/page/`, refuses a bad timeline, writes the captions, renders, encodes |
| `rebit-film.vtt` | the captions (also beside the films in `print/out/`, and burned in) |
| `stills/NN-<scene>.png` | each scene at its finished frame (the last frame before its wipe): for review and for readers who cannot watch motion |

Outputs: `print/out/rebit-film.mp4` (master, H.264 crf 16), `print/out/rebit-film-small.mp4`
(1280 × 720, the first of crf 26/29/32/35 under 12 MB), `print/out/rebit-film.vtt`.

## Checks `make.py` makes before it renders

- **Holds.** Every scene's last element finishes ≥ `motion.hold` (2.4 s) before its wipe starts
  (the end card: before its last-second fade). Measured: title 3.6 s, 1: 6.2, 2: 8.4, 3: 5.0,
  4: 5.6, 5: 8.4, 6: 3.4, 7: 6.8, end 4.4.
- **Captions.** Never two at once, never into a wipe, at most 20 characters a second.
- **Timing against the script.** Every cut is at the script's time (0:08, 0:30, 0:52, 1:12, 1:34,
  1:50, 2:04, 2:38, 2:46 end). Caption times move by up to 2 s from the script so that no two
  overlap and each sits under the motion it names.
- **The data.** `export_data.py` asserts: every ensemble has weights summing to 1 and mean `m`
  (1e-12); the Poisson spread has mean `m`; the `cos 3θ` roof at `m` is −1 by the hull of the
  film and by `pictures/c3.json`; along the slide of scene 3 every state is solved by SDP and LP
  and agrees to 1e-7 (three atoms up to `z = 0.5`, two after: the crossing is where the data puts
  it); the quartic's gap `f − y − e` equals `t_on_circle` and is ≥ 0; the moments `c₀…c₄` of the
  optimal measure give `c₁ = m`, a positive Toeplitz matrix (rank 3) and `f̂₀ + 2 Re Σ f̂ℓ cℓ` =
  the roof (1e-9); along the slide of scene 6 the entropy roof equals `F(0.1)` at eight states
  (1e-7); the checkerboards have weighted trace `2^N`; every level at the centre lies in its
  bracket and equals −1/(N−1) (even N) or −1/N (odd N).
- **The page** reports any script error, console error or missing file, and the render stops.

## Where the film departs from the script, and why

- **Sound: none.** The script is headed "Silent" and argues against voice and bed; its five
  remaining cues would each need a bracketed caption on the one caption plate, which here already
  carries the text at reading pace, and the three "locks" are visible as the motion stopping. A
  silent file also plays everywhere without a volume decision. No audio track is written.
- **Scene 2, plumb line.** "From the ring in the map" would join two different views. The plumb
  line is drawn in the 3D view itself, from below the skin up to the point of the flat face over
  `m`, where it ends in the ring and the word `cheapest`; the map beside it carries the same ring.
- **Scene 2, the skin rising.** The skin is the roof translated downward, rising to its place; since
  the roof is below the curve, the first contact is exactly at the end. Which parts of the curve it
  hides is recomputed (the figure's own ray test) for 13 heights and the nearest is used.
- **Scene 4, hairlines to the corners.** Dropped: three long lines across the frame tangled the
  plot. The atoms and the zeros are tied by printing the same weights under both.
- **Scene 4, the plane's descent.** Drawn as subtracting the plane: the cost becomes `f − s(y+e)`
  and the plane `(1−s)(y+e)`, so the shaded gap between them is the same at every frame and ends
  as `|q|²` over the axis.
- **Scene 5.** No "unrolled axis at the foot" (it competed with the caption plate). The matrix
  cells carry no digits; each diagonal is one hairline, swept once in vermilion, labelled at its
  right end with its one number `c_d` (from data, two decimals).
- **Scene 7.** Shown at `N = 4` only (the matrix of scene 5 is 5 × 5, so it returns at the same
  size); `N = 2, 3` are not drawn. The `D_a` dome is not drawn: in the coordinates of
  `rb-bosons` Statement 1 a mixture of rim condensates *is* the constant-diagonal matrix, so the
  rescaling adds a symbol and no idea. Beat (b) shows the best mixture at the centre (cost
  `cos²θ`, entries `1, 0, −1, 0, 1` constant along diagonals, energy 0 = the roof) beside the
  checkerboard `G₄` (true zeros left empty, its diagonal `6, 0, 2/3, 0, 6` tinted: not constant,
  energy −1/3). The staircase plots every level of `levels.json` at `m = 0` (N = 2…12, 16, 20,
  24, 32, 48), each with its gap to the roof as a hairline. The disc of (d) shows the state of
  this scene, `m = 0`, not the film's ring at `0.35 + 0.2i`. The caveat that a level belongs to the
  chosen operator (`Z ⊗ Z` on pairs) is stated here and in `export_data.py`, not on screen.
- **Renderer item 10.** The page does not use `rebit/web/js/roof.mjs`: every shape is precomputed
  in Python from `src/rebit` (the slide of scene 3 is solved at 141 states), so there is no JS
  maths to check against `roof.csv`.
- **End card.** The lockup file is ink on paper and would vanish on the field; the device is
  traced and the name set in the trace colour, as on the title card.

## What the captions claim, and on what it rests

- Scenes 1–3: definitions, and the lower-hull picture of the roof (`rb-shape`, numerical; the
  pictures are computed). Scene 4: the certificate `f − y − e = |q|²`, `rb-toeplitz`.
- Scene 6, "the roof is … the entanglement of formation": for the real states on span{|00⟩, |11⟩}
  the concurrence is `|x|` and `F(|x|)` is Wootters' formula, an established result; the node
  that says it for this film, `rb-formation`, is a draft, not yet reviewed. The film shows the
  computed chords and checks the roof against `F` at eight states.
- Scene 7: `rb-bosons` Statements 1 and 4 (the node's round 1 accepted it with minor revisions);
  levels numerical (`levels.json`, brackets ≤ 1e-7).

## Not yet done

- No critic from another provider has looked at the frames yet (the brief's taste review).
- Scene 7 beats (a) and (b) are busy at 1280 × 720; worth a look by the critic.
