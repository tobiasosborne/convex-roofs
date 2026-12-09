"""Do the moment discs, stopping rule, chord geometry and Poisson law agree?
From the repository root: bin/light -- .venv/bin/python -I test/rebit/rb-schur/check_rb_schur.py
Writes the numerical checks and the three nested-disc examples to runs/rebit/rb-schur/.
"""

from collections import defaultdict
import json
from pathlib import Path
import subprocess

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
OUTPUT = ROOT / "runs/rebit/rb-schur"
SEED = 472910
COMMAND = "bin/light -- .venv/bin/python -I test/rebit/rb-schur/check_rb_schur.py"
SCRIPT = "test/rebit/rb-schur/check_rb_schur.py"


def gram(moments):
    """First row is c_0,...,c_k. Reflect the upper triangle by conjugation."""
    moments = np.asarray(moments, dtype=complex)
    powers = np.arange(len(moments))
    offsets = powers[None, :] - powers[:, None]
    entries = moments[abs(offsets)]
    return np.where(offsets >= 0, entries, entries.conj())


def disc(moments):
    """Conditional moment disc, only for a normalised, strictly positive prefix."""
    moments = np.asarray(moments, dtype=complex)
    if moments.ndim != 1 or not len(moments) or moments[0] != 1 or not np.isfinite(moments).all():
        raise ValueError("a finite, one-dimensional moment list starting at 1 is required")
    if len(moments) == 1:
        return 0j, 1.0
    matrix = gram(moments)
    if np.linalg.eigvalsh(matrix)[0] <= 32 * np.finfo(float).eps * len(moments):
        raise ValueError("prefix must be positive definite at numerical resolution")
    middle = matrix[:-1, :-1]
    left = moments[1:].conj()
    right = moments[:0:-1]
    centre = np.vdot(left, np.linalg.solve(middle, right))
    radius = 1.0 - np.vdot(left, np.linalg.solve(middle, left)).real
    return centre, radius


def polynomial_moments(parameters):
    """Independent forward construction using the monic polynomial recursion."""
    moments = [1.0 + 0j]
    poly = np.array([1.0 + 0j])  # ascending powers
    for gamma in parameters:
        poly = np.r_[0, poly] - gamma * np.r_[poly[::-1].conj(), 0]
        moments.append(-np.dot(poly[:-1], moments))
    return np.array(moments)


def power_means(points, weights, degree):
    powers = np.arange(degree + 1)
    result = weights @ (points[:, None] ** powers[None, :])
    result[0] = 1
    return result


def last_gamma(points, weights, degree):
    """Project w^degree onto lower powers directly on the weighted atoms."""
    basis = np.vander(points, N=degree, increasing=True)
    root_weights = np.sqrt(weights)
    coefficients = np.linalg.lstsq(root_weights[:, None] * basis,
                                    root_weights * points**degree, rcond=None)[0]
    return coefficients[0]


def chord(mean, angle):
    direction = np.exp(1j * angle)
    projection = (mean * direction.conjugate()).real
    spread = np.sqrt(projection**2 + 1 - abs(mean)**2)
    offsets = -projection + np.array([-spread, spread])
    weights = np.array([offsets[1], -offsets[0]]) / (2 * spread)
    return mean + direction * offsets, weights


def complex_pair(value):
    return [float(np.real(value)), float(np.imag(value))]


class Checks:
    def __init__(self):
        self.rows = defaultdict(lambda: {"comparisons": 0, "max_absolute_error": 0.0})

    def compare(self, name, actual, expected, tolerance=2e-10):
        error = float(np.max(np.abs(np.asarray(actual) - expected)))
        if not error <= tolerance:
            raise AssertionError(f"{name}: {error} exceeds {tolerance}")
        row = self.rows[name]
        row["comparisons"] += 1
        row["max_absolute_error"] = max(row["max_absolute_error"], error)
        row["absolute_tolerance"] = tolerance


