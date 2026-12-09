# FINDINGS: the rebit numerics, core implementation (wave 4, first showing)

Status: **numerical** throughout. Nothing here is certified: the lower bounds use a minimum over
the circle found on a grid of 4096 points and refined by Brent's method, in floating point. Not
yet reviewed.

Sources of every number below: `roof.csv`, `methods.csv`, `checks.json`, `README.md` and
`pictures/<cost>.json` in this directory (written by `src/rebit/run_table.py` and
`src/rebit/run_pictures.py`), and the output of `test/rebit/test_agree.py` (command in its header).
Commit `73ea14c`, with `src/rebit` not yet committed.

## 1. What agreed

**The three methods inside core.** At each of the 2885 points (5 costs × 577) the methods give
upper bounds, and each upper bound is the cost of a real ensemble with mean m. The largest spread
between those upper bounds (`checks.json` → `table`) is:

| cost | largest spread between methods | at (r, j) | largest `err_est` (upper − lower bound) |
|---|---|---|---|
| sq | 6.55e-12 | (0.99, 24) | 2.74e-14 |
| c3 | 4.18e-10 | (0.8, 35) | 2.70e-14 |
| c4 | 8.69e-13 | (0.99, 16) | 2.82e-14 |
| q4 | 8.93e-11 | (0.95, 25) | 3.07e-14 |
| ent | 8.00e-13 | (0.95, 37) | 3.71e-14 |

So the bracket between a feasible ensemble and a dual witness closes to about 3e-14 for every
cost. That is far inside the spec's 1e-7 (and 1e-6 for `ent`). The spread between methods is at
most 4.2e-10: the LP stops at grid spacing 3e-9, and its value is the largest of the three where
they differ.

A method that returned no valid ensemble (mean off by more than 1e-11) is not counted. This
happened at 5 of the 2885 points. At 4 boundary points (|m| = 1) the SDP's ensemble read off the
kernel missed m: sq ×2, c3 ×1, q4 ×1. At `ent`, r = 0.99, j = 24 the LP's ensemble missed m.
At every one of those points the other methods gave a valid ensemble.

**The three implementations** (`test_agree.py`, 2885 common rows, none missing on either side):

| pair | sq | c3 | c4 | q4 | ent |
|---|---|---|---|---|---|
| core – astra | 7.77e-16 | 3.19e-15 | 3.89e-15 | 1.86e-13 | 9.33e-15 |
| core – neon | 1.33e-15 | 5.05e-15 | 5.00e-15 | 5.27e-15 | 9.55e-15 |
| astra – neon | 1.33e-15 | 4.16e-15 | 3.28e-15 | 1.85e-13 | 7.77e-16 |

The largest difference anywhere is 1.86e-13 (q4, core against astra, r = 0.95, j = 36).

**Closed formulas against the table** (`checks.json`; the formulas are in `src/rebit/closed.py`,
and they are not used in the computation):

- `sq`: R = u_f − 2|f̂_2|(1 − |m|²), which is z². The largest |difference| over the 577 points is 7.2e-16.
  `test_closed.py` checks three random quadratics in the same way, to 1e-9.
- `c3`: R = −1 on the triangle spanned by e^{iπ/3}, −1 and e^{−iπ/3}. 298 table points lie in it, and
  the largest |difference| is 2.2e-16. Outside it the tests find R > −1.
- `c4`: R = −1 on the square spanned by e^{i(2j+1)π/4}. 373 table points lie in it, and the largest
  |difference| is 2.2e-16.
- `ent`: R = F(|Im m|). The largest |difference| over the 577 points is 9.3e-15.

## 2. Claims of `explore/rebit/rebit.md` §§2–5, checked against the numbers

