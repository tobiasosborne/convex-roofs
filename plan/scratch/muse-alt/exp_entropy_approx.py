# Question: how fast do polynomials approximate h2(t) uniformly on [0,1]?
# h2 has infinite slope at t=0,1; polynomial (finite boson degree) rates should be slow.
# Command: bin/light -- .venv/bin/python plan/scratch/muse-alt/exp_entropy_approx.py
# Method: least-squares Chebyshev fit on 20001-point grid, report sup error on same grid.
# Seed: none (deterministic). float64.
import numpy as np

def h2(t):
    t = np.clip(t, 1e-300, 1-1e-16)
    return -t*np.log2(t) - (1-t)*np.log2(1-t)

t = np.linspace(0, 1, 20001)
y = h2(t); y[0] = 0.0; y[-1] = 0.0
x = 2*t - 1  # Chebyshev domain
for deg in [2, 4, 8, 16, 32, 64, 128]:
    coef = np.polynomial.chebyshev.chebfit(x, y, deg)
    approx = np.polynomial.chebyshev.chebval(x, coef)
    err = np.max(np.abs(approx - y))
    print(f"deg={deg:4d} sup_err~{err:.5f} bits")
# smooth comparison: t(1-t)*4 (already degree 2, exact) and sin^2(pi t/2)-like analytic fn
y2 = np.sin(np.pi*t/2)**2
for deg in [8, 16, 32]:
    coef = np.polynomial.chebyshev.chebfit(x, y2, deg)
    err = np.max(np.abs(np.polynomial.chebyshev.chebval(x, coef) - y2))
    print(f"smooth deg={deg:4d} sup_err~{err:.2e}")
