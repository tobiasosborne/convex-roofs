"""Do the graph and witness optima, contacts and atom counts agree in ranks two and three?
Run: bin/light -- .venv/bin/python test/rf-duality/check_rf-duality.py
Pipe stdout to test/rf-duality/rf-duality-output.txt to refresh the node's Check paragraph.
Deterministic qubit grid, asymmetric qutrit costs with seed 81. HiGHS tolerance 1e-10.
"""

import warnings

import numpy as np
from scipy.optimize import OptimizeWarning, linprog

TOL = 1e-8
ANGLES = np.arange(64) * (2 * np.pi / 64)


def grid():
    circle = np.column_stack((np.cos(ANGLES), np.sin(ANGLES)))
    rings = [
        np.column_stack((np.sqrt(1 - z**2) * circle, np.full(len(circle), z)))
        for z in np.linspace(-1, 1, 65)[1:-1]
    ]
    return np.vstack(([0, 0, -1], *rings, [0, 0, 1]))


def solve(moments, cost, mean):
    rhs = np.r_[1, mean]
    options = dict(primal_feasibility_tolerance=1e-10, dual_feasibility_tolerance=1e-10, threads=2)
    with warnings.catch_warnings():
        # SciPy forwards the native HiGHS thread cap and warns about forwarding it.
        warnings.filterwarnings("ignore", message="Unrecognized options detected:.*threads", category=OptimizeWarning)
        result = linprog(cost, A_eq=moments, b_eq=rhs, method="highs-ds", options=options)
    assert result.success, result.message
    np.testing.assert_allclose(moments @ result.x, rhs, rtol=0, atol=TOL)
    assert result.x.min() >= -TOL
    return result


def qutrit_checks():
    rng = np.random.default_rng(81)

    def random_projectors(count):
        vectors = rng.normal(size=(count, 3)) + 1j * rng.normal(size=(count, 3))
        vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
        return vectors[:, :, None] * vectors[:, None, :].conj()

    # Assign different heights to unrelated rays. The cost away from them is
    # the least of the corresponding distance cones, capped at height 4.
    sites = random_projectors(32)
    heights = rng.uniform(-0.5, 0.5, len(sites))
    cap, slope = 4.0, 20.0
    grid_rays = np.concatenate((sites, random_projectors(256)))
    distances = np.linalg.norm(grid_rays[:, None] - sites, axis=(-2, -1)) / np.sqrt(2)
    costs = np.minimum(cap, np.min(heights + slope * distances, axis=1))
    np.testing.assert_allclose(costs[:len(sites)], heights, atol=TOL, rtol=0)
    assert costs.max() == cap  # Hence max f = cap, min f = min heights on all rays.

    row, col = np.triu_indices(3, 1)
    off_diagonal = grid_rays[:, row, col].T
    moments = np.vstack((np.ones(len(grid_rays)), grid_rays[:, 0, 0].real,
                         grid_rays[:, 1, 1].real, 2 * off_diagonal.real, 2 * off_diagonal.imag))
    gaps, atom_counts = [], []
    for _ in range(3):
        weights = rng.dirichlet(np.ones(len(sites)))
        rho = np.einsum("i,ijk->jk", weights, sites)
        target = moments[1:, :len(sites)] @ weights
        upper = solve(moments[:, :len(sites)], heights, target)
        grid_optimum = solve(moments, costs, target)
        coeff = grid_optimum.eqlin.marginals
        field = np.diag(coeff[0] + np.r_[coeff[1:3], 0]).astype(complex)
        field[row, col] = coeff[3:6] + 1j * coeff[6:]
        field[col, row] = field[row, col].conj()
        site_prices = np.einsum("ij,kji->k", field, sites).real
        spectrum = np.linalg.eigvalsh(field)
        # A ray expectation is Lipschitz with constant the spectral spread.
        # Subtracting the worst site/cap violation makes the LP plane feasible
        # on every ray, independently of the 256 extra grid constraints.
        assert np.ptp(spectrum) <= slope
        offset = min(0.0, cap - spectrum[-1], np.min(heights - site_prices))
        lower = np.trace(field @ rho).real + offset
        gaps.append(abs(upper.fun - lower))
        active = upper.x > TOL
        atom_counts.append(np.count_nonzero(active))
        np.testing.assert_allclose(site_prices[active] + offset, heights[active], atol=TOL, rtol=0)
        assert np.linalg.matrix_rank(moments[:, :len(sites)][:, active], tol=TOL) == atom_counts[-1]
        assert cap - spectrum[0] - offset <= (cap - min(heights)) / np.linalg.eigvalsh(rho)[0] + TOL
    assert max(gaps) <= TOL and atom_counts == [9, 9, 9]
    return max(gaps), atom_counts


