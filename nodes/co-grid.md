# co-grid — the grid linear programme of A8 (draft)

Status: draft (wave 3, code node), paused by the orchestrator mid-work.

## Unfinished (exactly what is missing)
- **Tests:** after the last change (L_A8_star, L_C2) the suite passed: 38 passed in 116 s under
  `bin/light` (close to the two-minute limit; the formation tests are the slowest).
- **Runs:** only `runs/co-grid/width_q2.csv/.json` exists, and it was made *before* L_C2 and
  L_A8_star (its `lower` column is the first-order one). Still to do: rerun q2 and run ef, q3, q4
  with the new columns: `bin/light -m 6 -- .venv/bin/python src/co-grid/run_grid.py q2 ef q3 q4`.
  q3 at 10^6 rays and q4 were never run; time them first.
- **Proof of κ_f in the node:** for a polynomial cost of degree k with
  ν ≤ f − c ≤ μ (proved by an exact pencil test), along a great circle of rays
  |f''| ≤ (μ−ν)(√(3k²−2k) + k). Derivation: Z = z^{⊗k}, ‖Z'‖² = k, ‖Z''‖² = 3k² − 2k,
  F'' = 2Re⟨Z, ÃZ''⟩ + 2⟨Z', ÃZ'⟩ with ‖Ã‖ ≤ (μ−ν)/2. Also arcsin(h)² ≤ h²/(1−h²).
  e(W) ≥ min_grid(f − y_W) − ½(κ_f + 2b)·arcsin(h)²: expand around a global minimiser
  of f − y_W, where the derivative vanishes. Still to do: write this up properly, then fill in
  the sections below (What was built, How checked, Results, Domain, Unresolved, prior work:
  Carrijo et al. 2020 eq. (4), the cutting-plane method; Audenaert–Verstraete–De Moor 2000
  Lemma 1 eq. (2); Zhu et al. 2025 eqs. (2), (4), Theorem 2 (polar projection = the
  "moving atoms" step); "Is this the natural form?").
- No refinement of the covering check for supplied rays by the checker (checker trusts it).

## Statement
For a state ρ of rank r > 1 on its support V, a finite set of rays of V with covering radius h,
0 < h² < λ_min, the grid LP U = min Σ w_i f(z_i), w ≥ 0, Σ w_i P_{z_i} = ρ satisfies
U − m_f(h) − h·osc f/(λ_min − h²) ≤ roof_f(ρ) ≤ U (A8, node al-grid). `grid_bound` returns a
certified upper bound with an ensemble of mean exactly ρ, and certified lower bounds.

## What was built (all in src/co-grid/)
- `grid.py`: `grid_bound(cost, rho, h=None, n_rays=None, seed=0, rays=None, refine=False)`.
  - Net: box-chart net (`net.py`), coordinates in Gaussian integers. Proved radius
    h² ≤ (n_max/n_min)(r−1)/(2M²); the code refuses h² ≥ λ_lo. λ_lo ≤ λ_min is proved by an
    exact LDL test.
  - Upper bound: the LP is solved with HiGHS, then repaired exactly. The ensemble
    (1−t)·w̃ plus the LDL atoms of tρ + (1−t)Δ has mean exactly ρ; its cost is exact (polynomial)
    or enclosed (`enclose`).
  - Lower bound: the maximum of L_W, L_A8, L_A8_star and L_C2. The grid minimum of f − y_W is
    taken in outward-rounded interval arithmetic (`ival.py`); spreads come from exact pencil LDL
    tests (`qexact.py`).
  - Refinement: column generation, then moving the atoms over isometries (polar
    parametrisation). The mean stays exact, then the ensemble is repaired exactly as above.
- `check.py`: independent checker (no imports from the solver; Sylvester/Bareiss positivity,
  net regenerated, exact ambient mean, exact grid minimum, all lower bounds recomputed).
- `costs.py`: variance (roof F_Q/4, rf-ratio), (Tr ZP)², entanglement entropy with a qubit factor
  (modulus h_2(h), proved in its docstring; mpmath interval enclosure).
- `run_grid.py`: width-against-grid-size runs. Tests: test/co-grid/ (qexact, ival, net, costs, grid).

## Results so far (numerical record; certified values from runs/co-grid/width_q2.csv, first-order lower only)
qubit Var(X+Z/2), exact 0.1725: n=448 h=0.088 lower −0.299; n=1928 lower −0.046; n=7976 lower
0.064; n=31296 lower 0.118; n=127736 h=0.0050 lower 0.1457; upper 0.17250000000000 (refined) at every n.
The first-order width is ≈ 5.4·h. With L_C2 (spot run, not yet in runs/): n=8000 lower 0.1701.

## Prior work (added 2026-12-13, part D of `waves/introduction-01.md`)

The roof as a linear programme over pure states with the mean fixed, and its dual over Hermitian
`X` with `E([ψ]) + Tr([ψ]X) ≥ 0` on all rays, is Carrijo, Cardoso and Avelar
(arXiv:2007.13818; Phys. Rev. A 104, 022413 (2021)), Eqs. (1)–(3); they solve the dual by
Gribik's central cutting-plane algorithm, a discretisation method (their Sec. III B), and test it
on three qubits. The dual over operators below the cost on pure states is older: Audenaert and
Braunstein (arXiv:quant-ph/0303045), Eqs. (3)–(6). Not found in the sources read (a partial
search, `explore/prior-art/LEDGER.md`, sections 1 and 4): a grid bound with a proved error term
in the covering radius and both ends confirmed in exact arithmetic by an independent checker.
