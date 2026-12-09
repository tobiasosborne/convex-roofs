# Task: the rebit paper, v3, after its second reading (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/paper-2.md` (your last task: its
rules hold), the second reading `reviews/read-paper-2.md` (Astra: **NOT READY**; six blockers, two majors, minors; its
checker `scratch/read-paper-2/check.py` passes all 41 values), your source `rebit/paper.md` with
`scratch/rebit-paper/numbers.py` and `status.py`, and for each finding the node it cites (`nodes/rb-*.md`, all
accepted). Every blocker is a place where the paper says more than its node; none is a fault in a node.

**This is the last revision.** The third reading (round 3 of 3) follows and is final. So: for each finding, make the
paper say exactly what the cited node says, with the node's hypotheses, and no more. Where the reader gives the
counterexample, use it to choose the narrower wording, not as new text unless one line makes the limit clear. Where the
narrower statement is too long, cut the claim rather than extend the proof.

**Blockers** (numbers as in the reading): 14 Proposition 3, the slope tree is the tree of vectors
`b = e^{iα}(u + i f′(α))` of `rb-shape` Statement 9, not the scalar `u`; 15 §10, quadratic contacts suffice for the
half coefficient, drop the converse and the single-quartic-well rule (the reader's `g = (1−cos 3θ)(1−cos θ)`);
16 §13, the moment space of `rb-beyond` H2–H3 (real and imaginary parts of products, `L` extended complex linearly,
the sphere identities and conjugation); 18 the paragraph before Theorem 7, the rim (at `m = 1`, `f = 0`); 19 §§8 and 12,
`rb-bosons` Statement 5 gives an implicit eigenvalue calculation and leaves a closed form open; constant diagonals
describe *rescaled* real-condensate mixtures, and general symmetric separable states include more; 20 §11,
`rb-symplectic` Statement 7 proves piecewise rationality for boosts of `cos 3θ` and `cos 4θ` only. **Majors:** 17
Theorem 7's degree hypothesis; 21 `status.py` must catch the four labels at source lines 526, 535, 635, 895 and the
ledger once (fix the script, and make `--check` fail on any untied label). Then the partly resolved round-1 items
(5 "it rises", 8 the Laraki–Lasserre hypothesis, 1 the abstract's partition, 3 the quotient topology, 11 the touching
test, 12 the two locators, 13 Fig. 6 "comb") and minor 22, each in a line.

Layout: the reading lists pages 21, 30, 33 ending early, four statements crossing pages, Fig. 4 between Theorem 7 and
its proof, a stray proof square on p. 15, four inline formulas across breaks. Fix what source order can fix (move
Fig. 4); leave the rest for the pipeline and list it. Keep 35 pages at most. Remove the section "Responses to the
reading"; put the responses in `scratch/rebit-paper/responses-v3.md` instead.

Rebuild with `bin/light -- bin/roofs-pdf rebit-paper --single --proof` (no warning; `node print/check/single.mjs`
passes), rerun the reader's checker and `status.py --check`, look at every page.

**You may write only:** `rebit/paper.md`, `scratch/rebit-paper/`, `print/out/rebit-paper*`,
`print/out/artifacts/rebit-paper.html`. Time: about 1.5 hours. Reply in 8–12 lines: each blocker and major and its
fix, page count, checks, layout faults left.
