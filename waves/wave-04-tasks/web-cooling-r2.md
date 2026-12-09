# Task: revise the interactive page "Cooling" after its critique (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then
`waves/wave-04-tasks/web-cooling.md` (the original task: its standards, build, test and contract all still hold),
`rebit/web/README.md` (your Cooling section), the page source (`rebit/web/cooling.html`,
`rebit/web/js/cooling*.mjs`), the node `nodes/rb-analysis.md` (now **accepted**: replace the page's DRAFT mark
with the accepted status), and the critique `reviews/critic-web-cooling-r1.md` (Astra, score 5/10, four
blocking; its browser captures and independent reproducers are in `scratch/critic-web-cooling/`). If your session
lists the `design`, `dataviz` or `artifact-design` skills, load them first.

**Goal.** Fix the four blocking findings first, each with a test that fails on the round-1 page and passes after
(Node tests on the page's functions where the fault is in the maths; a browser probe under
`scratch/rebit-web-cooling/` where it is in the drawing or the controls):
(1) the quartic at `m = 0.600 − 0.100i` prints a roof above a feasible mixture: the page's sampled-hull fallback is
wrong there; validate every roof the page shows against a feasible mixture and a certificate (or use `roof.mjs`'s
certified method), and never draw an unvalidated number;
(2) unequal wells at `m = −0.350 + 0.600i`: the weight fit fails and four zero probabilities are drawn; validate
weights (non-negative, sum one, mean `m`) before drawing, and fix the fit;
(3) the temperature controls disagree with their marks (slider ends, "cool slowly", the plate-4 tick); make hot
and cold one direction everywhere;
(4) "narrower wells win less" fails off-centre: say only what `rb-analysis` proves (its selection rule, with its
hypotheses), and qualify the `√τ` peak width to quadratic wells.
Then the other findings, in the critic's order of first changes, or write in the README ("Cooling, critique r1:
what changed") why not. The critic's best idea (one arc from spread to weight: peak area, not peak height,
determines the weight) is where the page becomes extraordinary.

Build only this page (`node rebit/web/build.mjs cooling`), rerun `node --test test/rebit/web/roof.test.mjs
test/rebit/web/bosons.test.mjs test/rebit/web/cooling.test.mjs` and `node print/check/single.mjs`, retake the
shots `rebit/web/shots/cooling-*.png` (replace the old ones; keep any old ones you need in
`scratch/rebit-web-cooling/`) and look at them yourself before you stop.

**You may write only:** `rebit/web/cooling.html`, `rebit/web/js/cooling*.mjs`, the page-3 entry of
`rebit/web/build.mjs`, the Cooling section of `rebit/web/README.md`, `test/rebit/web/cooling.test.mjs`,
`rebit/web/shots/cooling-*.png`, `print/out/artifacts/rebit-cooling.html`, `scratch/rebit-web-cooling/`.
Time: about 75 minutes.
