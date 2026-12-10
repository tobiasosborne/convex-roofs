"""Measure the U-against-atoms curve on the full-rank d=20, r=400 Wishart draw (seed 20281610).

Question: On the full-rank d = 20, r = 400 random Wishart draw (seed 20281610) where Round 1
gave U = 1.12514 at m = 400 and independent expansion to m = 800 lowered U to 0.73443, how
far does U drop as the number of ensemble atoms m grows adaptively (400 -> 800 -> 1600 ->
3200 -> 6400 -> 12800), where does U settle, and what is the resulting proved interval [L, U]?

Command (from repository root):
  systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- \
    env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u runs/al-fast/run_u_curve.py
"""
import hashlib
import json
import os
import platform
import subprocess
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BIN = ROOT / "src/al-fast/target/release/al-fast"
SCRATCH = ROOT / "scratch/al-fast"


def git_commit():
    return subprocess.check_output(
        ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True
    ).strip()


def src_sha256():
    h = hashlib.sha256()
    src_dir = ROOT / "src/al-fast"
    files = sorted((src_dir / "src").glob("*.rs")) + [src_dir / "Cargo.toml"]
    for p in files:
        h.update(str(p.relative_to(ROOT)).encode())
        h.update(b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def machine_info():
    cpu = "unknown"
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    return {
        "cpu": cpu,
        "logical_cpus": os.cpu_count(),
        "os": platform.platform(),
        "memory_cap": "12G (MemorySwapMax=0)",
    }


def pure_entropy_np(vec, d):
    s = np.linalg.svd(vec.reshape(d, d), compute_uv=False)
    p = s * s
    p = p / np.sum(p)
    p = p[p > 1e-15]
    return float(-np.sum(p * np.log2(p)))


def verify_ensemble(ens_path, d):
    """Independently verify weights, normalization, and average entanglement entropy in NumPy."""
    atoms = json.loads(ens_path.read_text())
    w_sum = 0.0
    ent_sum = 0.0
    max_norm_err = 0.0
    min_w = float("inf")
    max_w = 0.0
    top_schmidt_wavg = 0.0
    for a in atoms:
        w = float(a["weight"])
        assert w >= 0.0
        v = np.array([complex(re, im) for re, im in a["vector"]], dtype=np.complex128)
        nrm = float(np.linalg.norm(v))
        max_norm_err = max(max_norm_err, abs(nrm - 1.0))
        v = v / nrm
        s = np.linalg.svd(v.reshape(d, d), compute_uv=False)
        p = s * s
        p = p / np.sum(p)
        top_schmidt_wavg += w * float(p[0])
        p_pos = p[p > 1e-15]
        ent = float(-np.sum(p_pos * np.log2(p_pos)))
        w_sum += w
        ent_sum += w * ent
        min_w = min(min_w, w)
        max_w = max(max_w, w)
    return {
        "num_active_atoms": len(atoms),
        "weight_sum": w_sum,
        "weight_sum_err": abs(w_sum - 1.0),
        "max_atom_norm_err": max_norm_err,
        "recomputed_U": ent_sum,
        "min_atom_weight": min_w,
        "max_atom_weight": max_w,
        "mean_top_schmidt_prob": top_schmidt_wavg,
    }


def main():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    ens_path = SCRATCH / "coder20-best-ensemble.json"
    cmd_args = [
        str(BIN),
        "random",
        "--d", "20",
        "--rank", "400",
        "--seed", "20281610",
        "--m", "400",
        "--adaptive-m",
        "--max-m", "12800",
        "--c32",
        "--c32-iters", "300",
        "--max-iters", "250",
        "--starts", "1",
        "--tol", "1e-4",
        "--pricing-rounds", "1",
        "--pricing-starts", "6",
        "--threads", "8",
        "--ensemble-out", str(ens_path),
    ]
    print("Running adaptive U-vs-atoms curve on d=20, r=400, seed=20281610 up to m=12800...", flush=True)
    out = subprocess.check_output(cmd_args, text=True)
    res = json.loads(out)

    print("\n=== U vs m curve (d=20, r=400, seed=20281610) ===", flush=True)
    for pt in res.get("m_curve") or []:
        print(
            f"  m={pt['m']:5d}  U={pt['U']:.6f}  active={pt['active_atoms']:5d}  "
            f"grad={pt['grad_norm']:.2e}  iso={pt['iso_residual']:.2e}  "
            f"iters={pt['stage_iters']:3d}  stage_t={pt['stage_time_s']:6.2f}s  cum_t={pt['elapsed_s']:6.2f}s",
            flush=True,
        )
    print(
        f"\nFinal interval: L_proved={res['L']:.8f} ({res['lower_method']}), "
        f"U={res['U']:.8f}, gap={res['proved_gap']:.8f}, total_t={res['time_s']:.2f}s",
        flush=True,
    )
    if res.get("search_estimate"):
        se = res["search_estimate"]
        print(f"Search estimate: {se['value']:.6f} (search_gap={se['search_gap']:.6f})", flush=True)

    print("Independently verifying saved ensemble in NumPy...", flush=True)
    ver = verify_ensemble(ens_path, 20)
    print(f"NumPy verification: {json.dumps(ver, indent=2)}", flush=True)

    payload = {
        "metadata": {
            "command": (
                "systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- "
                "env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u runs/al-fast/run_u_curve.py"
            ),
            "cli": " ".join(cmd_args),
            "commit": git_commit(),
            "src_sha256": src_sha256(),
            "threads": 8,
            "machine": machine_info(),
            "units": "bits for formation, seconds for time",
        },
        "state": {"family": "random", "d": 20, "rank": 400, "seed": 20281610},
        "result": res,
        "independent_ensemble_check": ver,
        "ensemble_file": str(ens_path.relative_to(ROOT)),
    }
    (HERE / "coder20_u_curve.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(f"Wrote {HERE / 'coder20_u_curve.json'}", flush=True)


if __name__ == "__main__":
    main()
