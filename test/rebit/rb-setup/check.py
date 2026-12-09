"""Can real ray laws and partner measurements reconstruct each other, even on a face?
Run from the repo root: bin/light -- .venv/bin/python test/rebit/rb-setup/check.py
"""

import json
from pathlib import Path
import subprocess

import numpy as np


SEED = 410321
TOLERANCE = 2e-10
COMMAND = "bin/light -- .venv/bin/python test/rebit/rb-setup/check.py"
OUTPUT = Path("runs/rebit/rb-setup/check.json")


def projectors(angles):
    vectors = np.column_stack((np.cos(angles / 2), np.sin(angles / 2)))
    return np.einsum("ni,nj->nij", vectors, vectors)


def density(mean):
    return np.array([[1 + mean.real, mean.imag], [mean.imag, 1 - mean.real]]) / 2


def event_state(purification, effect):
    # Direct joint Born rule, leaving both indices of the first rebit open.
    joint = np.outer(purification.ravel(), purification.ravel()).reshape(2, 2, 2, 2)
    return np.einsum("abcd,db->ac", joint, effect)


def main():
    rng = np.random.default_rng(SEED)
    errors = {}

    def compare(name, actual, expected):
        residual = float(np.max(np.abs(actual - expected)))
        if not residual <= TOLERANCE:
            raise AssertionError(f"{name}: {residual}")
        errors[name] = max(residual, errors.get(name, 0.0))

    def from_ensemble(angles, weights):
        rays = projectors(angles)
        rho = np.einsum("i,ijk->jk", weights, rays)
        mean = weights @ np.exp(1j * angles)
        compare("mean_matrix", rho, density(mean))
        values, basis = np.linalg.eigh(rho)
        compare("spectrum", values, np.array([1 - abs(mean), 1 + abs(mean)]) / 2)
        positive = values > 1e-13
        basis = basis[:, positive]
        root = (basis * np.sqrt(values[positive])) @ basis.T
        inverse = (basis / np.sqrt(values[positive])) @ basis.T
        effects = inverse @ (weights[:, None, None] * rays) @ inverse
        compare("effect_total_on_support", effects.sum(axis=0), basis @ basis.T)
        for weight, ray, effect in zip(weights, rays, effects, strict=True):
            state = event_state(root, effect)
            compare("born_label_weight", state.trace(), weight)
            compare("born_event_matrix", state, weight * ray)
            compare("rank_one_effect_determinant", np.linalg.det(effect), 0.0)
        return mean, effects

    examples = {}
    for name, angles, weights in [
        ("pure_with_repeated_label", [0.7, 0.7], [0.4, 0.6]),
        ("fair_poles", [0, np.pi], [0.5, 0.5]),
        ("equilateral_triangle", 2 * np.pi * np.arange(3) / 3, np.ones(3) / 3),
    ]:
        angles, weights = np.array(angles), np.array(weights)
        mean, effects = from_ensemble(angles, weights)
        if name != "pure_with_repeated_label":
            compare("central_balance", mean, 0j)
            compare("central_effects", effects, 2 * weights[:, None, None] * projectors(angles))
        examples[name] = {"weights": weights.tolist(), "mean_zx": [mean.real, mean.imag]}

    random_labels = [2, 3, 5, 11] * 4
    for n in random_labels:
        from_ensemble(rng.uniform(0, 2 * np.pi, n), rng.dirichlet(np.ones(n)))

    # Start instead from a partner measurement chosen before the ensemble.
    lower_eigenvalues = [0.5, 0.29, 0.035, 1e-5, 0.0]
    for small in lower_eigenvalues:
        basis, _ = np.linalg.qr(rng.normal(size=(2, 2)))
        values = np.array([1 - small, small])
        basis, values = basis[:, values > 0], values[values > 0]
        root = (basis * np.sqrt(values)) @ basis.T
        inverse = (basis / np.sqrt(values)) @ basis.T
        frame, _ = np.linalg.qr(rng.normal(size=(7, len(values))))
        vectors = frame @ basis.T
        effects = np.einsum("ni,nj->nij", vectors, vectors)
        states = np.array([event_state(root, effect) for effect in effects])
        weights = states.trace(axis1=1, axis2=2)
        rays = states / weights[:, None, None]
        compare("measurement_rays_idempotent", rays @ rays, rays)
        compare("measurement_mean", states.sum(axis=0), root @ root)
        compare("measurement_weight", weights.sum(), 1)
        compare("measurement_recovered", inverse @ states @ inverse, effects)
        compare("union_of_events", event_state(root, effects[::2].sum(axis=0)),
                states[::2].sum(axis=0))

    # Off-centre chord prepared by the two X effects.
    t = 0.23
    root = np.diag(np.sqrt([t, 1 - t]))
    for sign in (-1, 1):
        vector = np.array([1, sign]) / np.sqrt(2)
        conditional = np.sqrt([t, 1 - t]) * [1, sign]
        compare("off_centre_half_weight_state", event_state(root, np.outer(vector, vector)),
                np.outer(conditional, conditional) / 2)

    # Uniform angle, upper semicircle: M(B) integrates (I+cos(theta)Z+sin(theta)X)/(2*pi).
    quadrature_order = 32
    nodes, gauss_weights = np.polynomial.legendre.leggauss(quadrature_order)
    effects_on_arc = np.einsum("i,ijk->jk", gauss_weights / 2, projectors((nodes + 1) * np.pi / 2))
    exact_arc = density(2j / np.pi)
    compare("continuous_semicircle_effect", effects_on_arc, exact_arc)
    compare("continuous_semicircle_event_state", event_state(np.eye(2) / np.sqrt(2), effects_on_arc),
            exact_arc / 2)

    result = {
        "kind": "numerical", "command": COMMAND, "seed": SEED, "absolute_tolerance": TOLERANCE,
        "checkout": subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip(),
        "random_ensemble_label_counts": random_labels, "measurement_lower_eigenvalues": lower_eigenvalues,
        "measurement_labels": 7, "off_centre_diagonal_entry": t, "quadrature_order": quadrature_order,
        "examples": examples, "max_absolute_residuals": errors,
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(f"{OUTPUT}: maximum absolute residual {max(errors.values()):.3g}")


if __name__ == "__main__":
    main()
