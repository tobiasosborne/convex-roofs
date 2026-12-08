# Task: write node `al-flow` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item E4, the exact reweighting path (`plan/plan.tex`, Line E; dag row `al-flow`).** Along
the family of smoothed minimisers `p_\beta` (`\beta=1/\tau`; smoothed problem as in the dictionary,
or `\min\{\int fp\,d\nu+\tau\int p\ln p\,d\nu : p\nu\in\mathcal M(\rho)\}`; prove what you need of it
here — another author writes `an-fieldfit` in parallel and you may not cite it):
`\partial_\beta p=-p\,(f-\Pi_pf)`, `\Pi_p` the least-squares prediction of `f` by functions
`c+y_{W_0}` (constant plus observable) under `p\,\nu`; the excess cost
`\int f p_\beta d\nu-\roof_f=\int_\beta^\infty\|f-\Pi_{p_s}f\|^2_{L^2(p_s\nu)}ds`. State the
hypotheses (full rank, regularity in `\beta`), prove differentiability of `\beta\mapsto p_\beta`
(implicit function theorem on the fitted field, elementary), and state plainly what stays a guess:
the session's transport/diffusion flow (dag row `al-flow`, session part) is not proved and must be
said to be a guess, with what exactly would be needed. Say whether the path gives an algorithm
(an ODE in the field `W`) and what its error after stopping at `\beta` is, from the formula.
**Drafted proof (unreviewed):** `plan/drafts/astra-analysis.md` statement 8.
**Accepted nodes you use:** `rf-duality`, `rf-continuity`.
**Smallest-case check:** one qubit, one cost: integrate the ODE numerically, compare the excess
cost formula with direct computation at several `\beta`. Script `test/al-flow/`, numbers in
`runs/al-flow/`.

**Paths you may write (nothing else):** `nodes/al-flow.tex`, `test/al-flow/`, `runs/al-flow/`, `scratch/al-flow/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
