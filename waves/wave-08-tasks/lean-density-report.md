# Track `lean-density`: report

Orchestrator: Claude Opus 5.6. Kept current; a successor starts here.

## Design

- A *site* is one pair, with basis states `ι`. A vector of the finite set `S` of sites is `χ : (S → ι) → ℂ`. `lean/ConvexRoofs/Density/Sites.lean`: `proj`, `tens`, `relabel`, `site k ω` (reduced matrix), `density ω`.
- `Density/Cost.lean`: `AdditiveCost ι`, a cost for all finite sets of sites, homogeneous, additive on tensor products, blind to the names of the sites, at most `C n` on `n` sites. All of `BOOK.md` Section 7 except the
  tangent planes is to be proved for every `AdditiveCost`. The entropy of entanglement is an instance with `ι = α × β`.
- The block construction: the triples (sum of the one-site matrices, number of sites, cost) reached by unit vectors form an additive submonoid. So copies and products need no big tensor products.
- Schur and Horn in the weak form: `A ≥ 0` on `ι` with trace the integer `k ≥ |ι|` is a sum of `k` projectors on unit vectors. No rank is needed.
- First half of `bk-onepure`: the only analytic input is a one-sided one, `F(ψ + εη) ≤ F(ψ) + ε Re⟨η, g(ψ)⟩ + o(ε)` with `g(ψ⊗φ) = g(ψ)⊗φ + ψ⊗g(φ)`. For the entropy this is Klein's inequality.

## State

| File | Content | State |
|---|---|---|
| `Density/Sites.lean` | sites, tensor products, reduced matrices | builds |
| `Density/Cost.lean` | `AdditiveCost` | builds |
| `Density/Least.lean` | attainable triples, `E_*`, blocks, `E_C` | orchestrator, in work |
| `Density/Entropy*.lean` | the entropy instance | delegate `entropy` |
| `Coins.lean` | Section 4 | delegate `coins` |
