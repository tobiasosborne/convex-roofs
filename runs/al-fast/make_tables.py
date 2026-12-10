"""Generate Markdown tables for nodes/al-fast.md directly from JSON data files in runs/al-fast/.

Question: What are the formatted Markdown tables for the reference speedup, blind formula ladder,
random Wishart state ladder, kernel profiles, thread scaling, and smoothed perturbation
distributions from the recorded JSON files in runs/al-fast/?

Command (from repository root):
  bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python runs/al-fast/make_tables.py
"""
import json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def fmt_time(t):
    if t is None:
        return "—"
    if t < 0.01:
        return f"{t*1000:.2f} ms"
    if t < 1.0:
        return f"{t*1000:.1f} ms"
    return f"{t:.2f} s"


def fmt_sci(x):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "—"
    if abs(x) < 1e-15:
        return "0"
    if 1e-3 <= abs(x) < 1e3:
        return f"{x:.4f}"
    return f"{x:.2e}"


def make_reference_table():
    d = json.loads((HERE / "reference_bench.json").read_text())
    cases = d["cases"]
    lines = [
        "| Instance | Kind | Reference `[L, U]` | `al-fast` `[L, U]` | Lower method | Ref (ms) | `al-fast` (ms) | Speed-up |",
        "|:---|:---|---:|---:|:---|---:|---:|---:|",
    ]
    tot_ref = 0.0
    tot_fast = 0.0
    bloch_ref = bloch_fast = form_ref = form_fast = 0.0
    for c in cases:
        tot_ref += c["ref_seconds"]
        tot_fast += c["fast_seconds"]
        if c["kind"] == "bloch":
            bloch_ref += c["ref_seconds"]
            bloch_fast += c["fast_seconds"]
        else:
            form_ref += c["ref_seconds"]
            form_fast += c["fast_seconds"]
        lines.append(
            f"| {c['name']} | {c['kind']} | [{c['ref_L']:.5f}, {c['ref_U']:.5f}] | "
            f"[{c['fast_L']:.5f}, {c['fast_U']:.5f}] | `{c['lower_method']}` | "
            f"{c['ref_seconds']*1000:.1f} | {c['fast_seconds']*1000:.2f} | {c['speedup']:.1f}× |"
        )
    lines.append(
        f"| **Total (all 30)** | **both** | — | — | — | **{tot_ref*1000:.1f}** | **{tot_fast*1000:.2f}** | **{tot_ref/tot_fast:.1f}×** |"
    )
    lines.append(
        f"| **Total (15 Bloch)** | **bloch** | — | — | — | **{bloch_ref*1000:.1f}** | **{bloch_fast*1000:.2f}** | **{bloch_ref/bloch_fast:.1f}×** |"
    )
    lines.append(
        f"| **Total (15 formation)** | **formation** | — | — | — | **{form_ref*1000:.1f}** | **{form_fast*1000:.2f}** | **{form_ref/form_fast:.1f}×** |"
    )
    return "\n".join(lines)


def make_formula_table():
    d = json.loads((HERE / "formula_ladder.json").read_text())
    seen = set()
    lines = [
        "| Target | $d$ | $r$ | $m$ | Exact | `U` | $U - E_F$ | `L` (proved) | Method | `L` (no twirl) | Time to $10^{-3}$ | Time to $10^{-6}$ | Total time |",
        "|:---|---:|---:|---:|---:|---:|---:|---:|:---|---:|---:|---:|---:|",
    ]
    for c in d["cases"]:
        if c["label"] in seen:
            continue
        seen.add(c["label"])
        ms = c["milestones"]
        lines.append(
            f"| {c['label']} | {c['d']} | {c['rank']} | {c['num_atoms']} | {c['exact']:.6f} | "
            f"{c['U']:.6f} | {c['U_err']:+.2e} | {c['L_proved']:.6f} | `{c['lower_method']}` | "
            f"{c['L_non_twirl']:.6f} | {fmt_time(ms['t_1e3'])} | {fmt_time(ms['t_1e6'])} | {fmt_time(c['time_s'])} |"
        )
    return "\n".join(lines)


def make_random_table():
    d = json.loads((HERE / "random_ladder.json").read_text())
    lines = [
        "| $d$ | $r$ | $m$ | $\\lambda_{\\min}$ | `U` | `L` (proved) | Lower method | Proved gap | Search gap | Iters | ms / iter | Total time |",
        "|---:|---:|---:|---:|---:|---:|:---|---:|---:|---:|---:|---:|",
    ]
    for c in d["cases"]:
        sg = f"{c['search_gap']:.2e}" if c["search_gap"] is not None else "—"
        tag = " (full)" if c["full_rank"] else ""
        lines.append(
            f"| {c['d']} | {c['rank']}{tag} | {c['num_atoms']} | {c['lambda_min']:.2e} | "
            f"{c['U']:.5f} | {c['L_proved']:.5f} | `{c['lower_method']}` | "
            f"{c['proved_gap']:.4f} | {sg} | {c['iterations']} | {c['ms_per_iter']:.1f} | {fmt_time(c['time_s'])} |"
        )
    return "\n".join(lines)


