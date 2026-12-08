"""Check curvature, the filtered free gas, and one noncommuting variance integral.
From repository root: bin/light -- .venv/bin/python plan/scratch/astra-analysis/check.py
"""
from itertools import product

import numpy as np
from scipy.special import comb, roots_hermitenorm, roots_legendre


def covariance_check():
    rng = np.random.default_rng(20261208)
    for rank in (2, 3, 4):
        ratios = []
        for support, _ in product((rank, rank + 2, 2 * rank**2), range(30)):
            rays = rng.normal(size=(support, rank)) + 1j * rng.normal(size=(support, rank))
            rays /= np.linalg.norm(rays, axis=1, keepdims=True)
            probs = rng.dirichlet(np.ones(support))
            projectors = np.einsum("ni,nj->nij", rays, rays.conj())
            mean = np.einsum("n,nij->ij", probs, projectors)
            differences = (projectors - mean).reshape(support, rank**2)
            covariance = (differences.conj().T * probs) @ differences
            eigenvalue = np.linalg.eigvalsh(covariance)[-(rank - 1)]
            bound = np.linalg.eigvalsh(mean)[0] / (rank**2 - rank + 1)
            assert eigenvalue + 1e-12 >= bound
            ratios.append(eigenvalue / bound)
        print(f"rank {rank}: minimum covariance/bound {min(ratios):.8f}")


def qubit_checks():
    heights, weights = roots_legendre(320)
    weights /= 2
    for tau in (0.1, 0.03, 0.01):
        probs = weights * np.exp(-(1 - heights**2) / tau)
        probs /= probs.sum()
        height_variance = probs @ heights**2
        axial, transverse = 2 * tau / height_variance, 4 * tau / (1 - height_variance)
        print(f"tau {tau}: HS curvatures {axial:.8f} {transverse:.8f} {transverse:.8f}")

    field = 1.3
    x = (1 + heights) / 2
    canonical = weights * np.exp(field * heights)
    canonical /= canonical.sum()
    for occupation in (1, 2, 4, 8, 16, 32):
        exponents = np.arange(occupation + 1)
        thermal = np.exp(field * (2 * exponents / occupation - 1))
        thermal /= thermal.sum()
        # Coherent-state diagonal entries in the occupation basis.
        binomial = comb(occupation, exponents) * x[:, None] ** exponents * (
            1 - x[:, None]
        ) ** (occupation - exponents)
        inverse = x * np.exp(-field / occupation) + (1 - x) * np.exp(field / occupation)
        exact_law = weights * inverse ** (-occupation - 2)
        exact_law /= exact_law.sum()
        residual = np.abs(exact_law @ binomial - thermal).sum()
        error = np.abs(canonical @ binomial - thermal).sum()
        assert residual < 5e-12
        print(f"N {occupation}: identity residual {residual:.3g}, lift trace error {error:.8f}")

    # A = sigma_z, W = b sigma_x + c sigma_z. Haar height is uniform.
    b, c, tau = 0.35, -0.2, 0.6
    direct = weights @ (np.exp((c * heights - 1 + heights**2) / tau)
                        * np.i0(b * np.sqrt(1 - heights**2) / tau))
    normal_nodes, normal_weights = roots_hermitenorm(96)
    scales = np.hypot(b / tau, c / tau + np.sqrt(2 / tau) * normal_nodes)
    transformed = (normal_weights @ (np.sinh(scales) / scales)
                   * np.exp(-1 / tau) / np.sqrt(2 * np.pi))
    assert abs(direct - transformed) < 5e-12
    print(f"variance partition {direct:.12f}, disagreement {abs(direct-transformed):.3g}")


if __name__ == "__main__":
    covariance_check()
    qubit_checks()
