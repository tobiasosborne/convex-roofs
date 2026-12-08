# Review of rf-ratio — round 1
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: ACCEPT

Both statements are true as stated and proved by the proofs given. That includes the rank-deficient case
of Statement 2 and the claim that Statement 1 identifies every optimal law. I found no blocker and no
major issue. The minor fixes below are to be applied without another review.

## Blockers (the statement is false, or the proof has a gap with no visible repair)
None.

## Major issues (numbered; each: where, what is wrong or missing, what would fix it)
None.

## Minor issues and nits
1. **Statement 1, uniqueness (say it).** The statement says which rays carry an optimal law (the images of
   the eigenrays of `X`). It does not say which laws on those rays have mean `ρ`. By `fd-ensembles`
   Statement 3 (accepted), these are the images of the laws `ξ ∈ M(I_V/r)` carried by the eigenrays of `X`,
   that is, `ξ = Σ_λ (m_λ/r) ξ_λ` with `ξ_λ ∈ M(I_{V_λ}/m_λ)` for each eigenspace `V_λ` of dimension `m_λ`.
   In particular **the optimal law is unique exactly when `X` has simple spectrum**. This is one line and
   turns "identifies every optimal ensemble" into a complete description. I checked a degenerate case
   numerically (item 3 of Checked).
2. **Prior result: cite Yu's uniqueness paragraph.** Yu (2013) already remarks, in the paragraph after
   Eq. (12), that the minimal ensemble is unique "as long as … `Y_H` is non degenerated". His argument is
   informal and confined to `r`-element ensembles of the form (8). Name this paragraph in the remark on prior
   results. The node's contribution is then: every law (not only `r`-atom ones), the full contact set, and
   general `C > 0`.
3. **Statement 2, make the support convention explicit in the statement.** The proof is right: on a ray of
   `V` the ambient variance uses `B = ΠA²Π`, and `ΠA²Π ≠ (ΠAΠ)²`. The difference
   `ΠA(I−Π)AΠ` produces the terms `s_a|A_ab|²` with `s_a > 0 = s_b`. One sentence in the statement would
   prevent the natural misreading "the variance of the compressed observable". For example: "transitions into
   `ker ρ` count: `B = ΠA²Π`, not `(ΠAΠ)²`." The misreading gives a different and wrong number: in my three
   rank-2-in-`C³` tests it gave 0.165, 0.159 and 0.016, where the true roofs are 1.402, 0.845 and 0.678.
4. **Statement 2, step ⟨1⟩2.** When `s_a = s_b = 0` the SLD equation leaves `L_ab` free. Add that
   `Tr(ρL²)` does not depend on this choice, because those entries carry weight `s_a = 0`. Otherwise the
   dictionary's `F_Q` is not visibly well defined for singular `ρ`.
5. **Dependence on `rf-duality` is only nominal.** The QED step proves the optimality criterion directly:
   `∫f dμ − Tr(Wρ) = ∫(f − y_W) dμ ≥ 0`, with equality iff `f = y_W` μ-almost surely. Attainment is also
   shown directly. Say so, and cite `rf-duality` only in the closing remark. The node then rests only on
   `fd-ensembles` (accepted) and need not wait for `rf-duality`, which is still a draft. Step ⟨1⟩3 does not
   need `fd-ensembles` either: the two-line sum `Σ p_i F_ρ(P_{u_i}) = √ρ(Σ P_{u_i})√ρ = ρ` is the proof.
6. **Notation clash.** The dictionary reserves `X, Y, Z` for the Pauli matrices. Here `X` is the solution
   matrix, and the opening example needs `σ_x` to avoid a collision. Moreover `rf-flat` uses `X` for the
   logical Pauli. Rename the solution, for example `M`, or add it to the proposed dictionary entries as a
   declared local clash.
7. **Step ⟨1⟩1 title.** "All denominators in the two scalar divisions are positive" is vague. Write
   "`y_C > 0` on rays, `D ≥ λ_low(C)λ_min I_V`, and `DX + XD = 2E` has the unique solution
   `X_ij = 2E_ij/(d_i + d_j)`".
8. **Novelty sentence.** "The square … treats a positive denominator" is the actual new content, beyond Yu
   and beyond `refs/toth-2021-uncertainty-convex-decompositions-2109.06893` (its Eq. (16) restates Yu). Say plainly that general
   `C > 0` is new as far as `refs/` shows, and that its closest prior is Yu.

## The two standards
**Elementary.** Passes. `DX + XD = 2E` is solved entrywise on the spot (no Sylvester or Lyapunov
vocabulary). The ray map, witness, contact, variance and SLD are dictionary entries. "Eigenray" is
self-explanatory. There are no undefined notions.

