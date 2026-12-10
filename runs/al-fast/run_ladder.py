"""Run the full al-fast benchmark ladder and write JSON data files into runs/al-fast/.

Question: What are the wall times, accuracy (time to 1e-3 and 1e-6 bits of exact),
proved lower bounds (including Statement 2 partial_transpose/aligned twirls, Statement 3
ppt_log, Statement 13 finite templates), search gaps, and kernel profiles of `al-fast` across:
  (1) all 30 small reference instances vs `src/al-simplex/` (2 threads),
  (2) blind formula targets across d = 2..100 including locally rotated isotropic & Werner (8 threads),
  (3) random Wishart states at d = 20, 50, 100 (r = 2..64) and full rank up to d = 50 (8 threads),
  (4) kernel profiles, thread scaling (1, 2, 4, 8), and c32 vs c64 warm-start (up to 8 threads)?

Command (from repository root):
  systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- \
    env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u runs/al-fast/run_ladder.py all
"""
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BIN = ROOT / "src/al-fast/target/release/al-fast"
REF_JSON = ROOT / "runs/al-simplex/reference.json"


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
        "memory_cap": "12G (2-thread reference under 4G equivalent)",
    }


def metadata(command, threads):
    return {
        "command": command,
        "commit": git_commit(),
        "src_sha256": src_sha256(),
        "threads": threads,
        "machine": machine_info(),
        "units": "bits for formation, seconds for time",
    }


def h2(p):
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -(p * math.log2(p) + (1.0 - p) * math.log2(1.0 - p))


def wootters_f(c):
    c = max(0.0, min(1.0, c))
    return h2(0.5 * (1.0 - math.sqrt(max(0.0, 1.0 - c * c))))


def exact_isotropic(d, f):
    if f <= 1.0 / d:
        return 0.0
    if d == 2:
        return wootters_f(2.0 * f - 1.0)
    t = 4.0 * (d - 1) / (d * d)
    if f < t:
        gamma = (math.sqrt(f) + math.sqrt((d - 1) * (1.0 - f))) ** 2 / d
        return h2(gamma) + (1.0 - gamma) * math.log2(d - 1)
    return math.log2(d) + (d * math.log2(d - 1) / (d - 2)) * (f - 1.0)


def exact_werner(w):
    return 0.0 if w >= 0.0 else wootters_f(-w)


def random_unitary(d, rng):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, r = np.linalg.qr(z)
    diag = np.diag(r)
    ph = diag / np.where(np.abs(diag) > 0, np.abs(diag), 1.0)
    return q * ph


def build_rotated_dense_instance(family, d, param, seed):
    rng = np.random.default_rng(seed)
    ua = random_unitary(d, rng)
    ub = random_unitary(d, rng)
    u_loc = np.kron(ua, ub)
    n = d * d
    if family == "isotropic":
        phi = np.zeros(n, dtype=np.complex128)
        for i in range(d):
            phi[i * d + i] = 1.0 / math.sqrt(d)
        p_phi = np.outer(phi, phi.conj())
        rho = param * p_phi + (1.0 - param) / (n - 1) * (np.eye(n, dtype=np.complex128) - p_phi)
    else:
        swap = np.zeros((n, n), dtype=np.complex128)
        for i in range(d):
            for j in range(d):
                swap[i * d + j, j * d + i] = 1.0
        p_sym = 0.5 * (np.eye(n) + swap)
        p_anti = 0.5 * (np.eye(n) - swap)
        rho = (1.0 + param) / (d * (d + 1)) * p_sym + (1.0 - param) / (d * (d - 1)) * p_anti
    rho_rot = u_loc @ rho @ u_loc.conj().T
    rho_rot = 0.5 * (rho_rot + rho_rot.conj().T)
    rho_rot /= np.trace(rho_rot).real
    return {
        "kind": "formation",
        "dims": [d, d],
        "rho": [
            [[float(rho_rot[i, j].real), float(rho_rot[i, j].imag)] for j in range(n)]
            for i in range(n)
        ],
    }


