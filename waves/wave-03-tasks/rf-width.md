# Task: write node `rf-width` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item A4, the width of the unseen moments (`plan/plan.tex`, Line A; dag row `rf-width`).**
With `a=\min_W\|f-y_W\|_\infty` (`W` over all Hermitian matrices; council A11: the traceless
convention makes the statement false, `f=1` gives spread 2):
`\max_\sigma[-\roof_{-f}(\sigma)-\roof_f(\sigma)]=2a` (maximum over all states `\sigma` on `V`,
attained) and `2\lambda_{\min}a\le-\roof_{-f}(\rho)-\roof_f(\rho)\le2a`. Explain the meaning in
one sentence: the largest spread of mean costs among the ensembles of one average. Check that both
constants are sharp (examples), and say what the natural statement is (Chebyshev best uniform
approximation by observables; the extremal state).
**Drafted proof (unreviewed):** `plan/drafts/astra-measures.md` statement 7; verification
`plan/drafts/neon-verify-2.md` V6. Council: `council/plan/LEDGER.md` A11.
**Accepted nodes you use:** `rf-duality` (and `fd-ensembles` if useful).
**Smallest-case check:** one qubit, two or three costs: compute `a` by a linear programme on a grid
and both roofs, verify the identities and inequalities. Script `test/rf-width/`, numbers in
`runs/rf-width/`.

**Paths you may write (nothing else):** `nodes/rf-width.tex`, `test/rf-width/`, `runs/rf-width/`, `scratch/rf-width/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
