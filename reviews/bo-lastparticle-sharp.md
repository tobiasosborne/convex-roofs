# Review of bo-lastparticle-sharp — round 1
Reviewer: Claude Opus 5.5
Verdict: (provisional) ACCEPT, only minor issues found so far — see "Unfinished"

## Unfinished
Stopped by the orchestrator (wave paused) at about 11:50Z. What is missing:
- My exact-rational check of the balanced qubit Dicke states (all k ≤ N ≤ 30, including k = N−1, N),
  unbalanced qubit Dicke states, and qutrit occupations
  (`scratch/review-bo-lastparticle-sharp/exact_dicke.py`) was killed before it wrote output.
  The k = 2 value 2N/(N²−1) and the k = N lower bound were checked **by hand only** (below).
- The labelled-space check of each proof step (`labelled_steps.py`: H_z C_k = L_z C_1, Tr Z = m,
  Z ≥ m²Γ^(k), Z = c∫L_z S L_z†, Ω ≥ B/(1+d), step 4 bound) was killed before output. Every step was
  checked by hand (below); the numerical confirmation is missing.
- The general quadrature sweep (`quad_general.py`) finished qubit N = 2–6 and part of N = 8 only (no
  qutrit rows); the adversarial search (`adversary.py`) finished 8 of 9 cases (qutrit N = 4 missing).
- Not done: reading the Chiribella reference for the remark; the session comparison.
A round-1 verdict should be confirmed by rerunning the three scripts (each under `bin/light`).

## Blockers
None found.

## Major issues
None found so far.

## Minor issues and nits
1. **The bound before simplification is the natural statement and needs no case split.** Step ⟨1⟩3
   gives Γ^(k) ≤ Ω/m and B ≤ (1+d)Ω, all of trace one. Hence for every k, with no restriction on u,
   e_k ≤ 2·max{1/m − 1, (k−1)θ_N} + √(2k(k−1))·θ_N, m = (D_{N−k}/D_N)(1+(r−1)k/N) (m ≤ 1 since
   Tr Z = m and Z ≥ m²Γ^(k)). The step "u ≤ 3/5" is then only needed for the simplified form. At r = 2,
   k = 2 this gives 4/(N+1), against 2N/(N²−1) for the balanced qubit (factor ≈ 2) and 2(2+√2)/N in
   \eqref{eq:bolp-sharp}. State it (in the statement or the remark) and use it for b in the energy bound.
2. Step ⟨1⟩2, "inserts Q on N−1 slots on the left of Γ": say that by cyclicity of the partial trace in
   the traced slots R_z = Tr_{N−k}[(I^{⊗k}⊗Q^{⊗(N−k)})Γ]; otherwise the move of the traced-slot Q's
   from the right to the left is silent.
3. Final step: ∏(1−x_j) ≥ 1−Σx_j needs x_j ∈ [0,1] (true since k ≤ N); say so in one clause.
4. Remark "natural form": "This tends to zero, since … equals ∏(1−1/(2j))" — add "and Σ1/(2j)
   diverges". Also note that this lower example lives at u = 1, where min{2, 2u} is the trivial cap; it
   shows C ≥ 2 for the form min{2, C u} but says nothing in the regime u < 2−√2. There the largest
   observed ratio N e_k/((r−1)k) is ≈ 1.08 (author's CSV: balanced Dicke N = 12, k = 7; my adversarial
   search: ≤ 1.067 for qubits, N ≤ 10). Say this; it is the informative number.
5. Check paragraph: the reported maxima 1.843 (qubit Haar, N = k = 30) and 0.991 (qutrit, k = 29) lie
   at u ≥ 1, where the bound is the cap 2. Report also the maximum over u < 2−√2 (1.077 for r = 2,
   0.789 for r = 3 from the same CSV).
6. Comparison with `bo-twobody`: compare at every even N, not only N = 2: the balanced qubit gives
   e_2 = 2N/(N²−1), ratio 2N/(N+1) → 2 to the closest-ensemble radius 1/(N−1). Also say that the
   r-dependence here is (r−1) against √(r−1) there; whether last-particle rounding itself needs (r−1)
   at k = 2 is open.
7. Merge: the accepted energy statement says "at k = N only \eqref{eq:bolp-growing} is available", the
   closest-prior remark says the bounds are "of order k²/N or √(k/N)", and the accepted "natural form"
   remark poses e_k ≤ C rk/N as open; all three must be updated when merged. The label
   "Statement 4" does not match the node's numbering. dag row of bo-lastparticle to be updated.

