# Task: write node `fd-fock` — wave 2, batch 1, vital

You are a node author (worker) in a mathematical research project on convex roofs. Your node is
`fd-fock`: step 3 of `NORTHSTAR.md`, functions on pure states as observables of many bosons. It is
on the main line (vital).

**Statement target (plan `plan/plan.tex`, Section 2, Line B, item B1, "both forms"; and story §3).**
Setting: `V` of dimension `r`, `\nu` the invariant measure on pure states, `s_N(K)(z)=\bra{z;N}K\ket{z;N}`
(dictionary: Symbol, Condensate, Harmonics, Doubled modes, Toeplitz operator).
1. **Operator form.** `s_N` is a linear bijection from operators on `\Sym^NV` onto the polynomials
   of degree `\le N` in the entries of `P` (Hermitian operators ↔ real polynomials); the union over
   `N` is dense in the continuous functions in the uniform norm; its `L^2(\nu)` closure is
   `L^2(\nu)`; and `T_N/D_N` is the adjoint of `s_N` (Hilbert–Schmidt inner product on operators,
   `L^2(\nu)` on functions). State the inclusion `s_N(\cdot)` of degree `\le N` into degree `\le N+1`
   (the operator `K` on `\Sym^NV` and the operator on `\Sym^{N+1}V` with the same symbol).
2. **Vector form (step 3 with the modes doubled).** `L^2(\nu)\cong\bigoplus_\ell\{\psi\in\Sym^\ell V\otimes
   \Sym^\ell\bar V:(\sum_ia_ib_i)\psi=0\}` (charge zero, killed by the pair annihilator), where a
   vector of `\Sym^\ell V\otimes\Sym^\ell\bar V` is read as an operator `K` on `\Sym^\ell V`; for `K` in
   the kernel, `\norm{s_\ell(K)}^2_{L^2(\nu)}=c_\ell\Tr(K^\dagger K)` with `c_\ell=1/(D_{2\ell}\binom{2\ell}\ell)`;
   the kernel at level `\ell` is mapped by `s_\ell` onto the harmonics `\mathcal H_\ell`; the unitary
   is `(K_\ell)_\ell\mapsto\sum_\ell s_\ell(K_\ell)/\sqrt{c_\ell}`; without the factors it is not onto
   (the unit vectors `\ket{0^{\otimes\ell}}\bra{1^{\otimes\ell}}` give a uniformly convergent sum of
   symbols with no preimage of finite norm — check this example and state it correctly).
   Qubit check: `\ell=1`, `c_1=1/6`, `\int y_W^2d\nu=\Tr W^2/6` for traceless `W`.
   Explain in two sentences why charge zero: a Fock vector over `V` alone changes by `e^{\ii N\theta}`
   under `z\mapsto e^{\ii\theta}z`, which no function on rays sees.
3. **The uniform-norm statement that matters for roofs.** `|\roof_f-\roof_g|\le\norm{f-g}_\infty`
   (cite node `rf-duality`, which proves it; you may also prove it in one line), hence the roofs of
   continuous costs are uniform limits of roofs of symbols of `N`-boson operators. Say plainly that
   `L^2` is a weaker completion and does not control roofs (council finding A7), with a one-line
   example if you have one.
4. One more sentence of honest scope: a measure `\mu` gives the compatible family
   `\Gamma_N[\mu]`, one state per `N`, not one Fock-space state (council A7).

**Prior work, read locally and cite by number:** the vector form with the same constant is
Aschieri's thesis ch. 4, Props. 4–5, eqs. (2.12)–(2.16)
(`refs/aschieri-2025-sharp-quantization-thesis/`); the node's statement 2 is then an `input` with a
self-contained elementary proof here, and what is new is only the reading as particles and
antiparticles. Berezin transform eigenvalues: same source (dag row `in-berezin`). Say so plainly.

**Drafted proofs** (unreviewed): `plan/drafts/astra-bosons.md` statement 2 and its bridges;
`plan/drafts/muse-alt.md` S4; `plan/drafts/astra-symplectic.md` statement 14. Council corrections
(`council/plan/LEDGER.md`): C2, C10, A12 (round 3: the factor `1/\sqrt{c_\ell}`), A7, A17 (with the
dictionary's mode operators the pair annihilator is `\ell` times the partial trace; same kernel),
M12. Council scratch with numerical probes: `council/plan/round-1/scratch-opus/fock_vector_probe.py`.

**The Book standard.** The cleanest route is probably: the condensate expectation of `K` is
`\Tr(K P^{\otimes\ell})`; Schur's lemma / invariance gives `\int P^{\otimes\ell}\otimes P^{\otimes\ell}d\nu`
as a multiple of the symmetrizer on `2\ell` particles, which yields `c_\ell`. Keep it elementary: if
you use Schur's lemma or representation theory, state the one fact used, in linear-algebra terms.

**Smallest-case check:** qubit (`r=2`), exact (sympy or exact rationals): `c_\ell` for `\ell=1,2,3`
by integrating over the Bloch sphere; the bijection `s_N` (dimension count `D_N^2` = number of
polynomials of degree `\le N` in the Bloch vector, `(N+1)^2`); the adjoint relation; plus one
`r=3` case of `c_\ell`. Script in `test/fd-fock/`.

**Paths you may write:** `nodes/fd-fock.tex`, `test/fd-fock/`, `scratch/fd-fock/`, new folders under `refs/`.
