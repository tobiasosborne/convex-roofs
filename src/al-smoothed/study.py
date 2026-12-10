"""What conditions and pivots are observed on the circle and rank-two supports?
From the repository root: bin/light -- .venv/bin/python -B src/al-smoothed/study.py
All outputs are floating-point diagnostics. No finite sample certifies a tail.
"""
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.linalg import expm, null_space
from scipy.spatial import ConvexHull

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src/qubit/formation"))
from ball import product_roots


def _chord(mean, direction):
    mean = np.asarray(mean, dtype=float)
    if not np.all(np.isfinite(mean)) or np.linalg.norm(mean) >= 1:
        raise ValueError("the mean must be in the open unit ball")
    height = mean @ direction
    centre = mean - height * direction
    width = np.sqrt(1 - centre @ centre)
    return (centre + np.array([-1, 1])[:, None] * width * direction,
            (1 + np.array([-1, 1]) * height / width) / 2, width)


def condition_components(mean, direction, transverse_hessian, margin_factor, concurrence=None):
    """Fixed Bloch coordinates (1,n)/sqrt(2), unit sphere tangent angles, unweighted rows."""
    atoms, weights, width = _chord(mean, direction)
    d = len(direction)
    count = 2
    n = d - 1
    field_size = d + 1
    # Mean residual first, then value and gradient for each contact.
    size = field_size + count * (1 + n)
    jacobian = np.zeros((size, size))
    field = slice(size - field_size, size)
    curvature = np.inf
    for i, (atom, weight) in enumerate(zip(atoms, weights)):
        tangent = null_space(atom[None, :])
        column = np.r_[1, atom] / np.sqrt(2)
        dcolumn = np.vstack([np.zeros((1, n)), tangent]) / np.sqrt(2)
        local = slice(count + i*n, count + (i+1)*n)
        row = field_size + i*(1+n)
        jacobian[:field_size, i] = column
        jacobian[:field_size, local] = weight * dcolumn
        jacobian[row, field] = -column
        hessian = tangent.T @ transverse_hessian @ tangent
        jacobian[row+1:row+1+n, local] = hessian
        jacobian[row+1:row+1+n, field] = -dcolumn.T
        curvature = min(curvature, np.linalg.eigvalsh(hessian)[0])
    result = dict(weight=float(np.min(weights)), curvature=float(curvature),
                  singular=float(np.linalg.svd(jacobian, compute_uv=False)[-1]),
                  state_min=float((1-np.linalg.norm(mean))/2),
                  margin_per_radius_squared=float(margin_factor/(1+4/width**2)))
    if concurrence is not None:
        result["concurrence"] = float(concurrence)
    return result


def rebit_components(a, b, mean):
    matrix = np.array([[a, b], [b, -a]])
    eigen, vectors = np.linalg.eigh(matrix)
    gap = eigen[1] - eigen[0]
    if not np.isfinite(gap) or gap <= 0:
        raise ValueError("two distinct eigenvalues required")
    # Fixed linear term 2 n_x. Divide jets by a known upper bound on oscillation.
    scale = 4 + gap
    hessian = 2 * (matrix - eigen[0]*np.eye(2)) / scale
    row = condition_components(mean, vectors[:, 0], hessian, gap/scale)
    row["geometry"] = max(1/row["state_min"], 1/row["weight"], scale/gap)
    return gap, row


def formation_components(basis, mean):
    roots = product_roots(basis)
    if not roots.points:
        raise ValueError("the support consists of product rays")
    a, b = roots.points
    chord = (a-b)/2
    length = np.linalg.norm(chord)
    concurrence = roots.concurrence(mean)
    if length <= 1e-12 or concurrence <= 1e-12:
        raise ValueError("distinct product roots and nonzero concurrence required")
    direction = chord/length
    midpoint = (a+b)/2
    # A.T A, from the two invariant root coordinates in qb-formation.
    gram = roots.scale**2 * (np.outer(midpoint, midpoint)
                            + length**2 * (np.eye(3)-np.outer(direction, direction)))
    vector = gram @ (mean-midpoint) / concurrence
    t = np.sqrt(max(0., 1-concurrence**2))
    if t < 1e-3:
        radial = (1/3 + t*t/5 + t**4/7) / np.log(2)
        transverse = (1 + t*t/3 + t**4/5) / np.log(2)
    else:
        atanh = np.log1p(t) - np.log(concurrence)
        radial = (atanh-t) / (t**3*np.log(2))
        transverse = atanh / (t*np.log(2))
    hessian = transverse*gram + (radial-transverse)*np.outer(vector, vector)
    row = condition_components(mean, direction, hessian,
                               roots.scale**2*length**2/(6*np.log(2)), concurrence)
    _, _, width = _chord(mean, direction)
    row["geometry"] = max(1/row["state_min"], 1/row["weight"], 1/roots.scale, 1/length,
                          1/width, 1/concurrence, 1.)
    return row