def main():
    rays = grid()
    heights = rays[:, 2]
    moments = np.vstack((np.ones(len(rays)), rays.T))
    means = [(0.19, -0.23, -0.625), (-0.31, 0.12, 0), (0.41, 0.28, 0.4375), (0.05, 0.01, 0.875)]
    gaps = []
    contact_errors = []
    costs = [(np.square, lambda z: 2 * z), (np.exp, np.exp)]
    for cost, derivative in costs:
        for mean in means:
            s = mean[2]
            # W = derivative(s) Z. Convexity gives e(W) from the tangent at s.
            slope = derivative(s)
            intercept = cost(s) - slope * s
            slack = cost(heights) - (slope * heights + intercept)
            assert slack.min() >= -TOL
            result = solve(moments, cost(heights), mean)
            gaps.append(abs(result.fun - (slope * s + intercept)))
            active = result.x > TOL
            contact_errors.append(np.max(np.abs(heights[active] - s)))
            assert np.count_nonzero(active) <= 4
    assert max(gaps) <= TOL and max(contact_errors) <= TOL

    # Between adjacent grid heights, the chord replaces the quadratic.
    # An axial mean is attainable by antipodal pairs on both bracketing rings.
    off_grid_height = 1 / 64
    off_grid = solve(moments, heights**2, (0, 0, off_grid_height))
    grid_excess = off_grid.fun - off_grid_height**2
    assert abs(grid_excess - 1 / 4096) <= TOL

    # f is the pure-state trace distance to the nearest of four prescribed rays.
    targets = np.array([[0, 0, 1], [0, 0, -1], [1, 0, 0], [0, 1, 0]])
    distances = np.linalg.norm(rays[:, None, :] - targets[None, :, :], axis=2) / 2
    sharp = solve(moments, distances.min(axis=1), targets.mean(axis=0))
    target_rows = np.argmin(distances, axis=0)
    np.testing.assert_allclose(sharp.x[target_rows], 0.25, rtol=0, atol=TOL)
    assert np.count_nonzero(sharp.x > TOL) == 4 and abs(sharp.fun) <= TOL
    assert np.linalg.matrix_rank(moments[:, target_rows], tol=TOL) == 4

    pole_rank = np.linalg.matrix_rank(moments[:, [0, -1]], tol=TOL)
    assert pole_rank == 2
    # The two-pole preparation is feasible at the centre, with a unit gap for z^2.
    pole_masses = np.array([0.5, 0.5])
    np.testing.assert_allclose(moments[:, [0, -1]] @ pole_masses, [1, 0, 0, 0], atol=TOL)
    assert np.dot(heights[[0, -1]] ** 2, pole_masses) == 1

    # These densities split the continuous uniform equator law. The equally spaced
    # grid integrates the Fourier modes through degree three in their moments.
    equator = np.vstack((np.ones(len(ANGLES)), np.cos(ANGLES), np.sin(ANGLES), np.zeros(len(ANGLES))))
    h = np.cos(2 * ANGLES) / 2
    split = np.stack((1 + h, 1 - h)) / len(ANGLES)
    assert np.all(split >= 0) and np.max(np.abs(split[0] - split[1])) > TOL
    np.testing.assert_allclose(split.mean(axis=0), 1 / len(ANGLES), atol=TOL)
    split_residual = np.max(np.abs(split @ equator.T - [1, 0, 0, 0]))
    assert split_residual <= TOL

    qutrit_gap, counts = qutrit_checks()
    print(f"{len(rays)} qubit rays, {len(gaps)} LP/witness pairs, max gap {max(gaps):.3g}.")
    print(f"Max contact latitude error {max(contact_errors):.3g}, off-grid excess {grid_excess:.12g}.")
    print(f"Sharp qubit example gave {np.count_nonzero(sharp.x > TOL)} atoms of mass "
          f"{sharp.x[target_rows].mean():.6f}.")
    print(f"Pole rank {pole_rank}, equator split residual {split_residual:.3g}.")
    print(f"Asymmetric qutrit LPs gave {', '.join(map(str, counts))} atoms, max gap {qutrit_gap:.3g}.")


if __name__ == "__main__":
    main()
