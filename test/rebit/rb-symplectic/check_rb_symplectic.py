"""Do filtering and the closed roofs agree with direct atom and moment programmes?

From the repository root:
bin/light -- .venv/bin/python test/rebit/rb-symplectic/check_rb_symplectic.py
"""

import json
import subprocess
from pathlib import Path

import cvxpy as cp
import numpy as np
import sympy as sp
from scipy.linalg import eigh, solve_sylvester
from scipy.optimize import linprog


ROOT = Path(__file__).resolve().parents[3]
COMMAND = "bin/light -- .venv/bin/python test/rebit/rb-symplectic/check_rb_symplectic.py"
SEED = 427319
GRID = 8192
LP_TOL = 1e-9
SDP_TOL = 1e-8
# Absolute comparison thresholds, in cost units for roofs.
GRID_TOL = 5e-5
MATRIX_TOL = 3e-7
ROUND_TOL = 2e-10
RIM = np.exp(2j * np.pi * np.arange(GRID) / GRID)


def state(m):
    return np.array([[1 + m.real, m.imag], [m.imag, 1 - m.real]]) / 2


def image_state(a, m):
    block = a @ state(m) @ a.T
    trace = np.trace(block)
    return (block[0, 0] - block[1, 1] + 2j * block[1, 0]) / trace, trace


def image_atoms(a, rim):
    # Act on real amplitudes. The output Bloch angle is twice the amplitude angle.
    angle = np.angle(rim) / 2
    u, v = a @ np.array([np.cos(angle), np.sin(angle)])
    trace = u**2 + v**2
    return (u + 1j * v)**2 / trace, trace


def rotation(t):
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])


def random_filter(rng, sign):
    s = rng.uniform(0.10, 0.58)
    return (rotation(rng.uniform(0, np.pi)) @ np.diag([np.exp(s), sign * np.exp(-s)])
            @ rotation(rng.uniform(0, np.pi)) * rng.uniform(0.8, 1.2))


def root(matrix):
    vals, basis = eigh(matrix)
    return (basis * np.sqrt(vals)) @ basis.T


def grid_lp(rim, prices, m):
    equations = np.array([np.ones(len(rim)), rim.real, rim.imag])
    result = linprog(prices, A_eq=equations, b_eq=[1, m.real, m.imag],
                     bounds=(0, None), method="highs-ipm",
                     options={"primal_feasibility_tolerance": LP_TOL,
                              "dual_feasibility_tolerance": LP_TOL})
    if not result.success:
        raise RuntimeError(result.message)
    assert np.max(abs(result.eqlin.residual)) < 1e-8
    return result.fun


def moment_sdp(degree, numerator, denominator, m):
    # Finite positive law nu, with mu=q*nu. Reconstruct the coefficients
    # of each real test polynomial by an exact-length discrete Fourier sum.
    sample = np.exp(2j * np.pi * np.arange(2 * degree + 1) / (2 * degree + 1))

    def functional(samples):
        coeff = np.fft.fft(samples)[:degree + 1] / len(sample)
        return np.r_[coeff[0].real, 2 * coeff[1:].real, -2 * coeff[1:].imag]

    var = cp.Variable(2 * degree + 1)
    lag = np.arange(degree + 1)[None, :] - np.arange(degree + 1)[:, None]
    real = var[abs(lag)]
    imag = cp.multiply(np.sign(lag), var[degree + abs(lag)])
    block = cp.bmat([[real, -imag], [imag, real]])
    q = denominator(sample)
    problem = cp.Problem(cp.Minimize(functional(numerator(sample)) @ var),
                         [block >> 0, functional(q) @ var == 1,
                          functional(q * sample.real) @ var == m.real,
                          functional(q * sample.imag) @ var == m.imag])
    problem.solve(solver="SCS", eps=SDP_TOL, max_iters=100000)
    if problem.status != cp.OPTIMAL:
        raise RuntimeError(problem.status)
    return problem.value


def record(data, label, difference, tolerance):
    value = float(abs(difference))
    if not value <= tolerance:
        raise AssertionError(f"{label} absolute error {value} exceeds {tolerance}")
    series = data.setdefault(label, {"trials": 0, "max_abs_error": 0.0, "limit": tolerance})
    series["trials"] += 1
    series["max_abs_error"] = max(series["max_abs_error"], value)


def polynomial(coefficients, w):
    return np.polynomial.polynomial.polyval(w, coefficients).real


def ones(w):
    return np.ones_like(w.real)


def random_state(rng):
    return np.sqrt(rng.uniform(0, 0.92**2)) * np.exp(2j * np.pi * rng.random())


