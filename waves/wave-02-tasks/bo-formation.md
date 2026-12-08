# Task: write node `bo-formation` — wave 2, batch 3, vital

You are a node author (worker) in a mathematical research project on convex roofs. Your node is
`bo-formation`: the entanglement of formation as the lowest energy of many bosons at fixed one-body
density. It is the end of the main line of this wave (vital), step 5 of `NORTHSTAR.md` for formation.

**Statement target (plan `plan/plan.tex`, Line C, item C2, route (ii)).** Dictionary: Schur yield
`C_N`, `M_N`, `L_N^S`, `\delta_N^S`, `\theta_N`, Bipartite orbitals, Formation.
1. `L_N^S(\rho)\le\EF(\rho)` for every `N` and `L_N^S(\rho)\to\EF(\rho)` as `N\to\infty`.
2. **The explicit bound, with no `\lambda_{\min}`.** The plan's guess (unproved; it is your job to
   prove it, correct it, or say exactly what is true):
   `0\le\EF(\rho)-L_N^S(\rho)\le\delta_k^S+\big(\min\{1,\,rk/(N-1)+\sqrt{k\theta_N}\}+(N\bmod k)/N\big)\log_2d_A`
   for every `1\le k<N`. Route: split `N` into blocks of size `k` (superadditivity, node `bo-schur`),
   replace each block's marginal by the `k`-body marginal of the ensemble `\mu` produced by "keep the
   last particle" (node `bo-lastparticle`, its growing-`k` bound), which has mean **exactly**
   `\rho`, and use node `bo-schur` on each condensate. Track every constant (the factor between a
   trace-norm distance and an energy, the midpoint trick for `0\le M_k\le\log_2d_A`, the remainder
   block). Then give the rate obtained by optimising `k` (e.g. `k\sim N^{1/3}`-type choice; state
   the resulting explicit `O(\cdot)` with constants in `r` and `d_A`).
3. For comparison, a remark on the alternative route (i) through the shifted-mean Husimi rounding
   (Lewin–Nam–Rougerie Thms. 2.1–2.2, eqs. (2.7)–(2.8), `refs/lewin-2013-definetti-bosonic-1310.2200/`),
   which needs `\lambda_{\min}`; do not reprove it, say what it gives and why route (ii) is preferred.
4. The operational reading in two sentences (Alice measures the permutation type of her `N` halves;
   the two parties are left with a maximally entangled state of random size `f^\lambda`; the formation
   roof is the least such yield per particle over `N`-boson states with one-body density `\rho`).
   Keep it as a reading, not a theorem about LOCC (plan C5, C8: no such theorem is claimed).

**Dependencies (cite by statement number; they are drafts or under review — read the current
files):** `nodes/bo-schur.tex`, `nodes/bo-lastparticle.tex`, `nodes/bo-lift.tex`,
`nodes/rf-duality.tex` (attainment of `\EF`), `nodes/fd-fock.tex` if needed. If one of them proves a
weaker statement than the plan says, use what it proves and say so.

**Drafted material** (unreviewed): `plan/drafts/astra-bosons.md` statement 12 (route (ii), convergence
only); `plan/drafts/astra-formation.md` statement 7 (route (i), with `\eta_N`). Council corrections:
A4, M3, C3 (the main line goes through B6; the explicit bound is a guess).

**Smallest-case check:** two qubits, `\rho` on a two-dimensional `V` (e.g. `\rho_s` of the
dictionary's two-qubit model, `V=\mathrm{span}\{\ket{00},\ket{11}\}`, where the problem reduces to
a small one): compute `L_N^S(\rho_s)` for `N\le 8` or more (exactly or by a semidefinite programme /
dual over one-body fields), compare with `F(s)=\EF(\rho_s)` (Wootters) and with your bound. Report
the numbers and whether the bound is far from the truth. Script in `test/bo-formation/`.

**Paths you may write:** `nodes/bo-formation.tex`, `test/bo-formation/`, `scratch/bo-formation/`, new folders under `refs/`.
