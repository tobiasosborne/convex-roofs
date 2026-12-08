# Review of rf-flat — round 1
Reviewer: Claude Opus 5.5 (Anthropic)
Verdict: FIX NEEDED

Everything stated is true. Statement 1 and its strict-case converse are proved. The concurrence lower bound
`c ≥ y_K` is proved for every law. The explicit formation witness is correct: I rebuilt it independently
and found a closed form for it. Every fact taken from Wootters is there under the number given.

The node is not finished on the two standards. The only nontrivial input, the flat optimal ensemble
(step ⟨1⟩3), is imported as a black box in terms the node never defines. The node's own witness `K` makes
that input elementary and yields every optimal ensemble of `E_F`. That would also make the "one mechanism"
with `rf-ratio` a theorem rather than a remark. One major issue; no blocker.

## Blockers (the statement is false, or the proof has a gap with no visible repair)
None.

## Major issues (numbered; each: where, what is wrong or missing, what would fix it)
1. **Step ⟨1⟩3 is a black box with undefined notions, and the witness that would open it is left unused.**

   **Where.** Statement 2, step ⟨1⟩3, and the closing remarks of this node and of `rf-ratio`.

   **What is wrong.** The step relies on "the phase changes in Eq. (14)", "rotations of pairs equalise the
   normalised overlaps" and "cancelling phases". The normalised overlap is Wootters' preconcurrence
   `⟨z|J|z̄⟩/⟨z|z⟩` (his Eq. (15)), which is never defined in the node. A reader cannot check from the node
   that the ensemble is flat, and that is the whole two-qubit content. By `CLAUDE.md` an undefined notion
   that the argument needs is a major issue.

   The remarks also claim that both closed formulas come from one mechanism: a witness whose contact set
   carries an ensemble of `ρ`. Here the ensemble comes from Wootters' continuity argument, and `K` only
   certifies it afterwards. The contact set of `K` is never described. So, unlike `rf-ratio` Statement 1,
   the optimal ensembles are not identified.

   **The fix.** It is short; I checked each part numerically.
   - **(a) Closed form for `K`.** Let `R = (√ρ ρ̃ √ρ)^{1/2}`, with top eigenvector `w_1`. That eigenvalue
     is simple when `k > 0`: `d_1 = d_2` would force `k ≤ −d_3 − d_4 ≤ 0`. Then
     `K = ρ^{-1/2}(2d_1 P_{w_1} − R)ρ^{-1/2}` on `V`.

     **Proof.** `x = √ρU` with `U` unitary from `C^r` onto `V`. Condition (12) says `U^†τŪ = diag(d)` for
     the symmetric matrix `τ = √ρ J √ρ̄`, and `ττ^† = R²`, so `R = U diag(d) U^†`. Then
     `K = ρ^{-1/2}U diag(d_1, −d_2, …)U^†ρ^{-1/2}`.

     This makes the formation witness `F'(k)K + (F(k) − kF'(k))I_V` explicit in `ρ`, with no ensemble in
     sight.
   - **(b) Contact set of `K`.** Put `y_1 = x_1` and `y_j = ix_j` for `j ≥ 2`; this is Wootters' Eq. (14).
     On the real span of the `y_j`, `⟨z|J|z̄⟩ = y_K(P_z)‖z‖²` is real. Hence `c = |y_K|` there.

     By the equality case of the triangle inequality in ⟨2⟩1, `c(P_z) = y_K(P_z)` holds exactly on rays
     `z = e^{iφ}(Σ_j t_j y_j)` with `t_j` real, plus arbitrary components along any `x_j` with `d_j = 0`,
     and `y_K ≥ 0`.
   - **(c) Equalisation, elementary.** In the real span, a real orthogonal change of the frame `y_j` keeps
     the barycentre `ρ` and keeps `Σ_i ⟨z_i|J|z̄_i⟩ = Tr(Kρ) = k`, because the trace of `O diag(d_1, −d_2, …) O^T`
     does not depend on `O`. Rotating the frame members with the largest and the smallest value of `y_K`,
     the intermediate value theorem fixes one member at `y_K = k`. Repeating this `r − 1` times gives a frame
     with `c = y_K = k` on every ray: five lines.

     Then the only import from Wootters is the basis of Eq. (12) (via (a), only the phase fixing of the
     eigenvectors of `R`, which is Horn–Johnson's Takagi factorisation as cited in Wootters' ref. [15]), and
     Eqs. (23)–(24) for `k = 0`.
   - **(d) Every optimal ensemble.** For `k > 0`, the optimal laws for `E_F` are exactly the laws of mean
     `ρ` on the rays of (b) with `y_K = k`. Equality in both inequalities of the QED step forces `c = y_K`,
     and, `F` being strictly convex, `c = k`. This is the exact analogue of `rf-ratio` Statement 1. It is
     what turns the shared remark into a statement: in both nodes an explicit witness is given, its contact
     set is computed, and the contact set carries ensembles of `ρ`. State this, and keep "not a
     classification" as it stands.

