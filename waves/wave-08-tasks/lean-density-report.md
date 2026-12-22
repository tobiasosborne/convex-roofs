# Track `lean-density`: report

Orchestrator: Claude Opus 5.6. Kept current; a successor starts here.

## Design

- A *site* is one pair, with basis states `ι`. A vector of the finite set `S` of sites is `χ : (S → ι) → ℂ`. `lean/ConvexRoofs/Density/Sites.lean`: `proj`, `tens`, `relabel`, `site k ω` (reduced matrix), `density ω`.
- `Density/Cost.lean`: `AdditiveCost ι`, a cost for all finite sets of sites, homogeneous, additive on tensor products, blind to the names of the sites, at most `C n` on `n` sites. The entropy of entanglement is an instance with `ι = α × β`.
- The block construction: the triples (sum of the one-site matrices, number of sites, cost) reached by unit vectors form an additive submonoid. So copies and products need no big tensor products.
- Schur and Horn in the weak form: `A ≥ 0` on `ι` with trace the integer `k ≥ |ι|` is a sum of `k` projectors on unit vectors. No rank is needed.

## Target 5 (order of the lead, 22 December): `E_* = E_C`, by Schmitt's argument (arXiv:2612.24962, Lemma 1.2)

The form that is being formalised. It is written for `n` sites and for the average density at once, so the regrouping step of his Theorem 1.1 is not needed for `E_* = E_C`
(it gives `E_C(ω) ≥ E_C(⊗ρ_i)`, which follows afterwards from `E_* = E_C` and the regrouping for `E_*`). Track `density` may use it; nothing here is checked until the table below says so.

