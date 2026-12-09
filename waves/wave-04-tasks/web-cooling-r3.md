# Task: page 3 "Cooling", round 3 (final): the critic's remaining changes (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/web-cooling-r2.md` (its standards,
build and limits hold), the round-2 critique `reviews/critic-web-cooling-r2.md` (Astra, **8/10, CHANGES**; its probes
and captures in `scratch/critic-web-cooling-r2/`), and the page source. This is the last round (CLAUDE.md rule 9): make
exactly these changes, each with a test that fails before and passes after, and nothing else.

1. **Round-1 #4, still blocking**: at `m = −0.200` the entropy cost's peak at `π` displays a quadratic width that is
   wrong there (the entropy's wells at `0` and `π` are not parabola-shaped: see your own note and `rb-analysis`). Show
   a width only where the node's statement about it applies; elsewhere say what the node says, or nothing.
2. **New blocker #8**: at the centre of the square (`cos 4θ`, `m = 0`), hovering or focusing any of the four corners
   highlights the same corner: each must highlight its own, in all plates.
3. **New blocker #9**: at 360 px the right edge cuts off both endpoint weights of the unequal-wells cost: make them fit
   at 320, 360 and 390 px, light and dark (a bounding-box check like `scratch/rebit-web-bosons/clip/check.py`).
Also take any non-blocking finding of round 2 that is a one-line fix; list the others in the README as open.

Build only this page (`node rebit/web/build.mjs cooling`), rerun the three page test files and
`node print/check/single.mjs`, run the critic's round-2 probes (read them first; copy under
`scratch/rebit-web-cooling/r3/` if they write elsewhere), retake the affected shots, look at them, and add "Cooling,
critique r2: what changed" to the README.

**You may write only:** `rebit/web/cooling.html`, `rebit/web/js/cooling*.mjs`, the Cooling section of
`rebit/web/README.md`, `test/rebit/web/cooling.test.mjs`, `rebit/web/shots/cooling-*.png`,
`print/out/artifacts/rebit-cooling.html`, `scratch/rebit-web-cooling/`. Time: about 40 minutes.
