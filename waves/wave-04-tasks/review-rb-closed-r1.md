# Task: review round 1 of the node rb-closed (Muse)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (verdicts; blocker /
major / minor / nit), `CLAUDE.md` "The two standards" and rule 9, `print/FORMAT.md`, `dictionary.tex`
(§ "The rebit"), the accepted nodes the node cites (`nodes/rb-toeplitz.md`, `nodes/rf-ratio.tex`,
`nodes/rf-flat.tex`), `rebit/summary.md` (the house register), then the node `nodes/rb-closed.md` (author:
Astra, another provider) with its check `test/rebit/rb-closed/check_rb_closed.py` and data
`runs/rebit/rb-closed/`.

**Your job.** Decide whether every numbered statement is true and proved on the page, in the house format
(structured Lamport proofs, named hypotheses), cites accepted nodes by the right statement numbers, and meets
the two standards (from the Book; elementary and self-contained). Attack it with your own code under
`scratch/rb-closed-review/` (no import from `src/`): every closed formula against a direct numerical roof (a
linear programme over atoms on a fine grid of angles is enough) at random states, the rim and the centre; the
derivatives of `F` used in the entropy proof. Rerun the check; if it rewrites a tracked file in `runs/`, restore
it with `git show HEAD:<path> > <path>` (never `git checkout`). And as the different eye: is this the most
memorable form of these formulas?

**Write** `reviews/rb-closed.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or `VERDICT: REJECT`; then
findings numbered, each with severity, place, what is wrong and the fix; then "Is this the natural form?".
Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/rb-closed.md`, `scratch/rb-closed-review/`. Do not edit the node.