def solve_one(inst, args):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fp:
        json.dump(inst, fp)
        path = Path(fp.name)
    try:
        out = subprocess.check_output([str(BIN), "solve", str(path), *args], text=True)
        return json.loads(out)
    finally:
        path.unlink(missing_ok=True)


def milestones(trace, exact):
    t3 = next((p["elapsed_s"] for p in trace if p["upper"] - exact <= 1e-3), None)
    i3 = next((p["iter"] for p in trace if p["upper"] - exact <= 1e-3), None)
    t6 = next((p["elapsed_s"] for p in trace if p["upper"] - exact <= 1e-6), None)
    i6 = next((p["iter"] for p in trace if p["upper"] - exact <= 1e-6), None)
    return {"t_1e3": t3, "iter_1e3": i3, "t_1e6": t6, "iter_1e6": i6}


def run_reference():
    print("=== [1/4] Reference comparison (2 threads) ===", flush=True)
    cmd = f"bin/light -- {BIN.relative_to(ROOT)} reference runs/al-simplex/reference.json --threads 2"
    out = subprocess.check_output(
        [str(BIN), "reference", str(REF_JSON), "--threads", "2"], text=True
    )
    raw = json.loads(out)
    rows = []
    for c in raw["cases"]:
        r = c["result"]
        ref_t = c["ref_seconds"]
        fast_t = r["time_s"]
        if "l_float" in r:
            kind = "bloch"
            L, U = r["l_float"], r["u_float"]
            method = r["method"]
            arith = r["arithmetic"]
            lmin = None
            iters = r["iterations"]
        else:
            kind = "formation"
            L, U = r["L"], r["U"]
            method = r["lower_method"]
            arith = r["arithmetic"]
            lmin = r["lambda_min"]
            iters = r["iterations"]
        rows.append(
            {
                "name": c["name"],
                "kind": kind,
                "tolerance": c["tolerance"],
                "exact_numeric": c["exact_numeric"],
                "ref_L": float(Fraction(c["ref_L"])),
                "ref_U": float(Fraction(c["ref_U"])),
                "ref_seconds": ref_t,
                "fast_L": L,
                "fast_U": U,
                "fast_seconds": fast_t,
                "speedup": ref_t / max(fast_t, 1e-9),
                "lower_method": method,
                "arithmetic": arith,
                "lambda_min": lmin,
                "iterations": iters,
            }
        )
    tot_ref = sum(x["ref_seconds"] for x in rows)
    tot_fast = sum(x["fast_seconds"] for x in rows)
    print(f"Reference total: fast={tot_fast*1000:.2f}ms vs ref={tot_ref*1000:.1f}ms ({tot_ref/tot_fast:.1f}x)", flush=True)
    (HERE / "reference_bench.json").write_text(
        json.dumps({"metadata": metadata(cmd, 2), "cases": rows}, indent=2) + "\n"
    )


