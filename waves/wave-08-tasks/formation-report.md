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

`nodes/bk-steep.md` is a complete draft. (A), (B), (C) are certified by both programs and agree (`test/bk-steep/`, 66 tests). So statement 2 above no longer rests on numerics; it still has no referee.

## Running
- node `bk-coins` (author, Opus 5.6 xhigh): `nodes/bk-coins.md`.
- review of `bk-steep`, round 1 (GPT-6.2 Sol xhigh): `reviews/bk-steep.md`.

## Next, in this order
1. Done: certificates in the node.
2. Running: review of `bk-steep` by GPT-6.2 Sol (`reviews/bk-steep.md`); weakest places to look at: the filter lemma, step 4 of Statement 5, the reduction to two values, (C).
3. Review of `bk-coins` by a fresh reviewer.
4. `dag.md` rows of both nodes; proposed text for `BOOK.md` ("Formation has no steep places") in this file.
5. For the lead: Statements 5 and 6 of `bk-steep` (the cost) could become a node of their own.

## For other tracks (draft results, not refereed)
- `density`, `lean-density`: `bk-steep`, Statement 5: `|E_F(rho^n) - E_F(sigma^n)| <= n C_d 2 sin(A/2)` for every `n`, with `C_d` depending only on `d = min(dim A, dim B)` of one pair. Proof by a coupling
  `T` with `T T+ <= rho`, `T+ T <= sigma`, `|T - sqrt(sigma)|_2 <= (2 + sqrt 2) 2 sin(A/2)`, and `E cosh Y <= d` for the surprisal `Y` of `S(A|C)`. It may replace "continuity of `E_F` per pair" where one copy is exchanged at a time.
- `prior`: we did not find in print a bound for `E_C` linear in the angle, nor the speed limit (Statement 1), nor the best constant (Statement 4). Worth a search.
