import ConvexRoofs.Density.Sites

/-!
# Additive costs
-/

open Matrix
open scoped ComplexOrder

namespace ConvexRoofs

/-- An *additive cost* on systems of many sites with basis states `ι`. It gives a number `cost χ` to every vector `χ` of
every finite set `S` of sites, with four properties.
* `isCost`: `cost (z χ) = |z|² cost χ`, so it is fixed by its values on unit vectors.
* `tens`: for unit vectors `cost (χ ⊗ φ) = cost χ + cost φ`. The formula below is this one for vectors of any length.
* `relabel`: the names of the sites do not matter; in particular the sites may be permuted.
* `bound`: on unit vectors of `n` sites the cost is at most `C n` in absolute value.

The entropy of entanglement is the example that matters: a site is one pair of Alice and Bob. -/
structure AdditiveCost (ι : Type*) [Fintype ι] where
  /-- The cost of a vector. -/
  cost : {S : Type} → [Finite S] → ((S → ι) → ℂ) → ℝ
  isCost : ∀ {S : Type} [Finite S], IsCost (cost (S := S))
  tens : ∀ {S T : Type} [Fintype S] [DecidableEq S] [Fintype T] [DecidableEq T]
    (χ : (S → ι) → ℂ) (φ : (T → ι) → ℂ),
    cost (ConvexRoofs.tens χ φ) = normSq φ * cost χ + normSq χ * cost φ
  relabel : ∀ {S T : Type} [Finite S] [Finite T] (e : S ≃ T) (χ : (S → ι) → ℂ),
    cost (ConvexRoofs.relabel e χ) = cost χ
  bound : ∃ C : ℝ, 0 ≤ C ∧ ∀ {S : Type} [Fintype S] [DecidableEq S] (χ : (S → ι) → ℂ),
    |cost χ| ≤ C * Fintype.card S * normSq χ

end ConvexRoofs
