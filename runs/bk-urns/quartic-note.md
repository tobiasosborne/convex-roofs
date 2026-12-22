# x^4 for N = 3 to 7: does (J) hold?

Note of 22 December 2026, stopped early on order after about 15 minutes. Nothing here is accepted or refereed.

**Status.** No failure of (J) for x^4 was found at N = 3, 4, 5, 6, 7. This is `numerical` and the search was narrow. The question stays **open**.
Nothing is proved. For N = 5 and 6 only the states near sharp J_z = m were tested, with no random starts.
The random search failed its control at N = 9 and 10 (below), so its silence at N = 3, 4, 7 is weak evidence.

## What is computed

Up to its affine part and a factor, (a + b x)^4 with b not 0 is psi(x) = 6c^2 x^2 + 4cs x^3 + s^2 x^4, x = n.v, (c,s) = (cos t, sin t).
For a function psi and a law with mean x0 let gap = E psi - psi(x0). For a pure state G put

    kappa(G) = min over measures mu on the sphere with mean r of max over (n,t) of gap_mu(psi)/gap_G(psi).

(J) holds for x^4 at N if and only if kappa(G) <= 1 for all pure G (mixed G: mix the measures; states with a sharp axis: as limits). This step is a short argument, not written out.
kappa comes from a linear program with points and tests added by a continuous search. The dual gives LB, the ensemble gives UB.
"Relative slack" is 1 - kappa. LB and UB are floating point, and both rely on a global search over a grid with Newton steps, so they are not certified.

## Table (all `numerical`)

"Limit" is the reciprocal of the number printed by `scratch/bk-urns/crit.py`, largest over m. It is the orchestrator's second-order criterion.
"Largest seen" is over the tilted states below, second version of the code unless marked v1.

| N | limit (at m) | largest kappa seen | slack there | random search: starts, kappa evaluations, best | failure found |
|---|---|---|---|---|---|
| 2 | 0.62527 (0) | 0.62407 (v1) | 0.376 | smoke test, 3 climbs, 0.599 | no |
| 3 | 0.72212 (1/2) | 0.72043 (search, start near m = 1/2) | 0.280 | 4, 15, 0.72043; smoke test, 2 climbs, 0.653 | no |
| 4 | 0.83369 (0) | 0.83197 | 0.168 | 3, 30, 0.75363; 5, 320, 0.66667 | no |
| 5 | 0.88429 (1/2) | 0.88225 (v1) | 0.118 | none | no |
| 6 | 0.93790 (0) | 0.93601 | 0.064 | none | no |
| 7 | 0.96866 (1/2) | 0.96444 (v1) | 0.036 | 3, 14, 0.77871 | no |
| 8 | 1.00042 (0) | 0.99799 (v1) | 0.002 | none | not seen here, eps not small enough |
| 9 | 1.02105 (1/2) | 0.99957 (v1, m = 3/2) | 0.0004 | 3, 148 and 3, 115, both 0.81818 | not seen here, see below |
| 10 | 1.04211 (0) | 1.04018 | -0.040 | 1, 2 and 4, 183, both 0.83333 | **yes, on the tilted states only** |

Seeds: 0 for the smoke test, 1 for `search.py`, 1 for `hop.py` at N = 4 and 9, 2 for `hop.py` at N = 9 and 10.
Tolerance on UB - LB: 1e-5 for the tilted states, 1e-6 for `search.py`, 1e-3 inside `hop.py` with 1e-6 at the end.

## The family with a sharp axis

    G = |m> + eps ( sqrt(b-) |m+1> + sqrt(b+) |m-1> ) / sqrt(b+ + b-),   b+- = j(j+1) - m(m +- 1),   normalised, eps = 0.3, 0.1, 0.03, 0.01.

- At every N and m where several eps gave a value, kappa grows as eps falls, and approaches the limit from below. Example N = 6, m = 0: 0.74225, 0.89778, 0.93071, 0.93601, limit 0.93790.
  This agrees with the second-order criterion, by a different computation.
- N = 10, m = 0: kappa = 1.00036 at eps = 0.1 and 1.04018 at eps = 0.01. Also m = 1: 1.02795 at eps = 0.03. m = 2: 1.00531 at eps = 0.03. So x^4 fails at N = 10 on explicit states.
  The violation is relative to gap_G, which is of order eps^2. The absolute size was not recorded, nor were the tests (a_k, b_k, n_k, w).
  It was **not** confirmed by exact diagonalisation.
- N = 9, m = 1/2, eps = 0.03 returned LB 0.99398 above UB 0.92356. That is impossible, so the v1 grid missed a narrow peak. Finer grids near sharp axes were then added (v2). The v2 run was cut off before N = 9, 8, 7.
  The v1 numbers for N = 7, 8, 9 are therefore less safe: their UB can be too low, and LB is the figure quoted.
- Many LPs failed (printed as -1, 9), in v1 74 of 100 and in v2 15 of 48. In v1, among N <= 7, no value was obtained for N = 5, m = 3/2, for N = 6, m = 2, or for N = 7, m = 5/2. In v2, N = 6 was finished for m = 0 only.

## Controls

- N = 2, x^4: no failure. Passed, on few states.
- N = 10, x^4: failure found on the tilted states. The random search did **not** find it. It stops at kappa = N/(N+2), at r = 0. **Failed** for the search. The same at N = 9.
- (x)_+^3 at N = 3 and 4: **not done**.

## Two remarks, both `sketch`

1. *Why the search stops.* The sum of the squares of three orthogonal components is 1 on the sphere and 1 + 2/N on the bosons. So kappa(G) >= (1-|r|^2)/(1-|r|^2+2/N) for every G,
   largest at r = 0 with value N/(N+2). With this dual the seesaw sees no direction to climb. A better search must leave this plateau, for example with several duals at once, and must weight starts near sharp axes.
2. *A pattern.* For N = 3 to 7 no computed kappa exceeds the largest limit in the table, which is the limit of a sharp axis with m = 0 or 1/2. If this holds for all states, (J) for x^4 is true exactly for N <= 7, since the limit is below 1 there.
   This is a guess. No ensemble that would prove it was found, and no sum-of-squares certificate was tried.

## Unfinished

Hinge control; exact diagonalisation of the N = 10 violation; v2 runs at N = 7, 8, 9; random search at N = 5 and 6; the three-parameter scan at N = 3; repair of the LP failures.

## Commands (from the repo root)

`q4.py` is the library, now v2. The rows marked v1, `t0.py`, `search.py` and `hop.py` used earlier states of it that were not kept, so a rerun need not give the same digits.

    bin/light -- .venv/bin/python scratch/bk-urns/crit.py
    bin/light -- .venv/bin/python scratch/bk-urns-quartic/t0.py                  # cut off at 100 s, during N = 3
    bin/light -- .venv/bin/python scratch/bk-urns-quartic/search.py N 1 50       # N = 3, 4, 7, 10
    bin/light -- .venv/bin/python scratch/bk-urns-quartic/hop.py N 1 50          # N = 4, 9
    bin/light -- .venv/bin/python scratch/bk-urns-quartic/hop.py 9 2 50 dicke 1
    bin/light -- .venv/bin/python scratch/bk-urns-quartic/hop.py 10 2 50 dicke 0
    bin/light -- .venv/bin/python scratch/bk-urns-quartic/tilt.py 2 3 4 5 6      # v2 cut off at 58 s
    bin/light -- .venv/bin/python scratch/bk-urns-quartic/tilt.py 10 9 8 7       # v2 cut off at 58 s, after N = 10
