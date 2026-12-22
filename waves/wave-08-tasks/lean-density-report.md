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

## State

| File | Content | State |
|---|---|---|
| `Density/Sites`, `Cost`, `Attain`, `Product`, `UnitSum` | sites, reduced matrices, additive costs, weak Schur-Horn | proved |
| `Density/Least.lean` | `E_*`, the block construction `eStar_mix_le` | proved |
| `Density/Formation.lean` | `E_* ≤ E_C ≤ E_F`; "if copies are cheaper, some pure state is"; `E_*` convex; mixtures never beat one vector | proved |
| `Density/Limit.lean` | `E_C` is the limit of `E_F(ρ^{⊗n})/n` | proved |
| `Density/Block.lean` | blocks of sites as sites, reduced matrices of blocks | proved |
| `Density/Entropy*.lean` | the entropy instance, continuity, first order bound | proved (delegate `entropy`) |
| `Coins.lean` | Section 4, all statements | proved (delegate `coins`) |
| `Density/Mixed.lean` | `PartCost`, the properties (h0) to (h3) | definition |
| `Density/EntropyParts.lean` | (h0) to (h3) for the entropy of Alice's part | to do |
| `Density/Kraus.lean` | steps 2 and 3 | to do |
| `Density/Perturb.lean` | step 4 | to do |
| `Density/Main.lean` | steps 1 and 5, `E_* = E_C` | to do |
| `Density/Pure`, `Universal`, `Correlation` | value on pure states, greatest extensive function, correlations never help | to do |

No reviewer has compared any statement with the text yet.
