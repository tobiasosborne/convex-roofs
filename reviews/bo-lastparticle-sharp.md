# Review of bo-lastparticle-sharp — round 1
Reviewer: Claude Opus 5.5 (round 1 begun by one Opus in wave 3, stopped; finished by a second Opus
in wave 5, who re-derived every step and reran every check. Marks: **[both]** = found by the first
reviewer and confirmed independently by the second; **[2nd]** = new in wave 5.)
Verdict: ACCEPT

The statement `e_1 = 0`, `e_k ≤ min{2, (2+√2)(r−1)k/N}` for all `1 ≤ k ≤ N`, for every measurable
pure decomposition of the conditional one-particle state, with no `λ_min`, is true, and the proof
is complete. Only minor issues and nits remain; they are to be applied when the fragment is merged
into `nodes/bo-lastparticle.tex`.

## Blockers
None.

## Major issues
None.

## Minor issues and nits
0. **[2nd] No paragraph "On the circle" (wave-5 requirement).** The author should add it. Suggested
   content, all checked by the second reviewer (`compare_circle.out`):
   *On the circle.* `rb-bosons` Statement 8 applies `bo-lastparticle` Statements 1 and 3 at `r = 2` and
   gets the error `ε_{N,k}` (three entries, the largest of order `k²/N`). With this fragment it can
   take `min{2, (2+√2)k/N}` instead. That value is never larger than `ε_{N,k}`: checked for all
   `2 ≤ k ≤ N ≤ 2000`. Example: `N = 100`, `k = 2`, 0.068 against 0.201. So the gap bound of
   Statement 8, for the harmonic and square extensions, becomes `½·min{2,(2+√2)k/N}·(λ_max − λ_min)(K_k)`.
   That is `O(k/N)` uniformly in `k ≤ N`, where Statement 8 says `O(1/N)` at fixed `k`. Two cautions
   belong in the paragraph. (a) The rounding law lives on the **sphere**, not the circle. A real input
   gives complex conditional vectors `v(z)`, because `z` ranges over all complex rays. (b) The sharpened
   bound **cannot** hold for circle laws. Statement 8's real state `½((|+⟩⟨+|)^{⊗N} + (|−⟩⟨−|)^{⊗N})`
   has `‖Γ^(2) − Γ_2[μ]‖_1 ≥ 1` for every circle law `μ` of mean `I/2`. Yet `(2+√2)·2/N < 1` once `N ≥ 7`.
   So on the circle the sharpening improves only the cost-transfer route (Statement 8, step 3), not
   rounding by real condensates. No `qb-*` node on two-mode bosons exists yet (`qb-bosons` is planned
   in wave 5), so there is no sphere node to cite. At `r = 2` the fragment *is* the sphere statement.
1. **[both] The bound before simplification is the natural statement and needs no case split.**
   Step ⟨1⟩3 gives `Γ^(k) ≤ Ω/m` and `B ≤ (1+d)Ω`, all three of trace one. Hence for every `k`, with
   no restriction on `u`,
   `e_k ≤ 2·max{1/m − 1, (k−1)θ_N} + √(2k(k−1))·θ_N`, with `m = (D_{N−k}/D_N)(1 + (r−1)k/N)`.
   The condition `u ≤ 3/5` is needed only for the simplified form. At `r = 2`, `k = 2` this is
   `1/m − 1 = 2/(N²+N−2) < d = 1/(N+1)`, so the bound is `4/(N+1)`. The balanced qubit has
   `2N/(N²−1)`, a factor of about 2 smaller, and the statement itself gives `2(2+√2)/N`. On every case
   tested (`N < 400`, `r ∈ {2,3,5}`) the unsimplified bound is at most the stated one. Example:
   `N = 100`, `k = 3`, `r = 2`: 0.074 against 0.102. State it in the statement or the remark, and
   allow it as `b` in the energy bound.
2. **[both] Step ⟨1⟩2, "inserts Q on N−1 slots on the left of Γ".** Say why: cycling inside the
   partial trace gives `R_z = Tr_{N−k}[(I^{⊗k} ⊗ Q^{⊗(N−k)}) Γ]`. Otherwise the move of the
   traced-slot `Q`s from the right of `Γ` to its left is silent.
