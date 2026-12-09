# Task: interactive page 3, "Cooling" (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph: `rebit/summary.md`
is the reference for how much picture and plain words against equations). Then
`waves/wave-04-tasks/web-roof.md` (the first page's task: every standard, the build, the test discipline and
the single-file contract hold here too), `rebit/web/README.md` and the sources of pages 1 and 2 in
`rebit/web/` (reuse the design, tokens and build; keep the family look; page 1 round 3 and page 2 are the
current standard), the critiques `reviews/critic-web-roof-r1.md` and `reviews/critic-web-roof-r2.md`
(learn from them), and the node `nodes/rb-analysis.md` (a draft, **not yet reviewed**: the sections "The
spread on the circle at positive temperature", "How fast the smoothed value reaches the roof", "Which atoms
survive cooling?" and "Reweighting at fixed mean") with its data `runs/rebit/rb-analysis/cooling.json`.

**The page.** *Cooling*: temperature as a slider; the cheapest smooth spread of pure states with mean `m`
at temperature `τ` (the Gibbs density `exp((y − f)/τ)` with `y = a + Re(b̄ e^{iθ})` fitted so the first
coefficient is `m`) sharpening to the atoms of the roof as `τ → 0`. The reader picks the cost (the five
examples) and drags `m` in the disc as on page 1. Show, linked: the density around the circle (drawn on the
circle itself and unrolled), its value against the roof as `τ` falls (the gap closing like `√τ` or `τ log`,
as the node says, with the node's leading term drawn faintly), and where the roof has ties (the flat square
of `cos 4θ` at the centre) which corners cooling selects and with what weights (the node's rule:
narrower wells win less). At `τ = ∞`-like temperatures and `f = 0` the von Mises law: say so in one line.
One idea at the top in plain words, in the summary's register: *give every way of mixing a small entropy
bonus and the cheapest one becomes a smooth spread; cool it and the spread gathers onto the roof's atoms,
and where many mixtures tie, the temperature picks one.* Everything computed in the page (Newton's method on
the two-parameter dual is enough: the fitted field `b` solves a smooth convex problem), and the page says
on its face that the node behind it is not yet reviewed.

**Build and test** as pages 1 and 2: source `rebit/web/cooling.html` (+ `rebit/web/js/cooling*.mjs`; inline
`roof.mjs` if you reuse it), `node rebit/web/build.mjs cooling` writes `print/out/artifacts/rebit-cooling.html`
(single file; the contract as in the wave brief; `node print/check/single.mjs` must pass), and
`test/rebit/web/cooling.test.mjs` runs the page's own functions against `runs/rebit/rb-analysis/cooling.json`
and the roof against `runs/rebit/core/roof.csv`. Shots desk and phone, light and dark, one per cost, into
`rebit/web/shots/cooling-*.png`; look at them and improve. Build only your page (do not rewrite the other two
pages' outputs); pages 1 and 2's tests must still pass.

**You may write only:** `rebit/web/cooling.html`, `rebit/web/js/cooling*.mjs`, `rebit/web/build.mjs` (add the
third page; pages 1 and 2 must build byte-identically), `rebit/web/README.md` (a section for this page),
`test/rebit/web/cooling.test.mjs`, `rebit/web/shots/cooling-*.png`, `print/out/artifacts/rebit-cooling.html`,
`scratch/rebit-web-cooling/`. Time: about 90 minutes.
