# Track `formation`: no steep places, and coins

Read: `explore/book/BOOK.md` Sections 4, 6; `formation.md`, `lipschitz.md`, `copies.md` (Sections 2 and 3, on flat preparations and paying a fraction; Section 3 has no referee), `lipschitz_interval.py`, `lipschitz_check.py` there; `reviews/book-notes*.md`; the nodes `rf-continuity`, `rf-flat`, `rb-formation`, `mc-ladder`.

Goals.
1. **`nodes/bk-steep.md`.** `|E_F(ρ) − E_F(σ)| ≤ (log₂ m + 1) sin A`, `cos A` the root fidelity. Full proof with the one-variable inequality certified by two programs that share no code (port the two scripts into `src/bk-steep/` with tests). The comparison with Wilde's bound, read in the source.
2. **The best constant.** `log₂ m` is not enough and `log₂ m + 1` is. Find the least `c(m)`, or its behaviour, with certified brackets. Is there a bound that is best at small and at large distance at once?
3. **The same for `E_C`** and for the regularised quantities: is there a dimension-only modulus of continuity in the angle? `copies.md`, seed (d), records an attempt that gives only `n log d` per step. If track `density` succeeds, `E_C` is a density functional and convexity may give more; follow its report file.
4. **`nodes/bk-coins.md`.** `N E(s) − log(N+1) ≤ min E log C(N,K) ≤ N E(s)`; the second-order term, if it is short. Flat preparations: `ρ^{⊗n}` as a mixture of pure states of equal entanglement `c_n`, with `c_n/n → E_C`, and what fidelity one gets when paying only a fraction (referee this part first).

Paths: `nodes/bk-steep.md`, `nodes/bk-coins.md`, their reviews, `src/bk-steep/`, `test/bk-steep/`, `runs/bk-steep/`, `scratch/bk-steep*/`, `waves/wave-08-tasks/formation-report.md`.
