# Task: page 3 "Cooling", the last two fixes (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then the last critique `reviews/critic-web-cooling-r3.md`
(Astra, 8.5/10, CHANGES, two blocking) with its probes in `scratch/critic-web-cooling-r3/`, and your own round-3 notes
in `rebit/web/README.md`. This was round 3 of 3: no further critique follows. The critic's own probes are the test.

**Fix exactly these two, nothing else:**

1. **Finding 4, between grid points.** The sentence "well not a parabola: the node does not say how wide" may appear
   only for the entropy's contacts on the real axis (where `rb-analysis` Statement 4 says the well is not a parabola),
   decided from the cost and the contact, not from difference steps that can cross the nearby singularity. Wherever
   the numerical check of the curvature is inconclusive, draw no width and no sentence. The critic's reproduction:
   `scratch/critic-web-cooling-r3/nearby.py` (keyboard path; mean with imaginary part −0.00054945; gap curvature
   10.387).
2. **New, label hover.** For the square at `m = 0.69 + 0.64i`, hovering the label "at 1.75π" must light 1.75π and
   report its own shaded area (0.047), on desktop and at both phone widths. Give each two-line label its contact identity
   and use it for hovering either line. Reproduction: `scratch/critic-web-cooling-r3/label-hover.py`.

**Check:** a test for each in `test/rebit/web/cooling.test.mjs` that fails on the current page; copies of the critic's
`nearby.py` and `label-hover.py` (paths changed only) pass, as do your round-3 probe and the critic's four round-2
probes; the three page test files; `node rebit/web/build.mjs cooling` and `node print/check/single.mjs` on the single file; retake the shots
that change and look at them. Add "Critique r3: what changed" to the README.

**You may write only:** `rebit/web/js/cooling*.mjs`, `rebit/web/cooling.html`, `rebit/web/README.md`,
`rebit/web/shots/cooling-*`, `test/rebit/web/cooling.test.mjs`, `scratch/rebit-web-cooling/r4/`,
`print/out/artifacts/rebit-cooling.html`. Time: about 45 minutes.
