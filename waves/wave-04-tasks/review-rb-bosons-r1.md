# Task: review round 1 of the node rb-bosons (Opus, fresh) — wave 4, vital

Read `waves/wave-04-tasks/_common.md` first and follow it. Then `reviews/REVIEWER.md` (the reviewer
brief: verdicts, blocker / major / minor / nit), `CLAUDE.md` "The two standards" and rule 9,
`print/FORMAT.md`, `dictionary.tex` (§ "The rebit", § "The bosonic side"), the accepted nodes the node
cites (`nodes/bo-lift.tex`, `nodes/bo-gap.tex`, `nodes/fd-fock.tex`, `nodes/bo-lastparticle.tex`,
`nodes/rb-toeplitz.md`), `explore/rebit/rebit.md` §6 and `explore/rebit/ideas-neon.md` candidate 1 (the node
takes it up), then the node `nodes/rb-bosons.md` (author: Astra, another provider) with its check
`test/rebit/rb-bosons/check_rb_bosons.py` and data `runs/rebit/rb-bosons/`.

**Your job.** Decide whether every numbered statement is true and proved on the page, in the house format
(structured Lamport proofs, named hypotheses, constants explicit with their dependence on `N`), cites
accepted nodes by the right statement numbers, and meets the two standards (from the Book; elementary
and self-contained; Fock space known, nothing else of many-body theory). Attack it: rerun the check (it
takes about a minute; if it rewrites a tracked file in `runs/`, restore the committed version with
`git show HEAD:<path> > <path>` — do not use `git checkout`); recompute the printed matrices for
`N = 2, 3, 4` yourself; test the identity "mixtures of real condensates = `D_a 𝕋 D_a†`" and the
diagonal structure of the constraint and the energy by your own code; check the optimal-lift statement
and the claim that the tuned operator erases the gap; check the quadratic levels and the `(log N)/N`
bounds for the entropy on small cases. Your code goes under `scratch/rb-bosons-review/`; do not import
from `src/`.

**Write** `reviews/rb-bosons.md`: first line `VERDICT: ACCEPT`, `VERDICT: FIX NEEDED` or `VERDICT: REJECT`;
then findings numbered, each with severity, place (statement, step), what is wrong and the fix where you
can; then "Is this the natural form?". Round 1 rule: ACCEPT if only minor issues and nits remain.

**You may write only:** `reviews/rb-bosons.md`, `scratch/rb-bosons-review/`. Do not edit the node.
