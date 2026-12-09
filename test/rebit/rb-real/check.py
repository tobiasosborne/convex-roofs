"""When do the least costs on a circle and on the whole sphere agree?
Run from the repo root: bin/light -- .venv/bin/python test/rebit/rb-real/check.py
"""

import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.optimize import linprog
from scipy.special import entr


SEED = 410322
CIRCLE_SIZE = 512
REFLECTED_PAIRS = 768
TOLERANCE = 2e-8
SOLVER_TOLERANCE = 1e-10
COMMAND = "bin/light -- .venv/bin/python test/rebit/rb-real/check.py"
OUTPUT = Path("runs/rebit/rb-real/check.json")


def minimum(points, cost, target):
    coordinates = points[:, :len(target)]
    constraints = np.vstack((np.ones(len(points)), coordinates.T))
    rhs = np.r_[1, target]
    result = linprog(cost(points), A_eq=constraints, b_eq=rhs, method="highs",
                     options={"dual_feasibility_tolerance": SOLVER_TOLERANCE,
                              "primal_feasibility_tolerance": SOLVER_TOLERANCE})
    if not result.success:
        raise AssertionError(result.message)
    assert np.max(np.abs(constraints @ result.x - rhs)) <= TOLERANCE
    assert np.min(result.x) >= -TOLERANCE
    return result.fun, result.eqlin.marginals


def entropy(z):
    p = np.clip((1 + z) / 2, 0, 1)
    return (entr(p) + entr(1 - p)) / np.log(2)


def real_chord(mean, direction):
    """The two real rim points on the given line, in (z,x,y) order."""
    projection = mean @ direction
    radius = np.sqrt(max(0, projection**2 + 1 - mean @ mean))
    return np.column_stack((mean + np.outer([-projection - radius, -projection + radius],
                                           direction), np.zeros(2)))


def symbol(matrix, points):
    z, x = points[:, 0], points[:, 1]
    return (matrix.trace() + (matrix[0, 0] - matrix[1, 1]) * z + 2 * matrix[0, 1] * x) / 2


def ratio_solution(mean, a, b, c):
    z, x = mean
    rho = np.array([[1 + z, x], [x, 1 - z]]) / 2
    eigenvalues, basis = np.linalg.eigh(rho)
    positive = eigenvalues > 1e-14
    basis = basis[:, positive]
    root = np.diag(np.sqrt(eigenvalues[positive]))
    d = root @ (basis.T @ c @ basis) @ root
    e = root @ (basis.T @ a @ basis) @ root
    ds, vectors = np.linalg.eigh(d)
    solution = vectors @ (2 * (vectors.T @ e @ vectors) / (ds[:, None] + ds)) @ vectors.T
    optimum = np.trace(rho @ b) - np.trace(d @ solution @ solution)
    columns = basis @ root @ np.linalg.eigh(solution)[1]
    v0, v1 = columns / np.linalg.norm(columns, axis=0)
    return optimum, np.column_stack((v0**2 - v1**2, 2 * v0 * v1, np.zeros(len(v0))))


def reflected_quadratic(mean, low, high, normal, direction):
    perpendicular = np.array([-direction[1], direction[0]])

    def plane_part(points):
        return (0.25 - points[..., 0] + 0.3 * points[..., 1]
                + low * (points @ direction)**2 + high * (points @ perpendicular)**2)

    def cost(points):
        return plane_part(points[:, :2]) + normal * points[:, 2]**2

    slack = 1 - mean @ mean
    real_value = plane_part(mean) + low * slack
    # When normal < low, subtracting normal times the sphere identity leaves
    # a convex function of the projection, attained by its two reflected lifts.
    sphere_value = plane_part(mean) + min(low, normal) * slack
    return cost, real_value, sphere_value, real_chord(mean, direction)


