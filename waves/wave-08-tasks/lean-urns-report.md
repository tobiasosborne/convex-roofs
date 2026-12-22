# Track `lean-urns`: report at the wind-up (2026-12-22)

Orchestrator: Claude Opus 5.6. A successor starts here. The theorems in plain words are in `nodes/ln-urns.md`.

## State

All five targets of the task file are proved in Lean, in eleven files of `lean/ConvexRoofs/Urns/` (namespace `ConvexRoofs`). At 18:03 the gate was clean on all eleven, and the 29 theorems in `AuditAll.lean` rested on `propext`, `Classical.choice`, `Quot.sound` only.

**Proved and reviewed:** nothing. No fresh reviewer has read the Lean statements. The node is `draft`.

**Proved, not yet reviewed:**

| File | Main theorems |
|---|---|
| `Symmetric.lean` | the interface: `tensor`, `site`, `avg`, `condensate`, `IsSymm`, `IsBose`, `density`, `mean`, `variance`; `trace_density_mul`, `IsBose.density_apply`, `IsBose.exists_cov` |
| `Spin.lean` | `IsSymm.sum_avg_pauli_sq`, `IsBose.sum_mean_avg_pauli_sq` |
| `Chords.lean` | `IsBose.exists_chord_ensemble`, `covariance_iff`, `exists_blochCov_eq`, `roof_quadratic`, `roof_quadratic_eigenvalues` |
| `SqCost.lean`, `Pairs.lean` | `sqCost`; `withReplacement_eq`, `bosonLevel_le_roof`, `le_bosonLevel` |
| `Nearest.lean` | `IsSymm.eq_zero_of_condensate`, `IsSymm.exists_nearest`, `nearest_avg` |
| `Squares.lean` | `sq_expval_le_of_nearest`, `expval_avg_le_sum_sq`, `roof_sqCost_le` (uses `Core/Duality.lean`, no hypothesis left) |
| `TwoUrns.lean` | `two_urns`, `roof_sub_bosonLevel_le`, `mean_sub_cost_eq` |
| `OneEnsemble.lean` | `IsBose.exists_one_ensemble` (every dimension), `isCompact_convexHull_of_finiteDimensional` |
| `ThreePoint.lean`, `TwoBosons.lean` | `three_point`, `three_point_neg`, `three_point_of_even`; `two_bosons`, `two_bosons_outcomes` |

**Failed:** nothing. **Running:** nothing. The three delegates (chords; nearest condensate; two bosons) finished before the wind-up.

## Known defect

`Urns/Symmetric.lean` and `Density/Sites.lean` cannot be imported together: both define `ConvexRoofs.site`, `site_add`, `site_smul` and `density`. No file imports both today.
Tried and taken back: moving all Urns files to the namespace `ConvexRoofs.Urns`. It builds, and imports together with `Density.Sites`. It was taken back because `Core/ThreeCosts.lean` (track `lean-core`, in work at that time)
imports `Urns.Chords` and stopped compiling. To do it again, in `lean/ConvexRoofs/Urns/`:
`sed -i 's/^namespace ConvexRoofs$/namespace ConvexRoofs.Urns/; s/^end ConvexRoofs$/end ConvexRoofs.Urns/; s/^\(lemma\|theorem\) IsCost\./\1 _root_.ConvexRoofs.IsCost./' *.lean`,
and add `open ConvexRoofs.Urns` to every file outside that imports them.

## Next steps

1. **Review** (first): a fresh reviewer compares the statements in `nodes/ln-urns.md` with the Lean files and with `bk-urns` and `bk-chords`, and looks for vacuous hypotheses and wrong quantifiers. Verdict to `reviews/ln-urns.md`.
   Points worth a look: `mean` is a real part; `bosonLevel` is an infimum (nonempty and bounded below for `N ≥ 2`, `bddBelow_withoutReplacement`); `density` is `0` for `N = 0`; `cfc` in `two_bosons`.
2. **The stronger main theorem of `bk-urns`** (Statements 1 to 3), new file `Urns/NearestPairs.lean`. Not begun. Plan:
   - A nearest pair is a unit `u` and a symmetric `Φ` with `⟨u^N|Φ⟩ = 1` and `|⟨v^N|Φ⟩| ≤ 1` for all unit `v`. The set of nearest pairs is closed. It is bounded because finitely many condensates span
     (`IsSymm.eq_zero_of_condensate`), so `max_v |⟨v^N|Φ⟩|` is a norm on the symmetric vectors. No Haar integral is needed.
   - `isCompact_convexHull_of_finiteDimensional` and `geometric_hahn_banach_compact_closed` separate `G` from the averages of `Re |u^N⟩⟨Φ|`. The functional is `σ ↦ Re tr (B σ)` (`Core/Duality.lean`). Take a lowest eigenvector on the
     symmetric subspace: `exists_lowest_eigenvector` in `Squares.lean` needs an operator that preserves the subspace, so compress first.
   - The density follows from `nearest_avg`, the lower bound from `sq_expval_le_of_nearest`. The upper bound `Re⟨u^N|Ā²Φ⟩ ≤ ⟨A⟩² + (2/N) Var` needs one more variation: along `u' = A u` instead of `u' = i A u`, with
     `hasDerivAt_condensate_dotProduct` and `hasDerivAt_normSq`.
3. **The window** (`bk-chords`, Statement 3(a)): short, from `IsBose.exists_chord_ensemble` and `mean_cfc` in `TwoBosons.lean`.
4. **Three and more bosons** (`bk-chords`, Statement 5): the lune. A common vector of two spin subspaces by counting dimensions, then `s → 0`. Longer.
5. `bk-chords`, Statement 2(a) second half and 2(c): short, from `covariance_iff` and `eq_of_bloch_eq`.
6. Not planned: `bk-urns`, Statements 5 and 6.

## Proposed text for `explore/book/BOOK.md` (the lead writes it)

At the end of the section "Two urns": "The two inequalities, the gap, *One ensemble for all squares*, *Chords* with its consequence, and *Two bosons on a qubit* are proved in Lean (`nodes/ln-urns.md`). The Lean statements have not yet been compared with this text by a
reviewer. *Only squares* is not formalised."

## Files that are not landed

`scratch/ln-urns/`, `scratch/ln-urns-A/`, `-B/`, `-C/` (untracked): working copies of the landed files, logs, and `AuditAll.lean`, which prints the axioms of all theorems named in the node.
