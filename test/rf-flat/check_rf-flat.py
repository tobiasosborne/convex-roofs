"""Does a direct minimisation of mean Schmidt entropy reproduce two-qubit formation?

From the repository root: bin/light -- .venv/bin/python test/rf-flat/check_rf-flat.py
"""

import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize
from scipy.special import entr


TOL_BITS = 5e-7
MEAN_TOL = 1e-11
STARTS = 3
FLIP = np.kron([[0, -1j], [1j, 0]], [[0, -1j], [1j, 0]])


def gaussian(rng, shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)


def entropy(probabilities):
    return np.sum(entr(probabilities), axis=-1) / np.log(2)


def formation_formula(factor):
    # rho = factor factor*. The singular values below square to the nonzero
    # eigenvalues of sqrt(rho) tilde(rho) sqrt(rho), by the polar decomposition.
    spin = factor.conj().T @ FLIP @ factor.conj()
    values = np.linalg.svd(spin, compute_uv=False)
    concurrence = np.clip(values[0] - np.sum(values[1:]), 0, 1)
    small = concurrence**2 / (2 * (1 + np.sqrt(1 - concurrence**2)))
    return concurrence, entropy(np.array([small, 1 - small]))


def ensemble_entropies(columns):
    states = columns.T.reshape(-1, 2, 2)
    weights = np.linalg.svd(states, compute_uv=False)**2
    p = weights.sum(axis=1)
    reduced = np.divide(weights, p[:, None], out=np.zeros_like(weights),
                        where=p[:, None] > 0)
    return p, entropy(reduced)


def check_witness(factor, concurrence, formation, rng):
    """Check the tangent witness on support rays of the three seeded states."""
    left, values, _ = np.linalg.svd(factor.conj().T @ FLIP @ factor.conj())
    if concurrence > 0:
        # The positive-concurrence fixtures have distinct singular values.
        # Phases of the overlap diagonal do not affect its triangle bound.
        vectors = factor @ left
        coordinates = np.linalg.pinv(vectors)
        signs = values.copy()
        signs[1:] *= -1
        witness = (coordinates.conj().T * signs) @ coordinates
    else:
        witness = np.zeros((4, 4), dtype=complex)
    rho = factor @ factor.conj().T
    assert abs(np.trace(witness @ rho) - concurrence) < MEAN_TOL
    rays = factor @ gaussian(rng, (factor.shape[1], 4096))
    rays /= np.linalg.norm(rays, axis=0)
    readings = np.sum(rays.conj() * (witness @ rays), axis=0).real
    q = np.sqrt(1 - concurrence**2)
    if concurrence == 0:
        slope = 0.
    elif q == 0:
        slope = 1 / np.log(2)
    else:
        slope = concurrence * np.log((1 + q) / concurrence) / (q * np.log(2))
    _, pure_entropies = ensemble_entropies(rays)
    slack = pure_entropies - (formation + slope * (readings - concurrence))
    assert np.min(slack) >= -MEAN_TOL
    return np.min(slack)


def generator_basis():
    """A real basis for traceless Hermitian four-by-four matrices."""
    identity = np.eye(4, dtype=complex)
    basis = [np.diag(identity[k] - identity[3]) for k in range(3)]
    for j in range(4):
        for k in range(j):
            unit = np.outer(identity[j], identity[k])
            basis.extend([unit + unit.T, 1j*(unit - unit.T)])
    return np.array(basis)


def minimise_formation(factor, rng):
    # Right unitary mixing preserves the sum of outer products. Four labels
    # suffice for every two-qubit state, with zero columns allowed initially.
    padded = np.zeros((4, 4), dtype=complex)
    padded[:, :factor.shape[1]] = factor
    basis = generator_basis()
    results = []
    for _ in range(STARTS):
        unitary, _ = np.linalg.qr(gaussian(rng, (4, 4)))
        initial = padded @ unitary

        def columns(parameters):
            generator = np.tensordot(parameters, basis, axes=1)
            return initial @ expm(1j * generator)

        def objective(parameters):
            p, entropies = ensemble_entropies(columns(parameters))
            return p @ entropies

        result = minimize(objective, np.zeros(15), method="BFGS",
                          options={"gtol": 1e-7, "maxiter": 250})
        final = columns(result.x)
        p, entropies = ensemble_entropies(final)
        mean_error = np.linalg.norm(final @ final.conj().T - factor @ factor.conj().T)
        results.append((p @ entropies, mean_error, np.sqrt(p @ (entropies - p @ entropies)**2)))
    return min(results, key=lambda result: result[0])


def main():
    eye = np.eye(4)
    bell = (eye[:, 0] + eye[:, 3]) / np.sqrt(2)
    for factor, exact in ((bell[:, None], 1.), (eye[:, :1], 0.), (eye / 2, 0.)):
        assert abs(formation_formula(factor)[1] - exact) < 1e-12
        if factor.shape[1] == 1:
            assert abs(ensemble_entropies(factor)[1].item() - exact) < 1e-12

    for seed, kind in ((701, "rank two"), (702, "full rank"), (703, "product mixture")):
        rng = np.random.default_rng(seed)
        if kind == "product mixture":
            factor = np.column_stack([np.kron(gaussian(rng, 2), gaussian(rng, 2))
                                      for _ in range(4)])
        else:
            factor = gaussian(rng, (4, 2 if kind == "rank two" else 4))
            if kind == "full rank":
                factor[:, 0] += 6 * bell
        factor /= np.linalg.norm(factor)
        concurrence, formula = formation_formula(factor)
        observed, mean_error, spread = minimise_formation(factor, rng)
        min_slack = check_witness(factor, concurrence, formula, rng)
        print(f"{kind:15} seed={seed}  C={concurrence:.7f}  formula={formula:.9f}"
              f"  minimum={observed:.9f}  delta={observed-formula:+.2e}"
              f"  mean error={mean_error:.2e}  entropy SD={spread:.2e}  min slack={min_slack:.2e}")
        assert abs(observed - formula) < TOL_BITS
        assert mean_error < MEAN_TOL


if __name__ == "__main__":
    main()
