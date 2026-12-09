# Task: review round 1 of the nodes rb-setup and rb-real (Muse)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (verdicts; blocker /
major / minor / nit), `CLAUDE.md` "The two standards" and rule 9, `print/FORMAT.md`, `dictionary.tex`
(§ "The rebit"), the accepted nodes they cite (`nodes/fd-ensembles.tex`, `nodes/rf-duality.tex`,
`nodes/rf-ratio.tex`, `nodes/rf-flat.tex`), `rebit/summary.md` (the house register), then the two nodes
(author: Astra, another provider): `nodes/rb-setup.md` with `test/rebit/rb-setup/check.py` and
`runs/rebit/rb-setup/`; `nodes/rb-real.md` with `test/rebit/rb-real/check.py` and `runs/rebit/rb-real/`.

**Your job.** For each node, decide whether every numbered statement is true and proved on the page, in the house
format (structured Lamport proofs, named hypotheses), cites accepted nodes by the right statement numbers, and
meets the two standards. Attack them with your own code under `scratch/rb-setup-real-review/` (no import from
`src/`): for `rb-setup`, that every probability measure on the circle with first coefficient `m` is an ensemble of
`ρ(m)` and comes from a real rank-one measurement (build the measurement from random discrete measures, including
ones with many atoms and near the rim); for `rb-real`, the rebit roof against the qubit roof (an LP over a fine
grid of real rays against one over a fine grid on the sphere) at random states for random costs, the example
`g = 1 − y²` (real roof 1, qubit roof `|m|²`), the witness criterion for equality, the exact gap for
reflection-invariant quadratics, and the entropy application. Rerun both checks; if one rewrites a tracked file
in `runs/`, restore it with `git show HEAD:<path> > <path>` (never `git checkout`). And as the different eye: is
this the most memorable form?

**Write** `reviews/rb-setup.md` and `reviews/rb-real.md`: each with first line `VERDICT: ACCEPT`,
`VERDICT: FIX NEEDED` or `VERDICT: REJECT`; then findings numbered, each with severity, place, what is wrong and
the fix; then "Is this the natural form?". Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/rb-setup.md`, `reviews/rb-real.md`, `scratch/rb-setup-real-review/`. Do not edit
the nodes.
