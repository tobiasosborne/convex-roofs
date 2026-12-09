# Task: the rebit paper, v2, after its independent reading (Opus)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `waves/wave-04-tasks/paper-1.md` (the original task: its
standards, register, honesty and build rules all hold), the reading `reviews/read-paper-1.md` (Astra: **NOT READY**;
three blockers, six majors, four minors; its checker `scratch/read-paper-1/check.py` matched all 41 table values and
2885 roof rows), your source `rebit/paper.md` and your number script `scratch/rebit-paper/numbers.py`, `dag.md` (rebit
rows now: every node **accepted** except `rb-table`, which passed review and is being finished), and the nodes
`nodes/rb-*.md` (the statements there carry the hypotheses the paper dropped).

**Goal.** Every finding fixed, or a line in a new last section "Responses to the reading" (to be removed before v3)
saying why not. First the three blockers, each by restoring the node's own hypotheses and showing, in one line or a
small example, the boundary case where they matter: (§9) Theorem 16 holds for real density matrices only (a complex
Bell ray has `x = 0` and one ebit); (§10) the leading term of the cooling error needs quadratic contacts, smoothness
gives only an upper bound; (§13) compactness in the moment-matrix equivalence and the hypotheses of the convergence
claim. Then the six majors (narrower statements in §§1–3; feasibility conditions and a positive moment matrix in §4;
the chord recipe at the centre and `1 − |γ₂|²` in §§5–7; an interior state for the boson gap limit, at `m = i` the gap is
zero for every `N`, in §8; inverse weights for pulling an ensemble back and explicit cost hypotheses for the table in
§§11–12; status labels in §§6–14). For the statuses, follow the reader's change 3: generate every status word from
`dag.md` in `numbers.py` (or one small script beside it) rather than by hand, so that a later acceptance is one rerun.
The reader's change 2 (open technical sections with a worked picture; correct the caption keys; keep tables together)
as far as the 35-page limit allows.

Rebuild with `bin/light -- bin/roofs-pdf rebit-paper --single --proof` (no warning; single file passes
`node print/check/single.mjs`), rerun the reader's checker (read it first), look at every page, and report pipeline
faults that remain (do not edit `print/`; phase 3 of the pipeline is being finished by another delegate and may change
the build under you: if the build breaks, wait and retry, and report).

**You may write only:** `rebit/paper.md`, `scratch/rebit-paper/`, `print/out/rebit-paper*`,
`print/out/artifacts/rebit-paper.html`. Time: about 2 hours.