3. **[both] Final step.** `∏(1 − x_j) ≥ 1 − Σ x_j` needs `x_j ∈ [0, 1]`, which holds since `k ≤ N`.
   Say so in one clause.
4. **[both] Remark "Is this the natural form?".** In "this tends to zero, since … equals
   `∏(1 − 1/(2j))`", add "and `Σ 1/(2j)` diverges". Also say that the lower example lives at
   `u = 1`, where `min{2, Cu}` is already the cap. It shows `C ≥ 2` for the form `min{2, Cu}`. It
   says nothing in the regime `u < 2 − √2`, where the statement has content. There the largest
   `N e_k/((r−1)k)` found is 1.077, for the balanced qubit at `N = 12`, `k = 7` (exact rational,
   `regime.out`; same value in the author's CSV). An adversarial search over pure qubit states,
   `N ≤ 10`, found at most 1.067. That is the informative number, and the remark should give it.
5. **[both] Check paragraph.** The reported maxima 1.843 (qubit Haar, `N = k = 30`) and 0.991
   (qutrit, `k = 29`) lie at `u ≥ 1`, where the bound is the cap 2. Also report the maximum over
   `u < 2 − √2` from the same CSV: 1.077 for `r = 2`, 0.789 for `r = 3`.
6. **[both] Comparison with `bo-twobody`.** Compare at every even `N`, not only `N = 2`. The balanced
   qubit gives `e_2 = 2N/(N²−1)`, so the ratio to the closest-ensemble radius `1/(N−1)` is
   `2N/(N+1) → 2`. Also say that the `r`-dependence here is `(r−1)`, against `√(r−1)` there. Whether
   last-particle rounding itself needs `(r−1)` at `k = 2` is open.
7. **[both] Merge.** Three passages of the accepted node must be updated when the fragment is merged:
   - the energy statement says "at `k = N` only \eqref{eq:bolp-growing} is available";
   - the "Closest prior results" remark says the bounds are "of order `k²/N` or `√(k/N)`";
   - the "natural form" remark poses `e_k ≤ C rk/N` as open.

   The label "Statement 4" does not match the node's numbering (Statement, Corollary, Polynomial
   energy). The `dag.md` row of `bo-lastparticle` must be updated. `rb-bosons` cites "Statements 1
   and 3". Keep those numbers, or update the citation.
8. **[2nd] Statement wording, nit.** "let `μ` be its last-particle rounding law. Every measurable
   pure decomposition … gives" makes `μ` sound fixed. But `μ` depends on the decomposition. Say: "let
   `μ` be the law of the reported ray for any measurable pure decomposition of the conditional
   one-particle state (remark on other decompositions); then …". The proof uses only the
   conditional mean `E[P_w | z] = S(z)/p(z)` (steps ⟨1⟩3, ⟨1⟩4), so the claim for every decomposition
   is correct.
9. **[2nd] Step ⟨1⟩3, nit.** `L_z` depends on the unit representative of `z` only through a global
   phase `e^{i(k−1)φ}`. So `L_z P_w L_z†` and `B` are well defined. One clause.

## The two standards
Elementary: yes. `H_z`, `L_z`, matrix order and the trace norm of a positive matrix are defined on
the spot. The dimension formula, condensates, the resolution \eqref{eq:bolp-resolution} and the
distance of pure states are in the dictionary or the accepted node. Two notions are not defined on
the spot: the "measurable" pure decomposition (inherited from the accepted node, acceptable) and the
product inequality `∏(1−x_j) ≥ 1 − Σx_j` (elementary, minor 3). No undefined notion.

From the Book: the proof is short. Its idea is the right one: one positive `Ω` of trace one
dominates both the marginal (step ⟨1⟩2) and the average built from the reported ray (step ⟨1⟩3),
and a union bound over pairs handles the rest (step ⟨1⟩4). I would make two changes. State the
unsimplified bound (minor 1), which removes the `u ≤ 3/5` case split. Phrase the comparison step as
a one-line lemma: if two states are both `≤ tΩ` and `Ω` is a state, they are at trace distance at
most `2(t−1)`. The coefficient question then reads: is `t − 1 ≤ C'u` with a better `C'`, and how
much does the pair bound of step ⟨1⟩4 lose?

