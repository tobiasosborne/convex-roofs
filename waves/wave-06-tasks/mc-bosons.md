# Task: author `mc-bosons` (wave 6)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md`.

You are the author (GPT-6.2 Astra). Node: `nodes/mc-bosons.md`. Other authors are writing
`mc-ladder` (setup, identity (I), free part, binding energy) and `mc-meanfield` now; use the
brief's notation and cite them for those items. Your subject: the many-copy problem as a Bose
system on a lattice, with two numbers: `N` particles (`ħ = 1/N`) and `n` sites (volume).

What is wanted, as numbered statements with structured proofs:

1. **Two systems, one inside the other.** The array of `N × n` systems `V`, rows = particles,
   columns = sites. `Sym^N(V^{⊗n})` (symmetric under permutations of whole rows; each boson is a
   chain; `r^n` modes) contains `Sym^N(V)^{⊗n}` (symmetric under permutations within each column
   separately; `N` bosons at each site; `n·r` modes; the Fock space of an ordinary lattice Bose
   field restricted to `N` particles per site). Prove the inclusion, give both dimensions, say
   when they agree, identify which condensates `Ψ^{⊗N}` lie in the smaller space (the product
   `Ψ`), and what the smaller space is in terms of creation operators `a†_{j,α}` (site `j`, mode
   `α`).
2. **The site-wise level.** With `M_N` the yield observable of `bo-schur` for Alice's space `A^n`:
   the least mean of `M_N` over states of `Sym^N(V)^{⊗n}` whose one-row reduced state is `ρ^{⊗n}`.
   The advisor expects it to tend to `n·E_F(ρ)` as `N → ∞` at fixed `n` (the lattice-field sector
   computes formation; mean field), by a several-site form of the last-particle rounding of
   `bo-lastparticle` giving mixtures of product condensates. Prove it with an explicit rate, or
   find what is true. Compare with the full level `L_N^S(ρ^{⊗n}) → F_n(ρ)` (`bo-formation`).
   Does the rate in the smaller space avoid the exponential number of bosons of `bo-limits`
   (the one-particle dimension is `n·r`-like, not `r^n`; but the observable `M_N` still reads
   `A^n`: say which wins)? If the natural observable for the smaller space is instead the sum of
   the site yields `Σ_j M_N^{(A_j)}`, treat that too: its level, its limit, its rate.
3. **The interaction as an operator.** For two sites: compare the yield observable of `A_1 A_2`
   with the sum of those of `A_1` and of `A_2`, as operators on `(A_1 ⊗ A_2)^{⊗N}`: an operator
   form of `S(A_1A_2) ≤ S(A_1) + S(A_2)` with an explicit error (the permutation types of the pair
   that occur inside given types of the two sites: Kronecker coefficients; read
   `refs/christandl-2004-spectra-quant-ph-0409016`, `refs/christandl-2014-marginal-distributions-1204.0741`,
   `refs/keyl-2001-spectrum-quant-ph-0102027`). Define the interaction operator
   `Σ_j M_N^{(A_j)} − M_N^{(A^n)}`; show its mean on a condensate `Ψ^{⊗N}` is `T(Ψ)/N`-normalised
   as appropriate, up to an explicit error; say whether it is positive as an operator on the
   relevant space, up to that error.
4. **The classical field.** The limit `N → ∞` of the site-wise system: classical configurations
   `(CP^{r−1})^n`, one pure state per site; condensate (coherent-state) expectation values;
   `bo-hbar` is a draft, so prove what you use or cite `fd-fock`. The name in the literature (the
   `CP^{r−1}` model on a lattice, large-spin limit) once, in passing. On the complete graph the
   sites have no geometry: say what that does to the classical problem (it is solved by one site).
5. **Volume against `ħ`.** `bo-limits` (accepted; read its five statements) restated in this
   language: classical limit first, then volume, gives `E_C`; volume first gives zero; the
   double-scaling parameter `γ = lim log₂N / n` and the proved crossover for pure states;
   the open least exponent. What the site-wise system changes here, if anything.
6. "On the circle" (two modes per site, real amplitudes; small `N`, `n = 2` computed exactly),
   "Is this the natural form?", and the other closing sections.

Code for the small exact cases (`src/mc-bosons/`, `test/mc-bosons/`, `runs/mc-bosons/`): the two
spaces and both levels at `n = 2`, `N ≤ 4` or what fits, for the house family and one non-additive
candidate of your choice; the operator comparison of Statement 3 at small `N`.

Read: `nodes/bo-schur.tex`, `nodes/bo-formation.tex`, `nodes/bo-lastparticle.tex`,
`nodes/bo-lastparticle-sharp.tex`, `nodes/bo-limits.tex`, `nodes/bo-lift.tex` (statements),
`nodes/fd-fock.tex`, `nodes/rb-bosons.md`, `nodes/sh-reference.md` (its section on the auxiliary
Bose system).

May write: `nodes/mc-bosons.md`, `src/mc-bosons/`, `test/mc-bosons/`, `runs/mc-bosons/`,
`scratch/mc-bosons/`, new folders under `refs/`. Nothing else.

Reply as `_common.md` says.
