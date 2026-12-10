"""Generate Markdown tables for nodes/al-fast.md directly from JSON data files in runs/al-fast/.

Question: What are the formatted Markdown tables for the reference speedup, blind + rotated
formula ladder, d=20 r=400 U-vs-atoms curve, random Wishart state ladder, kernel profiles,
thread scaling, and Round 2 smoothed perturbation distributions (with merged contacts,
contact Newton singular value sigma_min(J), and non-contact far margin) from the recorded
JSON files in runs/al-fast/?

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
        "| Instance | Kind | Reference `[L, U]` | `al-fast` `[L, U]` | Arithmetic | Lower method | Ref (ms) | `al-fast` (ms) | Ratio |",
        "|:---|:---|---:|---:|:---|:---|---:|---:|---:|",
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
            f"[{c['fast_L']:.5f}, {c['fast_U']:.5f}] | `{c['arithmetic']}` | `{c['lower_method']}` | "
            f"{c['ref_seconds']*1000:.1f} | {c['fast_seconds']*1000:.2f} | {c['speedup']:.1f}× |"
        )
    lines.append(
        f"| **Total (all 30)** | **both** | — | — | mixed | — | **{tot_ref*1000:.1f}** | **{tot_fast*1000:.2f}** | **{tot_ref/tot_fast:.1f}×** |"
    )
    lines.append(
        f"| **Total (15 Bloch)** | **bloch** | — | — | `rigorous` | — | **{bloch_ref*1000:.1f}** | **{bloch_fast*1000:.2f}** | **{bloch_ref/bloch_fast:.1f}×** |"
    )
    lines.append(
        f"| **Total (15 formation)** | **formation** | — | — | `float64` | — | **{form_ref*1000:.1f}** | **{form_fast*1000:.2f}** | **{form_ref/form_fast:.1f}×** |"
    )
    return "\n".join(lines)


def make_u_curve_table():
    d = json.loads((HERE / "coder20_u_curve.json").read_text())
    res = d["result"]
    curve = res["m_curve"]
    lines = [
        "| Atoms $m$ | Active atoms | `U` (bits) | Drop $\\Delta U$ | $\\|H - MX\\|_F$ | $\\|XX^\\dagger - I_r\\|_F$ | Stage iters | Stage time | Cum. time |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    prev_u = None
    for pt in curve:
        du = "—" if prev_u is None else f"{pt['U'] - prev_u:+.6f}"
        prev_u = pt["U"]
        lines.append(
            f"| {pt['m']} | {pt['active_atoms']} | {pt['U']:.6f} | {du} | "
            f"{pt['grad_norm']:.2e} | {pt['iso_residual']:.2e} | {pt['stage_iters']} | "
            f"{fmt_time(pt['stage_time_s'])} | {fmt_time(pt['elapsed_s'])} |"
        )
    return "\n".join(lines)


def make_formula_table():
    d = json.loads((HERE / "formula_ladder.json").read_text())
    seen = set()
    lines = [
        "| Target | $d$ | $r$ | $m$ | Exact | `U` (Stiefel) | `U_tpl` (St. 13) | $U - E_F$ | `L` (proved) | Method | `L` (no twirl) | @ $10^{-3}$ | @ $10^{-6}$ | Total |",
        "|:---|---:|---:|---:|---:|---:|---:|---:|---:|:---|---:|---:|---:|---:|",
    ]
    for c in d["cases"]:
        if c["label"] in seen:
            continue
        seen.add(c["label"])
        ms = c["milestones"]
        tpl = f"{c['template_upper']:.6f}" if c.get("template_upper") is not None else "—"
        lines.append(
            f"| {c['label']} | {c['d']} | {c['rank']} | {c['num_atoms']} | {c['exact']:.6f} | "
            f"{c['U']:.6f} | {tpl} | {c['U_err']:+.2e} | {c['L_proved']:.6f} | `{c['lower_method']}` | "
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
        "| Centre | Group | $(d, r)$ | $\\sigma$ | $n$ | Med time | Med iters | Med contacts | Med least wt | Med least curv | Med $\\sigma_{\\min}(J)$ | Med least Schmidt | Med search gap | Med far margin (hit) | Med proved gap |",
        "|:---|:---|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    tail_lines = [
        "| Centre | $\\sigma$ | $P(\\sigma_{\\min}(J) < 10^{-4})$ | $P(\\text{lwt} < 10^{-2})$ | $P(\\text{far\\_marg} < 10^{-4})$ | Corr(iters, $-\\log_{10} \\sigma_{\\min}(J)$) | Corr(iters, $-\\log_{10}$ lwt) |",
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
            ns_vals = [s["newton_sigma_min"] for s in sub if s.get("newton_sigma_min") is not None]
            med_ns = float(np.median(ns_vals)) if ns_vals else float("nan")
            med_sch = float(np.median([s["least_schmidt"] for s in sub]))
            med_sg = float(np.median([s["search_gap"] for s in sub]))
            fm_vals = [s["far_margin"] for s in sub if s.get("far_margin") is not None]
            if fm_vals:
                fm_str = f"{fmt_sci(float(np.median(fm_vals)))} ({len(fm_vals)}/{len(sub)})"
            else:
                fm_str = f"— (0/{len(sub)})"
            med_pg = float(np.median([s["proved_gap"] for s in sub]))
            sig_s = "0*" if sig == 0.0 else f"{sig:.0e}"
            lines.append(
                f"| {entry['name']} | {entry['group']} | ({entry['d']},{entry['rank']}) | {sig_s} | {len(sub)} | "
                f"{fmt_time(med_t)} | {med_it:.0f} | {med_act:.0f} | {fmt_sci(med_w)} | {med_c:+.2e} | "
                f"{fmt_sci(med_ns)} | {fmt_sci(med_sch)} | {fmt_sci(med_sg)} | {fm_str} | {med_pg:.3f} |"
            )
            if sig > 0 and entry["name"] in (
                "sym-werner-d3-w-1", "sym-iso-d3-F23", "bnd-iso-d3-out",
                "ppt-tiles-upb-3x3", "rand-d3-r4", "rand-d5-r4", "rand-d10-r4", "rand-d10-r8"
            ):
                p_ns = np.mean([s["newton_sigma_min"] < 1e-4 for s in sub if s.get("newton_sigma_min") is not None]) if ns_vals else float("nan")
                p_w = np.mean([s["least_weight"] < 1e-2 for s in sub])
                # Fraction of samples that had a non-contact minimum with far_margin < 1e-4
                p_fm = np.mean([(s.get("far_margin") is not None and s["far_margin"] < 1e-4) for s in sub])
                iters = np.array([s["iterations"] for s in sub], dtype=float)
                lw = np.array([-np.log10(max(s["least_weight"], 1e-12)) for s in sub])
                corr_w = float(np.corrcoef(iters, lw)[0, 1]) if np.std(iters) > 0 and np.std(lw) > 0 else float("nan")
                if len(ns_vals) == len(sub):
                    lns = np.array([-np.log10(max(s["newton_sigma_min"], 1e-15)) for s in sub])
                    corr_ns = float(np.corrcoef(iters, lns)[0, 1]) if np.std(iters) > 0 and np.std(lns) > 0 else float("nan")
                else:
                    corr_ns = float("nan")
                cns_s = f"{corr_ns:+.2f}" if not np.isnan(corr_ns) else "—"
                cw_s = f"{corr_w:+.2f}" if not np.isnan(corr_w) else "—"
                pns_s = f"{p_ns:.2f}" if not np.isnan(p_ns) else "—"
                tail_lines.append(
                    f"| {entry['name']} | {sig_s} | {pns_s} | {p_w:.2f} | {p_fm:.2f} | {cns_s} | {cw_s} |"
                )
    return "\n".join(lines), "\n".join(tail_lines)


def main():
    ref_tbl = make_reference_table()
    ucurve_tbl = make_u_curve_table()
    form_tbl = make_formula_table()
    rand_tbl = make_random_table()
    prof_tbl, scale_tbl = make_profile_tables()
    sm_tbl, tail_tbl = make_smoothed_tables()
    out = {
        "reference": ref_tbl,
        "u_curve": ucurve_tbl,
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
    print("\n--- U CURVE TABLE ---")
    print(ucurve_tbl)
    print("\n--- SMOOTHED TAIL TABLE ---")
    print(tail_tbl)


if __name__ == "__main__":
    main()