def hyperbolic_cosh(m, n):
    return (1 - (m.conjugate() * n).real) / np.sqrt((1 - abs(m)**2) * (1 - abs(n)**2))


def geometry_and_covariance(rng, data):
    for i in range(12):
        degree = 2 + i % 4
        a = random_filter(rng, (-1)**i)
        m = 0j if i == 0 else random_state(rng)
        n = random_state(rng)
        image_m, mass = image_state(a, m)
        image_n, _ = image_state(a, n)
        record(data, "klein_distance_cosh", hyperbolic_cosh(image_m, image_n)
               - hyperbolic_cosh(m, n), ROUND_TOL)
        record(data, "inverse_state", image_state(np.linalg.inv(a), image_m)[0] - m, ROUND_TOL)
        w, trace = image_atoms(a, RIM)
        coeff = (rng.normal(size=degree + 1) + 1j * rng.normal(size=degree + 1)) / degree
        if i == 1:
            coeff[-1] *= 1e-10
        transformed_lp = grid_lp(RIM, trace * polynomial(coeff, w), m)
        original_sdp = moment_sdp(degree, lambda v: polynomial(coeff, v), ones, image_m)
        record(data, "covariance_grid_vs_sdp", transformed_lp - mass * original_sdp, GRID_TOL)
        original_lp = grid_lp(w, polynomial(coeff, w), image_m)
        record(data, "covariance_paired_grids", transformed_lp - mass * original_lp, 3e-8)

        # A non-uniform ensemble of five unrelated atoms, including its inverse weights.
        rays = np.exp(2j * np.pi * rng.random(5))
        weights = rng.dirichlet(np.ones(5))
        new_rays, factors = image_atoms(a, rays)
        new_mean, total = image_state(a, weights @ rays)
        new_weights = weights * factors / total
        old_rays, inverse = image_atoms(np.linalg.inv(a), new_rays)
        record(data, "measure_mean", new_weights @ new_rays - new_mean, ROUND_TOL)
        record(data, "measure_inverse", np.max(abs(old_rays - rays)), ROUND_TOL)
        record(data, "measure_weights", np.max(abs(new_weights * inverse * total - weights)), ROUND_TOL)

        base = root(state(n))
        parameter = n / (1 + np.sqrt(1 - abs(n)**2))
        predicted = (RIM + parameter) / (1 + parameter.conjugate() * RIM)
        record(data, "rim_mobius", np.max(abs(image_atoms(base, RIM)[0] - predicted)), ROUND_TOL)


def symbol(matrix, m):
    return ((matrix[0, 0] + matrix[1, 1]) / 2
            + (matrix[0, 0] - matrix[1, 1]) * m.real / 2 + matrix[0, 1] * m.imag)


def ratios(rng, data):
    for i in range(12):
        a = random_filter(rng, (-1)**i)
        c = a.T @ a if i else np.eye(2)
        d, b = [v + v.T for v in rng.normal(size=(2, 2, 2))]
        if i == 0:
            d, b = np.diag([1, -1]), np.zeros((2, 2))
        if i == 1:
            d = -2 * c  # affine degeneracy
        m = 0j if not i else random_state(rng)
        q = symbol(c, m)
        plus = symbol(b, m) + symbol(d, m)**2 / q
        eigenvalues, vectors = eigh(d, c)
        half_gap = (eigenvalues[1] - eigenvalues[0]) / 2
        minus = symbol(b, m) - (symbol(d, m)**2 + 4 * half_gap**2
                                * np.linalg.det(c) * np.linalg.det(state(m))) / q

        rho_root = root(state(m))
        middle = rho_root @ c @ rho_root
        rhs = 2 * rho_root @ d @ rho_root
        solution = solve_sylvester(middle, middle, rhs)
        rf_value = symbol(b, m) - np.trace(middle @ solution @ solution)
        record(data, "negative_ratio_vs_rf_ratio", minus - rf_value, ROUND_TOL)
        # Whitening plus diagonalising the numerator makes the two optimal chord directions explicit.
        s = vectors.T @ c
        u, _ = image_state(s, m)
        for sign, value in [(1, plus), (-1, minus)]:
            def prices(w):
                return symbol(b, w) + sign * symbol(d, w)**2 / symbol(c, w)

            label = "positive" if sign == 1 else "negative"
            record(data, label + "_ratio_grid", grid_lp(RIM, prices(RIM), m) - value, GRID_TOL)
            level = u.real if sign == 1 else u.imag
            spread = np.sqrt(1 - level**2)
            pair = level + 1j * np.array([-spread, spread]) if sign == 1 else (
                np.array([-spread, spread]) + 1j * level)
            ends, _ = image_atoms(np.linalg.inv(s), pair)
            weight = ((m - ends[0]) / (ends[1] - ends[0])).real
            assert 0 <= weight <= 1
            record(data, label + "_chord_mean", (1 - weight) * ends[0] + weight * ends[1] - m, ROUND_TOL)
            record(data, label + "_chord_price", np.array([1 - weight, weight]) @ prices(ends) - value,
                   ROUND_TOL)


