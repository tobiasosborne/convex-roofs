# Track `lean-core`: report

Orchestrator: Claude Opus 5.6. Kept current; a successor starts here.

## For the tracks `lean-urns` and `lean-density`: the interface

`lean/ConvexRoofs/Basic.lean` is landed (2026-12-22) and will not change without a line in this section. `import ConvexRoofs.Basic`, namespace `ConvexRoofs`.

| Name | Meaning |
|---|---|
| vectors | `ψ : ι → ℂ`, `ι` finite. The weight of a member is its squared length. Mathlib's norm on `ι → ℂ` is the largest entry: do not use it, use `normSq` |
| `cov ψ` | `∑ k, vecMulVec (ψ k) (star (ψ k))` for a family `ψ : κ → ι → ℂ`, `κ` any finite type. "`ψ` prepares `ρ`" is `cov ψ = ρ` |
| `IsCost F` | `F (z • ψ) = ‖z‖ ^ 2 * F ψ`, for `F : (ι → ℂ) → ℝ`. Continuity is a separate hypothesis `Continuous F` |
| `roof F ρ` | infimum of `∑ k, F (ψ k)` over `ψ : Fin n → ι → ℂ`, all `n`, with `cov ψ = ρ` |
| `normSq ψ`, `expval W ψ` | `∑ i, ‖ψ i‖ ^ 2`, and the real part of `⟨ψ\|W\|ψ⟩` |

Lemmas: `cov_apply`, `cov_eq_mul`, `cov_col`, `cov_posSemidef`, `cov_comp_equiv`, `cov_sumElim`, `cov_smul`, `cov_mulVec`, `trace_mul_cov`, `re_trace_mul_cov`, `re_trace_cov`, `exists_cov_eq`,
`isCost_normSq`, `isCost_expval`, `continuous_normSq`, `continuous_expval`, `IsCost.map_zero`, `IsCost.exists_bound`,
`roof_le_of_bound` and `roof_le` (upper bound from one preparation, labels in any finite type), `le_roof` (lower bound), `exists_cost_lt`.

## State at the wind-up (2026-12-22, 18:10)

All files are landed, `gate` clean, axioms of the main theorems `propext`, `Classical.choice`, `Quot.sound` only. Statements in words: `nodes/ln-core.md`. Nothing is half done.

| File | Main theorems | Lean statement reviewed (Sol, round 1) |
|---|---|---|
| `Basic.lean` | `cov`, `IsCost`, `roof` | yes |
| `Core/Roof.lean` | `exists_mulVec_eq_of_cov_eq`, `roof_mul_mul_conjTranspose`, `convexOn_roof`, `roof_vecMulVec`, `le_roof_of_subadditive` | yes |
| `Core/Attained.lean` | `exists_optimal` (at most `r^2` members), `continuousOn_roof` | yes |
| `Core/EqualMeans.lean` | `convex_numericalRange`, `exists_unitary_diag_eq_zero`, `exists_mixture_equal_means` | yes |
| `Core/Duality.lean` | `exists_lt_re_trace_mul`, `isLUB_roof`, `exists_re_trace_mul_eq_roof` (positive definite), `sum_eq_roof_iff` | yes |
| `Core/Pairing.lean` | `isGreatest_rootFid`, `exists_partner`, `isGreatest_rootFid_sq_div_roof` | yes |
| `Core/Brouwer.lean` | `brouwer_closedBall` (plane) | yes |
| `Core/Crossings.lean` | `exists_small_shift_no_crossing`, `ae_no_crossing` | yes |
| `Core/TwoCosts.lean` | `exists_cov_eq_two_costs`, no topological hypothesis | yes |
| `Core/Mixtures.lean` | `roof_eq_sInf_mixtures` (the usual definition), `exists_mixture_two_costs` | yes |
| `Core/ThreeCosts.lean` | `no_three_costs` | yes, briefly |
| `Core/Lipschitz.lean` | `abs_roof_sub_roof_le`, `abs_roof_sub_roof_le_of_fderiv`, `sub_le_mul_sin` | **no** |

**Review.** `reviews/ln-core.md`, round 1, GPT-6.2 Sol: FIX NEEDED. No Lean statement was found wrong. The two blockers and two major issues are about the text of the node (nonempty index set and positive `sigma` in Statement 11; the dual on the circle
is a supremum on the rim, not a maximum; Euclidean length; estimates in the proof of Statement 8). All are repaired in `nodes/ln-core.md`, and no reader has seen the repairs. So the node is `draft`, not `accepted`.

Rule for names: helper lemmas that another track may also need (`expval_add`, `isCompact_normSq_eq_one`, ...) are `private` in our files, so nothing clashes.
**Clash between the two other tracks:** `ConvexRoofs.site`, `site_add`, `site_smul`, `density`, `trace_proj` are defined both in `Urns/Symmetric.lean` and in `Density/Sites.lean`.
Each track builds, but no file can import both. One of the two should move to its own sub-namespace, for example `ConvexRoofs.Urns`.

## For the track `costs`: a shorter proof of "two costs at once"

Proved in Lean (`exists_cov_eq_two_costs`). It needs neither the connectedness of half-spaces nor simple connectedness, and it explains the count. Full text in `nodes/ln-core.md`, "The proof of Statement 8". In short:

1. Let `G_c = |f + i g - c|`, a continuous cost for each complex `c`. The claim is that `R_{G_c}(rho) = 0` for some `c`. Suppose not.
2. By duality there is a Hermitian `W_c` with `<W_c> <= G_c` and `tr W_c rho > 0`. The good `W` for a given `c` form a convex set and a slightly lowered one serves nearby `c`, so `c -> W_c` can be chosen smooth.
3. Degenerate Hermitian matrices have codimension three, `c` has two parameters: a small constant shift `X` removes all degeneracies of `W_c + X`. Its top eigenvector is then continuous in `c` up to a phase.
4. Brouwer in the plane: for some `c` the top eigenvector has `f + i g = c`. There `G_c = 0`, so `<W_c> <= 0` on the top eigenvector, while the top eigenvalue is at least `tr (W_c + X) rho / tr rho > 0`. Contradiction for small `X`.

The number of costs is the codimension of degeneracy less one: 1 for real symmetric, 2 for complex Hermitian, 4 for quaternionic matrices (codimensions 2, 3, 5). Only the complex case is formalised. The number of members in Lean is at most `r^2`.

## Next steps for a successor

1. Round 2 of the review of `nodes/ln-core.md`: the repairs, and Statement 12 against `Core/Lipschitz.lean`. If it says ACCEPT, the row in `dag.md` becomes `accepted`.
2. For the bound on `E_F` ("Formation has no steep places"): `Core/Lipschitz.lean` asks for a tangent from above of length at most `Lambda` at unit vectors. `entanglement_le_tangent` in `Density/EntropyTangent.lean` gives the tangent, also at vanishing Schmidt
   coefficients (tried in `scratch/ln-core/lipschitz/Use.lean`, untracked). Missing is the bound on its length: `normSq (entropyTangent psi) <= Lambda^2`, or the same for the entropy less a constant `c`.
3. Not in the task, natural next: the slope formula (BOOK Section 5), "What a roof is" and "Sticks" (Sections 10, 9), costs with the value infinity in Statement 11.
4. One small file of shared lemmas (`expval_add`, `expval_sub`, `continuous_expval_prod`, `isCompact_normSq_eq_one`) would remove the private copies in three tracks.
