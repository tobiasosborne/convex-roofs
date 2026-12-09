# Task: film "The roof on a circle", round 2 after its critique (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then your film's sources
and `rebit/film/README.md`, the script `rebit/film/SCRIPT.md`, and the critique `reviews/critic-film-r1.md` (Muse,
**6/10**; its frames are in `scratch/critic-film/`). The accepted nodes behind the scenes are `rb-toeplitz`,
`rb-shape`, `rb-bosons`, `rb-formation`, `rb-closed`, `rb-analysis` (all in `nodes/`): what the film says must be
what they say.

**Goal.** First the four blocking findings, then the rest in the critic's order, or a line in the README
("Critique r1: what changed") saying why not:
1. **Scene 7 true on screen**: name the operator (`Z⊗Z` on pairs) and the rescaling; bound the limit claim to what
   `rb-bosons` proves; remove "this same matrix", "matrix positive" for a singular matrix, and any other sentence the
   critic marks false (also "every picture computed from data" if the title device is not).
2. **Scene 7 matrices and staircase**: no hairline through a digit; print the zeros; state one normalisation for both
   matrices (the critic: they share a weighted trace of 16) so 1/−1 and 6/−2/2/3 can be compared; visible steps in
   the level staircase; cost, state and `N` changes announced, not silent; the centre disc on time; captions within
   the 20 characters a second your own timeline check enforces (it evidently did not catch these: fix the check too).
3. **Scene 4**: weights not set as θ-axis labels; `|q|²` must never dip below zero mid-motion (interpolate the
   coefficients so every frame is a true picture, or cut instead of morphing).
4. **Scene 6**: the rings on the chord the bar reads (`x = 0.6`), in every frame.
Add a frame-level check to `make.py` for what can be checked mechanically (no negative `|q|²` in any frame; labels
not crossed by lines where you can test it; captions' rate) and run it. Re-render the master and the small copy,
regenerate the stills, look at the frames around every change yourself.

**You may write only:** `rebit/film/`, `print/out/rebit-film.mp4`, `print/out/rebit-film-small.mp4`,
`print/out/rebit-film.vtt`, `scratch/rebit-film/`. Run the render under `bin/light`. Time: about 75 minutes.