## Checked
Files are in `scratch/review-bo-lastparticle-sharp/`. Each script's header gives its question and
its exact command, and each ran under `bin/light`.

- **Every step by hand [both].**
  - Step ⟨1⟩1. `H_z = Q^{⊗k} + Σ_i (I−Q)_i Q_{≠i}` is a sum of projectors with orthogonal ranges, so
    it is a projector. Since `I_i Q_{≠i} = Q^{⊗k} + (I−Q)_i Q_{≠i}`, the two forms agree.
    `H_z C_k(z)Ψ = L_z C_1(z)Ψ` with `a = ⟨z;N|Ψ⟩`. ✓
  - Step ⟨1⟩2. `D_{N−k}∫H_zR_z dν = mΓ^(k)`, with `m = kc − (k−1)D_{N−k}/D_N = (D_{N−k}/D_N)(1+u)`,
    using `D_N/D_{N−1} = (N+r−1)/N`. `Tr Z = m`. `Z − m²Γ^(k) = D_{N−k}∫(H−m)R(H−m) dν ≥ 0`. ✓
  - Step ⟨1⟩3. `Z = c E[L_z P_w L_z†]` for every decomposition with conditional mean `S(z)/p(z)`.
    `‖L_z w‖² = s + k(1−s)`. `E s = D_{N−1}/D_N`, so `E(1−s) = θ_N`. `m = c(1 + (k−1)θ_N)` was
    checked independently: `(1−θ_N)(1+u) = (N + k(r−1))/(N+r−1) = 1 + (k−1)θ_N`. ✓
  - Step ⟨1⟩4. `H_z w^{⊗k} = a^{k−1} L_z w`. The squared overlap is `s^{k−1}(s + k(1−s))`, also at
    `a = 0`. The union bound over pairs gives `√(2k(k−1))·θ_N ≤ √2·u`. ✓
  - Final step. `D_{N−k}/D_N = ∏_{j=1}^{r−1}(1 − k/(N+j)) ≥ 1 − u`. `1 − u² ≥ 1/(1+u)` iff
    `u + u² ≤ 1`, which holds for `u ≤ (√5−1)/2 ≈ 0.618`, so for `u ≤ 2−√2 ≈ 0.586`. `d ≤ u`. Both
    differences with `(1+u)Ω` are positive, of trace `u`, so `‖Γ^(k) − B‖_1 ≤ 2u`; total `(2+√2)u`. ✓
  - Edge cases. `k = 1` and `r = 1` ✓. `k = N` (`C_N` the identity, `D_0 = 1`) ✓. For
    `u > 2−√2` the cap 2 is trivial ✓. Energy assertion: only `e_k ≤ b` and the exact mean enter
    the accepted energy proof ✓.
- **Labelled-space check of each step [2nd ran it].** `labelled_steps.py`, 5 min. Inputs: `r = 3`,
  `N = 4` (random rank-3 mixed `Γ`, `k = 2, 3, 4`) and `r = 2`, `N = 5` (rank 2, `k = 2…5`).
  Decompositions: the node's per-vector rays and the eigenvectors of `S(z)`. Results:
  - `H_z C_k = L_z C_1` pointwise, and `H_z` is a Hermitian projector;
  - `|D∫R − Γ^(k)|`, `|D∫HR − mΓ^(k)|`, `|Tr Z − m|`, `|Z − c∫LSL†|` are all ≤ 1.0e−14;
  - `min eig(Z − m²Γ^(k)) ≥ −3e−17` and `min eig(Ω − B/(1+d)) ≥ −6e−17`;
  - `|E(1−s) − θ_N| ≤ 7.3e−15`;
  - `‖B − Γ_k[μ]‖_1 ≤ √(2k(k−1))θ_N` in every case (e.g. 0.2399 against 1.6330);
  - `‖Γ^(k) − B‖_1 ≤ 2u`;
  - `e_k ≤ min{2, (2+√2)u}` everywhere (e.g. `r = 2`, `N = 5`, `k = 2`: 0.1218 against 1.3657).
