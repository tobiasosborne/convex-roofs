# Track `urns`: two urns, chords, and which costs work for three and more bosons

Read: `explore/book/BOOK.md` Section 3; `bosons.md`, `urns.md`, `ensemble.md` there; the reviews `reviews/book-notes*.md`; nodes `bo-gap`, `bo-lastparticle`, `bo-lastparticle-sharp`, `fd-fock`, `qb-bosons`, `rb-bosons`. The chord theorem and Theorem 2 of `ensemble.md` have
no referee's report yet; the lead checked both proofs by hand.

Goals.
1. **`nodes/bk-urns.md` (vital).** `L_N ≤ R_f ≤ Σ_k ⟨Ā_k²⟩` for costs that are sums of squares; the gap bound; one ensemble for all squares; only squares work for all `N`. The proof that only squares work (`urns.md`, Theorem 2) is the longest: write it out and have it attacked.
2. **`nodes/bk-chords.md`.** `Var_G(Ā) = (1 + 2/(N(1−|r|²))) Var⟨A⟩_Ψ` by random chords, its consequences (which covariance matrices are possible, the rank-two formula of T. J. Osborne, spin squeezing), and the theorem for two bosons on a qubit.
3. **The open question.** For `N ≥ 3` bosons on a qubit, is there one ensemble with `E φ(⟨A⟩) ≤ ⟨φ(Ā)⟩` for all `A` and all `φ` with `φ` and `φ''` convex? About 113,000 evaluations at `N = 3, 4` found no counterexample. Prove it, or find one. "Only squares" forces failure for large `N`, so
   there is a largest `N` for each `φ`: find how it behaves. (First failures seen: `x⁴` at `N = 80`, `e^x` at `N = 2000`.)
4. A construction in dimension three and more in place of the separation argument, or a proof that none of a natural kind exists. What replaces the constant `|r|² + tr P = 1` there?

Paths: `nodes/bk-urns.md`, `nodes/bk-chords.md`, their reviews, `src/bk-urns/`, `test/bk-urns/`, `runs/bk-urns/`, `scratch/bk-urns*/`, `waves/wave-08-tasks/urns-report.md`. Tell `lean-urns` through your report file which statements are stable.
