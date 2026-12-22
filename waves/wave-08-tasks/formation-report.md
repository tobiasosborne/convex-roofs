# Track `formation`: report

Orchestrator: Claude Opus 5.6. Started 2026-12-22. **Nothing is accepted yet.** Status words are those of `CLAUDE.md`.

## Found on the first day (all `draft`, hand proofs in `nodes/bk-steep.md`, no referee yet)
1. **Speed limit.** Along any joint preparation the formation `e` obeys `e' <= 2 sqrt(Vhat(e))`. For `m = 2`: with `E_F = h(sin^2 theta)`, `|theta(rho) - theta(sigma)| <= arccos F`,
   attained by pure states on the rebit circle at every distance. So for `m = 2` this is the exact modulus of continuity. For `m >= 3` the bound is exact at small distance if `m <= 46`.
2. **Best constant.** `Lambda_m = min_c max_p 2 sqrt(sum p (ln 1/p - c)^2)` should be the best constant in every `m x n`, `n >= m` (the notes had this only for `m <= 46` or `n >= 2m`). For `m >= 47` this needs
   inequality (C) of `src/bk-steep/SPEC.md`: numerical so far.
3. **`E_C`.** `|E_C(rho) - E_C(sigma)| <= C(d) sin A` with a constant that depends only on `d`, and the same for `E_F(rho^n)/n` uniformly in `n`. New ingredients: a coupling by filters, and
   `E Z^2 <= arccosh(d)^2` for the surprisal of `S(A|C)`. Operator statements tested numerically (`scratch/bk-steep/coupling.py`).

## Running
See the end of this file.

## Next
Two independent certificates of SPEC (A), (B), (C); `bk-coins`; reviews of both nodes.
