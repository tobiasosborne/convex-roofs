"""Run the smoothed perturbation / typical-case difficulty experiment into runs/al-fast/smoothed/.

Question: Under random ambient unitary perturbations rho -> exp(i sigma H) rho exp(-i sigma H)
with ||H||_op = 1 and sigma in {0, 1e-3, 1e-2, 1e-1}, how are active-atom count, least weight,
least tangent Hessian curvature, least Schmidt coefficient, search gap, distinct pricing local
minima, margin between best and second-best local minimum, proved gap, time, and iterations
distributed across symmetric, separable-boundary, 3x3 PPT bound-entangled (Tiles UPB), and
random Wishart centres?

Command (from repository root):
  systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- \
    env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u runs/al-fast/smoothed/run_smoothed.py
"""
import json
import os
import platform
import subprocess
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BIN = ROOT / "src/al-fast/target/release/al-fast"


def git_commit():
    return subprocess.check_output(
        ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True
    ).strip()


def machine_info():
    cpu = "unknown"
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    return {"cpu": cpu, "logical_cpus": os.cpu_count(), "os": platform.platform()}


def verify_tiles_upb_ppt():
    """Independently check Tiles UPB 3x3 is PSD, trace 1, rank 4, and exact PPT."""
    s2 = 1.0 / np.sqrt(2.0)
    s3 = 1.0 / np.sqrt(3.0)
    vecs = [
        np.kron([1, 0, 0], [s2, -s2, 0]),
        np.kron([0, 0, 1], [0, s2, -s2]),
        np.kron([s2, -s2, 0], [0, 0, 1]),
        np.kron([0, s2, -s2], [1, 0, 0]),
        np.kron([s3, s3, s3], [s3, s3, s3]),
    ]
    gram = np.array([[np.vdot(a, b) for b in vecs] for a in vecs])
    assert np.linalg.norm(gram - np.eye(5)) < 1e-14
    rho = 0.25 * (np.eye(9) - sum(np.outer(v, v.conj()) for v in vecs))
    evals = np.linalg.eigvalsh(rho)
    assert abs(np.trace(rho) - 1.0) < 1e-14
    assert np.sum(evals > 1e-12) == 4
    # Partial transpose on B
    rho_pt = rho.reshape(3, 3, 3, 3).transpose(0, 3, 2, 1).reshape(9, 9)
    pt_evals = np.linalg.eigvalsh(rho_pt)
    assert pt_evals[0] >= -1e-14
    assert np.linalg.norm(rho_pt - rho) < 1e-14
    return {
        "min_eig_rho": float(evals[0]),
        "rank": 4,
        "min_eig_partial_transpose": float(pt_evals[0]),
        "pt_diff_fro": float(np.linalg.norm(rho_pt - rho)),
    }