def master_breakpoints(points, lo=-0.5, hi=0.5):
    """Count distinct optimal-facet transitions strictly inside the feasible diameter."""
    points = np.asarray(points, dtype=float)
    if (points.ndim != 2 or points.shape[1] not in (2, 3)
            or len(points) < points.shape[1]+2 or not lo < hi
            or not np.allclose(np.linalg.norm(points, axis=1), 1)):
        raise ValueError("expected circle or sphere points and a nonempty interval")
    lifted = np.column_stack([points, points[:, 0]**2])
    hull = ConvexHull(lifted)
    changes = []
    for vertices, eq in zip(hull.simplices, hull.equations):
        if eq[-2] >= -1e-12:
            continue
        moments = np.vstack([np.ones(len(vertices)), points[vertices].T])
        basis = np.eye(len(vertices))
        try:
            intercept, slope = np.linalg.solve(moments, basis[:, :2]).T
        except np.linalg.LinAlgError:
            continue
        if np.any((np.abs(slope) <= 1e-13) & (intercept < -1e-12)):
            continue
        positive = slope > 1e-13
        negative = slope < -1e-13
        start = np.max(-intercept[positive]/slope[positive], initial=-np.inf)
        end = np.min(-intercept[negative]/slope[negative], initial=np.inf)
        if min(hi, end) > max(lo, start) + 1e-11:
            changes.append((max(lo, start), min(hi, end)))
    return max(0, len(changes)-1)


def tail(records, thresholds):
    minima = np.array([min(v for k,v in row.items() if k != "geometry") for row in records])
    inverse = 1/minima
    geometry = np.array([row["geometry"] for row in records])
    return {"draws": len(records), "inverse_component_max_quantiles":
            dict(zip(["p50", "p90", "p99"], np.quantile(inverse, [.5, .9, .99]))),
            "exceedances": [int(np.sum(inverse >= threshold)) for threshold in thresholds],
            "geometry_quantiles": dict(zip(["p50", "p90", "p99"], np.quantile(geometry, [.5,.9,.99]))),
            "geometry_exceedances": [int(np.sum(geometry >= t)) for t in thresholds],
            "component_minima": {k: min(row[k] for row in records) for k in records[0] if k != "geometry"}}


def study(seed=392043, draws=768):
    rng = np.random.default_rng(seed)
    thresholds = [10, 30, 100, 300, 1000, 3000]
    result = {"seed": seed, "draws_per_model_and_scale": draws, "thresholds": thresholds,
              "base_revision": subprocess.check_output(
                  ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip(),
              "command": "bin/light -- .venv/bin/python -B src/al-smoothed/study.py",
              "dtype": "float64 / complex128", "models": {}, "pivots": []}
    base = np.eye(4)[:, [0, 3]]
    mean = np.array([0., 0., .3])
    for sigma in [.02, .08, .20]:
        records = {key: [] for key in ["rebit", "cut", "within_support"]}
        gap_hits = cylinder_hits = 0
        for _ in range(draws):
            gap, row = rebit_components(*rng.normal(scale=sigma, size=2), mean[:2]+[.2, -.3])
            records["rebit"].append(row)
            gap_hits += int(gap <= sigma)
            # Frobenius-orthonormal real Hermitian coordinates have iid N(0,1).
            z = (rng.normal(size=(4, 4))+1j*rng.normal(size=(4, 4)))/np.sqrt(2)
            h = (z+z.conj().T)/np.sqrt(2)
            records["cut"].append(formation_components(expm(1j*sigma*h) @ base, mean))
            direction = rng.normal(size=3)
            delta = sigma*rng.random()**(1/3)*direction/np.linalg.norm(direction)
            records["within_support"].append(formation_components(base, mean+delta))
            cylinder_hits += int(np.linalg.norm(delta[:2]) <= sigma/3)
        table = {k: tail(v, thresholds) for k, v in records.items()}
        table["gap_hits_at_sigma"] = gap_hits
        table["gap_probability_exact"] = float(-np.expm1(-1/8))
        table["cylinder_hits_at_sigma_over_three"] = cylinder_hits
        table["cylinder_probability_bound"] = 1/6
        result["models"][str(sigma)] = table
    for dim in [2, 3]:
        for m in [32, 64, 128, 256]:
            counts = []
            for _ in range(24):
                points = rng.normal(size=(m, dim))
                points /= np.linalg.norm(points, axis=1)[:, None]
                counts.append(master_breakpoints(points))
            result["pivots"].append({"bloch_dimension": dim, "columns": m, "counts": counts,
                                      "mean": float(np.mean(counts))})
    return result


if __name__ == "__main__":
    path = ROOT / "runs/al-smoothed/tails.json"
    path.write_text(json.dumps(study(), indent=2, allow_nan=False)+"\n")
