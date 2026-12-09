# `rebit/film/`: the film "The roof on a circle" (v2, after critique r1)

2 min 46 s, 1920 × 1080 at 30 fps, silent, open captions. Script: `SCRIPT.md` (Muse). Built as the
house builds films (`design/video/`, DESIGN.md §§10–11): one page that draws itself from the time
`t`, one cue list, frames rendered deterministically in headless Chrome, encoded with `ffmpeg`.

## Remake everything (repo root, about 15 minutes)

```sh
bin/light -- .venv/bin/python rebit/film/make.py
```

`--stills-only` writes only the checks, the captions and the stills (under a minute);
`--at 40.5,88` writes single frames into `scratch/rebit-film/` for looking; `--check` runs the frame
check below on all 4980 frames without rendering (about 3 minutes). `--check` and `--at` write no stills and leave
`stills/` untouched; only the modes that write new stills (the full build, `--stills-only`) clear the old ones first.

| file | what it is |
|---|---|
| `export_data.py` | writes `data/film.json`: every shape and numeral of the film, from `src/rebit` and `runs/rebit` (header gives question and command; every number the film shows is asserted there) |
| `film.html` | the page: `window.roofsFrame(t)` draws scene, wipe and caption from `t` and the data alone; no result is typed in it |
| `cues.json` | the one timeline: scenes (cuts), events (one element each, over `build` or its own `dur`), captions tied to events |
| `make.py` | runs the exporter, stages the page with the `series` tokens and fonts in `scratch/rebit-film/page/`, refuses a bad timeline, writes the captions, renders, encodes |
| `rebit-film.vtt` | the captions (also beside the films in `print/out/`, and burned in) |
| `stills/NN-<scene>.png` | each scene at its finished frame (the last frame before its wipe), and `NNx-…` mid-scene stills (the one state, the two- and three-mixes, the crossing in scene 3, the descent in 4, the slide in 6, both beats of 7): for review and for readers who cannot watch motion |

Outputs: `print/out/rebit-film.mp4` (master, H.264 crf 16), `print/out/rebit-film-small.mp4`
(1280 × 720, the first of crf 26/29/32/35 under 12 MB), `print/out/rebit-film.vtt`.

## Checks `make.py` makes before it renders

- **Holds.** Every scene's last element finishes ≥ `motion.hold` (2.4 s) before its wipe starts
  (the end card: before its last-second fade). Measured: title 3.6 s, 1: 5.4, 2: 8.4, 3: 5.0,
  4: 5.6, 5: 8.4, 6: 3.4, 7: 4.8, end 4.4.
- **Captions.** Never two at once, never into a wipe. Reading rate = characters / (duration − 0.3 s
  to find the plate): at most 20 a second, and at most 15 while two or more elements arrive under
  the caption (the viewer must also look). v1 measured only characters / duration ≤ 20, which the
  two Scene 7 captions met (17.2 and 17.6) while matrices filled: the rule was too loose, not
  broken. Every caption of v2 meets the stricter rule.
- **Timing against the script.** Every cut is at the script's time (0:08, 0:30, 0:52, 1:12, 1:34,
  1:50, 2:04, 2:38, 2:46 end). Caption times move by up to 2 s from the script so that no two
  overlap and each sits under the motion it names.
- **The data.** `export_data.py` asserts: every ensemble has weights summing to 1 and mean `m`
  (1e-12); the Poisson spread has mean `m`; the `cos 3θ` roof at `m` is −1 by the hull of the
  film and by `pictures/c3.json`; along the slide of scene 3 every state is solved by SDP and LP
  and agrees to 1e-7 (three atoms up to `z = 0.5`, two after: the crossing is where the data puts
  it); the quartic's gap `f − y − e` equals `t_on_circle` and is ≥ 0; the moments `c₀…c₄` of the
  optimal measure give `c₁ = m`, a positive Toeplitz matrix (rank 3) and `f̂₀ + 2 Re Σ f̂ℓ cℓ` =
  the roof (1e-9); along the slide of scene 6 (now on the chord `x = 0.6`) the entropy roof equals
  `F(0.6)` at eight states (1e-7); the checkerboards have weighted trace `2^N`, and at N = 4 both the checkerboard and the
  best mixture have weighted trace 16 with weights 1, 4, 6, 4, 1 (the normalisation printed on
  screen); the staircase is −1/(N−1) (even N) or −1/N (odd N) for every N = 2…48 (`rb-bosons`
  Statement 4), checked against every solved bracket in `levels.json` (N = 2…12, 16, 20, 24, 32, 48).
