# Task: page 2 "Bosons on a circle", round 3 (final): the critic's remaining changes (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/web-bosons-r2.md` (its
standards, build and limits hold), the round-2 critique `reviews/critic-web-bosons-r2.md` (Astra, **8/10, CHANGES**;
its files are in `scratch/critic-web-bosons-r2/`, including `probe.py` and `observations.json`), and the page
source. This is the last round (CLAUDE.md rule 9): make exactly these changes, each with a test that fails before
and passes after, and nothing else.

1. **Entropy at `m = ±1`** (round-1 blocker 1, partly resolved): at the rim points `m = ±1` the pair is a product
   state: the page must not call it entangled nor say the yield (zero) is below the entropy roof (also zero there).
   Make the entropy wording true at every rim point, using `rb-formation` (accepted) and `rb-bosons` Statement 9.
2. **New blocker 9, the opening matrix caption**: it says a condensate has almost nothing in the corners, but the
   displayed rescaled matrix has every entry of magnitude one. Make the caption say what the drawing shows (or
   change the drawing so the caption is true), and keep the two consistent at every `N`.
3. **The phone enlargement label** of the quartic level chart reads ×8.7 where the measured enlargement is ×7.4:
   compute the label from the drawing, at every width.

Build only this page (`node rebit/web/build.mjs bosons`), rerun the three page test files and
`node print/check/single.mjs`, run the critic's `scratch/critic-web-bosons-r2/probe.py` (read it first; run a copy
under `scratch/rebit-web-bosons/` if it writes elsewhere), retake the affected shots, look at them, and add a
"Page 2, critique r2: what changed" note to the README.

**You may write only:** `rebit/web/bosons.html`, `rebit/web/js/bosons*.mjs`, the page-2 section of
`rebit/web/README.md`, `test/rebit/web/bosons.test.mjs`, `rebit/web/shots/bosons-*.png`,
`print/out/artifacts/rebit-bosons.html`, `scratch/rebit-web-bosons/`. Time: about 30 minutes.
