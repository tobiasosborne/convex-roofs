"""Write the tables of node mc-renyi from the run files (no number in the node is typed by hand).

Command (repository root):
  bin/light -- .venv/bin/python -B src/mc-renyi/make_tables.py
Input: runs/mc-renyi/{ppt_lp,twocopy_d*,threecopy_d*,trial_branch,d3_simplex,tsign}.json
Output: runs/mc-renyi/tables.md
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from core import trial_vector, site_entropies, schmidt_probs, renyi

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
R = os.path.join(ROOT, "runs", "mc-renyi")


def load(name):
    return json.load(open(os.path.join(R, name)))


def f(x, n=4):
    if x is None:
        return "–"
    if isinstance(x, str):
        return x
    if x == math.inf:
        return "∞"
    return f"{x:.{n}f}"


lines = []
ppt = load("ppt_lp.json")
tb = {r["d"]: r for r in load("trial_branch.json")["rows"]}
two = {d: load(f"twocopy_d{d}.json") for d in range(3, 9)}

lines.append("### Table 1. Thresholds and exact values per d (two copies)\n")
lines.append("| d | k = dim V | ζ₂ (proved purity bound) | −log₂ ζ₂ | m₂(∞) = log₂(2d/(d−1)) | b₂ at p = ∞ | p_s (trial becomes a local min) | p_T (trial cost = 2) | first grid p with binding found | p_G (Grudka et al. sufficient) |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for d in range(3, 9):
    z = next(c for c in ppt["certificates"] if c["d"] == d and c["n"] == 2)
    L = two[d]["L_inf"]
    pG = 2 / (2 - L)
    lines.append(f"| {d} | {two[d]['k']} | {z['zeta']} | {f(z['S2_lower_bits'])} | {f(L)} | {f(1 - L / 2)} | "
                 f"{f(tb[d]['spinodal_p_s'])} | {f(two[d]['trial_threshold_closed'], 6)} | "
                 f"{f(two[d]['first_grid_p_with_binding_found'])} | {f(pG)} |")
lines.append("")
lines.append("Sources: `ppt_lp.json` (ζ₂, exact rationals, certificates checked by `check_certificate.py`), "
             "`twocopy_d<d>.json` (p_T, the grid), `trial_branch.json` (p_s, numerical). "
             "m₂(∞) and b₂(∞) are the closed forms of Statement 6.\n")

lines.append("### Table 2. The binding b₂ = 1 − m₂/2 as an interval [lower, upper] (bits per site)\n")
ps = [0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, "inf"]
lines.append("| d | " + " | ".join(f"p = {p}" for p in ps) + " |")
lines.append("|---|" + "---|" * len(ps))
for d in range(3, 9):
    cells = []
    for p in ps:
        r = next(r for r in two[d]["rows"] if r["p"] == p)
        cells.append(f"[{f(r['b2_lo'])}, {f(r['b2_hi'])}]")
    lines.append(f"| {d} | " + " | ".join(cells) + " |")
lines.append("")
lines.append("Lower end: 1 − (cost of an explicit vector)/2, the product or the trial vector (closed forms; "
             "no search found anything lower). Upper end: 1 − (proved lower bound on m₂)/2. "
             "Source: `twocopy_d<d>.json`, fields `b2_lo`, `b2_hi`.\n")

lines.append("### Table 3. The search against the two candidates (two copies, all grid points)\n")
lines.append("| d | grid points | starts per point | max over grid of (best found − min(2, trial)) | max over grid of (product-start value − 2) | overlaps of the best vector with the nearest product | 1/k |")
lines.append("|---|---|---|---|---|---|---|")
for d in range(3, 9):
    rows = two[d]["rows"]
    dev = max(r["best_found"] - min(2, r["trial_closed"]) for r in rows)
    pdev = max(abs(r["branch_product_start"] - 2) for r in rows)
    ov = sorted(set(round(r["overlap_best_nearest_product"], 4) for r in rows))
    lines.append(f"| {d} | {len(rows)} | {rows[0]['n_starts']} | {dev:.1e} | {pdev:.1e} | {', '.join(map(str, ov))} | {f(1 / two[d]['k'])} |")
lines.append("")
lines.append("Source: `twocopy_d<d>.json`. A negative first deviation would mean a vector cheaper than both "
             "candidates; none was found.\n")

lines.append("### Table 4. Stability of the product point (Statement 9): exact formula against numbers\n")
lines.append("| d | p values checked | max relative error, least normal Hessian eigenvalue vs p/((p−1) ln 2) | max |finite difference − formula| (p ≥ 2) | least cost increase over 8 random normal kicks of size 10⁻² |")
lines.append("|---|---|---|---|---|")
for d in range(3, 9):
    hm = [r for r in two[d]["rows"] if r.get("hess_min_normal")]
    rel = max(abs(r["hess_min_normal"] - r["hess_min_normal_closed"]) / r["hess_min_normal_closed"] for r in hm)
    fd = max(abs(r["hess_fd_along_min"] - r["hess_min_normal_closed"]) for r in hm if r["p"] >= 2)
    inc = min(r["min_increase_random_1e-2"] for r in hm)
    lines.append(f"| {d} | {len(hm)} | {rel:.1e} | {fd:.1e} | {inc:.2e} |")
lines.append("")

lines.append("### Table 5. Three copies against two (per-site binding)\n")
lines.append("| d | p | m₃ found | pair ⊗ single = m₂ + 1 | b₃ = 1 − m₃/3 | b₂ = 1 − m₂/2 | best random start |")
lines.append("|---|---|---|---|---|---|---|")
for d in (3, 4):
    th = load(f"threecopy_d{d}.json")
    for r in th["rows"]:
        if r["p"] in (2.0, 4.0, 5.0, 6.0, "inf"):
            lines.append(f"| {d} | {r['p']} | {f(r['best_found'])} | {f(r['candidate_pair_plus_single'])} | "
                         f"{f(1 - r['best_found'] / 3)} | {f(r['b2_numerical'])} | {f(r['random_best'])} |")
lines.append("")
lines.append("Source: `threecopy_d<d>.json` (numerical).\n")

lines.append("### Table 6. The binding vector: on-site and leg entropies (trial vector)\n")
lines.append("| d | p | S_p(A₁) = S_p(A₂) | S_p(A₁A₂) | T_p = S_p(A₁)+S_p(A₂)−S_p(A₁A₂) | free part − 2 (extra on-site cost) |")
lines.append("|---|---|---|---|---|---|")
for d in (3, 4, 6):
    for p in (6.0, math.inf):
        Sj, leg, T = site_entropies(trial_vector(d), d, 2, p)
        lines.append(f"| {d} | {f(p, 1)} | {f(Sj[0])} | {f(leg)} | {f(T)} | {f(sum(Sj) - 2)} |")
lines.append("")
lines.append("Computed by this script from the closed-form vector (`core.trial_vector`).\n")

d3 = load("d3_simplex.json")
lines.append("### Table 7. d = 3, exhaustive check on the Schmidt simplex (grid step 1/%d)\n" % d3["grid_N"])
lines.append("| p | least cost on the grid | where (weights s₁², s₂², s₃²) | product | centre (trial) |")
lines.append("|---|---|---|---|---|")
for r in d3["rows"]:
    lines.append(f"| {r['p']} | {f(r['min_on_grid'], 6)} | {', '.join(f(x, 3) for x in r['argmin_weights'])} | "
                 f"{f(r['product_value'])} | {f(r['centre_value'], 6)} |")
lines.append("")

ts = load("tsign.json")
lines.append("### Table 8. Negative Rényi total correlation (ladder states with diagonal reduced states)\n")
lines.append("| example | p | S_p(A₁A₂) | S_p(A₁) | S_p(A₂) | T_p |")
lines.append("|---|---|---|---|---|---|")
for e in ts["examples"]:
    lines.append(f"| {e['name']} | {e['p']} | {f(e['S_A1A2'])} | {f(e['S_A1'])} | {f(e['S_A2'])} | {f(e['T_p'])} |")
for e in ts["house"]["T_p"]:
    lines.append(f"| house, P = (0, 1/3, 1/3, 1/3) | {e['p']} | {f(math.log2(3))} | – | – | {f(e['T'])} |")
lines.append(f"\nThe house example's T_p vanishes at p = {f(ts['house']['zero_of_T_p'], 6)} (root of a closed form). Source: `tsign.json`.\n")

open(os.path.join(R, "tables.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
