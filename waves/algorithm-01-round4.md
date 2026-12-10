# Algorithm 1, prover round 4: how far in rank does pricing on symmetric copies go?

Advisor's brief (Claude Fable 5.2), 2026-12-10. Statement 16 of `nodes/al-lower.md` closed random
states of rank 2, 3, 4 at `d = 20` to gold with no branching: a Hermite interpolant `p` of
`−x log₂ x` (below it everywhere, tangent at chosen nodes), the symbol `tr p(σ_z) − y_W(z)` lifted
to `N` symmetric copies of the support, and one smallest eigenvalue of a matrix of side
`C(r + N − 1, N)`. That is the thesis of the whole project (roofs live on the bosonic Fock space
of the support) turned into a certificate. `al-lower` is now with its reviewers for round 2 and
should not grow further. **This round is a new node, `nodes/al-copies.md`** (code
`src/al-copies/`, tests `test/al-copies/`, runs `runs/al-copies/`), which depends on `al-lower`.

The user's north star: "d = 20 with good certificate intervals" (gold `U − L ≤ 0.05` bit or 2 %;
silver `≤ 0.2` bit or 10 %); the end is a package that computes roofs, not only the formation.

1. **The frontier in rank at `d = 20`.** Random states of rank 5, 6, 8, 12, 16, 32, 64 (same
   generator and seeds convention as the nine draws). For each: the best interval, and which of
   three things limits it: (a) the loss of the polynomial at the atoms (Statement 9: computable
   in advance for each degree and set of nodes, so compute the table first), (b) the error of the
   relaxation to `N` copies, (c) the size `C(r + N − 1, N)` (rank 8: 6435 at `N = 8`; rank 16:
   3876 at `N = 4`, 54 264 at `N = 6`; rank 32: 52 360 at `N = 4`). Where does gold end, where
   silver?
2. **Make (b) and (c) cheaper, with proofs.**
   - How does the error of the `N`-copy relaxation depend on `N`, the rank, and the instance
     (`bo-twobody`, `bo-lastparticle`, `bo-gap` give general rates; is there an instance-dependent
     statement in terms of the margin and curvature of the slack, the quantities of `al-smoothed`)?
     In the nine draws, what did raising `N` from `2j` to 14 buy?
   - Terms that tighten the relaxation at fixed `N` (Muse's Idea 1: operators that are
     non-negative on product-across-copies states; your Statement 12 says they are valid). Do they
     let a smaller `N` do the work of a larger one?
   - Matrix-free pricing with a real certificate: the operator is a sum of lifted few-body terms,
     so it can be applied without being stored; Statement 6 says how a Ritz value becomes a proof
     (a verified subspace plus a bound on the complement). Make that work at side `10⁵` to `10⁶`,
     or say why it cannot.
   - Symmetry and structure that shrink the space (the atoms' span, local unitary invariances of
     the instance, low Schmidt rank of the support vectors).
   - The polynomial on a cap: with Statement 14's caps, nodes fitted to the cap, lower degree and
     `N` per cap. Does a little branching buy a lot of rank?
3. **Roofs in general.** For which costs `f` of the Schmidt spectrum does the same construction
   give a minorant (sign conditions on derivatives; Rényi and Tsallis entropies, the concurrence
   and its powers, polynomial costs where the interpolant is exact)? State it as a theorem about a
   class of `f`, with the formation as the worked example and one other cost run numerically.
4. **Full rank, once more, with this tool.** At `r = 400` only `N = 2` fits, which is a purity
   bound and loses 0.28 bit at the atoms. Is there a way to bring the polynomial floor to bear on
   a full-rank state through a low-rank piece of it (a field supported on a subspace, a local
   projection or filter that lowers the rank and loses little by Statement 1, a decomposition of
   the pricing problem)? States of full rank with a few dominant eigenvalues (a pure state with
   noise, a thermal state at low temperature) are what users will bring first: aim there, and say
   what interval the best method gives at `d = 20` for a random pure state mixed with 1 %, 5 %,
   20 % white noise.

House rules as before (plain language, self-contained, proved / cited / measured kept apart,
"For the coder, now" at the end, no commits). The machine is heavily loaded: one run at a time,
`bin/light` unless a run needs more, then the `systemd-run` scope with at most 4 threads.