- **Exact occupation check [2nd ran it].** `exact_dicke.py`, 37 s, no assertion failed. The
  conditional vector of `|n⟩` is `v_i ∝ n_i z̄^{n−e_i}` (re-derived by the second reviewer).
  - Balanced qubit `|a,a⟩`, all `1 ≤ k ≤ N ≤ 30`, in exact rationals: `e_1 = 0`; `e_k ≤ (2+√2)k/N`,
    checked exactly as `(q−2)² ≤ 2`; `e_2 = 2N/(N²−1)` exactly, the author's value. At `k = N`,
    `e_N ≥ 2(1 − C(N,N/2)2^{−N})`; at `N = 30`, 1.7965 against the lower bound 1.7111. The largest
    `N e_k/k` is 1.7965 (`N = k = 30`). In the regime `u < 2 − √2` it is 1.077041 at `N = 12`,
    `k = 7` (`regime.py`).
  - Unbalanced qubit occupations, `N ≤ 12`, all `k ≤ N` (mpmath): no violation; the largest
    `N e_k/k` is 1.684 (`(6,6)`, `k = 12`).
  - Qutrit occupations `(1,1,1)` … `(5,5,5)`, all `k ≤ N`: Gauss–Legendre on the simplex with 200
    and 400 nodes; refinement ≤ 1e−14. No violation. The largest `N e_k/(2k)` is 0.980 (`(5,5,5)`,
    `k = 14`).
  - Cross-check: my `(3,3,3)` values for `k = 2…9` agree with the author's CSV to all 10 printed
    digits (e.g. `e_2 = 0.3097001879`). The balanced `N = 10` rationals (`20/99`, `4850/9009`,
    `76502/46189`) agree exactly.
- **Author's script [both].** Rerun on a copy that differs only in its output path
  (`author_copy.py`; `diff` against `test/bo-lastparticle/check_sharp_k.py` shows only line 31),
  8.7 s. The data rows are identical to `runs/bo-lastparticle/sharp_k.csv`. 1572 comparisons;
  maxima 1.842548936 and 0.991117836 as stated; largest `e_1` 2.1e−14; largest refinement 1.49e−5.
- **General quadrature [first reviewer ran it; output read by the 2nd].** `quad_general.py` finished
  in wave 3 after all (1057 s; the old "Unfinished" note was out of date). It covers qubits at
  `N ≤ 12` and qutrits at `N ≤ 5`, random pure and rank-3 mixed inputs, all `k`. Decompositions:
  per-vector rays, eigenvectors, `λ_min·I` spread uniformly, and a tilted two-point decomposition.
  No `VIOLATION` line. `E(1−s) − θ_N` ≤ 1e−15 in every case. Two refinement warnings, 1.3e−3, both
  for the tilted decomposition, with large margins.
- **Adversarial search [first reviewer ran it; output read by the 2nd].** `adversary.out`, all 8
  cases, max `N e_k/((r−1)k)` 1.0667 (balanced Dicke, `N = 4`, `k = 2`). Nothing near `2 + √2`.
- **Circle comparison [2nd].** `compare_circle.py`: `min{2,(2+√2)k/N} ≤ ε_{N,k}` of `rb-bosons`
  Statement 8 for all `2 ≤ k ≤ N ≤ 2000`, with no exception. `(2+√2)·2/N < 1` from `N = 7` on. The
  unsimplified bound is never larger than the stated one for `N < 400`, `r ∈ {2,3,5}`.
- **Citations [2nd].** Chiribella (2010), Thm. 3, Eq. (13) (`refs/chiribella-2010-…/paper.txt`,
  l. 371–377) bounds the universal measure-and-prepare channel against the partial trace, as the
  remark says. `bo-twobody` \eqref{eq:bo-twobody-marginal} is `ε_N = √(r−1)/(N−1)`, which is 1 at
  `N = r = 2`, as the remark says.
- **Novelty.** The fragment claims none beyond the accepted node, which says that last-particle
  rounding is not claimed as new (searched only in `refs/`). Nothing to add.
- **Not done.** The session comparison (not needed for the verdict).
