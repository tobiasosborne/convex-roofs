# Question: for qubit f(z)=<Z>^2 (degree 2), rho=I/2, roof=0 but bosonic
# relaxation L_N^pol = -1/(N-1)? Verify Dicke-state pair correlations numerically.
# Command: bin/light -- .venv/bin/python plan/scratch/muse-alt/exp_dicke_gap.py
# Sizes N=2..8, exact state-vector arithmetic on Sym^N (dim N+1), float64.
import numpy as np
from math import comb, sqrt

rng = np.random.default_rng(0)  # unused, stated for reproducibility
for N in range(2, 9):
    # Dicke state |N,k=N//2> in occupation basis |n> = n excitations (|1> count)
    # Represent symmetric state as vector over n=0..N.
    k = N // 2
    psi = np.zeros(N + 1); psi[k] = 1.0
    # <Z_i> : Z|0>=+|0>, Z|1>=-|1>; single-site mean = (N-2n)/N averaged
    z1 = sum(psi[n]**2 * (N - 2*n)/N for n in range(N+1))
    # <Z_1 Z_2>: for fixed total n, prob sites (1,2) both 0 etc. hypergeometric
    zz = 0.0
    for n in range(N+1):
        if psi[n] == 0: continue
        # n ones among N; P(both 1)=n(n-1)/N(N-1), P(both 0)=(N-n)(N-n-1)/N(N-1)
        p11 = n*(n-1)/(N*(N-1)); p00 = (N-n)*(N-n-1)/(N*(N-1))
        p_diff = 1 - p11 - p00
        zz += psi[n]**2 * (p11 + p00 - p_diff)
    print(f"N={N} k={k} <Z1>={z1:+.6f} <Z1Z2>={zz:+.6f} -1/(N-1)={-1/(N-1):+.6f} diff={abs(zz+1/(N-1)):.2e}")