def check_extensions(rng, checks):
    """Boundary PSD and determinant tests on random moment prefixes."""
    for _ in range(60):
        gammas = rng.uniform(0, 0.72, 7) * np.exp(2j * np.pi * rng.random(7))
        moments = polynomial_moments(gammas)
        for n, gamma in enumerate(gammas, start=1):
            prefix = moments[:n]
            centre, radius = disc(prefix)
            checks.compare("independent polynomial moments", centre + radius * gamma, moments[n])
            checks.compare("product radius", radius, np.prod(1 - abs(gammas[:n-1])**2))
            matrix = gram(prefix)
            prior_det = 1 if n == 1 else np.linalg.det(matrix[:-1, :-1])
            checks.compare("determinant ratio", np.linalg.det(matrix) / prior_det, radius)
            direction = np.exp(2j * np.pi * rng.random())
            for factor in (0.9, 1.0, 1.1):
                extended = gram(np.r_[prefix, centre + radius * factor * direction])
                least = np.linalg.eigvalsh(extended)[0]
                if factor == 1:
                    checks.compare("rim eigenvalue", least, 0)
                elif (factor < 1 and least <= 1e-8) or (factor > 1 and least >= -1e-8):
                    raise AssertionError(f"incorrect definiteness for radius factor {factor}")
    m = (1 + 1j) / 2
    checks.compare("complex centre sign", disc([1, m])[0], 0.5j)
    near_rim = (1 - 2**-20) * np.exp(0.7j)
    gamma = 0.4 - 0.6j
    near_moments = polynomial_moments([near_rim, gamma])
    centre, radius = disc(near_moments[:2])
    checks.compare("near-pure recovered parameter", (near_moments[2] - centre) / radius, gamma)
    for invalid in ([], [0.5], [1, np.nan], [1, 2], [1, 1j], [1, 0, 1]):
        try:
            disc(invalid)
        except ValueError:
            continue
        raise AssertionError("an invalid or already terminated prefix was admitted")


def check_atomic_laws(rng, checks):
    for n_atoms in range(1, 8):
        for _ in range(14):
            angles = 2 * np.pi * (rng.random() + (np.arange(n_atoms)
                                      + rng.uniform(-0.2, 0.2, n_atoms)) / n_atoms)
            points = np.exp(1j * angles)
            weights = rng.uniform(0.2, 1.0, n_atoms)
            weights /= weights.sum()
            moments = power_means(points, weights, n_atoms)
            parameters = []
            for n in range(1, n_atoms + 1):
                centre, radius = disc(moments[:n])
                gamma = (moments[n] - centre) / radius
                checks.compare("weighted projection on atoms", gamma, last_gamma(points, weights, n))
                if n < n_atoms and abs(gamma) >= 1 - 1e-10:
                    raise AssertionError("stopped before the last distinct atom")
                parameters.append(gamma)
            checks.compare("last parameter from atom product", parameters[-1],
                           (-1)**(n_atoms-1) * np.prod(points))
            checks.compare("finite-law round trip", polynomial_moments(parameters), moments)
            # The last monic polynomial vanishes at every support point. Use its
            # coefficients and the known list alone to extrapolate four more moments.
            polynomial = np.linalg.solve(gram(moments[:-1]), -moments[:0:-1])
            predicted = list(moments)
            for _ in range(4):
                predicted.append(-np.dot(polynomial, predicted[-n_atoms:]))
            checks.compare("moments forced after termination", predicted,
                           power_means(points, weights, n_atoms + 4))
            if n_atoms >= 2:
                pair_weights = weights[:, None] * weights[None, :] * abs(points[:, None] - points)**2
                direction = -(points[:, None] * points)
                checks.compare("chord average", np.sum(pair_weights * direction) / pair_weights.sum(),
                               parameters[1])
    points, weights = chord(0.35 + 0.2j, np.pi / 6)
    repeated_points = np.r_[points, points[0]]
    split_weights = np.array([weights[0] / 2, weights[1], weights[0] / 2])
    moments = power_means(repeated_points, split_weights, 2)
    centre, radius = disc(moments[:2])
    checks.compare("repeated atom stops at two", (moments[2] - centre) / radius, np.exp(1j*np.pi/3))


def check_triangles(rng, checks):
    for _ in range(100):
        angles = 2 * np.pi * (rng.random() + (np.arange(3) + rng.uniform(-0.35, 0.35, 3)) / 3)
        w = np.exp(1j * angles)
        dual = -np.roll(w, 1) * np.roll(w, 2)
        lengths = abs(np.roll(w, 1) - np.roll(w, 2))**2
        q = rng.uniform(0.08, 1, 3)
        q /= q.sum()
        p = lengths / q
        p /= p.sum()
        moments = power_means(w, p, 3)
        centre, radius = disc(moments[:2])
        checks.compare("dual triangle inverse", (moments[2] - centre) / radius, q @ dual)
        for k in range(3):
            ends = np.delete(w, k)
            for pair_weights in (np.array([0.25, 0.75]), np.array([0.75, 0.25])):
                edge = power_means(ends, pair_weights, 2)
                centre, radius = disc(edge[:2])
                checks.compare("edge collapse", (edge[2] - centre) / radius, dual[k])
    for t in (0.2, 0.5, 0.8):
        costs = [polynomial_moments([0, value, 1])[3].real for value in (-t, 0, t)]
        checks.compare("cubic cost midpoint defect", costs[1] - (costs[0] + costs[2]) / 2, t**2)