def make_profile_tables():
    d = json.loads((HERE / "profiles.json").read_text())
    lines = [
        "| Instance | $d$ | $r$ | $m$ | Iters | Total (s) | GEMM | Atom EVD | Retract | L-BFGS | `c32` warm | Pricing |",
        "|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for c in d["large_profiles"]:
        p = c["profile"]
        tot = max(c["time_s"], 1e-9)
        def pct(v):
            return f"{v:.2f}s ({100*v/tot:.0f}%)"
        lines.append(
            f"| {c['label']} | {c['d']} | {c['rank']} | {c['num_atoms']} | {c['iterations']} | "
            f"{c['time_s']:.2f} | {pct(p['gemm_s'])} | {pct(p['atom_evd_s'])} | {pct(p['retract_s'])} | "
            f"{pct(p['lbfgs_ops_s'])} | {pct(p['warmstart_c32_s'])} | {pct(p['pricing_s'])} |"
        )

    slines = [
        "| Instance | Threads | Wall time (s) | Speed-up vs 1 | GEMM (s) | Atom EVD (s) |",
        "|:---|---:|---:|---:|---:|---:|",
    ]
    for s in d["thread_scaling"]:
        p = s["profile"]
        slines.append(
            f"| {s['label']} | {s['threads']} | {s['time_s']:.3f} | {s['speedup_vs_1']:.2f}× | "
            f"{p['gemm_s']:.3f} | {p['atom_evd_s']:.3f} |"
        )
    return "\n".join(lines), "\n".join(slines)


def make_smoothed_tables():
    idx = json.loads((HERE / "smoothed/index.json").read_text())
    lines = [
        "| Centre | Group | $(d, r)$ | $\\sigma$ | $n$ | Med time | Med iters | Med active | Med least wt | Med least curv | Med least Schmidt | Med search gap | Med dist min | Med margin | Med proved gap |",
        "|:---|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    tail_lines = [
        "| Centre | $\\sigma$ | $P(\\text{curv} < 10^{-3})$ | $P(\\text{lwt} < 10^{-3})$ | $P(\\text{marg} < 10^{-6})$ | Corr(iters, $-\\log_{10}$ curv) | Corr(iters, $-\\log_{10}$ lwt) |",
        "|:---|---:|---:|---:|---:|---:|---:|",
    ]
    for entry in idx["centres"]:
        rec = json.loads((HERE / "smoothed" / entry["file"]).read_text())
        for sig in [0.0, 1e-3, 1e-2, 1e-1]:
            sub = [s for s in rec["samples"] if abs(s["sigma"] - sig) < 1e-15]
            if not sub:
                continue
            med_t = float(np.median([s["time_s"] for s in sub]))
            med_it = float(np.median([s["iterations"] for s in sub]))
            med_act = float(np.median([s["active_atoms"] for s in sub]))
            med_w = float(np.median([s["least_weight"] for s in sub]))
            med_c = float(np.median([s["least_curvature"] for s in sub]))
            med_sch = float(np.median([s["least_schmidt"] for s in sub]))
            med_sg = float(np.median([s["search_gap"] for s in sub]))
            med_dm = float(np.median([s["distinct_local_minima"] for s in sub]))
            mvals = [s["margin"] for s in sub if s["margin"] is not None]
            med_m = float(np.median(mvals)) if mvals else float("nan")
            med_pg = float(np.median([s["proved_gap"] for s in sub]))
            sig_s = "0" if sig == 0.0 else f"{sig:.0e}"
            lines.append(
                f"| {entry['name']} | {entry['group']} | ({entry['d']},{entry['rank']}) | {sig_s} | {len(sub)} | "
                f"{fmt_time(med_t)} | {med_it:.0f} | {med_act:.0f} | {fmt_sci(med_w)} | {med_c:+.2e} | "
                f"{fmt_sci(med_sch)} | {fmt_sci(med_sg)} | {med_dm:.0f} | {fmt_sci(med_m)} | {med_pg:.3f} |"
            )
            if sig > 0 and entry["name"] in (
                "sym-werner-d3-w-1", "sym-iso-d3-F23", "bnd-iso-d3-out",
                "ppt-tiles-upb-3x3", "rand-d3-r4", "rand-d5-r4", "rand-d10-r4", "rand-d10-r8"
            ):
                p_c = np.mean([s["least_curvature"] < 1e-3 for s in sub])
                p_w = np.mean([s["least_weight"] < 1e-3 for s in sub])
                p_m = np.mean([(s["margin"] is not None and s["margin"] < 1e-6) for s in sub])
                iters = np.array([s["iterations"] for s in sub], dtype=float)
                lc = np.array([-np.log10(max(abs(s["least_curvature"]), 1e-12)) for s in sub])
                lw = np.array([-np.log10(max(s["least_weight"], 1e-12)) for s in sub])
                corr_c = float(np.corrcoef(iters, lc)[0, 1]) if np.std(iters) > 0 and np.std(lc) > 0 else float("nan")
                corr_w = float(np.corrcoef(iters, lw)[0, 1]) if np.std(iters) > 0 and np.std(lw) > 0 else float("nan")
                cc_s = f"{corr_c:+.2f}" if not np.isnan(corr_c) else "—"
                cw_s = f"{corr_w:+.2f}" if not np.isnan(corr_w) else "—"
                tail_lines.append(
                    f"| {entry['name']} | {sig_s} | {p_c:.2f} | {p_w:.2f} | {p_m:.2f} | {cc_s} | {cw_s} |"
                )
    return "\n".join(lines), "\n".join(tail_lines)


def main():
    ref_tbl = make_reference_table()
    form_tbl = make_formula_table()
    rand_tbl = make_random_table()
    prof_tbl, scale_tbl = make_profile_tables()
    sm_tbl, tail_tbl = make_smoothed_tables()
    out = {
        "reference": ref_tbl,
        "formula": form_tbl,
        "random": rand_tbl,
        "profile": prof_tbl,
        "scaling": scale_tbl,
        "smoothed": sm_tbl,
        "smoothed_tails": tail_tbl,
    }
    (HERE / "tables.json").write_text(json.dumps(out, indent=2) + "\n")
    for k, v in out.items():
        print(f"=== TABLE: {k} ({len(v.splitlines())} lines) ===")
    print("\n--- TAIL TABLE PREVIEW ---")
    print(tail_tbl)


if __name__ == "__main__":
    main()
