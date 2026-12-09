# Task: revise `qb-setup` and `qb-symmetry` after review round 1 (Opus) — wave 5

Read `waves/wave-05-tasks/_common.md` first and follow it.

You are an Opus author. Astra reviewed both nodes (round 1, **FIX NEEDED**, no blockers):

**1. `nodes/qb-setup.md`**, `reviews/qb-setup.md`, majors: (1) Statement 2: the effect measured on
the partner is the transpose of the one named (Bell pair, `P_{+y}`); say which is measured; (2) the
sentence after Statement 4 gives two-qubit supports all four possibilities, but every two-qubit plane
contains a product ray, and the identically zero quadratic has no root multiplicities: correct it;
(3) the comparison of real and complex roofs drops the hypotheses of `rb-real` Statements 1–2
(interior real mean; every real mean at once): restore them; (4) the numerical search over larger
supports gives upper bounds on minimum Schmidt weights, not lower bounds: report observed values.

**2. `nodes/qb-symmetry.md`**, `reviews/qb-symmetry.md`, majors: (1) extend the proof of roof
covariance to optimal laws without atoms (or restrict the statement and say so); (2) state the
equal-cost criterion almost surely and keep the zero-cost exception for formation; (3) the code fails
on scalar matrices and near the sphere's boundary (push, chart, distance): fix it, refuse what is
outside its domain with an error, and test the refusal; (4) distinguish a small nonzero quadratic from
an all-product plane (numerically and in the text).

Fix the minors of both reviews. Write `reviews/qb-setup-response.md` and
`reviews/qb-symmetry-response.md` (finding → applied / declined, one line each, and every statement
changed). Rerun the checks and tests under `bin/light`; parse both nodes with pandoc as before.

May write: `nodes/qb-setup.md`, `nodes/qb-symmetry.md`, the two response files, `src/qubit/symmetry/`,
`test/qubit/symmetry/`, `runs/qubit/qb-setup/`, `runs/qubit/qb-symmetry/`, `scratch/qb-setup/`,
`scratch/qb-symmetry/`. Nothing else. Reply as `_common.md` says.