| claim (seed) | verdict | evidence |
|---|---|---|
| §2 Thm A: for degree k the roof is one Toeplitz SDP of size k+1 | **confirmed numerically** | the SDP value agrees with the LP over atoms and with the lower hull at all 2308 polynomial-cost points (spreads above) |
| §2 dual: f − y − e = \|q\|² with deg q ≤ k, contact set = zeros of q, every optimal measure on it | **confirmed** at the chosen states | `pictures/*.json`: at m = 0.35+0.2i and m = 0, t = f − y − e at the atoms is at most 4.3e-16 (q4) and 8.7e-27 (c3, m = 0); max \|t − \|q\|²\| ≤ 6.2e-15 for every polynomial cost; min t on the circle ≥ −2.3e-42 |
| §2 atoms read off the kernel of 𝕋_k(c*) | **confirmed** | the SDP's atoms (roots of a kernel vector), after Newton, give the reported ensembles; the SDP at c4, m = 0 has eigenvalues (5.7e-11, 1, 1, 1, 2): kernel of dimension 1, four roots, the whole square |
| §2 "some optimal ensemble has at most 3 atoms" | **confirmed** | every reported ensemble has ≤ 3 atoms (`checks.json` → `atom_counts`: sq 2 atoms at all 529 interior points; c3 3 atoms at 292, 2 at 237; c4 3 at 346, 2 at 183; q4 3 at 321, 2 at 208; ent 2 at all 529) |
| §2 "the contact set can have up to k points; for cos 4θ at m = 0 the optimal measure is not unique: (p, q, p, q), p + q = 1/2" | **confirmed** | `checks.json` → `c4_m0_family`: for p = 0, 0.1, 0.25, 0.4, 0.5 the cost is −1.0 and \|mean\| ≤ 7.9e-17; the roof at 0 is −1.0. The interior-point SDP returns the member p = q = 1/4 (eigenvalues above) |
| §3 table, n = 2 row: "two atoms can be strictly worse than three inside the flat triangle of cos 3θ" ([GUESS] in the seed) | **confirmed, now computed** | best two-atom ensemble V₂ (`src/rebit/twoatom.py`, minimum over chords through m), `checks.json` → `two_atoms`: c3 at m = 0: V₂ = −1.2e-15 (every diameter costs 0) against R = −1; at 0.35+0.2i: V₂ = −0.8785 against −1; at 0.2i: −0.4988; at −0.3: −0.4365; at 0.1: −0.2960 |
| (new, same row) the same happens for cos 4θ off its diagonals | **found** | c4 at 0.35+0.2i: V₂ = −0.9110125 against R = −1. On a diagonal two atoms suffice: m = 0 and m = 0.3+0.3i give V₂ = −1.0 |
| §5 quadratics: R = u_f − 2\|f̂_2\|(1 − \|m\|²), chords all parallel | **confirmed** | closed-formula difference as in §1; the tiling of `sq` has no flat face, and every chord satisfies θ + θ' ≡ 0 (the lines z = const, vertical in the house picture with z right and x up) to within 5.6e-11 (`tiling_sq_chord_direction_max_dev`). Uniqueness of the optimal ensemble was not tested separately |
| §5 cos 3θ, cos 4θ: R = −1 on the triangle / square | **confirmed** | as in §1; the tiling (`pictures/c3.json`, `pictures/c4.json`) finds exactly one flat polygon for each, with corners (1.0471975511965976, 3.141592653589793, 5.235987755982989) and (0.785398…, 2.356194…, 3.926990…, 5.497787…), all refined by Newton |
| §5 "the chords outside the flat faces have not yet been computed" | **now computed** | `pictures/{c3,c4}.json` → `tiling.chords`: 360 chords each, every one refined to an exact double tangent (0 unrefined) |
| §5 entropy: R = F(\|x\|), chords x = const | **confirmed** | closed-formula difference 9.3e-15; tiling of `ent`: no flat face, every chord satisfies θ + θ' ≡ π (the lines x = const, horizontal in the house picture) to within 3.8e-10 |
| q4 (not in the seed) | **found** | two flat triangles, corners (2.63850, 4.10099, 5.26294) and (0.97177, 2.51952, 5.39000) (`pictures/q4.json`); both m = 0.35+0.2i and m = 0 lie in the second, so they share one witness |

**Not examined here:** the seed's guessed rates (1/M² for polynomial densities, 1/G² for the
grid LP, log k / k² for truncating the entropy), §4 (Schur parameters), "never a density" beyond
the singular optimal Toeplitz matrices seen above, and §6 (bosons). I built no SDP on a
truncation of the entropy cost. The spec does not need one, and it would only measure the
truncation error.

## 3. Largest differences and their causes

- Between core's own methods: 4.18e-10 (c3, r = 0.8, j = 35). The cause is the final grid spacing
  of the refined LP. All other values at that point agree to 1e-14.
- Between implementations: 1.86e-13 (q4, astra against core and neon at r = 0.95, j = 36).
  Core and neon agree there to 5e-15, so the difference is on astra's side and well inside
  tolerance.
- The witness bound and the ensemble agree to ≤ 3.7e-14 at every point, so `err_est` in
  `roof.csv` is at most 3.7e-14. That is a numerical bracket, not a certified one.

## 4. Unresolved

- The minimum of f − y over the circle is not computed in interval arithmetic. A certified
  version would follow `src/co-grid/check.py`: exact rationals and an enclosure of the
  trigonometric polynomial.
- At |m| = 1 the SDP's own ensemble is not accurate to 1e-11 at 4 points. The value there is
  f(arg m) by the extreme-point argument, and the tests check the SDP's value there only to 1e-6.
