# Task: write nodes `bo-lift` and `bo-gap` — wave 2, batch 1, vital

You are a node author (worker) in a mathematical research project on convex roofs. Your node is
`bo-lift`, the exact part of step 4 of `NORTHSTAR.md` (the roof as a lowest-energy problem for
many bosons at fixed one-body density), with its example `bo-gap`. Vital (main line).

The advisor's ruling (`waves/wave-02.md`, "Rulings on wave 1", item 2): the theorem of step 4 is the
limit with its constant (nodes `bo-lastparticle`, `bo-twobody`, later). Exactness over mixtures of
condensates (this node, B4) is its lemma; the strict gap (B5, `bo-gap`) is the example that shows
the limit is needed.

**Statement target (plan `plan/plan.tex`, Line B, item B4, with B5).** Notation of the dictionary:
`\Gamma_N[\mu]`, marginals `\Gamma^{(k)}`, `H_N`, `\dG(W)`, `L_N^{\rm pol}`, polynomial cost of degree `k`.
1. For a cost `f` of degree `k` and every `N\ge k`: `\Gamma_N[\mu]^{(1)}=\int P\,d\mu` and
   `\Tr(H_N\Gamma_N[\mu])=\int f\,d\mu`; hence `\roof_f(\rho)` equals the least `\Tr(H_N\Gamma)` over
   mixtures of condensates `\Gamma=\Gamma_N[\mu]` with `\Gamma^{(1)}=\rho` (prior: Tóth–Moroder–Gühne
   2015 eq. (10), `refs/toth-2015-convex-roof-evaluation-1409.3806/`; read it and say exactly what is
   theirs).
2. Relaxation: `L_N^{\rm pol}\le L_{N+1}^{\rm pol}\le\roof_f` (partial trace argument; state that
   `H_{N+1}` and `H_N` are related by `\Tr(H_{N+1}\Gamma)=\Tr(H_N\Gamma^{(N)})`).
3. Dual and finite-`N` equality criterion: `L_N^{\rm pol}(f;\rho)=\max_W\{\Tr(W\rho)+\lambda_{\rm low}
   (H_N-\dG(W)/N)\}` (state the hypothesis under which there is no duality gap and the max is attained,
   e.g. `\rho` of full rank on `V`); and `L_N^{\rm pol}=\roof_f` iff some optimal witness `W` of the
   roof satisfies `H_N-\dG(W)/N\succeq e(W)` (operator inequality on `\Sym^NV`). Make "some" vs
   "every" precise. Explain in one sentence that `W` is a one-body external field (a chemical
   potential holding the one-body density at `\rho`).
4. **Second node `bo-gap`** in its own file `nodes/bo-gap.tex` (plan item B5): qubit, `f(P)=\Tr(ZP)^2`,
   `\rho=I/2`: `\roof_f=0`, and `L_N^{\rm pol}=-1/(N-1)` for even `N` (attained by the Dicke state
   with `N/2` bosons up) and `-1/N` for odd `N` (attained by the equal mixture of the two Dicke
   states nearest to half). So the bosonic minimum is strictly below the roof at every finite `N`.
   Explain physically in two sentences: correlated bosons that no common pure state can produce pay
   less. Prove both parities exactly (e.g. `H_N=(\dG(Z)^2-N)/(N(N-1))`), and check that the claimed
   optimisers satisfy the constraint `\Gamma^{(1)}=I/2`.

The note in the proposal: the "Gram certificate" (dag row `al-gram`) is merged into this node — the
matrix test of item 3 is that certificate. One remark suffices; say what it is.

You need: the fact that mixtures of condensates are exactly the bosonic states separable between
particles (plan B3; Lewin–Nam–Rougerie eq. (1.5) and Remark 2.1, `refs/lewin-2013-definetti-bosonic-1310.2200/`).
Use it only if your proof needs it; item 1 as stated does not.

**Drafted proofs** (unreviewed): `plan/drafts/astra-bosons.md` statements 3–5 and 8;
`plan/drafts/astra-formation.md` statement 3; `plan/drafts/astra-measures.md` statement 10;
`plan/drafts/muse-alt.md` S5–S6; verification `plan/drafts/neon-verify-1.md` V1. Council
corrections (`council/plan/LEDGER.md`): A2 and A2 (r2), M16 (odd `N` needs the mixture),
M7 (place against the symmetric-extension hierarchy; Navascués–Owari–Plenio is not on disk: do not cite it unless you fetch and read it).
You may cite node `fd-fock` (draft, being written in parallel) for the symbol map and node
`rf-duality` (draft, in parallel) for roof duality: state exactly which of their statements you use.

**Smallest-case check:** `bo-gap` exactly for `N\le 12` (exact rationals or sympy: minimise over
states on `\Sym^N\C^2` with one-body density `I/2` — the problem is small: diagonal in the Dicke
basis by symmetry, argue why, or solve the semidefinite programme numerically if you have a solver);
and item 3 on one qubit example where equality holds at finite `N` (e.g. an affine cost). Scripts in
`test/bo-lift/` and `test/bo-gap/`.

**Paths you may write:** `nodes/bo-lift.tex`, `nodes/bo-gap.tex`, `test/bo-lift/`, `test/bo-gap/`,
`scratch/bo-lift/`, `scratch/bo-gap/`, new folders under `refs/`.
