# Task: review round 1 of the node rb-schur (Muse)

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (verdicts; blocker /
major / minor / nit), `CLAUDE.md` "The two standards" and rule 9, `print/FORMAT.md`, `dictionary.tex`
(§ "The rebit"), the accepted node it cites (`nodes/rb-toeplitz.md`), the local copy of Simon, "OPUC on One Foot",
`refs/simon-2005-opuc-one-foot/` (read the cited theorems), `rebit/summary.md` (the house register), then the node `nodes/rb-schur.md` (author:
Astra, another provider) with its check `test/rebit/rb-schur/check_rb_schur.py` and data
`runs/rebit/rb-schur/`.

**Your job.** Decide whether every numbered statement is true and proved on the page, in the house format
(structured Lamport proofs, named hypotheses), cites accepted nodes by the right statement numbers, and meets
the two standards (from the Book; elementary and self-contained). Attack it with your own code under
`scratch/rb-schur-review/` (no import from `src/`): the map from a measure's first `k` coefficients to the Schur
(Verblunsky) parameters and back, at random states and near the rim; that every choice of parameters in the product of
discs gives a measure with mean `m` and every such measure arises; the Poisson measure at the centre; the cost as the
harmonic extension; the convention `γ_n = conj(α_{n−1})` against Simon's. A figure of nested discs will be drawn
from `runs/rebit/rb-schur/`, so a false number there matters. Rerun the check; if it rewrites a tracked file in `runs/`, restore
it with `git show HEAD:<path> > <path>` (never `git checkout`). And as the different eye: is this the most
memorable form of these formulas?

**Write** `reviews/rb-schur.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or `VERDICT: REJECT`; then
findings numbered, each with severity, place, what is wrong and the fix; then "Is this the natural form?".
Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/rb-schur.md`, `scratch/rb-schur-review/`. Do not edit the node.
