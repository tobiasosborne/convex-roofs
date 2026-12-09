# Task: review round 1 of the nodes rb-symplectic and rb-table (Muse)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (verdicts; blocker /
major / minor / nit), `CLAUDE.md` "The two standards" and rule 9, `print/FORMAT.md`, `dictionary.tex`
(§ "The rebit"), `rebit/summary.md` (the house register), `dag.md` (rebit rows: which nodes are accepted), then
the two nodes (author: Astra, another provider):

- `nodes/rb-symplectic.md` with `test/rebit/rb-symplectic/check_rb_symplectic.py` and `runs/rebit/rb-symplectic/`;
  the nodes it cites (`nodes/rf-ratio.tex`, `nodes/rb-toeplitz.md`, `nodes/rb-shape.md`, `nodes/rb-closed.md`, …)
  and `explore/rebit/ideas-neon.md` §3, which it corrects (the sign of the ratio roofs; the concurrence chords).
- `nodes/rb-table.md` with `test/rebit/rb-table/check_rb_table.py` and `runs/rebit/rb-table/`.

**Your job.** For `rb-symplectic`: is every numbered statement true and proved on the page, elementary, in the house
format? Attack it with your own code under `scratch/rb-symplectic-table-review/` (no import from `src/`): the
covariance of the roof under `ρ ↦ AρAᵀ/Tr(AρAᵀ)` with its cost map, against a direct LP over atoms, for random `A`,
costs and states; the ratio roofs of both signs; concurrence with roof `|x|`; a boosted `cos 3θ`. For `rb-table`:
does each cell say what the cited statement says (open each citation), are the four cells of each row really the
same statement, is anything claimed that no node proves, and is every "not yet reviewed" mark still right against
`dag.md`? Rerun both checks (restore any tracked `runs/` file they rewrite with `git show HEAD:<path> > <path>`).

**Write** `reviews/rb-symplectic.md` and `reviews/rb-table.md`, each with first line `VERDICT: ACCEPT`,
`VERDICT: FIX NEEDED` or `VERDICT: REJECT`; findings numbered with severity, place, what is wrong and the fix; then
"Is this the natural form?". Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/rb-symplectic.md`, `reviews/rb-table.md`, `scratch/rb-symplectic-table-review/`.
Do not edit the nodes.
