# Task: write node `bo-locc` — wave 3, batch 1

You are a node author (worker) in a mathematical research project on convex roofs, in the
repository `/home/tobias/Projects/convex-roofs`. Read `waves/wave-03-tasks/_author-common.md`
first and follow it exactly; it lists what to read (always `dictionary.tex`, the single database of
notation: use it, never redefine it), the format (`nodes/WORKER.md`), and the rules.

**Plan item C8, local operations on preparations (`plan/plan.tex`, Line C; dag row `bo-locc`).**
A local Kraus map (Alice measures with outcome `x` and matrices `K_x`, `\sum_xK_x^\dagger K_x=I`;
define on the spot) sends a preparation law `\mu` to, for each outcome `x`, the image of
`q_x\,d\mu/p_x` under `P\mapsto K_xPK_x^\dagger/q_x(P)`, `q_x(P)=\Tr(K_xPK_x^\dagger)`, `p_x=\int q_x\,d\mu`;
hence `\sum_xp_x\EF(\rho_x)\le\EF(\rho)` (formation does not increase on average under local
measurements; also for classical communication rounds: say which LOCC class your proof covers).
On `\Gamma_N[\mu]`: applying the same measurement to each of the `N` bosons, outcome counts are
multinomial given the common ray (state and prove). Say plainly that no theorem relating LOCC to the
ground-state problem is claimed, and what the natural Bose statement would be (open). Is the natural
form "roofs of LOCC-monotone costs are LOCC-monotone, because the map on laws is ..."? Decide.
**Drafted proof (unreviewed):** `plan/drafts/astra-formation.md` statement 8.
**Accepted nodes you use:** `rf-duality`, `fd-ensembles`, `fd-fock`.
**Smallest-case check:** two qubits, random `\rho` and a random local measurement: compute
`\EF` of the post-measurement states (two-qubit closed form, `rf-flat` accepted) and verify the
inequality; the multinomial law for `N\le6` exactly. Script `test/bo-locc/`, numbers in `runs/bo-locc/`.

**Paths you may write (nothing else):** `nodes/bo-locc.tex`, `test/bo-locc/`, `runs/bo-locc/`, `scratch/bo-locc/`, new folders under `refs/`.

No git commits, no `git add`. The orchestrator commits. Your node's status is `draft`.
