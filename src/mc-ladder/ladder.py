"""What does the leg entropy save on an explicit ladder preparation?
From the repository root: bin/light -- .venv/bin/python -B src/mc-ladder/ladder.py
Writes runs/mc-ladder/examples.json. All computed costs are numerical, in bits.
"""
import json
import subprocess
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.special import xlogy

ROOT = Path(__file__).resolve().parents[2]
SEED = 12062026
TOL = 1e-10
PAULIS = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], np.diag([1, -1])])
# Each row is a normalised coefficient matrix across A1 A2 : B1 B2.
BELL_PAIRS = np.array([np.kron(a, b) / 2 for a in PAULIS for b in PAULIS])
BELL_WEIGHTS = np.array([90, 5, 3, 2]) / 100


def entropy(probabilities):
    return float(-np.sum(xlogy(probabilities, probabilities)) / np.log(2))


def product_columns(s, n):
    """Subnormalised columns of the independent optimal chord preparation."""
    if not np.isfinite(s) or not 0 <= s <= 1 or n not in (2, 3):
        raise ValueError("the example uses 0 <= s <= 1 and two or three rungs")
    a = np.sqrt((1 + np.sqrt(1 - s * s)) / 2)
    b = s / (2 * a)
    one = np.array([[a, b], [b, a]]) / np.sqrt(2)
    block = np.kron(one, one)
    return block if n == 2 else np.kron(block, one)


def rotate_middle(s, angle):
    """Orthogonally mix the two columns with unequal labels."""
    if not np.isfinite(angle) or not 0 <= angle <= np.pi / 4:
        raise ValueError("the rotation dial runs from zero to pi/4")
    cols = product_columns(s, 2)
    c, t = np.cos(angle), np.sin(angle)
    cols[:, [1, 2]] = cols[:, [1, 2]] @ np.array([[c, -t], [t, c]])
    return cols


def house_observables(columns):
    """On the logical span Alice's eigenvalues are the letter probabilities."""
    columns = np.asarray(columns)
    if columns.ndim != 2 or columns.shape[0] not in (4, 8) or not np.isfinite(columns).all():
        raise ValueError("expected finite columns for two or three logical rungs")
    if abs(np.linalg.norm(columns) ** 2 - 1) > TOL:
        raise ValueError("preparation probabilities must sum to one")
    n = columns.shape[0].bit_length() - 1
    free = cost = total = 0.0
    for column in columns.T:
        weights = abs(column) ** 2
        mass = weights.sum()
        if mass == 0:
            continue
        joint = (weights / mass).reshape((2,) * n)
        whole = entropy(joint)
        onsite = sum(entropy(joint.sum(axis=tuple(k for k in range(n) if k != j)))
                     for j in range(n))
        free += mass * onsite
        cost += mass * whole
        total += mass * (onsite - whole)
    return {"free": float(free), "correlation": float(total), "cost": float(cost)}


def phase_atom(angles):
    if np.shape(angles) != (15,) or not np.isfinite(angles).all():
        raise ValueError("expected fifteen finite phases")
    return np.sqrt(np.outer(BELL_WEIGHTS, BELL_WEIGHTS)).ravel() * np.exp(1j * np.r_[0, angles])


def phase_objective(angles):
    """Entropy and gradient of a single Pauli-orbit representative."""
    weights = phase_atom(angles)
    matrix = np.einsum("a,aij->ij", weights, BELL_PAIRS)
    u, singular, vh = np.linalg.svd(matrix, full_matrices=False)
    spectrum = singular ** 2
    # s log(s^2) = 2 s log(s), continuous at zero.
    derivative = (u * (2 * xlogy(singular, singular) + singular)) @ vh
    overlaps = np.einsum("ij,aij->a", derivative.conj(), BELL_PAIRS)
    grad = (-2 / np.log(2)) * np.real(1j * weights * overlaps)
    return entropy(spectrum), grad[1:]


def bell_search():
    rng = np.random.default_rng(SEED)
    options = {"ftol": 1e-15, "gtol": 1e-9, "maxiter": 500}
    initial = [np.zeros(15)] + [rng.uniform(-np.pi, np.pi, 15) for _ in range(12)]
    rows = []
    for angles in initial:
        result = minimize(phase_objective, angles, jac=True, method="L-BFGS-B", options=options)
        rows.append({"initial": angles.tolist(), "angles": result.x.tolist(),
                     "initial_cost": phase_objective(angles)[0], "cost": float(result.fun),
                     "iterations": int(result.nit), "success": bool(result.success)})
    concurrence = 2 * max(BELL_WEIGHTS) - 1
    q = (1 + np.sqrt(1 - concurrence ** 2)) / 2
    return {"weights": BELL_WEIGHTS.tolist(), "seed": SEED, "method": "L-BFGS-B",
            "options": options, "runs": rows, "mean_field": 2 * entropy([q, 1-q]),
            "best": min(row["cost"] for row in rows)}


def main():
    s = 3 / 5
    record = {
        "command": "bin/light -- .venv/bin/python -B src/mc-ladder/ladder.py",
        "commit": subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                                          text=True).strip(),
        "units": "numerical bits per block", "check_tolerance": TOL,
        "house": {"s": s, "rows": [], "three_copies": house_observables(product_columns(s, 3))},
        "fair_bit": {"ordered": house_observables(product_columns(0, 2)),
                     "swap": house_observables(rotate_middle(0, np.pi / 4))},
        "bell_diagonal": bell_search(),
    }
    for tick in range(5):
        row = house_observables(rotate_middle(s, tick * np.pi / 16))
        record["house"]["rows"].append({"angle_over_pi": tick / 16, **row})
    target = ROOT / "runs/mc-ladder/examples.json"
    target.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
