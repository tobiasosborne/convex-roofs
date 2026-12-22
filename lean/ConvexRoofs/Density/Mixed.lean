import ConvexRoofs.Density.Block

/-!
# The cost of a part

A vector of many sites, seen on some of the sites only, is a mixed state. The proof that correlations do not lower the asymptotic cost needs a
cost `h` for such states, which agrees with the cost of vectors on pure states. For the entropy of entanglement `h θ` is the entropy of Alice's
part of `θ`. This is not a roof: `h` is concave, not convex.
-/

open Matrix Filter Topology Asymptotics
open scoped ComplexOrder

namespace ConvexRoofs

/-- Throw away site `k` of `θ` and put a fresh system in the state `ρ` there: `ρ_k ⊗ tr_k θ`. -/
def refresh {ι S : Type*} [DecidableEq S] [Fintype ι] (k : S) (ρ : Matrix ι ι ℂ) (θ : Matrix (S → ι) (S → ι) ℂ) :
    Matrix (S → ι) (S → ι) ℂ :=
  fun x y => ρ (x k) (y k) * ∑ b, θ (Function.update x k b) (Function.update y k b)

/-- A *cost of parts* for the additive cost `F`: a number `h θ` for every positive semidefinite matrix `θ` of every finite set of sites, with
* `pure`: on a pure state it is the cost of the vector;
* `superadd`: `h ω + h τ ≤ h (ω + τ)`. For a homogeneous function this is concavity;
* `subadd`: the cost of a vector of the blocks `I` is at most the sum of the costs of the reduced matrices of the blocks;
* `refresh`: to replace one site by a fresh state with the small probability `s` costs at most `δ s`, the same `δ` for any number of sites, and
  `δ s / √s → 0` as `s → 0`.

For the entropy of entanglement, `h θ` is the entropy of Alice's part, and `δ s` is the entropy of a coin with bias `s` plus `2 s log |α|`. -/
structure PartCost {ι : Type*} [Fintype ι] [DecidableEq ι] (F : AdditiveCost ι) where
  /-- The cost of a positive semidefinite matrix. -/
  h : {S : Type} → [Finite S] → Matrix (S → ι) (S → ι) ℂ → ℝ
  /-- The price of a refreshment with probability `s`. -/
  δ : ℝ → ℝ
  δ_small : δ =o[𝓝[>] 0] fun s => √s
  pure : ∀ {S : Type} [Finite S] (χ : (S → ι) → ℂ), h (proj χ) = F.cost χ
  superadd : ∀ {S : Type} [Fintype S] [DecidableEq S] {ω τ : Matrix (S → ι) (S → ι) ℂ}, ω.PosSemidef → τ.PosSemidef →
    h ω + h τ ≤ h (ω + τ)
  subadd : ∀ {I S : Type} [Fintype I] [DecidableEq I] [Fintype S] [DecidableEq S] (χ : (I → S → ι) → ℂ),
    F.cost (ungroup χ) ≤ ∑ i, h (site i (proj χ))
  refresh : ∀ {S : Type} [Fintype S] [DecidableEq S] (k : S) {ρ : Matrix ι ι ℂ} {θ : Matrix (S → ι) (S → ι) ℂ} {s : ℝ},
    ρ ∈ states ι → θ.PosSemidef → 0 < s → s ≤ 1 →
    h (((1 - s : ℝ) : ℂ) • θ + (s : ℂ) • ConvexRoofs.refresh k ρ θ) ≤ h θ + δ s * θ.trace.re

end ConvexRoofs
