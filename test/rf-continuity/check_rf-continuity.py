"""Do the roof, transported columns and the uniform cost bound agree at a qubit rank change?
Run: bin/light -- .venv/bin/python test/rf-continuity/check_rf-continuity.py
Deterministic, complex qubit columns; absolute tolerance 1e-12.
"""

import numpy as np

TOL = 1e-12
DELTA = 1 / 8
X = np.array([[0, 1], [1, 0]])
Q = np.diag([0, 1])


def projector(vector):
    return np.outer(vector, vector.conj())


def cost(ray):
    return -np.sqrt(ray[1, 1].real)


def column_cost(vector):
    weight = np.vdot(vector, vector).real
    return weight * cost(projector(vector) / weight) if weight else 0.0


def main():
    largest_gap = 0.0
    largest_mean_error = 0.0
    boundary_errors = []
    transported_errors = []
    perturbations = []
    for k in range(1, 11):
        t = 4.0 ** (-k)
        phase = np.exp(0.37j * k)
        rho = np.array([[1 - t, np.sqrt(t * (1 - t)) * phase.conjugate() / 2],
                        [np.sqrt(t * (1 - t)) * phase / 2, t]])
        eigenvalues, basis = np.linalg.eigh(rho)
        assert eigenvalues.min() > 0
        rays = [projector(np.array([np.sqrt(1 - t), sign * phase * np.sqrt(t)])) for sign in (1, -1)]
        weights = [0.75, 0.25]
        mean = sum(p * ray for p, ray in zip(weights, rays))
        largest_mean_error = max(largest_mean_error, np.max(np.abs(mean - rho)))

        # The tangent to -sqrt(q) at t lies below it for every q in [0,1].
        # Adding the affine perturbation to both sides preserves that lower bound.
        tangent = -(Q + t * np.eye(2)) / (2 * np.sqrt(t))
        prices = []
        for field in (np.zeros_like(X), DELTA * X):
            upper = sum(p * (cost(ray) + np.trace(field @ ray).real) for p, ray in zip(weights, rays))
            lower = np.trace((tangent + field) @ rho).real
            largest_gap = max(largest_gap, abs(upper - lower))
            prices.append(upper)
        assert abs(prices[0] + np.sqrt(t)) <= TOL
        boundary_errors.append(abs(prices[0]))  # f(|0>) = 0
        perturbations.append(abs(prices[1] - prices[0]))

        # At |0> the list is the computational basis. Use this same list at rho.
        root = (basis * np.sqrt(eigenvalues)) @ basis.conj().T
        largest_mean_error = max(largest_mean_error, np.max(np.abs(root @ root.conj().T - rho)))
        transported = sum(column_cost(column) for column in root.T)
        assert prices[0] - TOL <= transported <= TOL
        assert abs(np.linalg.norm(root[:, 1])**2 - t) <= TOL
        transported_errors.append(abs(transported))

    north = np.array([1.0, 0.0])
    assert np.linalg.matrix_rank(projector(north)) == 1
    assert column_cost(north) + column_cost(np.zeros(2)) == 0
    assert all(later < earlier for earlier, later in zip(boundary_errors, boundary_errors[1:]))
    assert transported_errors[-1] < transported_errors[0]

    # At |+> there is only one ray in the ensemble. The perturbation reaches its norm.
    plus = projector(np.ones(2) / np.sqrt(2))
    shifted_price = cost(plus) + np.trace(DELTA * X @ plus).real
    perturbations.append(abs(shifted_price - cost(plus)))
    assert abs(max(perturbations) - DELTA) <= TOL
    assert largest_gap <= TOL and largest_mean_error <= TOL
    print(f"10 full-rank states approach |0>: roof error {boundary_errors[0]:.10g} to "
          f"{boundary_errors[-1]:.10g}; endpoint 0.")
    print(f"Max primal/dual gap {largest_gap:.3g}, max mean residual {largest_mean_error:.3g}. "
          f"Final fixed-list cost magnitude {transported_errors[-1]:.6g}.")
    print(f"Max perturbation {max(perturbations):.10g}, uniform norm {DELTA:.10g}.")


if __name__ == "__main__":
    main()
