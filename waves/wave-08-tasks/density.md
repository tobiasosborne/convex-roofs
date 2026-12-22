# Track `density` (vital): does the entanglement cost see only the density?

**The claim.** Let `E_*(ρ) = inf E(χ)/n` over all `n` and all pure states `χ` of `n` pairs whose average one-pair state is `ρ`. Then `E_*(ρ) = E_C(ρ)`.
If true it is the strongest result of the Book strand, and `bk-onepure` becomes a corollary. It has two sketches and no referee. **Assume it may be false.**

Read: `explore/book/BOOK.md` Section 7 (the lead's sketch by fluctuations), `explore/book/density.md` (universal property; the sketch by highest weights; antisymmetric states),
`explore/book/copies.md`, `reviews/book-copies.md`, `explore/book/formation.md`, nodes `mc-ladder`, `mc-infinite`, `mc-bosons`.

Goals, in this order.
1. **Attack it first.** One delegate hunts for a counterexample or a contradiction with known theorems: consequences such as `E_C(ω) ≥ n E_C(ρ)` for all `ω` of `n` pairs with density `ρ`,
   locking, flagged mixtures, what it would say about regularised minimum output entropy, analogues with other additive costs where the answer is known. Another referees the two sketches as they stand.
2. **`nodes/bk-density.md`**: the full proof. In the fluctuation route the parts are: (a) a bounded function of finitely many fluctuations `M^{-1/2} Σ_k (A_k − tr ρA)` raises the log Schmidt rank by `o(M)`;
   (b) the central limit theorem for `χ^{⊗N}`, whose limit algebra depends only on `ρ`; (c) cheap operators that take one limit state to the other, including the classical directions, which may be degenerate for `χ`;
   (d) **the step not written out**: from convergence of expectations to trace norm for permutation averaged states (few excitations carry almost all the weight; `O(√M)` extra pairs in random numbers make the law of
   the Young diagrams smooth on the scale of the lattice); (e) continuity of `E_F` per pair, and removing the assumption of distinct eigenvalues by convexity, on both sides. Every limit with its order and its uniformity. Say which known theorem
   (quantum local asymptotic normality, Kahn and Guţă; quantum central limit theorems) can carry (b) to (d), after reading it. Prefer the shortest complete proof; try for a direct one that avoids limits.
3. **The general form.** Which costs have the property? Entanglement enters only through additivity, permutation invariance, continuity and "few-site operations are cheap". State the theorem for such costs if that is no longer. Then ask
   what it says for the Holevo capacity with a constraint on the average input.
4. **`nodes/bk-onepure.md`**: "one pure state decides whether `E_C < E_F`", with its own proof that does not use `bk-density`, from `copies.md` and its review. It is close to finished.
5. A numerical check where one is possible: small `M`, two-qubit supports where `E_F` is known; at least the operator statements of (a) to (d).

Paths: `nodes/bk-density.md`, `nodes/bk-onepure.md`, `reviews/` of the same names, `src/bk-density/`, `test/bk-density/`, `runs/bk-density/`, `scratch/bk-density*/`, `waves/wave-08-tasks/density-report.md`. Both nodes are vital: one Sol and one Opus review each.
Tell track `lean-density` (through your report file) as soon as a statement is stable enough to formalise.
