# Task: write node `bo-toeplitz` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item B8, every continuous cost (`plan/plan.tex`, Line B; dag row `bo-toeplitz`, which merges
`al-husimi`).** Two-sided finite-`N` bound for every continuous cost:
`L_N^T(f;\rho)-\varepsilon_N\le\roof_f(\rho)\le L_N^T(f;\rho)+b_N` with explicit `b_N\to0`
(and `\varepsilon_N`), where `L_N^T` is the level problem with the Toeplitz (anti-Wick) operator
`T_N(f)` of the dictionary (check the dictionary for `T_N` and its normalisation). Define the
quantities and say which side is exact. Use `bo-lastparticle` (accepted: the last-particle rounding
returns a law with exact mean and controlled marginals) for one side and the positivity of the
Toeplitz map for the other; constants explicit in `r`, `N`, the modulus of continuity of `f`, and
with no `\lambda_{\min}` if the route allows (say if not). The session's two forms (dag row) are
leads only. Is the natural statement "the Toeplitz levels converge to the roof from below/above at
rate ..."? Say what the Book statement is.
**Drafted proofs (unreviewed):** `plan/drafts/astra-bosons.md` statement 9;
`plan/drafts/astra-formation.md` statement 17. Inputs: Berezin transform eigenvalues (dag row
`in-berezin`: Aschieri–Ruba–Solovej, read locally in `refs/`).
**Accepted nodes you use:** `fd-fock`, `bo-lift`, `bo-lastparticle`, `rf-duality`, `rf-continuity`.
**Smallest-case check:** one qubit, a non-polynomial continuous cost (e.g. `|y_Z|`), `N\le 30`:
compute `L_N^T` by the level problem (no SDP solver may be installed yet when you start; for a qubit
at `\rho=I/2` with a `Z`-symmetric cost the problem is diagonal in the Dicke basis — argue why — or
wait for `cvxpy`, which the orchestrator is installing into `.venv`) and compare with the exact roof.
Script `test/bo-toeplitz/`, numbers in `runs/bo-toeplitz/`.

**Paths you may write (nothing else):** `nodes/bo-toeplitz.tex`, `test/bo-toeplitz/`, `runs/bo-toeplitz/`, `scratch/bo-toeplitz/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
