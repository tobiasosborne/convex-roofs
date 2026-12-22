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

## State

- `ConvexRoofs.Basic`: landed, gate clean.
- Next: `Core/Roof.lean` (item 1), `Core/EqualMeans.lean` (2), `Core/Duality.lean` (3), `Core/Pairing.lean` (4), `Core/TwoCosts.lean` (5).