def main():
    ppt_check = verify_tiles_upb_ppt()
    print(f"Verified Tiles UPB 3x3 PPT: {ppt_check}", flush=True)

    centres = [
        # (a) Symmetric exact-answer states
        ("sym-iso-d3-F23", "symmetric", {"family": "isotropic", "d": 3, "parameters": {"fidelity": "2/3"}}, 50, 24, 500),
        ("sym-werner-d3-w-35", "symmetric", {"family": "Werner", "d": 3, "parameters": {"swap_mean": "-3/5"}}, 50, 24, 500),
        ("sym-werner-d3-w-1", "symmetric", {"family": "Werner", "d": 3, "parameters": {"swap_mean": "-1"}}, 50, 24, 500),
        # (b) Near separable boundary (d=3 isotropic F_c=1/3, Werner w_c=0)
        ("bnd-iso-d3-in", "boundary", {"family": "isotropic", "d": 3, "parameters": {"fidelity": "47/150"}}, 50, 24, 500),
        ("bnd-iso-d3-out", "boundary", {"family": "isotropic", "d": 3, "parameters": {"fidelity": "53/150"}}, 50, 24, 500),
        ("bnd-werner-d3-in", "boundary", {"family": "Werner", "d": 3, "parameters": {"swap_mean": "1/50"}}, 50, 24, 500),
        ("bnd-werner-d3-out", "boundary", {"family": "Werner", "d": 3, "parameters": {"swap_mean": "-1/50"}}, 50, 24, 500),
        # (c) 3x3 PPT bound-entangled state (Tiles UPB, rank 4)
        ("ppt-tiles-upb-3x3", "ppt_bound", {"family": "tiles-upb-3x3", "d": 3, "parameters": {}}, 50, 24, 500),
        # (d) Random Wishart states at d=3, 5, 10, ranks 2, 4, 8
        ("rand-d3-r2", "random", {"family": "random", "d": 3, "rank": 2, "parameters": {"seed": 3002}}, 50, 24, 400),
        ("rand-d3-r4", "random", {"family": "random", "d": 3, "rank": 4, "parameters": {"seed": 3004}}, 50, 24, 400),
        ("rand-d3-r8", "random", {"family": "random", "d": 3, "rank": 8, "parameters": {"seed": 3008}}, 50, 24, 500),
        ("rand-d5-r2", "random", {"family": "random", "d": 5, "rank": 2, "parameters": {"seed": 5002}}, 50, 24, 400),
        ("rand-d5-r4", "random", {"family": "random", "d": 5, "rank": 4, "parameters": {"seed": 5004}}, 50, 24, 400),
        ("rand-d5-r8", "random", {"family": "random", "d": 5, "rank": 8, "parameters": {"seed": 5008}}, 50, 20, 400),
        ("rand-d10-r2", "random", {"family": "random", "d": 10, "rank": 2, "parameters": {"seed": 10002}}, 50, 20, 400),
        ("rand-d10-r4", "random", {"family": "random", "d": 10, "rank": 4, "parameters": {"seed": 10004}}, 50, 16, 400),
        ("rand-d10-r8", "random", {"family": "random", "d": 10, "rank": 8, "parameters": {"seed": 10008}}, 50, 16, 400),
    ]

    cmd = (
        "systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- "
        "env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u runs/al-fast/smoothed/run_smoothed.py"
    )
    meta = {
        "command": cmd,
        "commit": git_commit(),
        "threads": 8,
        "machine": machine_info(),
        "perturbation": "rho -> exp(i sigma H) rho exp(-i sigma H), H random GUE Hermitian with ||H||_op = 1",
        "sigmas": [0.0, 1e-3, 1e-2, 1e-1],
        "tiles_upb_ppt_check": ppt_check,
    }

    index = []
    for idx, (name, group, inst, n_samp, p_starts, max_it) in enumerate(centres):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fp:
            json.dump(inst, fp)
            path = Path(fp.name)
        try:
            out = subprocess.check_output(
                [
                    str(BIN),
                    "smoothed",
                    str(path),
                    "--samples",
                    str(n_samp),
                    "--sigmas",
                    "0,1e-3,1e-2,1e-1",
                    "--pricing-starts",
                    str(p_starts),
                    "--max-iters",
                    str(max_it),
                    "--threads",
                    "8",
                    "--seed",
                    str(20261210 + idx * 10000),
                ],
                text=True,
            )
            payload = json.loads(out)
        finally:
            path.unlink(missing_ok=True)

        file_name = f"{name}.json"
        record = {
            "metadata": meta,
            "name": name,
            "group": group,
            "centre": inst,
            **payload,
        }
        (HERE / file_name).write_text(json.dumps(record, indent=2) + "\n")

        # Print compact summary per sigma
        print(f"=== {name} ({group}, d={payload['dims'][0]}, r={payload['rank']}) ===", flush=True)
        for sig in [0.0, 1e-3, 1e-2, 1e-1]:
            sub = [s for s in payload["samples"] if abs(s["sigma"] - sig) < 1e-15]
            med_t = float(np.median([s["time_s"] for s in sub]))
            med_it = float(np.median([s["iterations"] for s in sub]))
            med_w = float(np.median([s["least_weight"] for s in sub]))
            med_c = float(np.median([s["least_curvature"] for s in sub]))
            med_s = float(np.median([s["least_schmidt"] for s in sub]))
            med_sg = float(np.median([s["search_gap"] for s in sub]))
            m_vals = [s["margin"] for s in sub if s["margin"] is not None]
            med_m = float(np.median(m_vals)) if m_vals else float("nan")
            med_dm = float(np.median([s["distinct_local_minima"] for s in sub]))
            med_pg = float(np.median([s["proved_gap"] for s in sub]))
            print(
                f"  sig={sig:6.0e} (n={len(sub):2d}): t={med_t*1000:5.1f}ms it={med_it:5.1f} "
                f"lwt={med_w:.2e} lcurv={med_c:+.2e} lsch={med_s:.2e} sgap={med_sg:.2e} "
                f"dmin={med_dm:4.1f} marg={med_m:.2e} pgap={med_pg:.3f}",
                flush=True,
            )
        index.append({"name": name, "group": group, "file": file_name, "d": payload["dims"][0], "rank": payload["rank"]})

    (HERE / "index.json").write_text(json.dumps({"metadata": meta, "centres": index}, indent=2) + "\n")


if __name__ == "__main__":
    main()