def main():
    rng = np.random.default_rng(SEED)
    angles = 2 * np.pi * np.arange(CIRCLE_SIZE) / CIRCLE_SIZE
    circle = np.column_stack((np.cos(angles), np.sin(angles), np.zeros(CIRCLE_SIZE)))
    sample = rng.normal(size=(REFLECTED_PAIRS, 3))
    sample /= np.linalg.norm(sample, axis=1, keepdims=True)
    sphere = np.vstack((circle, sample, sample * [1, 1, -1], [0, 0, 1], [0, 0, -1]))
    means = [[0, 0], [0.35, -0.2], [0, 0.6], [0.97, -0.17], [1, 0], [0.6, 0.8]]
    means.extend((np.sqrt(rng.random()) * np.array([np.cos(phi), np.sin(phi)])).tolist()
                 for phi in rng.uniform(-np.pi, np.pi, 4))
    direction = np.array([3, -4]) / 5
    perpendicular = np.array([-direction[1], direction[0]])
    a, b, raw = rng.normal(size=(3, 2, 2))
    a, b, c = (a + a.T) / 2, (b + b.T) / 2, raw.T @ raw + np.eye(2)

    def ratio(points):
        return symbol(b, points) - symbol(a, points)**2 / symbol(c, points)

    # Planar eigenvalues (small, large) and normal coefficient.
    quadratics = {"quadratic_above": (-0.6, 1.4, 0.1), "quadratic_tie": (-0.6, 1.4, -0.6),
                  "quadratic_below": (-0.6, 1.4, -1.1), "isotropic_plane": (0.8, 0.8, 0.1),
                  "isotropic_sphere": (0.8, 0.8, 0.8), "near_tie": (0.4, 0.400001, 0.399999)}

    rows = []
    tilt_at_centre = None
    for coordinates in means:
        mean = np.array(coordinates)
        norm2 = mean @ mean
        target = np.r_[mean, 0]
        height = np.sqrt(max(0.0, 1 - norm2))
        polar_pair = np.array([[*mean, height], [*mean, -height]])
        x_chord = real_chord(mean, np.array([1.0, 0]))
        z_chord = real_chord(mean, np.array([0, 1.0]))
        free_chord = real_chord(mean, direction)
        ratio_value, ratio_rays = ratio_solution(mean, a, b, c)

        # Each tuple supplies analytic values and candidate attaining rays.
        # Both optimisations choose their own weights from all available rays.
        cases = [
            ("constant", lambda p: np.ones(len(p)), 1.0, 1.0, x_chord),
            ("z_squared", lambda p: p[:, 0]**2, mean[0]**2, mean[0]**2, z_chord),
            ("real_variance", lambda p: 1 - (p[:, :2] @ direction)**2,
             (mean @ perpendicular)**2, (mean @ perpendicular)**2, free_chord),
            ("entropy", lambda p: entropy(p[:, 0]),
             entropy(np.sqrt(1 - mean[1]**2)), entropy(np.sqrt(1 - mean[1]**2)), x_chord),
            ("real_ratio", ratio, ratio_value, ratio_value, ratio_rays),
            ("one_minus_y_squared", lambda p: 1 - p[:, 2]**2, 1.0, norm2, x_chord),
            ("tilted_witness", lambda p: p[:, 2], 0.0, 0.0, x_chord),
            ("negative_abs_y", lambda p: -np.abs(p[:, 2]), 0.0, -height, x_chord),
        ]
        for name, (low, high, normal) in quadratics.items():
            cases.append((name, *reflected_quadratic(mean, low, high, normal, direction)))
        for name, cost, ref_circle, ref_sphere, real_rays in cases:
            assert np.max(np.abs(np.linalg.norm(real_rays, axis=1) - 1)) < TOLERANCE
            real_value, _ = minimum(np.vstack((circle, real_rays)), cost, mean)
            sphere_value, dual = minimum(np.vstack((sphere, real_rays, polar_pair)), cost, target)
            if name == "tilted_witness" and np.all(mean == 0):
                tilt_at_centre = float(dual[-1])
                assert abs(tilt_at_centre - 1) <= TOLERANCE
            errors = np.abs([real_value - ref_circle, sphere_value - ref_sphere])
            assert max(errors) <= TOLERANCE and sphere_value <= real_value + TOLERANCE
            row = {"case": name, "mean_zx": coordinates, "real": float(real_value),
                   "qubit": float(sphere_value), "real_reference": float(ref_circle),
                   "qubit_reference": float(ref_sphere), "max_abs_error": float(max(errors))}
            # Also run on grids with no analytic contacts added, for the continuous equality cases.
            if norm2 < 0.99 and name in {"z_squared", "entropy", "real_variance", "real_ratio"}:
                real_grid, _ = minimum(circle, cost, mean)
                sphere_grid, _ = minimum(sphere, cost, target)
                excess = np.array([real_grid - ref_circle, sphere_grid - ref_sphere])
                assert min(excess) >= -TOLERANCE and max(excess) < 1e-3
                row["unaugmented_grid_excess_real_qubit"] = excess.tolist()
            rows.append(row)

    result = {
        "kind": "numerical", "command": COMMAND, "seed": SEED,
        "checkout": subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip(),
        "circle_size": CIRCLE_SIZE, "extra_random_reflected_pairs": REFLECTED_PAIRS,
        "sampling": "Sphere also contains the circle and both y poles. Contact runs add the listed"
                    " real chord or matrix-equation contacts and the two sphere points above the mean.",
        "coordinates": "z,x,y", "real_observable_direction_zx": direction.tolist(),
        "ratio_A_B_C": [v.tolist() for v in (a, b, c)], "quadratics_low_high_normal": quadratics,
        "lp_feasibility_tolerance": SOLVER_TOLERANCE, "absolute_tolerance": TOLERANCE,
        "unaugmented_grid_upper_tolerance": 1e-3, "tilted_witness_y_slope_at_centre": tilt_at_centre,
        "max_absolute_error": max(r["max_abs_error"] for r in rows),
        "max_unaugmented_grid_excess": max(max(r["unaugmented_grid_excess_real_qubit"])
                                            for r in rows if "unaugmented_grid_excess_real_qubit" in r),
        "results": rows,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(f"{OUTPUT}: {len(rows)} comparisons, maximum absolute error {result['max_absolute_error']:.3g}")


if __name__ == "__main__":
    main()