**From the Book.** The pointwise square `f − y_W = min_t ‖D^{1/2}(X − t)ρ^{-1/2}z‖²` is the right proof:
two lines give the lower bound, the witness and the whole contact set. Two suggestions for the remark
"Is this the natural form?", which at present restates what the proof does rather than what a better
formulation would be:
- **The structural reason.** `f(P) = min_t y_{B − 2tA + t²C}(P)` is the lower envelope of a pencil of
  symbols that is quadratic in one real parameter. That is why the roof is a quadratic problem in one
  operator, and it is the natural seed for `rf-class`.
- **The measurement view, a second proof of the same length that uses the thesis.** By `fd-ensembles`
  Statement 1, a law of mean `ρ` is a rank-one measurement `M`. Labelling each ray by its optimal `t` gives
  a measurement `N` on the real line. Then
  `∫f dμ = Tr ρB − 2Tr(TE) + Tr(DS)`, with `T = ∫t dN` and `S = ∫t² dN ≥ T²`. Hence
  `∫f dμ ≥ Tr ρB − Tr(DX²) + Tr(D(T − X)²)`, with equality iff `N` is the spectral measure of `X`. This is the
  estimation-theory origin of `F_Q`: the optimal ensemble *is* the optimal estimator's measurement. It
  deserves a sentence in the remark.

## Checked (what you verified and how, including numbers and commands)
- **Every step by hand.**
  - The completed square: `v*(X−t)D(X−t)v = v*XDXv − 2t·y_A + t²·y_C` with `v = ρ^{-1/2}z`.
  - The witness: `W = B − ρ^{-1/2}XDXρ^{-1/2}` and `Tr(Wρ) = Tr ρB − Tr DX²`.
  - The contacts: `Xv = tv` iff `P_z = F_ρ(P_u)`, and the masses `p_i = ⟨u_i|ρ|u_i⟩ ≥ λ_min`.
  - The qubit example: `X = √(1−s²)σ_x`, contacts at `(±√(1−s²), 0, s)`, roof `s²`.
  - Pure north pole: roof 1 and `F_Q = 4`.
  - Statement 2 coefficients: `(s_a+s_b)/2 − 2s_as_b/(s_a+s_b) = (s_a−s_b)²/(2(s_a+s_b))`. The cross
    terms with `s_b = 0` give `s_a|A_ab|²` on both sides.
  - The SLD entries: `L_ab = 2i(s_a−s_b)A_ab/(s_a+s_b)` solves `½(ρL+Lρ) = −i[A,ρ]` in the dictionary
    convention, and `Tr ρL² = 2Σ(s_a−s_b)²|A_ab|²/(s_a+s_b)`.
- **Yu 2013 (local copy).** Eq. (1) is `F = 2Σ(λ_a−λ_b)²/(λ_a+λ_b)|H_ab|² = 4I`. Eq. (4) is `min = F/4`.
  Eq. (6) is `Y_H`, the node's `X` for `C = I`. Eq. (8) is the ensemble `|U_k⟩ ∝ √ρ|y_k⟩`, the node's
  `F_ρ(P_{u_k})`. Yu's `I = Tr ρH² − Tr Z_H²` (after Eq. (6)) includes the kernel transitions in
  `Tr ρH²`, so his convention agrees with the node and the dictionary. Citations by number: correct.
- **Author's script.** `bin/light -- .venv/bin/python test/rf-ratio/check_rf-ratio.py` (5 s) reproduces every
  number in the node:
  - grid excesses 2.135e-4, 2.762e-5, 8.590e-5;
  - qutrit errors 9.087e-16, 8.882e-16, 2.665e-15;
  - least slacks 6.102e-5 and 3.508e-3;
  - SLD error 1.277e-15 over 10 cases.
- **Reviewer script.** `bin/light -- .venv/bin/python scratch/review-rf-ratio/ratio_review.py` (seed 12345).
  It solves `DX + XD = 2E` by a Kronecker linear solve, independently of the entrywise formula.
  1. Brute-force minimisation over ensembles, `r² + 2` labels, unitary freedom, 6 BFGS starts. For 3 qubits
     and 3 qutrits with random `A, B` and `C > 0` it matched the formula to within 2.7e-14, never below it.
     The values range over +1.13 … −5.61.
  2. On 20 000 random rays per case: `min(f − y_W) ≥ 8.9e-6`, and the identity
     `f − y_W = min_t ‖…‖²` holds to 2.8e-14.
  3. Qutrit with `X` built to have a doubly degenerate eigenvalue. A law from a rotated eigenbasis, and a
     5-atom law with `(u_1 ± u_2)/√2, (u_1 ± iu_2)/√2` in the degenerate block, both have mean `ρ` (error
     2e-16) and cost equal to the formula (error 3e-16). This confirms "every ray in an eigenspace of
     dimension greater than one".
  4. Rank 2 inside `C³` with an ambient `A`. Brute force, the node's `ΠA²Π` formula, the explicit sum and
     `F_Q/4` (Kronecker least squares for `L`) agree to 1e-10: 1.4019278360, 0.8447284847, 0.6776515836.
     The variant without kernel transitions gives 0.165, 0.159, 0.016 (minor 3).