def run_formula_ladder():
    print("=== [2/4] Formula ladder (blind + locally rotated, 8 threads) ===", flush=True)
    cmd = (
        "systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- "
        "env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u runs/al-fast/run_ladder.py formula"
    )
    # (label, fam, d, params, exact, extra, custom_inst_or_None)
    cases_spec = []

    # 1. Isotropic across d = 2, 3, 5, 10, 20 (full rank, blind) and F=1 at d=20, 50, 100
    for d in (2, 3, 5, 10, 20):
        f_list = [("1/2", 0.5), ("3/4", 0.75)] if d == 2 else [
            (f"1/{2*d}", 1.0 / (2 * d)),
            (f"2/{d}", 2.0 / d),
            ("2/3", 2.0 / 3.0),
        ]
        for f_str, f_val in f_list:
            max_it = 400 if d <= 5 else (600 if d == 10 else 500)
            extra = ["--threads", "8", "--tol", "1e-7", "--starts", "1", "--max-iters", str(max_it), "--no-adaptive-m", "--trace"]
            if d == 20:
                extra += ["--c32", "--pricing-rounds", "1", "--pricing-starts", "4"]
            elif d == 10:
                extra += ["--pricing-rounds", "1", "--pricing-starts", "6"]
            else:
                extra += ["--pricing-rounds", "2", "--pricing-starts", "12"]
            cases_spec.append(
                (f"isotropic-d{d}-F={f_str}", "isotropic", d, {"fidelity": f_str}, exact_isotropic(d, f_val), extra, None)
            )
    for d in (20, 50, 100):
        cases_spec.append(
            (f"isotropic-d{d}-F=1", "isotropic", d, {"fidelity": "1"}, math.log2(d),
             ["--threads", "8", "--tol", "1e-7", "--starts", "1", "--pricing-rounds", "0", "--trace"], None)
        )

    # 2. Werner across d = 2, 3, 5, 10, 20 (blind) + d=50 antisymmetric w=-1
    for d in (2, 3, 5, 10, 20):
        w_list = [("-1", -1.0), ("-3/5", -0.6), ("1/4", 0.25)]
        for w_str, w_val in w_list:
            max_it = 400 if d <= 5 else (600 if d == 10 else 400)
            extra = ["--threads", "8", "--tol", "1e-7", "--starts", "1", "--max-iters", str(max_it), "--no-adaptive-m", "--trace"]
            if d == 20:
                extra += ["--c32", "--pricing-rounds", "1", "--pricing-starts", "4"]
            elif d == 10:
                extra += ["--pricing-rounds", "1", "--pricing-starts", "6"]
            else:
                extra += ["--pricing-rounds", "2", "--pricing-starts", "12"]
            cases_spec.append(
                (f"Werner-d{d}-w={w_str}", "Werner", d, {"swap_mean": w_str}, exact_werner(w_val), extra, None)
            )
    cases_spec.append(
        ("Werner-d50-w=-1", "Werner", 50, {"swap_mean": "-1"}, 1.0,
         ["--threads", "8", "--tol", "1e-6", "--starts", "1", "--m", "1225", "--no-adaptive-m", "--max-iters", "20", "--pricing-rounds", "0", "--trace"],
         None)
    )

    # 2b. Locally rotated isotropic (F=2/3) and Werner (w=-3/5) across d = 3, 5, 10, 20!
    for d in (3, 5, 10, 20):
        max_it = 400 if d <= 5 else (500 if d == 10 else 300)
        extra = ["--threads", "8", "--tol", "1e-7", "--starts", "1", "--max-iters", str(max_it), "--no-adaptive-m", "--trace"]
        if d == 20:
            extra += ["--c32", "--pricing-rounds", "0"]
        else:
            extra += ["--pricing-rounds", "1", "--pricing-starts", "6"]
        cases_spec.append(
            (f"rot-isotropic-d{d}-F=2/3", "rotated-isotropic", d, {"fidelity": "2/3", "seed": 51223 + d},
             exact_isotropic(d, 2.0 / 3.0), extra,
             build_rotated_dense_instance("isotropic", d, 2.0 / 3.0, 51223 + d))
        )
        cases_spec.append(
            (f"rot-Werner-d{d}-w=-3/5", "rotated-Werner", d, {"swap_mean": "-3/5", "seed": 61223 + d},
             exact_werner(-0.6), extra,
             build_rotated_dense_instance("Werner", d, -0.6, 61223 + d))
        )

    # 3. Embedded 2x2 across d = 2, 3, 5, 10, 20, 50, 100
    ex_emb = h2(0.1)
    for d in (2, 3, 5, 10, 20, 50, 100):
        cases_spec.append(
            (f"embedded-2x2-d{d}", "embedded-2x2", d,
             {"ordered_basis": ["00", "11"], "support_matrix": [["1/2", "3/10"], ["3/10", "1/2"]]},
             ex_emb, ["--threads", "8", "--tol", "1e-7", "--starts", "1", "--max-iters", "200", "--trace"], None)
        )

    # 4. Full-local-rank logical qubit across even d = 2, 4, 10, 20, 50, 100
    for d in (2, 4, 10, 20, 50, 100):
        cases_spec.append(
            (f"full-local-rank-d{d}", "full-local-rank-logical-qubit", d,
             {"ancilla": "maximally entangled of dimension d/2", "logical_support": ["00", "11"],
              "logical_matrix": [["1/2", "3/10"], ["3/10", "1/2"]]},
             math.log2(d // 2) + ex_emb,
             ["--threads", "8", "--tol", "1e-7", "--starts", "1", "--max-iters", "200", "--trace"], None)
        )

    # 5. Planted local flags (hidden by local Fourier(d) unitary!) at d = 10, 20, 50, 100
    for d in (10, 20, 50, 100):
        sizes = [1, 2, 3, 4] * (d // 10)
        n = len(sizes)
        denom = n * (n + 1) // 2
        weights_str = [f"{i+1}/{denom}" for i in range(n)]
        ex_pf = sum(((i + 1) / denom) * math.log2(sz) for i, sz in enumerate(sizes))
        cases_spec.append(
            (f"planted-local-flags-d{d}", "planted-local-flags", d,
             {"block_sizes": sizes, "weights": weights_str, "local_unitaries": ["Fourier(d)", "identity"]},
             ex_pf, ["--threads", "8", "--tol", "1e-7", "--starts", "1", "--max-iters", "250", "--trace"], None)
        )

    results = []
    for label, fam, d, params, exact, extra, custom_inst in cases_spec:
        inst = custom_inst if custom_inst is not None else {"family": fam, "d": d, "parameters": params}
        res = solve_one(inst, extra)
        ms = milestones(res.get("trace", []), exact)
        tu = res.get("template_upper")
        row = {
            "label": label,
            "family": fam,
            "d": d,
            "rank": res["rank"],
            "effective_dims": res["effective_dims"],
            "parameters": params,
            "exact": exact,
            "U": res["U"],
            "U_err": res["U"] - exact,
            "template_upper": tu["value"] if tu else None,
            "template_family": tu["family"] if tu else None,
            "L_proved": res["L"],
            "lower_method": res["lower_method"],
            "lower_uses_twirling": res["lower_uses_twirling"],
            "L_non_twirl": res["L_non_twirl"],
            "lower_non_twirl_method": res["lower_non_twirl_method"],
            "search_gap": res["search_estimate"]["search_gap"] if res.get("search_estimate") else None,
            "lambda_min": res["lambda_min"],
            "discarded_trace": res["discarded_trace"],
            "mean_trace_distance_upper": res["mean_trace_distance_upper"],
            "num_atoms": res["num_atoms"],
            "active_atoms": res["active_atoms"],
            "iterations": res["iterations"],
            "pricing_insertions": res["pricing_insertions"],
            "time_s": res["time_s"],
            "milestones": ms,
            "residuals": res["residuals"],
            "profile": res["profile"],
        }
        results.append(row)
        s3 = f"{ms['t_1e3']:.2f}s" if ms["t_1e3"] is not None else "None"
        s6 = f"{ms['t_1e6']:.2f}s" if ms["t_1e6"] is not None else "None"
        tpl = f" tpl={row['template_upper']:.5f}" if row["template_upper"] is not None else ""
        print(
            f"  {label:28s} r={row['rank']:4d} U-ex={row['U_err']:+.2e}{tpl} "
            f"L={row['L_proved']:.5f}({row['lower_method'][:10]:10s}) Lnt={row['L_non_twirl']:.5f} "
            f"t={row['time_s']:6.2f}s @1e-3={s3} @1e-6={s6}",
            flush=True,
        )

    (HERE / "formula_ladder.json").write_text(
        json.dumps({"metadata": metadata(cmd, 8), "cases": results}, indent=2) + "\n"
    )


def run_random_ladder():
    print("=== [3/4] Random state ladder (8 threads) ===", flush=True)
    cmd = (
        "systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- "
        "env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u runs/al-fast/run_ladder.py random"
    )
    specs = []
    for d in (20, 50, 100):
        ranks = [2, 4, 8, 16, 32, 64] if d >= 50 else [2, 4, 8, 16, 32, 64, 128]
        for r in ranks:
            max_it = 250 if r <= 32 else 150
            p_starts = 8 if r <= 32 else 6
            specs.append((d, r, max_it, 1, p_starts, False))
    specs.extend([
        (2, 4, 300, 1, 12, False),
        (3, 9, 300, 1, 12, False),
        (5, 25, 300, 1, 10, False),
        (10, 100, 250, 1, 6, False),
        (20, 400, 150, 1, 4, False),
        (30, 900, 20, 0, 0, False),
        (50, 2500, 5, 0, 0, False),
    ])

    results = []
    for d, r, max_it, p_rounds, p_starts, use_c32 in specs:
        inst = {"family": "random", "d": d, "rank": r, "parameters": {"seed": 20261210 + d * 1000 + r}}
        extra = [
            "--threads", "8",
            "--tol", "1e-6",
            "--starts", "1",
            "--max-iters", str(max_it),
            "--no-adaptive-m",
            "--pricing-rounds", str(p_rounds),
            "--pricing-starts", str(p_starts),
        ]
        if r >= 400:
            extra += ["--m", str(r)]
        if use_c32:
            extra.append("--c32")
        res = solve_one(inst, extra)
        p = res["profile"]
        opt_time = p["gemm_s"] + p["atom_evd_s"] + p["retract_s"] + p["lbfgs_ops_s"] + p["warmstart_c32_s"]
        ms_per_iter = (1000.0 * opt_time / max(res["iterations"], 1))
        se = res.get("search_estimate")
        row = {
            "d": d,
            "rank": r,
            "full_rank": r == d * d,
            "num_atoms": res["num_atoms"],
            "active_atoms": res["active_atoms"],
            "lambda_min": res["lambda_min"],
            "U": res["U"],
            "L_proved": res["L"],
            "lower_method": res["lower_method"],
            "L_non_twirl": res["L_non_twirl"],
            "lower_non_twirl_method": res["lower_non_twirl_method"],
            "proved_gap": res["proved_gap"],
            "search_value": se["value"] if se else None,
            "search_gap": se["search_gap"] if se else None,
            "grad_norm": res["residuals"]["stationarity_grad_norm"],
            "mean_trace_distance_upper": res["mean_trace_distance_upper"],
            "iterations": res["iterations"],
            "time_s": res["time_s"],
            "ms_per_iter": ms_per_iter,
            "profile": p,
        }
        results.append(row)
        sg = f"{row['search_gap']:.2e}" if row["search_gap"] is not None else "n/a"
        print(
            f"  rand d={d:3d} r={r:4d} m={row['num_atoms']:4d} U={row['U']:.5f} L={row['L_proved']:.5f}({row['lower_method'][:10]:10s}) "
            f"pgap={row['proved_gap']:.4f} sgap={sg:8s} it={row['iterations']:3d} {ms_per_iter:7.1f}ms/it tot={row['time_s']:5.2f}s",
            flush=True,
        )

    (HERE / "random_ladder.json").write_text(
        json.dumps({"metadata": metadata(cmd, 8), "cases": results}, indent=2) + "\n"
    )


def run_profiles():
    print("=== [4/4] Detailed profiles, thread scaling, and c32 comparison ===", flush=True)
    cmd = (
        "systemd-run --user --scope -q -p MemoryMax=12G -p MemorySwapMax=0 -- "
        "env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -u runs/al-fast/run_ladder.py profile"
    )
    large_profiles = []
    for label, inst, extra in [
        ("random-d100-r64-m128", {"family": "random", "d": 100, "rank": 64, "parameters": {"seed": 42}},
         ["--m", "128", "--no-adaptive-m", "--max-iters", "60", "--starts", "1", "--pricing-rounds", "1", "--pricing-starts", "6", "--threads", "8"]),
        ("isotropic-d20-r400-m800-c64", {"family": "isotropic", "d": 20, "parameters": {"fidelity": "1/10"}},
         ["--m", "800", "--no-adaptive-m", "--max-iters", "100", "--starts", "1", "--pricing-rounds", "1", "--pricing-starts", "4", "--threads", "8"]),
        ("isotropic-d20-r400-m800-c32", {"family": "isotropic", "d": 20, "parameters": {"fidelity": "1/10"}},
         ["--m", "800", "--no-adaptive-m", "--c32", "--max-iters", "100", "--starts", "1", "--pricing-rounds", "1", "--pricing-starts", "4", "--threads", "8"]),
        ("Werner-d50-r1225-m1225", {"family": "Werner", "d": 50, "parameters": {"swap_mean": "-1"}},
         ["--m", "1225", "--no-adaptive-m", "--max-iters", "10", "--starts", "1", "--pricing-rounds", "0", "--threads", "8"]),
        ("random-d50-r2500-m2500", {"family": "random", "d": 50, "rank": 2500, "parameters": {"seed": 42}},
         ["--m", "2500", "--no-adaptive-m", "--max-iters", "3", "--starts", "1", "--pricing-rounds", "0", "--threads", "8", "--no-twirl", "--no-pt", "--no-ppt-log", "--no-purity", "--no-chart", "--no-template"]),
    ]:
        res = solve_one(inst, extra)
        large_profiles.append({
            "label": label,
            "d": res["dims"][0],
            "rank": res["rank"],
            "num_atoms": res["num_atoms"],
            "U": res["U"],
            "L_proved": res["L"],
            "iterations": res["iterations"],
            "time_s": res["time_s"],
            "profile": res["profile"],
        })
        p = res["profile"]
        print(f"  prof {label:28s}: t={res['time_s']:5.2f}s (gemm={p['gemm_s']:.2f} evd={p['atom_evd_s']:.2f} ret={p['retract_s']:.2f} lb={p['lbfgs_ops_s']:.2f} c32={p['warmstart_c32_s']:.2f} pr={p['pricing_s']:.2f})", flush=True)

    scaling = []
    for label, inst, extra_base in [
        ("random-d100-r32-m64", {"family": "random", "d": 100, "rank": 32, "parameters": {"seed": 7}},
         ["--m", "64", "--no-adaptive-m", "--max-iters", "30", "--starts", "1", "--pricing-rounds", "0", "--no-purity", "--no-chart", "--no-pt", "--no-ppt-log", "--no-template"]),
        ("random-d20-r400-m400", {"family": "random", "d": 20, "rank": 400, "parameters": {"seed": 7}},
         ["--m", "400", "--no-adaptive-m", "--max-iters", "25", "--starts", "1", "--pricing-rounds", "0", "--no-twirl", "--no-purity", "--no-chart", "--no-pt", "--no-ppt-log", "--no-template"]),
    ]:
        t1 = None
        for th in (1, 2, 4, 8):
            res = solve_one(inst, [*extra_base, "--threads", str(th)])
            if th == 1:
                t1 = res["time_s"]
            scaling.append({
                "label": label,
                "threads": th,
                "time_s": res["time_s"],
                "speedup_vs_1": t1 / max(res["time_s"], 1e-9),
                "iterations": res["iterations"],
                "profile": res["profile"],
            })
            print(f"  scale {label:22s} th={th}: t={res['time_s']:.3f}s ({t1/res['time_s']:.2f}x)", flush=True)

    (HERE / "profiles.json").write_text(
        json.dumps({"metadata": metadata(cmd, 8), "large_profiles": large_profiles, "thread_scaling": scaling}, indent=2) + "\n"
    )


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "reference"):
        run_reference()
    if which in ("all", "formula"):
        run_formula_ladder()
    if which in ("all", "random"):
        run_random_ladder()
    if which in ("all", "profile"):
        run_profiles()
