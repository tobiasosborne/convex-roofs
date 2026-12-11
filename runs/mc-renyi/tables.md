### Table 1. Thresholds and exact values per d (two copies)

| d | k = dim V | ζ₂ (exact optimum of the corrected programme) | −log₂ ζ₂ | m₂(∞) = log₂(2d/(d−1)) | b₂ at p = ∞ | p_s (trial's local-stability crossing; numerical) | p_T (trial cost = 2) | first grid p with a binding witness | p_G (Grudka et al. sufficient) |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 3 | 1/4 | 2.0000 | 1.5850 | 0.2075 | 3.0000 | 4.782311 | 4.8073 | 4.8188 |
| 4 | 6 | 9/34 | 1.9175 | 1.4150 | 0.2925 | 2.0000 | 3.397945 | 3.4229 | 3.4190 |
| 5 | 10 | 2/7 | 1.8074 | 1.3219 | 0.3390 | 1.7147 | 2.934649 | 2.9596 | 2.9495 |
| 6 | 15 | 65/212 | 1.7056 | 1.2630 | 0.3685 | 1.5886 | 2.702437 | 2.7274 | 2.7138 |
| 7 | 21 | 27/83 | 1.6202 | 1.2224 | 0.3888 | 1.5211 | 2.562872 | 2.5629 | 2.5720 |
| 8 | 28 | 14/41 | 1.5502 | 1.1926 | 0.4037 | 1.4807 | 2.469705 | 2.4947 | 2.4772 |

Sources: `ppt_lp.json` (ζ₂, exact rationals, dual and primal certificates checked by `check_certificate.py`), `twocopy_d<d>.json` (p_T, the grid), `trial_branch.json` (p_s, numerical). m₂(∞) and b₂(∞) are the closed forms of Statement 6.

### Table 2. The binding b₂ = 1 − m₂/2 as a rigorous interval (bits per site)

| d | p = 0.5 | p = 1.0 | p = 2.0 | p = 3.0 | p = 4.0 | p = 5.0 | p = 6.0 | p = inf |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | 0 (exact) | [0.0108, 0.0519] | [0.0493, 0.0831] | ≈0.2075 (exact formula) |
| 4 | [0.0000, 0.0413] | [0.0000, 0.0413] | [0.0000, 0.0413] | [0.0000, 0.1669] | [0.0571, 0.2088] | [0.1156, 0.2297] | [0.1509, 0.2423] | ≈0.2925 (exact formula) |
| 5 | [0.0000, 0.0964] | [0.0000, 0.0964] | [0.0000, 0.0964] | [0.0106, 0.2177] | [0.1188, 0.2582] | [0.1737, 0.2784] | [0.2068, 0.2905] | ≈0.3390 (exact formula) |
| 6 | [0.0000, 0.1473] | [0.0000, 0.1473] | [0.0000, 0.1473] | [0.0535, 0.2579] | [0.1579, 0.2948] | [0.2106, 0.3132] | [0.2421, 0.3243] | ≈0.3685 (exact formula) |
| 7 | [0.0000, 0.1900] | [0.0000, 0.1900] | [0.0000, 0.1900] | [0.0835, 0.2894] | [0.1850, 0.3226] | [0.2360, 0.3391] | [0.2665, 0.3491] | ≈0.3888 (exact formula) |
| 8 | [0.0000, 0.2250] | [0.0000, 0.2250] | [0.0000, 0.2250] | [0.1057, 0.3143] | [0.2049, 0.3441] | [0.2545, 0.3590] | [0.2844, 0.3680] | ≈0.4037 (exact formula) |

Lower end: 1 − (closed-form cost of an explicit vector)/2, the product or the trial vector. Upper end: 1 − (proved lower bound on m₂)/2. Ends are rounded outward (lower down, upper up). “Exact” rows: m₂ is known exactly (p = ∞, Statement 6; d = 3, p ≤ 4, Statement 8); there the value is rounded to nearest. No search result enters this table. Source: `twocopy_d<d>.json`, fields `b2_lo`, `b2_hi`, `exact`.

### Table 3. The search against the two candidates (two copies, all grid points)

| d | grid points | starts per point | max \| best found − witness \| | most negative (best found − witness) | max \| product-start value − 2 \| | overlaps of the best vector with the nearest product | 1/k |
|---|---|---|---|---|---|---|---|
| 3 | 50 | 17 | 2.2e-14 | -2.2e-14 | 0.0e+00 | 0.3333, 1.0 | 0.3333 |
| 4 | 50 | 17 | 5.8e-14 | -5.8e-14 | 0.0e+00 | 0.1667, 1.0 | 0.1667 |
| 5 | 50 | 17 | 4.8e-14 | -4.8e-14 | 0.0e+00 | 0.1, 1.0 | 0.1000 |
| 6 | 50 | 17 | 9.1e-14 | -9.1e-14 | 0.0e+00 | 0.0667, 1.0 | 0.0667 |
| 7 | 50 | 12 | 1.1e-13 | -1.1e-13 | 0.0e+00 | 0.0476, 1.0 | 0.0476 |
| 8 | 50 | 12 | 8.6e-14 | -8.6e-14 | 0.0e+00 | 0.0357, 1.0 | 0.0357 |

Witness: min(2, S_p(Ψ_T)) from the closed forms. Source: `twocopy_d<d>.json`, field `search_minus_upper` (numerical). The most negative residual is of the size of rounding in the eigenvalues: the search found no vector cheaper than both candidates beyond rounding.

### Table 4. Stability of the product point (Statement 9): exact formula against numbers

| d | finite p > 1 checked | max relative error, least normal Hessian eigenvalue vs p/((p−1) ln 2) | max \|finite difference − formula\| (p ≥ 2) | least cost increase over 8 random kicks of size 10⁻², transverse to the orbit |
|---|---|---|---|---|
| 3 | 45 | 6.6e-16 | 4.3e-06 | 8.65e-05 |
| 4 | 45 | 6.6e-16 | 4.3e-06 | 1.07e-04 |
| 5 | 45 | 6.6e-16 | 4.3e-06 | 1.32e-04 |
| 6 | 45 | 6.6e-16 | 4.3e-06 | 1.42e-04 |
| 7 | 45 | 6.6e-16 | 4.3e-06 | 1.49e-04 |
| 8 | 45 | 6.6e-16 | 4.3e-06 | 1.55e-04 |

Source: `twocopy_d<d>.json`, fields `hess_min_normal`, `hess_min_normal_closed`, `hess_fd_along_min`, `min_increase_random_1e-2` (numerical; the exact statement is Statement 9). The finite-difference column uses step 10⁻³ along the least eigenvector, so its error is of order the step squared.

### Table 5. Three copies

| d | p | m₃: proved lower end | m₃: witness min(3, S_p(Ψ_T) + 1) | best found (numerical) | b₃ interval | b₂ of the candidate, 1 − min(2, S_p(Ψ_T))/2 | random starts reaching the best | perturbed pair-plus-single starts reaching the best |
|---|---|---|---|---|---|---|---|---|
| 3 | 2.0 | 3.0000 | 3.000000 | 3.000000 | 0 (exact) | 0.0000 | 48/48 | 24/24 |
| 3 | 3.5 | 2.1000 | 3.000000 | 3.000000 | [0.0000, 0.3000] | 0.0000 | 48/48 | 0/24 |
| 3 | 4.0 | 2.0000 | 3.000000 | 3.000000 | [0.0000, 0.3334] | 0.0000 | 48/48 | 0/24 |
| 3 | 5.0 | 1.8750 | 2.978396 | 2.978396 | [0.0072, 0.3750] | 0.0108 | 25/48 | 24/24 |
| 3 | 6.0 | 1.8000 | 2.901392 | 2.901392 | [0.0328, 0.4000] | 0.0493 | 31/48 | 24/24 |
| 3 | inf | 1.5000 | 2.584963 | 2.584963 | [0.1383, 0.5000] | 0.2075 | 48/48 | 24/24 |
| 4 | 2.0 | 2.7951 | 3.000000 | 3.000000 | [0.0000, 0.0683] | 0.0000 | 48/48 | 24/24 |
| 4 | 3.5 | 1.9566 | 2.977108 | 2.977108 | [0.0076, 0.3478] | 0.0114 | 6/48 | 24/24 |
| 4 | 4.0 | 1.8634 | 2.885618 | 2.885618 | [0.0381, 0.3789] | 0.0572 | 19/48 | 24/24 |
| 4 | 5.0 | 1.7469 | 2.768705 | 2.768705 | [0.0770, 0.4177] | 0.1156 | 45/48 | 24/24 |
| 4 | 6.0 | 1.6771 | 2.698037 | 2.698037 | [0.1006, 0.4410] | 0.1510 | 48/48 | 24/24 |
| 4 | inf | 1.3975 | 2.415037 | 2.415037 | [0.1949, 0.5342] | 0.2925 | 48/48 | 24/24 |
| 5 | 2.0 | 2.5448 | 3.000000 | 3.000000 | [0.0000, 0.1518] | 0.0000 | 24/24 | 0/12 |
| 5 | 3.5 | 1.7813 | 2.849855 | 2.849855 | [0.0500, 0.4063] | 0.0751 | 19/24 | 12/12 |
| 5 | 4.0 | 1.6965 | 2.762395 | 2.762395 | [0.0792, 0.4345] | 0.1188 | 23/24 | 12/12 |
| 5 | 5.0 | 1.5905 | 2.652402 | 2.652402 | [0.1158, 0.4699] | 0.1738 | 24/24 | 12/12 |
| 5 | 6.0 | 1.5269 | 2.586313 | 2.586313 | [0.1378, 0.4911] | 0.2068 | 24/24 | 12/12 |
| 5 | inf | 1.2724 | 2.321928 | 2.321928 | [0.2260, 0.5759] | 0.3390 | 24/24 | 12/12 |

Source: `threecopy_d<d>.json`. Lower end: −log₂ ζ₃ (p ≤ 2) or p/(2(p−1)) · (−log₂ ζ₃) (proved, weak). Witness and best found are rounded to nearest. “Reaching the best”: final value within 10⁻⁹ of the best found. Largest |best found − witness| over all rows and orders: 5.2e-13 (field `search_minus_upper`).

### Table 6. The binding vector: on-site and leg entropies (trial vector)

| d | p | S_p(A₁) = S_p(A₂) | S_p(A₁A₂) | T_p = S_p(A₁)+S_p(A₂)−S_p(A₁A₂) | free part − 2 (extra on-site cost) |
|---|---|---|---|---|---|
| 3 | 6.0 | 1.5850 | 1.9014 | 1.2685 | 1.1699 |
| 3 | ∞ | 1.5850 | 1.5850 | 1.5850 | 1.1699 |
| 4 | 6.0 | 2.0000 | 1.6980 | 2.3020 | 2.0000 |
| 4 | ∞ | 2.0000 | 1.4150 | 2.5850 | 2.0000 |
| 6 | 6.0 | 2.5850 | 1.5156 | 3.6543 | 3.1699 |
| 6 | ∞ | 2.5850 | 1.2630 | 3.9069 | 3.1699 |

Computed by this script from the closed-form vector (`core.trial_vector`).

### Table 7. d = 3, exhaustive check on the Schmidt simplex (grid step 1/240)

| p | least cost on the grid | where (weights s₁², s₂², s₃²) | product | centre (trial) |
|---|---|---|---|---|
| 0.5 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 3.058894 |
| 1.0 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.918296 |
| 2.0 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.584963 |
| 3.0 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.292481 |
| 4.0 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.098485 |
| 4.5 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.031418 |
| 4.75 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.003392 |
| 4.7823 | 2.000000 | 0.000, 0.000, 1.000 | 2.0000 | 2.000001 |
| 4.8 | 1.998164 | 0.333, 0.333, 0.333 | 2.0000 | 1.998164 |
| 5.0 | 1.978396 | 0.333, 0.333, 0.333 | 2.0000 | 1.978396 |
| 6.0 | 1.901392 | 0.333, 0.333, 0.333 | 2.0000 | 1.901392 |
| inf | 1.584963 | 0.333, 0.333, 0.333 | 2.0000 | 1.584963 |

### Table 8. Negative Rényi total correlation (ladder states with diagonal reduced states)

| example | p | S_p(A₁A₂) | S_p(A₁) | S_p(A₂) | T_p |
|---|---|---|---|---|---|
| cross | 2.0 | 2.1699 | 1.0000 | 1.0000 | -0.1699 |
| peak | 0.5 | 0.7074 | 0.3237 | 0.3237 | -0.0600 |
| house, P = (0, 1/3, 1/3, 1/3) | 0.5 | 1.5850 | – | – | 0.3313 |
| house, P = (0, 1/3, 1/3, 1/3) | 1.0 | 1.5850 | – | – | 0.2516 |
| house, P = (0, 1/3, 1/3, 1/3) | 1.5 | 1.5850 | – | – | 0.1778 |
| house, P = (0, 1/3, 1/3, 1/3) | 2.0 | 1.5850 | – | – | 0.1110 |
| house, P = (0, 1/3, 1/3, 1/3) | 3.0 | 1.5850 | – | – | 0.0000 |
| house, P = (0, 1/3, 1/3, 1/3) | 4.0 | 1.5850 | – | – | -0.0834 |
| house, P = (0, 1/3, 1/3, 1/3) | 6.0 | 1.5850 | – | – | -0.1900 |
| house, P = (0, 1/3, 1/3, 1/3) | 10.0 | 1.5850 | – | – | -0.2854 |
| house, P = (0, 1/3, 1/3, 1/3) | inf | 1.5850 | – | – | -0.4150 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 9.0e-04 | 0.1 | – | – | – | -1.02e-04 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 7.5e-04 | 0.25 | – | – | – | -1.74e-04 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 5.0e-04 | 0.5 | – | – | – | -1.47e-04 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 2.5e-04 | 0.75 | – | – | – | -5.16e-05 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 1.0e-04 | 0.9 | – | – | – | -9.48e-06 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = 1.0e-05 | 0.99 | – | – | – | -1.01e-07 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-05 | 1.01 | – | – | – | -1.03e-07 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-04 | 1.1 | – | – | – | -1.08e-05 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -5.0e-04 | 1.5 | – | – | – | -3.17e-04 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | 2.0 | – | – | – | -1.36e-03 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | 3.0 | – | – | – | -2.52e-03 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | 6.0 | – | – | – | -3.39e-03 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | 20.0 | – | – | – | -3.10e-03 |
| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = -1.0e-03 | inf | – | – | – | -2.95e-03 |

The house example's T_p vanishes at p = 3.000000 (exactly 3, Statement 2). Source: `tsign.json`.

### Table 9. At p = ∞ the product point is not a local minimum

| d | t | S_∞ of (e₀₁⊗e₀₁ + t e₀₂⊗e₀₂ + t e₁₂⊗e₁₂)/√(1+2t²) |
|---|---|---|
| 3 | 0.1 | 1.97251946111252 |
| 3 | 0.03 | 1.99741478172873 |
| 3 | 0.01 | 1.99971160518827 |
| 3 | 0.001 | 1.99999711462435 |
| 4 | 0.1 | 1.97251946111252 |
| 4 | 0.03 | 1.99741478172873 |
| 4 | 0.01 | 1.99971160518827 |
| 4 | 0.001 | 1.99999711462434 |
| 8 | 0.1 | 1.97251946111252 |
| 8 | 0.03 | 1.99741478172873 |
| 8 | 0.01 | 1.99971160518827 |
| 8 | 0.001 | 1.99999711462435 |

Source: `twocopy_d<d>.json`, field `pinf_instability` (closed-form vectors, floating-point evaluation).

