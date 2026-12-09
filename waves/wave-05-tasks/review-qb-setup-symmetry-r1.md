# Task: review round 1 of `qb-setup` and of `qb-symmetry` (Astra) — wave 5

Read `waves/wave-05-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (format,
verdicts, blocker / major / minor / nit), `CLAUDE.md` "The two standards" and rule 9,
`print/FORMAT.md`, `dictionary.tex` § "The qubit", `waves/wave-05.md` (rows `qb-setup`,
`qb-symmetry`).

Two Opus nodes (another provider), one review file each:

**1. `nodes/qb-setup.md`** (four statements: ball and sphere, roof attained on at most five points;
ensembles as rank-one measurements, preparations of `I/2`; every rank-two state of any system lives
on one ball per support, `R_E(ρ) = R_{f_U}(𝐫_U)`, what depends on the embedding; product points of a
two-dimensional support: none, one, two or all, with a `C²⊗C³` example of none). Check:
`runs/qubit/qb-setup/check.py`.

**2. `nodes/qb-symmetry.md`** (seven statements: pushes `ψ ↦ Aψ/‖Aψ‖` move the ball, chords to chords;
the open ball as hyperbolic space in the Klein picture, motions = pushes; two points to the poles;
the roof moves with the ball for every continuous cost; the scaling law under the exact homogeneity
hypothesis; a local filter as a push from the sphere of `V` to that of `KV`, Verstraete–Dehaene–De
Moor eq. (2); the canonical support worked out). Code `src/qubit/symmetry/`, tests
`test/qubit/symmetry/`, check `runs/qubit/qb-symmetry/check.py`. The author corrects the brief (roof
covariance needs no homogeneity; a local filter is not in general a push of one ball onto itself):
check both corrections. Check Loustau 8.28/8.31/8.34/8.36, 9.46 and Uhlmann 1999 eqs. (10), (11), (14)
in `refs/` by number.

For each: are the numbered statements true and proved on the page; break them on small cases with your
own scripts under `scratch/review-qb-setup/`, `scratch/review-qb-symmetry/` (import nothing from `src/`
or `runs/`); rerun the checks and tests under `bin/light`; "On the circle" against `rb-setup`,
`rb-real`, `rb-symplectic` by statement number; prior work claimed as ours only where it is.

**Write** `reviews/qb-setup.md` and `reviews/qb-symmetry.md`, each in the format of
`reviews/REVIEWER.md` (round 1). Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** those two files and the two scratch folders. Do not edit the nodes. If time
runs short, finish `qb-setup` completely first. Reply with each verdict line and the titles of the
blockers and major issues.
