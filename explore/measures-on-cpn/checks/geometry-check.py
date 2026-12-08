"""Check the rank-three partition, harmonic multipliers and an exactly soluble Toeplitz well.
From /home/tobias/Projects/convex-roofs run bin/light -- .venv/bin/python scratch/measures-on-cpn/geometry-check.py
"""
from math import comb, exp, factorial, prod

import numpy as np
from scipy.integrate import dblquad, quad
from scipy.special import eval_jacobi

# Independent deterministic quadrature over the probability simplex, including a repeated weight.
parameters = ((-1.0, 0.3, 1.7), (0.0, 0.0, 1.0))
partition_errors = []
for energies in parameters:
    def integrand(t, s):
        return 2 * exp(energies[0] * s + energies[1] * t + energies[2] * (1-s-t))

    integral, _ = dblquad(integrand, 0, 1, lambda s: 0, lambda s: 1-s,
                          epsabs=1e-12, epsrel=1e-12)
    if len(set(energies)) == len(energies):
        formula = 2 * sum(exp(e) / prod(e-h for h in energies if e != h) for e in energies)
    else:
        formula = 2 * (exp(1)-2)
    partition_errors.append(abs(integral-formula))

# At a pole the normalized zonal mode is a Jacobi polynomial at 2t-1, with t=overlap squared.
spectral_errors = []
for r in (2, 3, 5):
    for N in (1, 4, 9):
        dim = comb(N+r-1, r-1)
        for ell in (0, 1, 2, 4, 6):
            def radial_integrand(t):
                zonal = eval_jacobi(ell, r-2, 0, 2*t-1) / comb(ell+r-2, ell)
                return dim * (r-1) * (1-t)**(r-2) * t**N * zonal

            integral, _ = quad(radial_integrand, 0, 1, epsabs=1e-13)
            expected = (0 if ell>N else factorial(N)*factorial(N+r-1) /
                        (factorial(N-ell)*factorial(N+r-1+ell)))
            spectral_errors.append(abs(integral-expected))

# CP^1, h([z])=|z_2|^2, T_N(h) diagonal in occupations. Check both edges numerically.
well_errors = []
for N in (2, 4, 8, 16):
    levels = []
    for k in range(N+1):
        def well_integrand(t):
            return (N+1)*comb(N, k)*t**(k+1)*(1-t)**(N-k)

        levels.append(quad(well_integrand, 0, 1, epsabs=1e-13)[0])
    well_errors.extend(np.abs(np.array(levels) - np.arange(1, N+2)/(N+2)))

for label, errors in (("partition", partition_errors), ("Berezin", spectral_errors),
                      ("Toeplitz well", well_errors)):
    error = float(max(errors))
    print(f"{label}: max absolute error {error:.3e} over {len(errors)} checks")
    assert error < 1e-12
