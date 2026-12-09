# Task: review round 1 of the node rb-analysis (Muse)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (verdicts; blocker /
major / minor / nit), `CLAUDE.md` "The two standards" and rule 9, `print/FORMAT.md`, `dictionary.tex`
(§ "The rebit"), the accepted nodes the node cites (`nodes/rb-toeplitz.md`, `nodes/rf-duality.tex`,
`nodes/bo-freebose.tex`) and the dictionary section on entropic regularisation, `rebit/summary.md` (the house register), then the node `nodes/rb-analysis.md` (author:
Astra, another provider) with its check `test/rebit/rb-analysis/check_rb_analysis.py` and data
`runs/rebit/rb-analysis/`.

**Your job.** Decide whether every numbered statement is true and proved on the page, in the house format
(structured Lamport proofs, named hypotheses), cites accepted nodes by the right statement numbers, and meets
the two standards (from the Book; elementary and self-contained). Attack it with your own code under
`scratch/rb-analysis-review/` (no import from `src/`): the Gibbs fit (`exp((y − f)/τ)` with first coefficient `m`)
solved your own way, its value against the roof from a linear programme over atoms as `τ → 0` and the node's
leading term of the gap; the rule for which atoms survive cooling (`cos 4θ` at the centre, the cubic's triangle, a
case with unequal well curvatures); the bending across a chord against finite differences; the von Mises case
`f = 0`. Page 3 (`rebit/web/cooling.html`, being built) will show these statements, so a false one matters. Rerun the check; if it rewrites a tracked file in `runs/`, restore
it with `git show HEAD:<path> > <path>` (never `git checkout`). And as the different eye: is this the most
memorable form of these formulas?

**Write** `reviews/rb-analysis.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or `VERDICT: REJECT`; then
findings numbered, each with severity, place, what is wrong and the fix; then "Is this the natural form?".
Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/rb-analysis.md`, `scratch/rb-analysis-review/`. Do not edit the node.