## The two standards
Elementary: yes. H_z, L_z, matrix order, trace norm of a positive matrix are defined on the spot or
in the dictionary; the dimension formula, condensates, the distance of pure states are dictionary
entries. Not defined on the spot: "measurable" pure decomposition (inherited from the accepted node,
acceptable); the product inequality ∏(1−x_j) ≥ 1−Σx_j (elementary, one clause).
From the Book: the proof is short and the idea (one positive Ω dominating both the marginal and the
average built from the reported ray, then a union bound over pairs) is the right one. I would state
the unsimplified bound of minor 1, which removes the u ≤ 3/5 case split, and phrase the comparison
step as a one-line lemma: two states both ≤ tΩ, Ω a state, are at trace distance ≤ 2(t−1).

## Checked
- **Every step by hand.** Step 1: H_z = Σ_i I_iQ_{≠i} − (k−1)Q^{⊗k} is the projector (orthogonal
  summands); H_zC_k(z) = L_zC_1(z) with a = ⟨z;N|Ψ⟩ ✓. Step 2: D_{N−k}∫H_zR_z dν = mΓ^(k) with
  m = kc − (k−1)D_{N−k}/D_N = (D_{N−k}/D_N)(1+u) (using D_N/D_{N−1} = (N+r−1)/N) ✓; Tr Z = m ✓;
  Z − m²Γ^(k) = D_{N−k}∫(H−m)R(H−m) ≥ 0 ✓. Step 3: Z = c E[L_zP_wL_z†] for every decomposition with
  conditional mean S(z)/p(z) ✓ (only the conditional mean is used, so the claim "every measurable
  decomposition" holds); ‖L_zw‖² = s + k(1−s) ✓; m = c(1+(k−1)θ_N) — verified independently:
  (1−θ_N)(1+u) = (N+k(r−1))/(N+r−1) = 1+(k−1)θ_N ✓. Step 4: ⟨w^{⊗k}, L_zw⟩ = ā^{k−1}‖L_zw‖², overlap
  s^{k−1}(s+k(1−s)), union bound over pairs, √(2k(k−1))θ_N ≤ √2·u ✓. Final: D_{N−k}/D_N =
  ∏(1−k/(N+j)) ≥ 1−u ✓; 1−u² ≥ 1/(1+u) iff u+u² ≤ 1 ✓ for u ≤ 2−√2; d ≤ u ✓; both differences
  positive of trace u ⇒ 2u ✓; total (2+√2)u ✓. k = N (C_N = identity, D_0 = 1) is covered ✓.
- **Lower example** by hand: ⟨a,a|Γ_N[μ]|a,a⟩ ≤ C(N,a)max x^a(1−x)^a = C(N,N/2)2^{−N}; test operator
  2P−I gives e_N ≥ 2(1−C(N,N/2)2^{−N}) for every mixture of condensates ✓; C(2a,a)4^{−a} = ∏(1−1/(2j)) ✓.
- **k = 2 balanced qubit** by hand (my derivation: w ∝ (z̄₁,z̄₀), x ~ Beta(a,a)): lift entries
  (a+1)/(2(2a+1)), a/(2a+1); marginal (a−1)/(2(2a−1)), a/(2a−1); e_2 = 4a/(4a²−1) = 2N/(N²−1) ✓
  (author's value). N = 2: 4/3 ✓ (opening pair, I/3 lift).
- **Author's script** rerun on a copy writing to scratch (34 s): data rows identical to
  `runs/bo-lastparticle/sharp_k.csv` (diff empty); 1572 comparisons; maxima 1.842548936 and
  0.991117836 as in the Check paragraph; max e_1 = 2.1e−14; refinement 1.49e−5.
- **My quadrature** (`quad_general.py`, own occupation-basis code; decompositions: the node's per-vector
  rays, eigenvectors of S(z), λ_min·I spread uniformly, and a "tilted" two-point decomposition far
  from b): qubit N = 2–6 random pure and rank-3 mixed inputs, all k ≤ N including k = N−1, N: no
  violation; E(1−s) − θ_N ≤ 3e−16 for every decomposition; e_1 ≤ 1e−15. Example N = 6 pure:
  e = 0.191, 0.335, 0.527, 0.755, 1.129 for k = 2..6 against bounds 1.138, 1.707, 2, 2, 2.
- **Adversarial search** (`adversary.py`, Powell/Nelder–Mead over pure qubit states, fine-grid
  re-evaluation): max N e_k/((r−1)k) = 1.0667 (N=4,k=2; balanced Dicke), 1.0286 (6,2), 0.9615 (6,3),
  1.0159 (8,2), 1.0590 (8,4), 1.0101 (10,2), 1.0538 (10,5); qutrit N = 3, k = 2: 0.778. No state near
  the coefficient 2+√2; the balanced Dicke state is the k = 2 maximiser found (ratio N²/(N²−1)).