## Minor issues and nits
1. **H3 and Statement 1.**
   - Drop "even if `h` has an endpoint jump". A nondecreasing convex `h` can jump only at the right
     endpoint, and the generality costs a non-continuous cost that the dictionary's roof does not cover. Ask
     for `h` continuous.
   - "Strictly increasing and strictly convex" is redundant: nondecreasing and strictly convex already
     imply strictly increasing.
2. **Dependence on `rf-duality` is only nominal.** Statement 1 (Jensen) and Statement 2 (`c ≥ y_K` plus an
   attaining ensemble) are proved directly; only the closing remark uses `rf-duality`'s optimal witness. Say
   so, so that this node need not wait on a draft. The remark's tangent argument is right as stated:
   `h(c) ≥ h(k) + a(c − k) ≥ h(k) + a(ℓ − k)` for a slope `a ≥ 0`. It could replace Jensen as the proof of
   Statement 1 whenever `h` has a finite supporting slope at `k`, which puts both nodes on the same footing.
3. **`dag.md`.** `in-wootters` is still `open` ("equation numbers not yet extracted"). This node supplies
   them, and the orchestrator should promote the row to `input` with exactly these references:
   - Eqs. (5) and (7): spin flip and concurrence;
   - Eqs. (12)–(13) and Horn–Johnson p. 205: the tilde-orthogonal basis with `d_j` the eigenvalues of `R`;
   - Eq. (14) and the paragraph after Eq. (18): equalisation;
   - Eqs. (19)–(22): lower bound, re-proved here;
   - Eqs. (23)–(24): the case `k = 0`.
