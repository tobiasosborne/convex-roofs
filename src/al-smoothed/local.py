"""Does one coarse exclusion mesh survive through a contact Newton solve?
From repository root: bin/light -- .venv/bin/python -B src/al-smoothed/local.py
Floating-point check on the canonical rebit cost sin(theta)^2. The exact roof is mean_y^2.
"""
import json
import subprocess
from pathlib import Path
import numpy as np


def columns(angles):
    n = np.stack([np.cos(angles), np.sin(angles)], axis=-1)
    return n, np.stack([-n[..., 1], n[..., 0]], axis=-1)


def system(vector, mean):
    weights, angles, field = vector[:2], vector[2:4], vector[4:]
    n, tangent = columns(angles)
    p = np.column_stack([np.ones(2), n])
    dp = np.column_stack([np.zeros(2), tangent])
    slack = n[:, 1]**2 - p @ field
    gradient = np.sin(2*angles) - dp @ field
    curvature = 2*np.cos(2*angles) + n @ field[1:]
    residual = np.r_[weights @ p - np.r_[1, mean], slack, gradient]
    jacobian = np.zeros((7, 7))
    jacobian[:3, :2] = p.T
    jacobian[:3, 2:4] = (weights[:, None]*dp).T
    jacobian[3:5, 2:4] = np.diag(gradient)
    jacobian[3:5, 4:] = -p
    jacobian[5:, 2:4] = np.diag(curvature)
    jacobian[5:, 4:] = -dp
    return residual, jacobian


def repaired_preparation(vector, mean):
    weights = vector[:2] / np.sum(vector[:2])
    if np.min(weights) < 0:
        raise ValueError("weights must be nonnegative")
    atoms, _ = columns(vector[2:4])
    trial = weights @ atoms
    delta = np.linalg.norm(mean-trial)/2
    state_min = (1-np.linalg.norm(mean))/2
    fraction = delta/(state_min+delta)
    if fraction == 0:
        return weights, atoms
    residual = (mean-trial) + fraction*trial
    length = np.linalg.norm(residual)
    axis = residual/length if length else np.array([1., 0.])
    extra = np.array([fraction-length, fraction+length])/2
    return np.r_[(1-fraction)*weights, extra], np.vstack([atoms, -axis, axis])


def solve(mean=(.2, .3), tolerance=1e-12):
    mean = np.asarray(mean, dtype=float)
    if (mean.shape != (2,) or np.linalg.norm(mean) > .6 or not np.isfinite(mean).all()
            or not 1e-14 <= tolerance < 1):
        raise ValueError("this local check accepts |mean| <= .6 and tolerances in [1e-14,1)")
    angle = np.arcsin(mean[1])
    centres = np.array([angle, np.pi-angle]) + [.004, -.003]
    halfwidth = .13
    n, tangent = columns(centres)
    moments = np.column_stack([np.ones(2), n])
    weights = np.linalg.lstsq(moments.T, np.r_[1, mean], rcond=None)[0]
    jets = np.vstack([moments, np.column_stack([np.zeros(2), tangent])])
    field = np.linalg.lstsq(jets, np.r_[n[:, 1]**2, np.sin(2*centres)], rcond=None)[0]
    vector = np.r_[weights, centres, field]
    count = 16384
    mesh = 2*np.pi*np.arange(count)/count
    distance = np.abs(np.angle(np.exp(1j*(mesh[:, None]-centres))))
    outside = np.min(distance, axis=1) >= halfwidth - np.pi/count
    grid, _ = columns(mesh[outside])
    far = (grid[:, 1]**2 - field[0] - grid @ field[1:]).min()
    far -= (1+np.linalg.norm(field[1:])) * np.pi/count
    curvature = min(2*np.cos(2*centres) + n @ field[1:])
    curvature -= (4+np.linalg.norm(field[1:]))*halfwidth
    if min(far, curvature) <= 0:
        raise ValueError("coarse proof failed for this start")
    steps = []
    for _ in range(12):
        residual, jacobian = system(vector, mean)
        change = vector[4:] - field
        far_floor = far - abs(change[0]) - np.linalg.norm(change[1:])
        c = curvature - np.linalg.norm(change[1:])
        if c <= 0 or np.max(np.abs(vector[2:4]-centres)) >= halfwidth:
            raise RuntimeError("Newton left the certified local balls")
        near_floor = min(residual[3:5] - residual[5:]**2/(2*c))
        lower = vector[4] + vector[5:] @ mean + min(far_floor, near_floor)
        weights, atoms = repaired_preparation(vector, mean)
        upper = weights @ (atoms[:, 1]**2)
        steps.append({"lower": float(lower), "upper": float(upper),
                      "residual": float(np.linalg.norm(residual)), "far": float(far_floor)})
        if upper-lower <= tolerance:
            return dict(mean=mean.tolist(), exact=float(mean[1]**2), tolerance=tolerance,
                        far_mesh_evaluations=len(grid), total_mesh_points=count, iterates=steps)
        vector -= np.linalg.solve(jacobian, residual)
    raise RuntimeError("local iteration budget exhausted")


if __name__ == "__main__":
    path = Path(__file__).resolve().parents[2] / "runs/al-smoothed/newton.json"
    record = solve()
    record["base_revision"] = subprocess.check_output(
        ["git", "-C", str(path.parents[2]), "rev-parse", "HEAD"], text=True).strip()
    record["command"] = "bin/light -- .venv/bin/python -B src/al-smoothed/local.py"
    record["dtype"] = "float64"
    path.write_text(json.dumps(record, indent=2)+"\n")
