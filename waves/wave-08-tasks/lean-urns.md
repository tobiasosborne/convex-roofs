# Track `lean-urns`: bosons, chords and the two urns in Lean

Read `waves/wave-08-tasks/lean-core.md` (its rules for Lean tracks bind you; its `Basic.lean` is your import, expected within the hour; start with what does not need it), `explore/book/BOOK.md` Section 3, `explore/book/ensemble.md`, `explore/book/urns.md`, and the report file of track `urns`.

Targets, in this order.
1. **Symmetric space.** `N` particles as functions `(Fin N → ι) → ℂ`, symmetric vectors, states on them, one-particle density, the average `Ā` of a one-particle observable, condensates `u^{⊗N}`.
2. **The spin identity by swaps.** On a qubit `X⊗X + Y⊗Y + Z⊗Z = 2 SWAP − 1`, so on symmetric vectors `X̄² + Ȳ² + Z̄² = 1 + 2/N`. No representation theory needed.
3. **Chords.** For a state `G` of `N` bosons on a qubit with `|r| < 1`, an explicit finite ensemble with `Var_G(Ā) = (1 + 2/(N(1−|r|²))) Var⟨A⟩_Ψ` for all Hermitian `A`. Then the rank-two formula for quadratic costs.
4. **Two urns.** `L_N ≤ R_f` (condensates), the gap bound, and `R_f ≤ Σ_k ⟨Ā_k²⟩` by the nearest condensate: condensates span the symmetric space, a nearest one exists by compactness, first and second variation. The last step uses duality from `lean-core`; take it as a hypothesis until it lands.
5. **Two bosons on a qubit** (Theorem 2 of `ensemble.md`): the three-point inequality (*) is a pure statement about convex functions and can be done at any time.

Node file `nodes/ln-urns.md` as in `lean-core.md`. Paths: `lean/ConvexRoofs/Urns/`, `nodes/ln-urns.md`, `reviews/ln-urns.md`, `scratch/ln-urns*/`, `waves/wave-08-tasks/lean-urns-report.md`.