def concurrence(rng, data):
    swap = np.array([[0, 1], [1, 0]])
    for i in range(10):
        a = np.diag([np.exp(rng.uniform(-1, 1)), (-1)**i * rng.uniform(0.3, 2)])
        if i % 3 == 0:
            a = a @ swap
        w, trace = image_atoms(a, RIM)
        record(data, "concurrence_eigenfunction", np.max(abs(trace * abs(w.imag)
               - abs(np.linalg.det(a)) * abs(RIM.imag))), ROUND_TOL)
        m = random_state(rng) if i else 0j
        record(data, "concurrence_grid", grid_lp(RIM, abs(RIM.imag), m) - abs(m.imag), ROUND_TOL)
        end_z = np.sqrt(1 - m.imag**2)
        ends = np.array([-end_z, end_z]) + 1j * m.imag
        weight = (1 + m.real / end_z) / 2
        barycentre_error = abs(np.array([1 - weight, weight]) @ ends - m)
        cost_error = np.max(np.abs(np.abs(ends.imag) - abs(m.imag)))
        record(data, "concurrence_equal_cost_chord", max(barycentre_error, cost_error), ROUND_TOL)
    off_axis = np.array([[2, 1], [1, 2]])
    moved, trace = image_atoms(off_axis, RIM)
    for m in [0j, -0.5j, -0.95j, 0.6 + 0.4j]:
        transformed = grid_lp(RIM, trace * abs(moved.imag), m)
        expected = abs(symbol(off_axis.T @ swap @ off_axis, m))
        record(data, "concurrence_general_filter_grid", transformed - expected, GRID_TOL)
    moved, trace = image_atoms(off_axis, np.array([1 + 0j]))
    record(data, "off_axis_boost_at_zero", trace[0] * abs(moved[0].imag) - 4, ROUND_TOL)


def harmonic_roof(k, m):
    normals = np.exp(2j * np.pi * np.arange(k) / k)
    t = max(np.cos(np.pi / k), max((m * normals.conjugate()).real))
    return np.cos(k * np.arccos(np.clip(t, -1, 1)))


