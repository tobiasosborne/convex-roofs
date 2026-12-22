# Track `lean-density`: formation, cost and density in Lean

Read `waves/wave-08-tasks/lean-core.md` (its rules for Lean tracks bind you; its `Basic.lean` is your import, expected within the hour; start with what does not need it), `explore/book/BOOK.md` Sections 4 and 7, `explore/book/copies.md`, `explore/book/density.md`, `reviews/book-copies.md`, and the report file of track `density`.

**Idea to try first.** Much of Section 7 uses only that the cost is additive over tensor products, invariant under permutations of the pairs and bounded. So define an abstract family of costs `E n` on pure states of `n` sites with these properties, prove the theorems for every such family, and make the entropy of entanglement an instance at the end.

Targets, in this order.
1. Pure states of `n` sites as functions `(Fin n → ι) → ℂ`, tensor products, reduced states, the density (the average one-site state).
2. `E_*` for an additive cost: extensive, convex, equal to the cost on pure states, and the greatest function with these bounds (`density.md`, Section 1). Then subadditivity and "correlations never help".
3. The block construction: `E_* ≤ E_C`, and "if copies are cheaper, some pure state is" (`copies.md`, second half). It needs Schur and Horn only in the weak form: a positive matrix of rank at most `k` and trace `k` is a sum of `k` projectors on unit vectors.
4. The entropy of entanglement: von Neumann entropy of a finite matrix, additivity over tensor products, invariance, the bound `log d`, continuity. So the instance.
5. The first half of `bk-onepure` (tangent planes add when formation is additive): needs duality from `lean-core` and the derivative of the entropy cost; plan it, and do it if it is in reach.
6. **Coins** (Section 4): `N E(s) − log(N+1) ≤ min E log C(N,K) ≤ N E(s)`; Mathlib has `Real.binEntropy`. Independent of all else, good for a second delegate from the start.
7. If track `density` reports a stable proof of `E_* = E_C`: agree with it on lemmas that can be checked separately, first the cheapness of fluctuations.

Node file `nodes/ln-density.md` as in `lean-core.md`. Paths: `lean/ConvexRoofs/Density/`, `lean/ConvexRoofs/Coins.lean`, `nodes/ln-density.md`, `reviews/ln-density.md`, `scratch/ln-density*/`, `waves/wave-08-tasks/lean-density-report.md`.
