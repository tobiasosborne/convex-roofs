# Task: author `mc-meanfield` (wave 6, vital)

Read `waves/wave-06-tasks/_common.md` first and follow it. Then `waves/wave-06.md`.

You are the author (GPT-6.2 Astra). Node: `nodes/mc-meanfield.md`. Another author is writing
`nodes/mc-ladder.md` now (setup, identity (I), the free part, the binding energy `b`); use the
brief's notation and cite `mc-ladder` for those items without re-proving them. Your subject is
the user's conjecture: **"Hastings' counterexample could be interpreted as saying that the large-N
limit is not mean field (for certain systems)"**, made exact.

What is wanted, as numbered statements with structured proofs:

1. **Mean field on a complete graph, the theorem.** Elementary statement and full proof with an
   explicit error: for `n` sites with a fixed finite-dimensional site space and an energy that is
   the average over all `k`-subsets of sites of one fixed `k`-site observable (and the same with a
   constraint fixing the one-site state), the least energy per site over all states tends to the
   least over product states `σ^{⊗n}`, at an explicit rate. Proof from a finite de Finetti theorem
   read locally (`refs/christandl-2006-one-and-a-half-finetti-quant-ph-0602130`,
   `refs/diaconis-1980-finite-exchangeable`, `refs/lewin-2013-definetti-bosonic-1310.2200`,
   `refs/brandao-2012-local-definetti-1210.6367`). Prior work: fetch and read Raggio–Werner 1989
   (Helv. Phys. Acta 62, 980; on e-periodica) and Fannes–Spohn–Verbeure 1980 (J. Math. Phys. 21,
   355) if they can be had; say exactly what they prove and that our statement is theirs in
   elementary dress, or say they could not be fetched.
2. **Our cost in that frame, and the hypothesis that breaks.** Write the many-copy problem as a
   variational problem on `n` sites (with the `N`-boson lift of `bo-formation` if that is what
   makes the energy linear in the state: say which symmetric groups act and on what). Show which
   hypothesis of Statement 1 fails for the interaction `−T` and that it cannot be repaired: give
   a family of ladder states whose `k`-site reduced states on Alice's leg are within `ε` of
   product for every fixed `k`, while `T ≥ c·n` (quantified; random states of a subspace are the
   obvious candidate). Then the positive side: which truncations of `T` (its two-site part
   `Σ_{i<j} I(A_i : A_j)` suitably normalised, or its `k`-site parts) do satisfy the hypothesis,
   and what the mean-field value of the truncated problem is. Is there an honest sense in which
   binding needs correlations of unbounded order?
3. **The exact failure.** Read `refs/hastings-2008-superadditivity-0809.3972` (Thm. 1) and
   `refs/shor-2003-additivity-quant-ph-0305035` (Thm. 1) locally; fetch and read
   Matsumoto–Shimono–Winter (quant-ph/0206148 is local: check it is the right paper),
   Fukuda–King–Moser 0905.3697, Brandão–Horodecki 0907.3210, Aubrun–Szarek–Werner 1003.4925.
   State with constants: there is a state `ω` of some `A ⊗ B` with `b_2(ω) > 0`, hence `b(ω) > 0`
   (the flag construction of `nodes/sh-reference.md`, re-derived in full with every step named:
   it is used in an accepted node but deserves its own proof here). What the literature gives on
   the size of the system and of `Δ` (dimensions, the order of magnitude of the violation; that
   the proof is probabilistic and no explicit example is known: check each of these claims
   against the sources). So: on a complete graph of sites, with the on-site term solved exactly
   by one site, the true energy density is strictly below the mean-field one.
4. **When mean field is exact.** The known cases of additivity of the entanglement of formation
   re-derived, where possible, as "no binding possible" in the language of `mc-ladder` (the
   inequality on `T` against the on-site penalty that each case amounts to): supports whose
   partial trace is entanglement-breaking (`refs/vidal-2001-entanglement-cost-mixed-quant-ph-0112131`),
   and whatever else can be fetched and read (Shor 2002 entanglement-breaking channels; King 2002
   unital qubit channels; Yura 2003 antisymmetric states; Matsumoto–Yura 2004). Is there one
   criterion on the pair (support, cost) that covers them? State the best you can prove, and what
   stays a list.
5. **Vector against matrix: judge the lead.** In large-`N` physics, models whose variables are
   vectors have a classical limit on a space of pure states (our `N`-boson picture; Yaffe 1982,
   "Large N limits as classical mechanics", if it can be fetched), and matrix models do not have
   a product-state limit. Hastings' violating input is the maximally entangled state between a
   random-unitary channel and its complex conjugate, invariant under `U ⊗ Ū`. In our `fd-fock`
   the functions on pure states are bosons of two kinds, one for the ket and one for the bra,
   with no pair that can annihilate. Is there a theorem here, an analogy, or nothing? One page,
   honest. Do not stretch.
6. "On the circle" (what Statements 1–4 say for real states on span{00, 11}, where mean field is
   exact), "Is this the natural form?", and the other closing sections.

Small checks in code where a statement can be tested (`src/mc-meanfield/`, `test/mc-meanfield/`,
`runs/mc-meanfield/`): Statement 1's rate on a pair interaction; the family of Statement 2.

Read: `nodes/sh-reference.md`, `nodes/sh-reference.tex`, `nodes/bo-formation.tex`,
`nodes/bo-lastparticle.tex` (statements), `nodes/bo-limits.tex` (statements), `nodes/fd-fock.tex`
(statements), `dag.md` rows `in-definetti`, `in-ecost`, `in-msw`.

May write: `nodes/mc-meanfield.md`, `src/mc-meanfield/`, `test/mc-meanfield/`,
`runs/mc-meanfield/`, `scratch/mc-meanfield/`, new folders under `refs/`. Nothing else.

Reply as `_common.md` says.