4. **Name "spin flip" once, in passing,** where `ρ̃ = Jρ̄J` is defined (Wootters' Eq. (5)), as `CLAUDE.md`
   asks.
5. **Uhlmann prior.** Besides Def. 2.1b and Prop. 4.4, Uhlmann proves that the qubit concurrence is a flat
   roof (remark after Prop. 4.4, local paper.txt l. 1060) and gives flat decompositions for
   `|⟨ψ,ϑψ⟩|` via Hadamard matrices (Props. 4.1–4.2). That is a second route to H2 for two qubits; cite it.
6. **Local symbols clash with the dictionary.** `k` is a polynomial degree there; `K` is used for `K_k` and
   `K_A`; `d` for `g_φφ` and `d_A`. List them as local in the proposed entries, or rename them, for example
   `κ` and `K_c`.
7. **Header.** "`in-wootters`, Wootters (1998), Eqs. (5)–(13), (14)–(24)" cites essentially the whole paper.
   Cite only the list in minor 3.
8. **The check script does not test flatness directly.** The minimiser is unrelated to Wootters' ensemble.
   It certifies the value (entropy SD 3.7e-8, 8.1e-9) but never builds the four flat rays or checks `c = k`
   on them. Add that check; my script below does it.

## The two standards
**Elementary.** Statement 1 passes. Statement 2 defines the concurrence (`2|det Z|`) and `J = Y⊗Y` on the
spot, but step ⟨1⟩3 needs these undefined notions: preconcurrence ("normalised overlap"), Wootters' phase
change, "rotations of pairs", "cancelling phases", and the existence of the tilde-orthogonal basis (Takagi
factorisation, not named). This is major issue 1. Sylvester and Lyapunov equations and the SLD do not occur.

**From the Book.** Statement 1 is the natural form, and the node rightly attributes it to Uhlmann. For the
two-qubit result the natural form is the one in major 1:
- an explicit witness `F'(k)ρ^{-1/2}(2d_1P_{w_1} − R)ρ^{-1/2} + (F(k) − kF'(k))I_V`;
- its contact set, which is the real span of Wootters' frame up to phase;
- the optimal ensembles, which are exactly the laws of mean `ρ` on that contact set with `c = k`.

Then Wootters' construction is no longer a trick but the statement that the contact set is large enough
to carry `ρ`, and `rf-ratio` and `rf-flat` visibly show the same thing. The logical-qubit paragraph is a
good smallest example of this and should stay.

## Checked (what you verified and how, including numbers and commands)
- **By hand.**
  - Jensen and monotonicity in Statement 1, including the strict converse: split at a level, then
    conditional Jensen.
  - `det(ZZ^†) = |det Z|²`, so the Schmidt weights are `(1 ± √(1−c²))/2`.
  - `⟨z|J|z̄⟩ = −2·conj(det Z)`, so `c = |⟨z|J|z̄⟩|`.
  - `F'(t) = t·u(q)/(q ln 2)` and `F''(t) = (u(q) − q)/(q³ ln 2)` with `u = artanh`. Also `F'(0+) = 0` and
    `F'(1−) = 1/ln 2`.
  - `c ≥ y_K` by the triangle inequality, and `Tr(Kρ) = d_1 − d_2 − … = k`.
  - Both inequalities of the tangent witness, and `Tr(Wρ) = F(k)`.
  - The logical qubit: `c = √(n_x² + n_y²) ≥ n_x`.
- **Wootters 1998 (local copy), every number cited.**
  - Eq. (5) is `ρ̃`; Eq. (7) is `C = |⟨ψ|ψ̃⟩|`; Eqs. (9)–(10) give the formula with the `λ_i`, the
    eigenvalues of `R`.
  - Eqs. (11)–(13) and ref. [15] give the basis of (12). Eq. (14) is the phase change, and the paragraph
    after (18) is the pairwise equalisation for `λ_1 ≥ λ_2 + λ_3 + λ_4` (equality included).
  - Eqs. (19)–(22) are the triangle bound. Eqs. (23)–(24) give the product decomposition when
    `λ_1 < λ_2 + λ_3 + λ_4`, with "n = 1, 2 not possible", padding with a zero `x_4` when `n = 3`.

  All are as the node says.
- **Uhlmann (local).** Def. 2.1b and Eq. (5), with the paragraph after it on `f(G)`; Prop. 4.4 and
  Eq. (72). As the node says.
- **Author's script.** `bin/light -- .venv/bin/python test/rf-flat/check_rf-flat.py` (3 s) reproduces the
  node:
  - `C` = 0.3908447, 0.2153758, 0;
  - formation 0.241244369, 0.092083355, 0;
  - deltas ≤ 4.86e-15;
  - barycentre errors ≤ 2.67e-16;
  - least witness slacks 7.01e-5, 8.87e-3, 5.65e-4.
- **Reviewer script: Wootters rebuilt and the witness tested.** `bin/light -- .venv/bin/python
  scratch/review-rf-ratio/flat_review.py` (seed 777). 16 states of ranks 1, 2, 3 and 4, with a Bell bias so
  that `k > 0`.
  - Takagi basis: `|d − eig R| ≤ 8e-9` and tilde-orthogonality to 5e-16.
  - Equalisation by real pair rotations: `|c − k| ≤ 3e-15` on every ray, barycentre error ≤ 8e-16.
  - `Tr(Kρ) − k ≤ 1e-15`.
  - Closed form (a) equals the node's `K` to 3e-13.
  - On 20 000 random support rays per state, `min(c − y_K) ≥ −1.4e-15`. On 2000 rays per state,
    `min(S − y_W) ≥ −2e-15`, where `S` is the Schmidt entropy, and `|S − y_W| ≤ 2e-15` on Wootters' rays.
  - On random real combinations of the `y_j`, `|c − y_K| ≤ 1.4e-14` wherever `y_K ≥ 0`, which is
    major 1(b).
  - `F'` and `F''` agree with finite differences to within 5e-6.
- **Reviewer script: the case `k = 0`.** `bin/light -- .venv/bin/python scratch/review-rf-ratio/flat_k0.py`.
  - A rank-3 state with `d_1 − (d_2 + d_3 + d_4) = −0.027`: the decomposition of Eqs. (23)–(24) has
    concurrence ≤ 1.8e-15 on every ray and barycentre error 6e-16.
  - The Werner state at `p = 1/3`: `d = (1/2, 1/6, 1/6, 1/6)`, the threshold, which is case (i) with `k = 0`,
    as the node handles.
