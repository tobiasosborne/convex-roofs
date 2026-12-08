# Task: write node `bo-schur` — wave 2, batch 2

You are a node author (worker) in a mathematical research project on convex roofs. Your node is
`bo-schur`: the measured observable whose condensate expectation is (up to `O(\log N/N)`) the
entanglement entropy. It feeds the main-line node `bo-formation` (entanglement of formation as a
many-boson minimum).

**Statement target (plan `plan/plan.tex`, Line C, item C1; dictionary: Schur sectors, Schur yield
`C_N`, `M_N`, `\delta_N^S`, Bipartite orbitals).**
1. On a condensate `\ket{z;N}` of a bipartite orbital `z` with reduced state `\sigma=ZZ^\dagger`:
   `0\le S(\sigma)-\bra{z;N}M_N\ket{z;N}\le\delta_N^S\le N^{-1}\log_2\binom{N+d_A^2-1}N` (check this last
   inequality and the definition of `\delta_N^S`; state the bound you prove with its exact constant).
   Physical reading, in two sentences: if Alice measures the permutation type `\lambda` of her `N`
   halves, she and Bob share a maximally entangled state of Schmidt rank `f^\lambda` (Matsumoto–Hayashi
   Lemma 1, `refs/matsumoto-2005-universal-concentration-quant-ph-0509140/`; read it; it gives the
   structure only, the yield bound is to be proved here; note their eq. (3) has `a^2+2a`, not `a^2+a`).
2. Superadditivity: `C_{k+l}\succeq C_k\otimes I+I\otimes C_l` as operators on Alice's labelled
   particles (`A^{\otimes(k+l)}`, with Bob's identity), hence in expectation on bosonic states (the
   operators do not preserve the bosonic subspace — say exactly what "hence" means). Consequence:
   `N\,L_N^S` is superadditive; `L_{2N}^S\ge L_N^S`.
3. Upper bound `L_N^S(\rho)\le\EF(\rho)` for every `N` (from 1 and the lift of an optimal ensemble;
   attainment of `\EF` is node `rf-duality`).
Define every representation-theoretic notion used (Young diagram, `f^\lambda`, the decomposition of
`A^{\otimes N}`) in elementary terms, with `N=2` as the example (symmetric and antisymmetric
subspaces); state the one fact from representation theory you use (Schur–Weyl duality), with a
local citation if you cite it.

**Drafted proofs** (unreviewed): `plan/drafts/astra-formation.md` statements 4–6;
`plan/drafts/astra-bosons.md` statements 11–12 (step ⟨1⟩1 of 12 is superadditivity);
`plan/drafts/astra-symplectic.md` statement 8. Council corrections (`council/plan/LEDGER.md`): M2
(superadditivity is an operator inequality on labelled particles, expectation on bosons), C8 (M–H
Lemma 1 gives the structure only).

**Smallest-case check:** two qubits (`d_A=d_B=2`), `N\le6`: build `C_N` explicitly (Young
projectors on `(\C^2)^{\otimes N}`), check 1 on random (seeded) orbitals and on a Bell state and a
product state, check 2 for `k,l\le3` (least eigenvalue of the difference, exact or to `10^{-10}`).
Script in `test/bo-schur/`.

**Paths you may write:** `nodes/bo-schur.tex`, `test/bo-schur/`, `scratch/bo-schur/`, new folders under `refs/`.
