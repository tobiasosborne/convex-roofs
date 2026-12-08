# Task: write node `al-grid` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item A8, the grid programme and its two-sided bound (`plan/plan.tex`, Line A; dag row
`al-grid`).** For `r>1` and a finite grid of rays with covering radius `0<h<\sqrt{\lambda_{\min}}`
(every ray within distance `h` of a grid ray; use the dictionary's distance on rays), let `U` be the
value of the grid linear programme (least `\sum_i w_if(z_i)` over weights `w\ge0` on grid rays with
`\sum_iw_iP_{z_i}=\rho`). Then `U-m_f(h)-h\osc f/(\lambda_{\min}-h^2)\le\roof_f(\rho)\le U`, `m_f`
the modulus of continuity of `f`. Without `h^2<\lambda_{\min}` the lower end can exceed the upper
(two-pole qubit grid: give it). Council `council/plan/LEDGER.md` A5, M2 (hypotheses). Also state
(and prove) feasibility of the grid programme under the hypothesis, the dual of the grid programme
(a witness on grid rays), and how the bound is evaluated in practice from the dual solution; this
node feeds the code node `co-grid`, which is written in parallel, so make the computable form of
both ends explicit (which quantities the code must compute and certify). If the constant
`h/(\lambda_{\min}-h^2)` can be improved cheaply, or the bound can be stated through a smaller grid
on the support only, say so. For `\rho` not of full rank on `V`, say what to do (restrict to the
support: `\lambda_{\min}` is on the support).
**Drafted proof (unreviewed):** `plan/drafts/astra-measures.md` statement 17.
**Accepted nodes you use:** `rf-duality`, `rf-continuity`.
**Smallest-case check:** one qubit: grids of increasing size on the Bloch sphere (state the
covering radius you compute and how), two costs with known roofs, verify the two-sided bound; the
two-pole counterexample. Script `test/al-grid/`, numbers in `runs/al-grid/`.

**Paths you may write (nothing else):** `nodes/al-grid.tex`, `test/al-grid/`, `runs/al-grid/`, `scratch/al-grid/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