def harmonics_and_rational_costs(rng, data):
    for k in (3, 4):
        for i in range(6):
            a = random_filter(rng, (-1)**i)
            # Original states visit the polygon, a side, a cap and the pure rim.
            phase = np.exp(2j * np.pi * (i % k) / k)
            radius = [0, np.cos(np.pi / k), 0.96, 1, 0.1, 0.95 + 0.12j][i]
            m, _ = image_state(np.linalg.inv(a), radius * phase)
            image_m, mass = image_state(a, m)
            predicted = mass * harmonic_roof(k, image_m)

            def rational_parts(v):
                w, t = image_atoms(a, v)
                return (t * w)**k, t**(k - 1)

            # Add the exact pure input atom only for the rim case (a regular
            # polygon does not contain off-grid pure means).
            atoms = np.r_[RIM, m] if i == 3 else RIM
            w, t = image_atoms(a, atoms)
            direct = grid_lp(atoms, t * (w**k).real, m)
            record(data, f"harmonic_{k}_grid", direct - predicted, GRID_TOL)
            if i != 3:
                sdp = moment_sdp(k, lambda v: rational_parts(v)[0].real,
                                lambda v: rational_parts(v)[1], m)
                record(data, f"harmonic_{k}_rational_sdp", sdp - predicted, MATRIX_TOL)
            else:
                # The exact boundary moment list is rank one and determines a
                # unique atom. Check its scaled moments directly at the rim.
                moments = m**np.arange(k + 1) / mass**(k - 1)
                lag = np.arange(k + 1)[None, :] - np.arange(k + 1)[:, None]
                matrix = np.where(lag >= 0, moments[abs(lag)], moments[abs(lag)].conj())
                eigenvalues = np.linalg.eigvalsh(matrix)
                record(data, f"harmonic_{k}_rim_moment_rank", max(abs(eigenvalues[:-1])), ROUND_TOL)
                price, q = rational_parts(np.array([m]))
                record(data, f"harmonic_{k}_rim_mass", moments[0] * q[0] - 1, ROUND_TOL)
                record(data, f"harmonic_{k}_rim_price", moments[0] * price[0].real - predicted, ROUND_TOL)
            if i == 0:
                # The pullback of the polygon's supporting plane is -Tr(A^T A rho).
                corners = np.exp(1j * (2 * np.arange(k) + 1) * np.pi / k)
                original, inv_t = image_atoms(np.linalg.inv(a), corners)
                weights = inv_t / inv_t.sum()
                record(data, f"harmonic_{k}_polygon_mean", weights @ original - m, ROUND_TOL)
                record(data, f"harmonic_{k}_polygon_plane", predicted + mass, ROUND_TOL)
            if i == 2:
                side_height = (image_m / phase).real
                spread = np.sqrt(1 - side_height**2)
                pair = phase * np.array([side_height - 1j * spread, side_height + 1j * spread])
                original, _ = image_atoms(np.linalg.inv(a), pair)
                p = (m - original[0]) / (original[1] - original[0])
                assert 0 < p.real < 1
                record(data, f"harmonic_{k}_cap_chord", p.imag, ROUND_TOL)

    for degree_p, degree_q in ((3, 2), (2, 3), (0, 2), (1, 0)):
        p = rng.normal(size=degree_p + 1) + 1j * rng.normal(size=degree_p + 1)
        q = rng.normal(size=degree_q + 1) + 1j * rng.normal(size=degree_q + 1)
        q[0] = 1 + np.sum(abs(q[1:]))
        m = random_state(rng)
        degree = max(degree_p, degree_q + 1)
        sdp = moment_sdp(degree, lambda v: polynomial(p, v), lambda v: polynomial(q, v), m)
        direct = grid_lp(RIM, polynomial(p, RIM) / polynomial(q, RIM), m)
        record(data, "general_rational_sdp_vs_grid", sdp - direct, GRID_TOL)


def example_pole_orders():
    # Compute from the matrix entries of one filter, with the rim coordinates
    # treated as Laurent polynomials. Cancel the rational cost symbolically.
    w = sp.Symbol("w")
    z, x = (w + 1 / w) / 2, (w - 1 / w) / (2 * sp.I)
    rho = sp.Matrix([[1 + z, x], [x, 1 - z]]) / 2
    a = sp.diag(2, 1)
    block = a @ rho @ a.T
    trace = sp.trace(block)
    u = (block[0, 0] - block[1, 1]) / trace
    v = 2 * block[1, 0] / trace
    orders = {}
    for k in (3, 4):
        price = sp.cancel(trace * ((u + sp.I * v)**k + (u - sp.I * v)**k) / 2)
        numerator, denominator = sp.fraction(price)
        pole = -sp.Rational(1, 3)
        assert numerator.subs(w, pole) != 0
        order = 0
        while denominator.subs(w, pole) == 0:
            order += 1
            denominator = sp.diff(denominator, w)
        assert order == k - 1
        orders[str(k)] = order
    return orders


def main():
    rng = np.random.default_rng(SEED)
    data = {}
    # Differentiate the two angular coordinates of an ordinary complex qubit.
    angle, phase = np.linspace(0, np.pi, 35), np.exp(0.7j)
    u = np.array([-np.sin(angle / 2), phase * np.cos(angle / 2)]) / 2
    v = np.array([np.zeros_like(angle), 1j * phase * np.sin(angle / 2)])
    area = 2 * np.sum(u.conj() * v, axis=0).imag
    record(data, "sphere_area_coefficient", np.max(abs(area - np.sin(angle) / 2)), ROUND_TOL)
    geometry_and_covariance(rng, data)
    ratios(rng, data)
    concurrence(rng, data)
    harmonics_and_rational_costs(rng, data)
    result = {"status": "numerical", "command": COMMAND, "seed": SEED, "regular_rim_atoms": GRID,
              "lp_feasibility_tolerance": LP_TOL, "sdp_tolerance": SDP_TOL,
              "git_head": subprocess.check_output(["git", "rev-parse", "--short", "HEAD"],
                                                  cwd=ROOT, text=True).strip(),
              "checks": data,
              "exact_example": {"filter": [[2, 0], [0, 1]], "pole": "-1/3",
                                "pole_orders_by_harmonic": example_pole_orders()}}
    path = ROOT / "runs/rebit/rb-symplectic/check.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n")
    for label, series in data.items():
        print(f"{label:32s} {series['max_abs_error']:.3e}")


if __name__ == "__main__":
    main()
