# Task: the first rebit figures (Opus) — wave 4, first showing

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04.md` "Pictures"
(binding), `design/DESIGN.md` (§§1–3 and 7 above all), `design/README.md` "Figures",
`design/figures/roofsfig.py`, `src/rebit/README.md` (the library you draw from) and
`runs/rebit/core/` (its data and FINDINGS). If your session lists the `design` or `dataviz` skill,
load it before drawing.

**Goal.** Four static figures, SVG, made by scripts from `runs/rebit/` data and `src/rebit/` (never
from a sketch), that a reader remembers. The user asked for "extraordinary tasteful and elegant
visualisations"; a figure that is merely correct is a draft.

1. `roof-hull`: the curve `(cos θ, sin θ, f(θ))` on its cylinder and its lower convex hull, the roof,
   the surface you see from below (one cost; choose the one that shows it best, e.g. `q4` or `c3`).
2. `tilings`: the disc cut into chords and flat polygons with corners on the circle, for each of the
   five example costs (small multiples, the same scale, each named on itself).
3. `ensemble-dual`: one state `m`, its optimal ensemble on the circle (atoms sized by weight, joined to
   `m`), and the dual polynomial `f − y_W − e = |q|²` over the angle, touching zero exactly at the
   atoms, the two panels aligned so the eye sees the touching points are the atoms.
4. `entropy-roof`: the entropy cost on the circle and its roof `F(|x|)` on the disc (vertical chords),
   the entanglement of formation of the real states on span{00, 11}.

**Rules.** One idea per figure. Labels sit on the thing they name; no legends where a label will do; no
grid that carries no meaning; colour only where it means something (the accent is the roof, everywhere).
Tokens of `design/` (direction `series`, no band), print size from `roofsfig` widths (`working` for the
summary's A4 page), fonts as the package says. Each figure must work on cream paper and on screen in
light and dark: write the SVG so its colours come from CSS custom properties (or write a light and a
dark variant, and say which the pipeline should use; agree with `print/FORMAT.md` as it stands when
you finish). Put the caption text for each figure (what the marks are, what the reader should see) in
`rebit/figures/CAPTIONS.md`, one short paragraph each; captions are set in HTML, not in the figure.

**Deliver:** `rebit/figures/<name>.svg` (and PNG previews at 2×), scripts `rebit/figures/make_<name>.py`
(header: question, exact command; reads data, writes SVG; deterministic), `rebit/figures/README.md`
(one command to remake all). Look at every figure yourself as PNG, light and dark, and improve it at
least once. Report the PNG paths.

**You may write only:** `rebit/figures/`, `scratch/rebit-figures/`. Time: about 75 minutes.
