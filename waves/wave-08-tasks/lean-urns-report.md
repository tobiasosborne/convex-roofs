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

| File | Content | State |
|---|---|---|
| `Urns/Symmetric.lean` | the interface above | landed, gate clean |
| `Urns/Spin.lean` | `IsSymm.sum_avg_pauli_sq`, `IsBose.sum_mean_avg_pauli_sq`: `X̄² + Ȳ² + Z̄² = 1 + 2/N` | landed, gate clean |
| `Urns/SqCost.lean` | `sqCost A`: the cost `∑ k, ⟨A k⟩²`, homogeneous and continuous | landed, gate clean |
| `Urns/Pairs.lean` | `withReplacement_eq` (the two draws), `bosonLevel_le_roof` (`L_N ≤ R_f`), `le_bosonLevel` (the gap, given a lower bound with replacement) | landed, gate clean |
| `Urns/Nearest.lean` | condensates span, the nearest condensate, first variation | landed, gate clean |

Lean statements not yet read by a fresh reviewer.

## Running (delegates, Opus 5.6)

- A: `Urns/Chords.lean` (chord ensemble, covariances, rank-two formula), work in `scratch/ln-urns-A/`.
- B: `Urns/Squares.lean` (second variation, operator inequality, `R_f ≤` with replacement; needs duality from `lean-core`), work in `scratch/ln-urns-B/`.
- C: `Urns/ThreePoint.lean`, `Urns/TwoBosons.lean`, work in `scratch/ln-urns-C/`.
- The orchestrator: `Urns/OneEnsemble.lean` (one ensemble for all squares, by separation), work in `scratch/ln-urns/`.

## Next

`Urns/TwoUrns.lean` (both inequalities and the gap in one statement), `nodes/ln-urns.md`, a fresh reviewer of the statements.
