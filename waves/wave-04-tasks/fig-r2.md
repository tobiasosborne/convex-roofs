# Task: revise the rebit figures after their critique (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/fig-1.md` (the
original task: its standards and rules still hold), `rebit/figures/README.md`, the scripts and SVGs in
`rebit/figures/`, and the critique `reviews/critic-fig-r1.md` (Muse: roof-hull 5/10, tilings 7/10,
ensemble-dual 5/10, entropy-roof 4/10; its checks are in `scratch/critic-fig/`). If your session lists the
`design` or `dataviz` skill, load it first.

**Goal.** Every figure at least 8/10 in the next critique. Act on every finding, or write in
`rebit/figures/README.md` ("Critique r1: what changed") why not. The critic's first three are expected:
(1) both 3D roofs re-shot from below (the advisor's brief asked for "the surface you see from below"; a
lower hull seen from above reads as a hill) — if the tiling-as-shadow idea is worth keeping, find a way
that does not cost this; (2) the dual curve drawn over small open atom rings, so its touch at zero is
seen; (3) the entropy figure as the profile `F(|x|)` (the roof depends on `x` alone), and a new simple
first figure `ensembles.svg`: one state, two or three different ensembles of it, so the reader sees what
"a way of mixing" means before any roof.

**Orientation (binding):** the disc is the complex plane of `m = z + ix`, `z` to the right, `x` up; chords
are named by their equation, never "vertical"/"horizontal".

Keep the file names (a summary is being built against them now; `ensembles.svg` is new), keep the scripts
deterministic and the renderer's check (`preview.mjs`) passing, update `CAPTIONS.md`, and regenerate the
PNG previews. Look at every figure yourself, light and dark, before you stop.

**You may write only:** `rebit/figures/`, `scratch/rebit-figures/`. Time: about 60 minutes.
