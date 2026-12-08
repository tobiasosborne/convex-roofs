"""Check three phase-space predictions on qubits.
From the repository root: bin/light -- .venv/bin/python plan/scratch/astra-symplectic/check.py
"""

from math import comb, log

import numpy as np
from scipy.integrate import quad
from scipy.special import entr, roots_hermitenorm, roots_legendre


def entropy(x):
    return (entr(x) + entr(1 - x)) / log(2)


def random_preparations():
    target = np.array([0.8, 0.2])

    def weighted_cost(t):
        a, b = target * [t, 1 - t]
        return 2 * (a - b) ** 2 / (a + b)

    reference = quad(weighted_cost, 0, 1, epsabs=1e-13)[0]
    rng = np.random.default_rng(20261208)
    for m in (2, 4, 9):
        costs = []
        residual = 0.0
        for _ in range(2400):
            g = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))
            unitary, upper = np.linalg.qr(g)
            phase = np.diag(upper)
            unitary *= phase / np.abs(phase)
            columns = np.sqrt(target[:, None]) * unitary[:2]
            residual = max(residual, np.linalg.norm(columns @ columns.conj().T - np.diag(target)))
            sq = np.abs(columns) ** 2
            costs.append(np.sum((sq[0] - sq[1]) ** 2 / sq.sum(axis=0)))
        mean, se = np.mean(costs), np.std(costs, ddof=1) / np.sqrt(len(costs))
        print(f"Haar m={m}, mean={mean:.8f}, reference={reference:.8f}, SE={se:.8f}, "
              f"max mean-state error={residual:.2e}")
        assert abs(mean - reference) < 5 * se and residual < 1e-12


def schur_spectra():
    # Integrate the Schur outcome probability at a given Haar Schmidt spectrum.
    # Check its marginal independently against the dimension of the whole block.
    classical = quad(lambda x: 6 * (1 - 2*x)**2 * entropy(x), 0, .5, epsabs=1e-13)[0]
    for n in (2, 4, 16, 64):
        trace_energy = 0.0
        sector_discrepancy = 0.0
        max_bias = 0.0
        for j in range(n // 2 + 1):
            f = comb(n, j) - (comb(n, j-1) if j else 0)
            degree = n - 2*j
            weight = (degree + 1)**2 / comb(n+3, 3)

            def joint(x):
                y = 1 - x
                schur = (x*y)**j * sum(x**k * y**(degree-k) for k in range(degree+1))
                return 6 * (1-2*x)**2 * f * schur

            integrated = quad(joint, 0, .5, epsabs=1e-13, epsrel=1e-12)[0]
            scalar = quad(lambda x: entropy(x)*joint(x), 0, .5,
                          epsabs=1e-13, epsrel=1e-12)[0] / weight
            energy = np.log2(float(f)) / n
            trace_energy += weight * energy
            max_bias = max(max_bias, abs(scalar - energy))
            sector_discrepancy = max(sector_discrepancy, abs(integrated-weight))
        print(f"Schur N={n}, trace energy={trace_energy:.8f}, Haar entropy={classical:.8f}, "
              f"max sector bias={max_bias:.8f}, mass error={sector_discrepancy:.2e}")
        assert sector_discrepancy < 2e-12 and abs(classical - 1/(3*log(2))) < 1e-12


def gaussian_partition():
    # f = Var(sigma_z); W = .31 sigma_x - .17 sigma_z, so W and sigma_z do not commute.
    tau = .7
    z, zw = roots_legendre(64)
    angle = np.arange(192) * (2*np.pi / 192)
    x = np.sqrt(1-z[:, None]**2) * np.cos(angle)
    direct = np.dot(zw/2, np.exp((.31*x - .17*z[:, None] - 1 + z[:, None]**2)/tau).mean(axis=1))
    v, vw = roots_hermitenorm(64)
    radius = np.hypot(.31/tau, -.17/tau + np.sqrt(2/tau)*v)
    aux = np.dot(vw, np.exp(-1/tau) * np.sinh(radius)/radius) / np.sqrt(2*np.pi)
    print(f"Gaussian partition direct={direct:.12f}, Gaussian={aux:.12f}, "
          f"error={abs(aux-direct):.2e}")
    assert abs(aux-direct) < 1e-12


def formation_cooling():
    for tau in (1e-4, 1e-8, 1e-16):
        scale = tau * log(2) / np.log(1/tau)

        def scaled_integrand(v):
            x = scale * v / (1-v)
            bits = (entr(x) - (1-x)*np.log1p(-x)) / log(2)
            return (1-2*x)**2 * np.exp(-bits/tau) / (1-v)**2

        ratio, quadrature_error = quad(scaled_integrand, 0, 1/(1+2*scale),
                                       epsabs=1e-12, epsrel=1e-12)
        print(f"Formation tau={tau:.0e}, Z/(6*scale)={ratio:.8f}, "
              f"quadrature error estimate={quadrature_error:.2e}")
        assert quadrature_error < 2e-12


if __name__ == "__main__":
    random_preparations()
    schur_spectra()
    gaussian_partition()
    formation_cooling()
