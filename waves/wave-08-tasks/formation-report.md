# Track `formation`: report

Orchestrator: Claude Opus 5.6. Started 2026-12-22. **Nothing is accepted yet.** Status words are those of `CLAUDE.md`.

## Found on the first day (all `draft`, hand proofs in `nodes/bk-steep.md`, no referee yet)
1. **Speed limit.** Along any joint preparation the formation `e` obeys `e' <= 2 sqrt(Vhat(e))`. For `m = 2`: with `E_F = h(sin^2 theta)`, `|theta(rho) - theta(sigma)| <= arccos F`,
   attained by pure states on the rebit circle at every distance. So for `m = 2` this is the exact modulus of continuity. For `m >= 3` the bound is exact at small distance if `m <= 46`.
2. **Best constant.** `Lambda_m = min_c max_p 2 sqrt(sum p (ln 1/p - c)^2)` should be the best constant in every `m x n`, `n >= m` (the notes had this only for `m <= 46` or `n >= 2m`). For `m >= 47` this needs
   inequality (C) of `src/bk-steep/SPEC.md`: numerical so far.
3. **`E_C`.** `|E_C(rho) - E_C(sigma)| <= C(d) sin A` with a constant that depends only on `d`, and the same for `E_F(rho^n)/n` uniformly in `n`. New ingredients: a coupling by filters, and
   `E Z^2 <= arccosh(d)^2` for the surprisal of `S(A|C)`. Operator statements tested numerically (`scratch/bk-steep/coupling.py`).

4. **Trace norm.** `|E_C(rho) - E_C(sigma)| <= 2 arccosh(d) sqrt(eps(2-eps))` nats, no remainder (Winter's coupling and the arccosh bound); also `S(A|C)` with quantum `C` is Lipschitz in the angle.
5. **Fraction.** Expected: paying a fraction `x` gives fidelity exactly `x` for pure states; for mixed states this needs a strong converse for the cost, which seems open in print.

`nodes/bk-steep.md` is a complete draft except for the computations (A), (B), (C).

## Running (three delegates, Opus 5.6)
- certificate 1, intervals: `src/bk-steep/intervals/`; certificate 2, exact integers: `src/bk-steep/exact/`. They must share no code.
- node `bk-coins` (author, effort xhigh): `nodes/bk-coins.md`.

## Next, in this order
1. When the certificates are in: check the uniform argument in each README, put the numbers in the node, run the suite, land.
2. Review of `bk-steep` by GPT-6.2 Sol (`reviews/bk-steep.md`); weakest places to look at: the filter lemma, step 4 of Statement 5, the reduction to two values, (C).
3. Review of `bk-coins` by a fresh reviewer.
4. `dag.md` rows of both nodes; proposed text for `BOOK.md` ("Formation has no steep places") in this file.
5. For the lead: Statements 5 and 6 of `bk-steep` (the cost) could become a node of their own.
