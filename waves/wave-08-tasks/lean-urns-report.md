# Track `lean-urns`: report

Orchestrator: Claude Opus 5.6. Kept current; a successor starts here.

## Interface (landed)

`lean/ConvexRoofs/Urns/Symmetric.lean`, namespace `ConvexRoofs`, imports `ConvexRoofs.Basic`. An `N`-particle vector is `Ψ : (Fin N → ι) → ℂ`,
a state is a matrix `G` on configurations `Fin N → ι`.

| Name | Meaning |
|---|---|
| `tensor B`, `prodVec v` | product operator, product vector; `tensor_mul`, `tensor_mulVec_prodVec`, `tensor_conjTranspose` |
| `site A i`, `avg N A` | `A` on particle `i`; the average `Ā`; `site_mulVec_apply`, `site_mul_site_same`, `site_mul_site_of_ne`, `avg_add`, `avg_smul`, `avg_one`, `avg_isHermitian` |
| `condensate N u` | `u ⊗ ... ⊗ u`; `normSq_condensate`, `site_mulVec_condensate`, `expval_avg_condensate` |
| `IsSymm Ψ`, `symmSubmodule ι N` | symmetric vectors; `IsSymm.avg_mulVec` |
| `IsBose G` | positive, trace one, columns symmetric; `IsBose.exists_cov`, `IsBose.isSymm_of_cov`, `isBose_pure` |
| `density G` | one-particle density; `trace_density_mul`: `tr (ρ A) = tr (G Ā)`; `IsBose.density_apply`, `density_posSemidef`, `density_trace` |
| `mean G X`, `variance G X` | `tr (G X)`, `tr (G X²) - (tr G X)²`; `mean_density`, `mean_cov` |

## State

- `Urns/Symmetric.lean`: landed, gate clean.

## Running

(nothing yet)
