# Task: the last three rebit figures (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then `waves/wave-04.md`
"Pictures" (binding), `waves/wave-04-tasks/fig-1.md` (the first figures' task: its rules hold here unchanged),
`rebit/figures/README.md` (including both "Critique: what changed" sections), `rebit/figures/CAPTIONS.md`,
`rebit/figures/figkit.py` and one existing script (`make_ensembles.py`), the critiques `reviews/critic-fig-r1.md`
and `reviews/critic-fig-r2.md` (learn from them: the four existing figures are the house standard now), and the
interactive pages 2 and 3 (`rebit/web/bosons.html`, `rebit/web/cooling.html` and their shots in
`rebit/web/shots/`): the figures are their quiet printed siblings, the same marks and colours, not new designs. If
your session lists the `design` or `dataviz` skill, load it before drawing.

**The three figures** (the brief's 4, 5, 6), each one idea, drawn from data, never from a sketch:

1. `schur-discs` (node `rb-schur`, data `runs/rebit/rb-schur/nested-discs.json`; the reviewer confirmed every
   number in it; the node is being revised, so read the node as it stands and take statements only from it): the
   set of all ways of mixing one state, drawn as the same product of discs for every state: each next Schur
   parameter free in a disc, the Poisson measure at the centre of all of them.
2. `boson-matrix` (node `rb-bosons`, accepted; data `runs/rebit/rb-bosons/`): the cheapest `N`-boson matrix against
   the cheapest mixture's Toeplitz matrix (constant along diagonals), the checkerboard of `bo-gap` for `cos²θ` at
   `m = 0`, and the level rising to the roof with `N`. If that is two ideas, make two panels with one caption, or
   two figures; say which and why.
3. `cooling` (node `rb-analysis`, accepted; data `runs/rebit/rb-analysis/cooling.json`): the Gibbs density on the
   circle sharpening to the atoms as the temperature falls (a few temperatures, small multiples or overlaid),
   for one cost where it shows best (the flat square of `cos 4θ` at the centre shows the temperature choosing
   among tied mixtures).

**Deliver** as before: `rebit/figures/<name>.svg` (colours from CSS custom properties as the others), PNG previews
at 2× light and dark in `rebit/figures/png/`, scripts `rebit/figures/make_<name>.py` (header: question, exact
command; deterministic), a caption paragraph each in `CAPTIONS.md`, and the README's one command remaking all.
Look at every figure as PNG, light and dark, and improve it at least once. Do not change the four existing
figures.

**You may write only:** `rebit/figures/` (new files, and additions to `CAPTIONS.md` and `README.md`),
`scratch/rebit-figures-4/`. Time: about 75 minutes.
