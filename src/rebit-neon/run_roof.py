"""Generate runs/rebit/neon/roof.csv for all five benchmark costs.

Question:
    Compute the rebit convex roof R_f(m), optimal atoms, and rigorous
    supporting-plane error bounds for the five specification costs
    (sq, c3, c4, q4, ent) across all 577 disc grid points, using the
    pure geometric curve method (chords + triangles + supporting planes).

Command:
    bin/light -- .venv/bin/python src/rebit-neon/run_roof.py
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path
import subprocess
import time

from costs import BENCHMARK_COSTS, TWO_PI
from solver import solve_rebit_roof

COST_KEYS = ("sq", "c3", "c4", "q4", "ent")
RADII_STR = ("0", "0.1", "0.2", "0.3", "0.4", "0.5", "0.6", "0.7", "0.8", "0.9", "0.95", "0.99", "1")
N_ANGLES = 48
DEFAULT_N_ALPHA = 512
DEFAULT_N_GRID = 1009
DEFAULT_CERT_TOL = 1e-13


def _clean_zero(val: float) -> float:
    return 0.0 if val == 0.0 else val


def _format_atoms(atoms: tuple[tuple[float, float], ...]) -> str:
    return ";".join(f"{_clean_zero(th):.15g}:{w:.15g}" for th, w in atoms)


def generate_roof_table(out_path: Path) -> dict[str, dict[str, float | int]]:
    """Run the geometric solver on all 5 * 577 points and write roof.csv."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    summary: dict[str, dict[str, float | int]] = {}

    t_total_start = time.perf_counter()
    with out_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(["cost", "r", "j", "re_m", "im_m", "roof", "err_est", "atoms"])

        for key in COST_KEYS:
            cost = BENCHMARK_COSTS[key]
            t0 = time.perf_counter()
            max_err = 0.0
            worst_violation = 0.0
            n_boundary = 0
            n_chord = 0
            n_triangle = 0
            n_points = 0
            n_unconverged = 0

            for r_str in RADII_STR:
                r = float(r_str)
                j_range = (0,) if r == 0.0 else range(N_ANGLES)
                for j in j_range:
                    phi = TWO_PI * j / N_ANGLES
                    z0 = _clean_zero(r * math.cos(phi))
                    x0 = _clean_zero(r * math.sin(phi))
                    sol = solve_rebit_roof(
                        cost,
                        complex(z0, x0),
                        n_alpha=DEFAULT_N_ALPHA,
                        n_grid=DEFAULT_N_GRID,
                        cert_tol=DEFAULT_CERT_TOL,
                    )

                    n_points += 1
                    if sol.err_est > max_err:
                        max_err = sol.err_est
                    if sol.verification is not None:
                        viol = max(0.0, -sol.verification.lower_bound)
                        if viol > worst_violation:
                            worst_violation = viol
                        if not sol.verification.converged:
                            n_unconverged += 1

                    if sol.regime == "boundary":
                        n_boundary += 1
                    elif sol.regime == "chord":
                        n_chord += 1
                    else:
                        n_triangle += 1

                    writer.writerow([
                        key,
                        r_str,
                        j,
                        f"{z0:.16g}",
                        f"{x0:.16g}",
                        f"{_clean_zero(sol.roof):.15e}",
                        f"{sol.err_est:.6e}",
                        _format_atoms(sol.atoms),
                    ])

            elapsed = time.perf_counter() - t0
            summary[key] = {
                "points": n_points,
                "elapsed_s": elapsed,
                "max_err_est": max_err,
                "worst_plane_violation": worst_violation,
                "n_boundary": n_boundary,
                "n_chord": n_chord,
                "n_triangle": n_triangle,
                "n_unconverged": n_unconverged,
            }
            print(
                f"{key:4s}: {n_points} pts in {elapsed:5.2f}s | "
                f"max_err={max_err:.3e}, worst_viol={worst_violation:.3e} | "
                f"bdry={n_boundary}, chord={n_chord}, tri={n_triangle}, unconv={n_unconverged}"
            )

    total_elapsed = time.perf_counter() - t_total_start
    git_head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=out_path.parents[3], text=True
    ).strip()
    meta = {
        "git_head": git_head,
        "command": "bin/light -- .venv/bin/python src/rebit-neon/run_roof.py",
        "parameters": {
            "n_alpha": DEFAULT_N_ALPHA,
            "n_grid": DEFAULT_N_GRID,
            "cert_tol": DEFAULT_CERT_TOL,
            "n_init_verifier": 512,
            "weight_drop_tol": 1e-9,
        },
        "total_elapsed_s": total_elapsed,
        "total_rows": sum(int(v["points"]) for v in summary.values()),
        "costs": summary,
    }
    meta_path = out_path.parent / "run_meta.json"
    meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print(f"TOTAL: {total_elapsed:.2f}s -> {out_path} (meta -> {meta_path})")
    return summary


if __name__ == "__main__":
    repo_root = Path(__file__).resolve().parents[2]
    out_csv = repo_root / "runs" / "rebit" / "neon" / "roof.csv"
    generate_roof_table(out_csv)
