# Task: write node `an-fieldfit` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Two nodes, one author: `an-fieldfit` and `an-curvature` (plan item E2, `plan/plan.tex`, Line E).**
1. `an-fieldfit` (`nodes/an-fieldfit.tex`): the smoothed problem at temperature `\tau>0`:
   `\roof_\tau(\rho)=\min\{\int f\,p\,d\nu+\tau\int p\ln p\,d\nu : p\ge0,\ \int p\,d\nu=1,\ \int P\,p\,d\nu=\rho\}`
   (use the dictionary's `\nu`, the uniform law on rays, and its normalisation; if the dictionary
   has a different sign or normalisation convention for the smoothed roof, follow the dictionary).
   For `\rho` of full rank on `V` (say what happens on the boundary) the minimiser exists, is
   unique, and is a Gibbs density `p_\tau\propto e^{-(f-y_W)/\tau}` with a one-body field `W`
   fitted so that the mean is exactly `\rho` (the field is unique up to adding a multiple of `I`).
   Prove it elementarily (strict convexity; the dual problem in `W`, which is a smooth strictly
   convex function on traceless Hermitian matrices; coercivity from full rank). Then
   `D^2\roof_\tau(\rho)=\tau\,C_{p_\tau\nu}^{-1}` on traceless directions, `C_\mu` the covariance of
   `P` under `\mu` on traceless Hermitian matrices (dictionary convention, plan notation paragraph).
   Also: `\roof_\tau\downarrow`? State monotonicity in `\tau` only if you prove it.
2. `an-curvature` (`nodes/an-curvature.tex`): for every `\mu\in\mathcal M(\rho)`,
   `\lambda^\downarrow_{r-1}(C_\mu)\ge\lambda_{\min}/(r^2-r+1)` with equality for the uniform qubit
   (check whether that equality claim is right, and what is sharp); hence `r-1` curvatures of the
   smoothed roof are `O(\tau/\lambda_{\min})`, with the explicit constant. Say what this means in
   words: the smoothed roof is nearly flat in at least `r-1` directions, as the roof is flat along
   its optimal ensembles.
**Drafted proofs (unreviewed):** `plan/drafts/astra-analysis.md` statements 5–6;
`plan/drafts/neon-verify-2.md` V4 (numerical verification of the covariance bound).
Council: `council/plan/LEDGER.md` M4 (an-fieldfit introduced to break a cycle), A11 (traceless
convention only for covariances and fitted fields).
**Accepted nodes you use:** `rf-duality`, `rf-continuity`, `fd-ensembles`.
**Smallest-case checks:** one qubit: compute `p_\tau` and `W` numerically for one cost and one
`\rho`, verify the mean and the Hessian formula by finite differences; the covariance bound on
random ensembles of a qutrit and on the extremal case. Scripts `test/an-fieldfit/`,
`test/an-curvature/`; numbers to `runs/an-fieldfit/`, `runs/an-curvature/`.

**Paths you may write (nothing else):** `nodes/an-fieldfit.tex`, `nodes/an-curvature.tex`, `test/an-fieldfit/`, `test/an-curvature/`, `runs/an-fieldfit/`, `runs/an-curvature/`, `scratch/an-fieldfit/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