`F` is the cost of vectors, `h` a cost of mixed states of any number of sites (`Density/Mixed.lean`, `PartCost`; for entanglement `h θ` = entropy of Alice's part, `h(cθ) = c h(θ)`), with
(h0) `h = F` on pure states; (h1) `h(ω) + h(τ) ≤ h(ω + τ)`; (h2) for a vector of the blocks `I`: `F(χ) ≤ Σ_i h(χ_i)`, `χ_i` the reduced matrices; (h3) `h((1-s) θ + s ρ_k⊗tr_k θ) ≤ h(θ) + δ(s) tr θ`, with one `δ` for every number of sites and `δ(s)/√s → 0`.
For the entropy `δ(s) = h_2(s) + 2 s log|α|`.

1. Let `χ` be a unit vector of the sites `I = {1..n}` with density `ρ`. The mean `ω` over the cyclic shifts of `|χ⟩⟨χ|` has every reduced matrix equal to `ρ`, and `E_C(ω) ≤ F(χ)`.
2. `R = ρ^{⊗n}`, `ρ'` the inverse of `ρ` on its support, `P = ρρ'`, `V = ω ρ'^{⊗n} - P^{⊗n}`. Then `V R = ω - R`, and for every matrix `X` of site `i`: `tr_{others} V (X_i ⊗ ρ^{⊗(n-1)}) = PX - PX = 0`.
3. For a constant `c` and `s = c t² ≤ 1/2` the map `Λ(X) = (1-s) X - (t/2)(V X + X V†) + s tr(X) R` is completely positive: `Λ(X) = Σ_a K_a X K_a†`, because its matrix (index pairs) is a sum of three positive ones:
   `½|1-tV⟩⟨1-tV| + (½-s)|1⟩⟨1| + (s R⊗1 - ½ t²|V⟩⟨V|)`. The last is positive for large `c`, since `|V⟩⟨V| ≤ const · R⊗1`.
   `Λ(R) = σ := (1+t) R - t ω`. On `X_i ⊗ ρ^{⊗(n-1)}` the reduced matrix of site `i` of `Λ` is `(1-s) X + s tr(X) ρ`: a refreshment of the site with probability `s = O(t²)`.
4. Take `N` copies. Let `(ψ_x)` prepare `ρ^{⊗N}`. The vectors `(⊗_{copies} K_{a}) (ψ_{x_1} ⊗ ... ⊗ ψ_{x_n})` prepare `σ^{⊗N}`. By (h2), (h1) and 3, summing over everything except `x_i`, their total cost is at most
   `Σ_i Σ_x h(θ_x)`, `θ_x` the matrix `|ψ_x⟩⟨ψ_x|` with each of its `N` sites refreshed with probability `s`. Use (h3) `N` times, one site after the other: `h(θ_x) ≤ F(ψ_x) + N δ(s) |ψ_x|²`. No binomial distribution is needed.
   So `E_F(σ^{⊗N}) ≤ n E_F(ρ^{⊗N}) + n N δ(s)`, and `E_C(σ) ≤ n E_C(ρ) + n δ(ct²)`.
5. `E_C` is convex (Donald, Horodecki, Rudolph; proved here for every additive cost) and `R = (σ + t ω)/(1+t)`. So `(1+t) n E_C(ρ) ≤ n E_C(ρ) + n δ(ct²) + t F(χ)`. Divide by `t`, let `t → 0`: `n E_C(ρ) ≤ F(χ)`.

## State at the wind-up, 22 December 2026, evening

No reviewer has compared any statement with the text. So nothing here is accepted, and the node [ln-density] is a draft. "Proved" below means: Lean checks it, no `sorry`, only the three standard axioms.

**Proved and reviewed:** nothing.

**Proved, not yet reviewed:**

| File in `lean/ConvexRoofs/` | Content |
|---|---|
| `Density/Sites`, `Cost`, `Attain`, `Product`, `UnitSum`, `Block` | sites, reduced matrices, additive costs, weak Schur and Horn, blocks as sites |
| `Density/Least`, `Formation`, `Limit` | `E_*`, the block construction, `E_* ≤ E_C ≤ E_F`, `E_C` as a limit, "if copies are cheaper, some pure state is" (targets 2, 3) |
| `Density/Pure`, `Universal` | value on pure states, `E_*` is the greatest extensive function below the cost (target 2) |
| `Density/Correlation` | correlations never help, `E_*` is subadditive on products and additive on equal copies (target 2, last sentence) |
| `Density/Entropy`, `EntropyCost`, `EntropyContinuous` | the entropy of entanglement as an instance (target 4) |
| `Density/EntropyTangent` | the entropy to first order, from above, and its additivity (part of the first half of `bk-onepure`) |
| `Coins` | Section 4 of `BOOK.md` (target 6) |
| `Density/Convex` | `E_C` is convex (used in step 5) |
| `Density/Mixed`, `EntropyParts` | (h0) to (h3) for the entropy of Alice's part, `aliceEntropy` |
| `Density/Kraus` | steps 2 and 3, `exists_kraus` |
| `Density/Noise` | `N` refreshments cost at most `N δ(q)`, the counting part of step 4 |

**Missing:**

1. **`E_* = E_C`.** Steps 1, 5 and the end of step 4. No step of the plan failed. Until they are written, Lean has only `E_* ≤ E_C`.
2. The first half of `bk-onepure`.
3. That the least mean in `Coins.coins` is attained. The text says "least"; Lean has an infimum.
4. The review.

## Next steps for a successor

**1. Review first.** A fresh reviewer reads the definitions (`Sites`, `Cost`, `Least.eStar`, `Formation`, `Block`, `Mixed`, `EntropyCost`, `Universal.Extensive`) and the statements listed in `nodes/ln-density.md` against the text. Points to look at: `bound` in `AdditiveCost`; infima of real numbers are 0 for empty sets in Lean (`exists_attainable` says the set is not empty); `Extensive` ranges over finite sets in `Type`.

**2. `Density/Perturb.lean`** (end of step 4). A skeleton is in `scratch/ln-density/Perturb.lean`. It contains `sorry` and has not been run through Lean, so its written parts are unchecked too. The target:

```lean
theorem PartCost.roof_perturbed_le (G : PartCost F) (hρ : ρ ∈ states ι) (hq : 0 < q) (hq1 : q ≤ 1)
    (K : Fin m → Matrix (I → ι) (I → ι) ℂ) (hσ : ∑ a, K a * tpow I ρ * (K a)ᴴ = σ)
    (hK : ∀ i X, site i (∑ a, K a * tprod (Function.update (fun _ => ρ) i X) * (K a)ᴴ) =
      ((1 - q : ℝ) : ℂ) • X + (q : ℂ) • (X.trace • ρ)) :
    roof (F.block I).cost (tpow S σ) ≤ Fintype.card I * (roof F.cost (tpow S ρ) + Fintype.card S * G.δ q)
```

`hσ` and `hK` are the two conclusions of `exists_kraus`, with `q = c t²`. The idea: regard `S × I` as `|I|` rows of `|S|` sites. `L a = ⊗_s K_(a s)`. For a row `i` the linear map `θ ↦` (row `i` after all `L a`, the other rows in `ρ^{⊗S}`) agrees with `noisyAll q ρ` on product matrices, so everywhere (`linearMap_eq_of_tprod`). Four gaps:
   (a) `I` empty. (b) The vectors `L a (ψ_{x_1} ⊗ … ⊗ ψ_{x_n})` prepare `σ^{⊗S}`: `cov_mulVec`, `flipMat_tprod_tprod`, `hsum`. (c) For fixed `i` and `x_i = k` the sum of `h` over all other labels is at most `F(ψ_k) + |S| δ(q) |ψ_k|²`: `sum_h_le`, `sum_proj_prod`, `h_noisyAll_le`, `G.pure`. (d) The sum over `i` and `k`: `Finset.sum_fiberwise`.

**3. `Density/Main.lean`** (steps 1 and 5). Needed: the mean of `proj` over the cyclic shifts of `Fin n`, all its reduced matrices are the density; `(F.block I).eCost (tpow I ρ) = |I| * F.eCost ρ`, by `tendsto_copies` along the multiples of `|I|`; `(F.block I).eCost ω ≤ F.cost χ`, by `eCost_le_formation` and convexity of the roof; `eCost_mix_le` for `F.block I`; `δ(c t²)/t → 0` from `δ_small`. Conclusion: `F.eStar ρ = F.eCost ρ` for every `F` with a `PartCost`, then for `entanglement α β` by `aliceEntropy α β`.

**4. The first half of `bk-onepure`.** The first order bound is `entanglement_le_tangent`. From `lean-core` it needs duality (`exists_re_trace_mul_eq_roof`, for positive definite `ρ`) and best preparations (`exists_optimal`). A singular `ρ` has to be restricted to its support first. If `E_* = E_C` is done, this half is a corollary of it, and this route is not needed.

## Remarks

- `ConvexRoofs.site` and `ConvexRoofs.site_conjTranspose` are defined in `Density/` and also, with another meaning, in `Urns/Symmetric.lean`. No file can import both. One of the tracks should put its names in a namespace of its own.
- `Noise.lean` and `EntropyParts.lean` had two lemma names in common. Those in `Noise.lean` are now private.

## Proposed text for files of the lead

- `BOOK.md`, Section 4, after the proof: "Lean: `Coins.coins`, `Coins.roof_coinCost` ([ln-density]{.node}, not yet reviewed)."
- `BOOK.md`, Section 7, after "*If copies are cheaper, some pure state is.*": "Lean: `exists_vector_of_eCost_lt` ([ln-density]{.node}, not yet reviewed). The converse is not formalised." After "**Only the density matters.**": "In Lean only the inequality that the least entanglement per pair is at most $E_C(\rho)$ is proved (`eStar_le_eCost`)."
- `nodes/main.tex`, `dictionary.tex`, `CLAUDE.md`: nothing.
