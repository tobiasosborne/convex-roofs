"""Independent checks and geometric structure analysis of runs/rebit/neon/roof.csv.

Question:
    Verify every row of runs/rebit/neon/roof.csv for ensemble feasibility,
    compare against closed-form roof formulas for sq, c3, c4, and ent
    (post-hoc only), check supporting planes on a 100,000-point fine grid,
    and extract the exact flat-face and chord geometry of q4.

Command:
    bin/light -- .venv/bin/python src/rebit-neon/analyze_table.py
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np

from costs import BENCHMARK_COSTS, TWO_PI
from solver import solve_rebit_roof


def _closed_sq(z: float, x: float) -> float:
    return z * z


def _closed_c3(z: float, x: float) -> float:
    # Max projection onto the 3 cap normals e^{i * 2*pi*k/3}, k=0,1,2.
    m = complex(z, x)
    proj = max((m * complex(math.cos(TWO_PI * k / 3.0), -math.sin(TWO_PI * k / 3.0))).real for k in range(3))
    if proj <= 0.5:
        return -1.0
    return 4.0 * proj ** 3 - 3.0 * proj


def _closed_c4(z: float, x: float) -> float:
    # Max projection onto the 4 cap normals {+1, +i, -1, -i}.
    proj = max(abs(z), abs(x))
    c_edge = math.sqrt(0.5)
    if proj <= c_edge:
        return -1.0
    p2 = proj * proj
    return 8.0 * p2 * p2 - 8.0 * p2 + 1.0


def _closed_ent(z: float, x: float) -> float:
    # R_ent(z + i*x) = h_2((1 + sqrt(1 - x^2))/2).
    ax = min(1.0, abs(x))
    s = math.sqrt(max(0.0, 1.0 - ax * ax))
    p = 0.5 * (1.0 + s)
    q = 0.5 * (1.0 - s)
    val = 0.0
    if p > 0.0:
        val -= p * math.log2(p)
    if q > 0.0:
        val -= q * math.log2(q)
    return val


CLOSED_FORMULAS = {
    "sq": _closed_sq,
    "c3": _closed_c3,
    "c4": _closed_c4,
    "ent": _closed_ent,
}


def analyze(csv_path: Path, out_json: Path) -> None:
    rows_by_cost: dict[str, list[dict[str, str]]] = {}
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            rows_by_cost.setdefault(row["cost"], []).append(row)

    report: dict[str, object] = {}

    for key, rows in rows_by_cost.items():
        cost = BENCHMARK_COSTS[key]
        max_weight_err = 0.0
        max_mean_err = 0.0
        max_val_err = 0.0
        max_err_est = 0.0
        max_closed_diff = 0.0 if key in CLOSED_FORMULAS else None
        atom_counts: dict[int, int] = {}

        for row in rows:
            z = float(row["re_m"])
            x = float(row["im_m"])
            roof = float(row["roof"])
            err_est = float(row["err_est"])
            if err_est > max_err_est:
                max_err_est = err_est

            parts = [p for p in row["atoms"].split(";") if p]
            atoms = []
            for p in parts:
                th_s, w_s = p.split(":")
                th, w = float(th_s), float(w_s)
                assert 0.0 <= th < TWO_PI, f"Angle out of range: {th}"
                assert w >= 1e-9, f"Tiny weight not dropped: {w}"
                atoms.append((th, w))

            n_at = len(atoms)
            atom_counts[n_at] = atom_counts.get(n_at, 0) + 1

            w_sum = sum(w for _, w in atoms)
            m_re = sum(w * math.cos(th) for th, w in atoms)
            m_im = sum(w * math.sin(th) for th, w in atoms)
            f_val = sum(w * float(cost.f(np.array(th))) for th, w in atoms)

            max_weight_err = max(max_weight_err, abs(w_sum - 1.0))
            max_mean_err = max(max_mean_err, math.hypot(m_re - z, m_im - x))
            max_val_err = max(max_val_err, abs(f_val - roof))

            if key in CLOSED_FORMULAS:
                ref = CLOSED_FORMULAS[key](z, x)
                diff = abs(roof - ref)
                if diff > max_closed_diff:
                    max_closed_diff = diff

        report[key] = {
            "n_rows": len(rows),
            "atom_count_histogram": dict(sorted(atom_counts.items())),
            "max_err_est": max_err_est,
            "max_weight_sum_err": max_weight_err,
            "max_mean_reconstruction_err": max_mean_err,
            "max_value_reconstruction_err": max_val_err,
            "max_diff_vs_closed_formula": max_closed_diff,
        }

    # Inspect distinct flat faces (3-atom triangles) and chord directions in q4.
    q4_cost = BENCHMARK_COSTS["q4"]
    tri_clusters: list[tuple[tuple[float, float, float], list[complex]]] = []
    chord_angles_q4: list[tuple[float, float, float]] = []
    for row in rows_by_cost["q4"]:
        z, x = float(row["re_m"]), float(row["im_m"])
        parts = [p for p in row["atoms"].split(";") if p]
        atoms = [tuple(map(float, p.split(":"))) for p in parts]
        if len(atoms) == 3:
            ths = tuple(sorted(a[0] for a in atoms))
            placed = False
            for idx, (ref_ths, pts) in enumerate(tri_clusters):
                if max(abs(a - b) for a, b in zip(ths, ref_ths)) < 1e-4:
                    pts.append(complex(z, x))
                    placed = True
                    break
            if not placed:
                tri_clusters.append((ths, [complex(z, x)]))
        elif len(atoms) == 2:
            t1, t2 = atoms[0][0], atoms[1][0]
            # Chord direction angle in [0, pi)
            dz = math.cos(t2) - math.cos(t1)
            dx = math.sin(t2) - math.sin(t1)
            ang = math.atan2(dx, dz) % math.pi
            chord_angles_q4.append((t1, t2, ang))

    # Also compute exact plane & vertices for each flat face of q4
    q4_faces = []
    for ref_ths, pts in tri_clusters:
        # Take the centroid of points in this cluster and solve freshly to get plane
        c_m = sum(pts) / len(pts)
        sol = solve_rebit_roof(q4_cost, c_m)
        verts = [th for th, _ in sol.atoms]
        # Compute area of triangle in the unit disc
        z1, x1 = math.cos(verts[0]), math.sin(verts[0])
        z2, x2 = math.cos(verts[1]), math.sin(verts[1])
        z3, x3 = math.cos(verts[2]), math.sin(verts[2])
        area = 0.5 * abs((z2 - z1) * (x3 - x1) - (x2 - x1) * (z3 - z1))
        q4_faces.append({
            "vertices_rad": verts,
            "n_grid_points_inside": len(pts),
            "area": area,
            "area_fraction_of_disc": area / math.pi,
            "plane": None if sol.plane is None else {
                "a": sol.plane.a, "b_z": sol.plane.b_z, "b_x": sol.plane.b_x
            },
        })

    # Classify q4's 2-atom chord points into the 5 ruled regions (4 outer caps + 1 bridge)
    # determined by the two flat triangles T1 and T2.
    t1_v = sorted(q4_faces[0]["vertices_rad"])
    t2_v = sorted(q4_faces[1]["vertices_rad"])
    # Ensure t1_v is the triangle containing the smaller first angle (~0.97)
    if t1_v[0] > t2_v[0]:
        t1_v, t2_v = t2_v, t1_v

    region_buckets: dict[str, list[float]] = {
        "cap1_t1_wrap": [],
        "cap2_t1_upper": [],
        "bridge_t1_to_t2": [],
        "cap3_t2_left": [],
        "cap4_t2_lower": [],
        "other": [],
    }
    eps = 1e-3
    for a1, a2, ang in chord_angles_q4:
        lo, hi = (a1, a2) if a1 <= a2 else (a2, a1)
        if (lo <= t1_v[0] + eps and hi >= t1_v[2] - eps) or (hi <= t1_v[0] + eps) or (lo >= t1_v[2] - eps):
            region_buckets["cap1_t1_wrap"].append(ang)
        elif t1_v[0] - eps <= lo and hi <= t1_v[1] + eps:
            region_buckets["cap2_t1_upper"].append(ang)
        elif t1_v[1] - eps <= lo <= t2_v[0] + eps and t2_v[2] - eps <= hi <= t1_v[2] + eps:
            region_buckets["bridge_t1_to_t2"].append(ang)
        elif t2_v[0] - eps <= lo and hi <= t2_v[1] + eps:
            region_buckets["cap3_t2_left"].append(ang)
        elif t2_v[1] - eps <= lo and hi <= t2_v[2] + eps:
            region_buckets["cap4_t2_lower"].append(ang)
        else:
            region_buckets["other"].append(ang)

    ruled_regions_summary = {}
    for rname, angs in region_buckets.items():
        if not angs:
            ruled_regions_summary[rname] = {"n_points": 0, "chord_angle_spread_deg": 0.0}
            continue
        vecs = [(math.cos(2.0 * a), math.sin(2.0 * a)) for a in angs]
        mean_ang = 0.5 * math.atan2(sum(v[1] for v in vecs), sum(v[0] for v in vecs))
        diffs = [
            0.5 * math.atan2(math.sin(2.0 * (a - mean_ang)), math.cos(2.0 * (a - mean_ang)))
            for a in angs
        ]
        ruled_regions_summary[rname] = {
            "n_points": len(angs),
            "chord_angle_spread_deg": math.degrees(max(diffs) - min(diffs)),
        }

    # Measure chord direction spread in q4 (proving chords are NOT parallel in generic q4)
    chord_dirs = sorted(a[2] for a in chord_angles_q4)
    report["q4_geometry"] = {
        "n_distinct_flat_triangles": len(q4_faces),
        "flat_triangles": q4_faces,
        "n_chord_points": len(chord_angles_q4),
        "ruled_regions": ruled_regions_summary,
        "chord_direction_min_rad": chord_dirs[0] if chord_dirs else None,
        "chord_direction_max_rad": chord_dirs[-1] if chord_dirs else None,
    }

    # Independent 100,000-point fine-grid check on a representative sample of 25 points per cost
    fine_theta = np.linspace(0.0, TWO_PI, 100_000, endpoint=False, dtype=np.float64)
    fine_check: dict[str, float] = {}
    for key in ("sq", "c3", "c4", "q4", "ent"):
        cost = BENCHMARK_COSTS[key]
        f_fine = cost.f(fine_theta)
        worst_fine_viol = 0.0
        # Check every 23rd interior row (25 points covering all radii & angles)
        interior_rows = [r for r in rows_by_cost[key] if float(r["r"]) < 1.0]
        for row in interior_rows[::23]:
            sol = solve_rebit_roof(cost, complex(float(row["re_m"]), float(row["im_m"])))
            assert sol.plane is not None
            g_fine = f_fine - sol.plane.eval_circle(fine_theta)
            viol = max(0.0, float(-np.min(g_fine)))
            if viol > worst_fine_viol:
                worst_fine_viol = viol
        fine_check[key] = worst_fine_viol
    report["fine_grid_100k_sample_worst_violation"] = fine_check

    out_json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    analyze(
        root / "runs" / "rebit" / "neon" / "roof.csv",
        root / "runs" / "rebit" / "neon" / "analysis.json",
    )