- **The page** reports any script error, console error or missing file, and the render stops.
- **Every frame** (new in v2; `window.roofsCheck` in the page, read back by `make.py` after each
  frame; any problem refuses the render and is listed in `scratch/rebit-film/frame-check.txt`):
  scene 4, the gap drawn between the two moving curves is ≥ 0 in data units, no curve reaches the
  θ axis, and `|q|²` and its zero line are named only when the plane has arrived (s = 1); scene 6,
  the rings sit at the height of the bar (`x = 0.6`) in every frame; in every scene, no visible
  label (opacity > 0.25, glyph box) is crossed by a visible line, and none lies under the caption
  plate; and each caption's rate is measured again on the frames it is actually shown in (≤ 20/s).
  A label with a paper halo (one: `m` on its chord in scene 3) masks the hairline under it and is
  exempt from the crossing test. Result for the v2 render: 4980 frames, 20 captions, 0 problems.
  The check found, besides the critic's cases, five more it fixed: the scene-1 foot line under a
  two-line caption, `m` struck by a spoke in scene 1, the scene-2 `roof` label on a ruling, the
  scene-6 `x` label on a level chord, `F(0.6) = 0.469` on the bar above it.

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
  plot. The atoms and the zeros are tied by printing the same weights (with the word `weight` once)
  just under each zero; the θ axis is a separate line at the foot of the panel with only `0`, `θ`,
  `2π`, so no weight can be read as a θ value.
- **Scene 4, the plane's descent.** Drawn as subtracting the plane: the cost becomes `f − s(y+e)`
  and the plane `(1−s)(y+e)`, so the shaded gap between them is `f − y − e = |q|² ≥ 0` at every
  frame. v1 drew a fixed zero line through the motion, under which `f − s(y+e)` dipped while the
  caption already called it a square. v2 draws no zero line until the plane arrives: at that
  instant (s = 1, cue `s4-zero`) the plane is labelled `0`, the curve turns blue and is named
  `|q|²`, and the caption says "square" — all at once.
- **Scene 5.** No "unrolled axis at the foot" (it competed with the caption plate). The matrix
  cells carry no digits; each diagonal is one hairline, swept once in vermilion, labelled at its
  right end with its one number `c_d` (from data, two decimals).
