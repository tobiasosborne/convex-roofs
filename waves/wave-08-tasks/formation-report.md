# Track `formation`: report at the wind-up

Orchestrator: Claude Opus 5.6. 2026-12-22, stopped at about 18:15 on the user's order. Status words are those of `CLAUDE.md`.

## Accepted
Nothing.

## Draft
**`nodes/bk-steep.md`** (six statements, proofs written; round 1 by GPT-6.2 Sol, `reviews/bk-steep.md`: FIX NEEDED, no blocker, four major issues)
1. Speed limit: `|T_m(E_F(rho)) - T_m(E_F(sigma))| <= arccos F`.
2. For `m = 2`, with `E_F = h(sin^2 theta)`: `|theta(rho) - theta(sigma)| <= arccos F`, attained at every distance by pure states on the rebit circle. For `3 <= m <= 46` the bound of 1 is exact at small distance only.
3. `|Delta E_F| <= Lambda_m sin A`, with `ln m < Lambda_m <= ln 2m` (nats).
4. `Lambda_m` is the best constant for every `n >= m >= 2`.
5. `|E_C(rho) - E_C(sigma)| <= C_d 2 sin(A/2)`, `C_d = 2(2+sqrt 2)(ln d + arccosh d)` nats, and the same for `E_F(rho^n)/n`, uniformly in `n`.
6. `|E_C(rho) - E_C(sigma)| <= 2 arccosh(d) sqrt(eps(2-eps))` nats in trace norm.

Checks by program: the inequalities (A), (B), (C) of `src/bk-steep/SPEC.md` hold by `src/bk-steep/exact/` (integers only) and by `src/bk-steep/intervals/`, which share no code and agree (66 tests; the reviewer reproduced both outputs and read the hand steps).
The interval program assumes the accuracy of mpmath's `log`, `exp`, `pi`; so it is not a second certificate in the strict sense. The operator lemmas of 5 and 6 were tested in floating point only (`scratch/bk-steep/coupling.py`, `condent.py`).

After the review, corrected in the node: a false sentence before the filter lemma, an unproved one before Statement 6, credits (Tan and Tan; Shirokov; Streltsov et al.), the standing of the interval program. Still open from the review: issue 1 (the bounds themselves), issue 4 (derivative of the entropy at a change of rank; finite dimensions in 5 and 6), all minor points.
Known before us: most of Statement 6 (Tan and Tan, arXiv:2610.25299, Corollary 2, with Winter's proof), and Statement 2 for two qubits (it follows from Streltsov, Kampermann, Bruss, Eq. (41)).

**`nodes/bk-coins.md`** (eight statements; no referee; its author has not reread it as a whole; its first paragraph lists what is missing)
- Proofs written, no draft node used: coins count words; the gap `1/2 log N + O(1)`; every state is a mixture of pure states of one price; `c_n/n -> E_C`; `c_n <= n E_F + 1 + eps_n`.
- Paying the fraction `x` of the cost gives fidelity tending to `x`: proof written for pure states and Schmidt spans. For other mixed states it is conditional on the draft `bk-density`, 1(b) and 3(c).
- The upper bound of Statement 6 is conditional on `bk-steep`, 3.

## Failed or not reached
- Winter's coupling gives only order `sqrt A` in the angle for `E_C`. The filter coupling replaced it.
- For `m >= 3` at intermediate distance the exact modulus is not known. A linear program agrees with the pure states within its grid error of about 1e-2 (`scratch/bk-steep/modulus.py`): numerical.
- `C_d` in Statement 5 is not sharp. The best constant for `E_C` was not found.

## Next step for a successor, in this order
1. `bk-steep`: do issues 1 and 4 and the minor points of `reviews/bk-steep.md`; then round 2. The review also gives three shorter proofs, which I have not worked through: a filter lemma with `1+sqrt 2` in place of `2+sqrt 2`, which would lower `C_d`; an upper bound `Lambda_m <= ln 2m` without half of (A); an explicit arcsine tail of `T_m`.
   Then a first review of `bk-coins`, by a fresh reviewer; its least tested places are 5(b) and 7.
2. Does Theorem 5 of Parentin and Ganardi, arXiv:2612.27193 (the same number `x`, with a catalyst) imply Statement 8 of `bk-coins`? Not checked. Until then do not call Statement 8 new.
3. Reread `bk-coins` as a whole and run the house renderer on both nodes (not done).
4. The nodes cite scripts in `scratch/bk-steep/` and `scratch/bk-coins/`, which are untracked. Move the ones worth keeping to `src/`.
5. Perhaps give Statements 5 and 6 of `bk-steep` a node of their own.

## For other tracks
- `density`, `lean-density`: Statement 5 of `bk-steep` is linear in the angle for every `n`, with a constant that depends only on `d` of one pair. Draft.
- `prior`: we did not find in print Statements 1, 4, 5 of `bk-steep`, or 2 beyond two qubits; the search was short. The exchange of one copy at a time, with Winter's modulus, is in arXiv:2612.29274, proof of Theorem 11, after Eq. (85).
- Code: in mpmath, `mpf(x.a)` rounds an interval endpoint to nearest, not outward. Program 1 had this and it was fixed; other `iv` code of the repo was not checked.

## Proposed text for `BOOK.md`, section "Formation has no steep places" (all of it `draft`)
> Let `cos A` be the root fidelity of two states of an `m x n` system, `m <= n`. Then `|E_F(rho) - E_F(sigma)| <= Lambda_m sin A`, where `Lambda_m = min_c max_p 2 (sum_i p_i (ln(1/p_i) - c)^2)^(1/2)` nats and `ln m < Lambda_m <= ln 2m`. No smaller constant works, for any `n >= m`.
> For a qubit and any partner write `E_F = h(sin^2 theta)` with `0 <= theta <= pi/4`. Then `|theta(rho) - theta(sigma)| <= A`, and pure states on the rebit circle attain this at every distance.
> The cost obeys `|E_C(rho) - E_C(sigma)| <= C_d 2 sin(A/2)` with `C_d = 2(2+sqrt 2)(ln d + arccosh d)` nats, `d = m`. This constant is not the best one.
> Status: draft (`bk-steep`). One-variable inequalities checked by two programs; the first review asks for corrections. For two qubits the second paragraph follows from known results.

And for the section on copies:
> `rho^{⊗n}` is a mixture of pure states that all have the same entanglement `c_n`, with `c_n <= n E_F(rho) + 1 + eps_n`, `eps_n -> 0`, and `c_n/n -> E_C(rho)`. Who pays only the fraction `x` of the cost reaches a fidelity that tends to `x`; this is proved in draft for pure states and for states on a Schmidt span, and otherwise given `bk-density`. Status: draft (`bk-coins`), not refereed.
