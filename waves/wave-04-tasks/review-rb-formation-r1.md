# Task: review round 1 of the node rb-formation (Neon) — wave 4, vital

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (the reviewer
brief: verdicts, blocker / major / minor / nit), `CLAUDE.md` "The two standards" and rule 9,
`print/FORMAT.md`, `dictionary.tex` (§ "The rebit", § "Entanglement"), the accepted nodes the node cites
(`nodes/rb-toeplitz.md`, `nodes/rb-bosons.md`, `nodes/rf-flat.tex`, `nodes/bo-formation.tex`, and the
`in-*` rows of `dag.md` it uses with their local sources), `explore/rebit/rebit.md` §5, then the node `nodes/rb-formation.md` (author: Astra, another provider) with its check
`test/rebit/rb-formation/check_rb_formation.py` and data `runs/rebit/rb-formation/`.

**Your job.** Decide whether every numbered statement is true and proved on the page, in the house format
(structured Lamport proofs, named hypotheses, constants explicit with their dependence on `N`), cites
accepted nodes by the right statement numbers, and meets the two standards (from the Book; elementary
and self-contained; Fock space known, nothing else of many-body theory). Attack it: rerun the check (if it
rewrites a tracked file in `runs/`, restore the committed version with `git show HEAD:<path> > <path>`; never
`git checkout`); check `E_F = F(|x|)` on the real span against an independent computation (your own code: the
complex roof over all rays of the span, by a fine search or a small optimisation); check the claimed truncation
asymptotics `1/(2 ln 2 · k²)` numerically for `k` up to a few hundred; check the boson levels and the
`(log N)/N` bounds on small `N`; check the claim `E_C = E_F` here against what `in-ecost` actually says (read the
local source and its theorem number). Your code goes under `scratch/rb-formation-review/`; do not import from
`src/`.

**Write** `reviews/rb-formation.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or `VERDICT: REJECT`;
then findings numbered, each with severity, place (statement, step), what is wrong and the fix where you
can; then "Is this the natural form?". Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/rb-formation.md`, `scratch/rb-formation-review/`. Do not edit the node.