- **Scene 7 (v1, superseded below).** Shown at `N = 4` only (the matrix of scene 5 is 5 × 5, so it returns at the same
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

- **Scene 7 (v2).** Rebuilt after the critique. (a) Scene 5's grid returns with symbols only
  (`c₀ = 1`, `c₁ = m`, `c₂ … c₄`, no inherited digits), the small disc with the ring at `m`, the
  title "4 bosons, all in one rim state, drawn from the mixture", the binomial weights 1 4 6 4 1
  beside the rows, and the rescaling on screen: `Γ_jl = √(w_j w_l) · 𝕋_jl / 16` (`rb-bosons`
  Statement 1, `Γ = D_a 𝕋 D_a†`). (b) The switch is announced, in a header that stays and in a
  caption: cost `cos²θ`, felt by each pair as `Z ⊗ Z`, state `m = 0`; the ring slides to the centre
  in the small disc at that moment. Then the best mixture (every entry printed, zeros too, its
  diagonal tinted, energy 0: the roof) beside the checkerboard `G₄` (every entry printed, diagonal
  tinted, energy −1/3, "its diagonal is not constant"), and one line stating the shared
  normalisation (weights divided out, Σ w_j × diagonal = 16). No hairline runs through a digit.
  (c) The matrices leave; a true staircase (treads and risers) for every `N = 2…48`, dots where
  the level was solved numerically, roof 0 above, scaled so that the last tread (−1/47) sits a
  visible 10 px under the roof; the header names `Z ⊗ Z` and `m = 0`, and a small line says that
  another pair operator with the same cost can give other levels (`rb-bosons` Statements 3, 7).

## What the captions claim, and on what it rests

- Scenes 1–3: definitions, and the lower-hull picture of the roof (`rb-shape`, numerical; the
  pictures are computed). Scene 4: the certificate `f − y − e = |q|²`, `rb-toeplitz`.
- Scene 6, "the roof is … the entanglement of formation of these two-qubit states", the states
  being named on screen (`cos(θ/2)|00⟩ + sin(θ/2)|11⟩`): for the real states on span{|00⟩, |11⟩}
  the concurrence is `|x|` and `F(|x|)` is Wootters' formula, an established result; the node
  that says it for this film, `rb-formation`, is a draft, not yet reviewed. The film shows the
  computed chords and checks the roof against `F` at eight states.
- Scene 7: `rb-bosons` Statements 1 and 4 (the node's round 1 accepted it with minor revisions);
  levels numerical (`levels.json`, brackets ≤ 1e-7). "Their joint state is this matrix" holds in
  the rescaled coordinates shown on screen (Statement 1, `N = 4`, the measure of scene 5). The
  climb "back to the roof" is claimed only for `Z ⊗ Z` at the centre, where Statement 4 gives the
  level exactly; no general limit is claimed (Statements 7–8: another representative can attain
  the roof at every `N`, a general extension need not converge to the circle roof).

## Critique r1: what changed

`reviews/critic-film-r1.md` (Muse, 6/10). Findings in the critic's order.

1. **B, S7 not true on screen** — fixed: `Z ⊗ Z` and the rescaling named on screen and in captions;
   limit bounded to `Z ⊗ Z` at `m = 0`; "this same matrix" now said only with the weights divided
   out; "matrix positive" gone (scene 5 says "positive semidefinite"); end card no longer claims the
   title device is from data ("Every plot and every number in the film…"; "CR 8" replaced by "the
   rebit summary").
2. **B, S7 matrices** — fixed as above (zeros printed, no hairlines with digits, one normalisation,
   weighted trace 16 stated).
3. **B, S4** — fixed: weights off the θ axis, no zero line during the motion, blue and `|q|²` at the
   instant the plane arrives; checked on every frame.
4. **B, S6** — fixed: the rings ride the heavy chord `x = 0.6` (roof checked = `F(0.6)` at eight
   states along the slide), checked on every frame; "of what" stated on screen; the plot lifted
   clear of the caption plate (checked: no label under the caption in any frame).
5. **B, S7 thread and pace** — fixed: cost, state and `N` announced in header and captions; the
   ring moves to the centre when the caption says "at the centre"; six captions instead of three,
   all ≤ 15/s; true staircase ending visibly below the roof; Scene 5's digits not re-shown.
6. **S5** — fixed in part: lower diagonals labelled `c̄₁ … c̄₄`; the cost written
   `Σ_{|ℓ|≤4} f̂_ℓ c_ℓ` as in the summary; "positive semidefinite"; the caption says "only c₀ … c₄
   count; c₀ = 1, c₁ = m" instead of "five numbers"; the leader starts at the end of the `c₁` label
   (placed after layout). Not done: the word "complex".
7. **S2** — fixed in part: "flat face: roof −1" (was "f = −1"). Not done: the plumb ring's
   position and the map's role (the ring is placed at the roof value over `m` in the same camera
   as the face; the critic's "floats above" was not reproduced at the frames looked at, and there
   was no time to redesign the map).
8. **S1/S3** — fixed in part: the two-dot mix waits for its caption (14.8 s); numerals pushed
   clear of their dots by dot radius and text width, and faded before the comb grows over them;
   `m` placed off every spoke; in S3 `m` stands off its chord with a paper halo, and the side text
   that repeated the caption is gone (only "pure states mixed: N" stays). Not done: fewer, heavier
   S3 chords and a 0.5 s pause on the crossing frame.
9. **Colour, stills, cards** — fixed in part: eight mid-scene stills added (S1 ×3, S3, S4, S6, S7
   ×2); end card as in 1. Not done: restricting vermilion to roof and current piece throughout
   (the tilings of S3 and S6 still draw their chords in vermilion, which is the roof's colour there).

## Critique r2: what changed

`reviews/critic-film-r2.md` (Astra, 8/10, CHANGES). Round 3 is the last (CLAUDE.md rule 9): only its two
blocking findings were taken; findings 7–9 and 12 and the checkerboard suggestion stay as they were.

10. **B, S1 blend (0:18.30)** — fixed: the weights of the two-point mixture fade out in the first eighth
    of the blend, those of the three-point mixture fade in over its last eighth, so at every frame the
    weights on screen belong to one mixture. The dots still change size through the blend. The frame
    check now reads every drawn weight label in scene 1, however faint, and refuses a frame whose
    weights do not add to 1 within rounding (0.0005 for each label).
11. **B, S5 (1:42.2)** — fixed: the caption ends "The least cost among these matrices is the roof."
    (123 characters over 6.7 s of reading time: 18.4 a second, under the limit of 20; no element
    arrives under it). Not done: the critic's optional phrase "average the powers of the rim point".

## Not yet done

- The "not done" parts of round-1 findings 6–9 above, and round-2 findings 7–9 and 12
  (`reviews/critic-film-r2.md`); no further critique round is planned (round 3 was the last).