def check_poisson(checks):
    angles = 2 * np.pi * np.arange(4096) / 4096
    points = np.exp(1j * angles)
    for mean in (0j, 0.35 + 0.2j, 0.92 * np.exp(-1.3j)):
        weights = (1 - abs(mean)**2) / abs(points - mean)**2 / len(points)
        checks.compare("Poisson quadrature mass", weights.sum(), 1)
        moments = power_means(points, weights, 8)
        checks.compare("Poisson quadrature moments", moments, mean**np.arange(9))
        for n in range(2, 9):
            centre, radius = disc(moments[:n])
            checks.compare("Poisson centre choices", (moments[n] - centre) / radius, 0)
        cost = 1 + np.sin(2 * angles) - 0.7 * np.cos(3 * angles)
        checks.compare("harmonic cost", weights @ cost, 1 + (mean**2).imag - 0.7 * (mean**3).real)


def figure_data(checks):
    mean = 0.35 + 0.2j
    root, mass = chord(mean, 0.22 * np.pi)
    # Pull each endpoint inside along its chord, preserving the weighted mean.
    centres = mean + 0.96 * (root - mean)
    p1, a1 = chord(mean, -0.37 * np.pi)
    p2, a2 = chord(mean, 0.04 * np.pi)
    examples = [
        ("Poisson ensemble", "Poisson kernels", np.array([mean]), np.array([1.0])),
        ("Two Poisson peaks", "Poisson kernels", centres, mass),
        ("Four pure states", "circle atoms", np.r_[p1, p2], np.r_[0.68*a1, 0.32*a2]),
    ]
    rows = []
    for name, kind, locations, weights in examples:
        checks.compare("figure ensemble mass", weights.sum(), 1)
        if min(weights) <= 0:
            raise AssertionError("all weights in the figure must be positive")
        if kind == "circle atoms":
            checks.compare("figure pure-state moduli", abs(locations), np.ones(len(locations)))
        elif max(abs(locations)) >= 1:
            raise AssertionError("Poisson kernels must be centred inside the disc")
        moments = power_means(locations, weights, 4)
        checks.compare("figure ensemble mean", moments[1], mean)
        levels = []
        parameters = [mean]
        for n in range(2, 5):
            centre, radius = disc(moments[:n])
            gamma = (moments[n] - centre) / radius
            # The first branch is exactly central, by its known moments.
            if name == "Poisson ensemble":
                checks.compare("figure Poisson tail", gamma, 0)
                gamma, centre = 0j, moments[n]
            parameters.append(gamma)
            levels.append({"n": n, "centre": complex_pair(centre), "radius": float(radius),
                           "moment": complex_pair(moments[n]), "gamma": complex_pair(gamma),
                           "terminates": kind == "circle atoms" and n == 4})
        checks.compare("figure forward reconstruction", polynomial_moments(parameters), moments)
        if kind == "circle atoms":
            checks.compare("figure terminal decision", parameters[-1], -np.prod(locations))
        rows.append({"name": name, "support_type": kind, "locations": list(map(complex_pair, locations)),
                     "weights": weights.tolist(), "levels": levels})
    return {"m": complex_pair(mean), "complex_encoding": "[real, imaginary]",
            "planes": "Each level has its own c_n plane. The unit disc for gamma has centre [0,0] and radius 1.",
            "ensembles": rows}


def main():
    checks = Checks()
    rng = np.random.default_rng(SEED)
    check_extensions(rng, checks)
    check_atomic_laws(rng, checks)
    check_triangles(rng, checks)
    check_poisson(checks)
    figure = figure_data(checks)
    meta = {"script": SCRIPT, "command": COMMAND, "seed": SEED, "classification": "numerical",
            "git_head": subprocess.check_output(["git", "rev-parse", "--short", "HEAD"],
                                                cwd=ROOT, text=True).strip()}
    summary = {"random_prefixes": 60, "max_prefix_degree": 7, "atomic_trials_per_size": 14,
               "atom_counts": list(range(1, 8)), "triangle_trials": 100, "quadrature_nodes": 4096,
               "boundary_radius_factors": [0.9, 1.0, 1.1], "checks": dict(checks.rows)}
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name, data in [("checks", summary), ("nested-discs", figure)]:
        path = OUTPUT / f"{name}.json"
        path.write_text(json.dumps({"metadata": meta, **data}, indent=2, allow_nan=False) + "\n")
    print(f"PASS: {len(checks.rows)} groups of numerical comparisons. Data in {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
