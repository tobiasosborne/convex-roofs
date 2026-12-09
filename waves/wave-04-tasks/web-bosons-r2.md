# Task: revise the interactive page "Bosons on a circle" after its critique (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it (note the register paragraph). Then
`waves/wave-04-tasks/web-bosons.md` (the original task: its standards, build, test and contract all still
hold), `rebit/web/README.md`, the page source (`rebit/web/bosons.html`, `rebit/web/js/bosons*.mjs`), and the
critique `reviews/critic-web-bosons-r1.md` (Astra, score 6/10; its shots, recorded values and touch probe are
in `scratch/critic-web-bosons/`). If your session lists the `design`, `dataviz` or `artifact-design` skills,
load them first.

**Goal.** Act on every finding of the critique, or write in `rebit/web/README.md` ("Page 2, critique r1: what
changed") why you did not. Three are blocking and must be fixed, each with a test that fails before and passes
after: (1) the entropy cost gets its own truthful wording (at `m = i`, `N = 2` the matrices coincide, the
entropy roof is one bit and the yield per pair is zero; the common-operator argument of the lede holds for the
polynomial costs only; `rb-bosons` Statement 9 and `rb-formation` are what the page may say about entropy);
(2) exact state keys in the cache and series (no rounding), one rim test (the solver's) everywhere, and page
1's disc hit test (a press outside the disc is ignored; only an active drag clamps to the rim); (3) clear or
validate pinned cells whenever `N` changes, tested with real touch events at 360 px. Then findings 4–8, with
the critic's first three changes as your order; findings 5 and 6 (a diagonal the reader can compare as two
strips of numbers; the two-boson measurement as the opening experiment) are where the page becomes
extraordinary: do them unless you find a better answer to the same problem.

Keep: the maths module's tests (extend them), the single-file build and its contract, the look of the house
and the family with page 1. Build only this page (`node rebit/web/build.mjs bosons`; do not rewrite page 1's
or page 3's output: another agent is building page 3 now and edits `rebit/web/build.mjs` too: if you must
touch that file, change only your page's entry), rerun `node --test test/rebit/web/bosons.test.mjs
test/rebit/web/roof.test.mjs` and `node print/check/single.mjs`, retake the shots `rebit/web/shots/bosons-*.png`
(replace the old ones), rerun the critic's `scratch/critic-web-bosons/probe.py` (read it before running) and
look at your shots yourself before you stop.

**You may write only:** `rebit/web/bosons.html`, `rebit/web/js/bosons*.mjs`, the page-2 entry of
`rebit/web/build.mjs`, a page-2 section of `rebit/web/README.md`, `test/rebit/web/bosons.test.mjs`,
`rebit/web/shots/bosons-*.png`, `print/out/artifacts/rebit-bosons.html`, `scratch/rebit-web-bosons/`.
Time: about 75 minutes.
