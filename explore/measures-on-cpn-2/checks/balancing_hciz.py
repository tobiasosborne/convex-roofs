"""Check ordinary projective balancing and one-Gaussian partition and mean.
From the repository root: bin/light -- .venv/bin/python explore/measures-on-cpn-2/checks/balancing_hciz.py
Deterministic frames, quadrature and field fit. All tolerances are numerical.
"""
import numpy as np
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss
from scipy.linalg import dft
from scipy.optimize import root


def mean_projector(columns):
    normalized = columns / np.linalg.norm(columns, axis=0)
    return normalized @ normalized.conj().T / normalized.shape[1]


def check_balancing(rank):
    rays = np.column_stack((np.eye(rank), dft(rank, scale="sqrtn")))
    distortion = np.diag(np.linspace(0.65, 1.7, rank)).astype(complex)
    distortion[0, -1] = 0.3j
    rays = distortion @ rays
    target = np.eye(rank) / rank
    metric = np.eye(rank)
    for step in range(500):
        values, vectors = np.linalg.eigh(metric)
        balanced = (vectors * values**-0.5) @ vectors.conj().T @ rays
        residual = np.linalg.norm(mean_projector(balanced) - target)
        if residual < 1e-12:
            return step, residual
        lengths = np.linalg.norm(balanced, axis=0)
        rescaled = rays / lengths
        metric = rank * rescaled @ rescaled.conj().T / rays.shape[1]
        metric /= np.linalg.det(metric).real ** (1 / rank)
    raise AssertionError("Balancing iteration did not reach tolerance")


nodes, weights = hermgauss(64)
heights, height_weights = leggauss(80)
angles = 2*np.pi*np.arange(64) / 64
x = np.sqrt(1-heights[:, None]**2) * np.cos(angles)
z = np.broadcast_to(heights[:, None], x.shape)


def gaussian_integral(field, coefficient):
    hx, hz = field
    # E exp(i b ξ) for c>0; real Gaussian transform for c<0.
    tilted_z = hz + np.sqrt(complex(-2*coefficient)) * np.sqrt(2) * nodes
    radius = np.sqrt(hx**2 + tilted_z**2)
    if np.min(np.abs(radius)) < 1e-5:
        raise ValueError("This benchmark uses non-confluent quadrature nodes")
    part = np.sinh(radius) / radius
    factor = (np.cosh(radius) - part) / radius**2
    moments = np.stack((part, hx*factor, tilted_z*factor)) @ (weights/np.sqrt(np.pi))
    assert np.max(np.abs(moments.imag)) < 1e-12
    return moments.real


def sphere_integral(field, coefficient):
    hx, hz = field
    mass = np.exp(hx*x + hz*z - coefficient*z**2) * height_weights[:, None]/(2*len(angles))
    return np.array([mass.sum(), (x*mass).sum(), (z*mass).sum()])


for rank in (2, 3, 4):
    print("balance r, iterations, residual", rank, *check_balancing(rank))
filter_matrix = np.diag([2, 1])
poles = mean_projector(filter_matrix)
equator = mean_projector(filter_matrix @ np.array([[1, 1], [1, -1]]) / np.sqrt(2))
np.testing.assert_allclose(poles, np.eye(2)/2, atol=1e-14)
np.testing.assert_allclose(equator, np.diag([0.8, 0.2]), atol=1e-14)

target = np.array([0.12, -0.18])
for coefficient in (-0.9, 0.9):
    def residual(field):
        moments = gaussian_integral(field, coefficient)
        return moments[1:] / moments[0] - target

    solution = root(residual, [0.4, -0.55], tol=1e-11)
    assert solution.success, solution.message
    gauss = gaussian_integral(solution.x, coefficient)
    direct = sphere_integral(solution.x, coefficient)
    np.testing.assert_allclose(gauss, direct, atol=1e-12, rtol=0)
    np.testing.assert_allclose(direct[1:]/direct[0], target, atol=1e-12, rtol=0)
    print("square coefficient, partition, maximum integration difference",
          coefficient, direct[0], np.max(np.abs(gauss-direct)))
