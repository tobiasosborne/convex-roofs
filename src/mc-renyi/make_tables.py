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


def down(x, n=4):
    """Round down to n decimals (for lower ends of intervals)."""
    return f"{math.floor(x * 10 ** n + 1e-9) / 10 ** n:.{n}f}"


def up(x, n=4):
    """Round up to n decimals (for upper ends of intervals)."""
    return f"{math.ceil(x * 10 ** n - 1e-9) / 10 ** n:.{n}f}"


def interval(lo, hi, exact, n=4):
    if exact:
        return "0 (exact)" if abs(lo) < 1e-15 else f"≈{f(lo, n)} (exact formula)"
    return f"[{down(lo, n)}, {up(hi, n)}]"


lines = []
ppt = load("ppt_lp.json")
tb = {r["d"]: r for r in load("trial_branch.json")["rows"]}
two = {d: load(f"twocopy_d{d}.json") for d in range(3, 9)}

lines.append("### Table 1. Thresholds and exact values per d (two copies)\n")
lines.append("| d | k = dim V | ζ₂ (exact optimum of the corrected programme) | −log₂ ζ₂ | m₂(∞) = log₂(2d/(d−1)) | b₂ at p = ∞ | p_s (trial's local-stability crossing; numerical) | p_T (trial cost = 2) | first grid p with a binding witness | p_G (Grudka et al. sufficient) |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for d in range(3, 9):
    z = next(c for c in ppt["certificates"] if c["d"] == d and c["n"] == 2)
    L = two[d]["L_inf"]
    pG = 2 / (2 - L)
    lines.append(f"| {d} | {two[d]['k']} | {z['zeta']} | {f(z['S2_lower_bits'])} | {f(L)} | {f(1 - L / 2)} | "
                 f"{f(tb[d]['spinodal_p_s'])} | {f(two[d]['trial_threshold_closed'], 6)} | "
                 f"{f(two[d]['first_grid_p_with_binding_witness'])} | {f(pG)} |")
lines.append("")
lines.append("Sources: `ppt_lp.json` (ζ₂, exact rationals, dual and primal certificates checked by `check_certificate.py`), "
             "`twocopy_d<d>.json` (p_T, the grid), `trial_branch.json` (p_s, numerical). "
             "m₂(∞) and b₂(∞) are the closed forms of Statement 6.\n")

lines.append("### Table 2. The binding b₂ = 1 − m₂/2 as a rigorous interval (bits per site)\n")
ps = [0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, "inf"]
lines.append("| d | " + " | ".join(f"p = {p}" for p in ps) + " |")
lines.append("|---|" + "---|" * len(ps))
for d in range(3, 9):
    cells = []
    for p in ps:
        r = next(r for r in two[d]["rows"] if r["p"] == p)
        cells.append(interval(r["b2_lo"], r["b2_hi"], r["exact"]))
    lines.append(f"| {d} | " + " | ".join(cells) + " |")
lines.append("")
lines.append("Lower end: 1 − (closed-form cost of an explicit vector)/2, the product or the trial vector. "
             "Upper end: 1 − (proved lower bound on m₂)/2. Ends are rounded outward (lower down, upper up). "
             "“Exact” rows: m₂ is known exactly (p = ∞, Statement 6; d = 3, p ≤ 4, Statement 8); there the value is "
             "rounded to nearest. No search result enters this table. Source: `twocopy_d<d>.json`, fields `b2_lo`, `b2_hi`, `exact`.\n")

lines.append("### Table 3. The search against the two candidates (two copies, all grid points)\n")
lines.append("| d | grid points | starts per point | max \\| best found − witness \\| | most negative (best found − witness) | max \\| product-start value − 2 \\| | overlaps of the best vector with the nearest product | 1/k |")
lines.append("|---|---|---|---|---|---|---|---|")
for d in range(3, 9):
    rows = two[d]["rows"]
    res = [r["best_found"] - min(2, r["trial_closed"]) for r in rows]
    pdev = max(abs(r["branch_product_start"] - 2) for r in rows)
    ov = sorted(set(round(r["overlap_best_nearest_product"], 4) for r in rows))
    lines.append(f"| {d} | {len(rows)} | {rows[0]['n_starts']} | {max(abs(x) for x in res):.1e} | {min(res):.1e} | {pdev:.1e} | "
                 f"{', '.join(map(str, ov))} | {f(1 / two[d]['k'])} |")
lines.append("")
lines.append("Witness: min(2, S_p(Ψ_T)) from the closed forms. Source: `twocopy_d<d>.json`, field `search_minus_upper` "
             "(numerical). The most negative residual is of the size of rounding in the eigenvalues: the search found no "
             "vector cheaper than both candidates beyond rounding.\n")

lines.append("### Table 4. Stability of the product point (Statement 9): exact formula against numbers\n")
lines.append("| d | finite p > 1 checked | max relative error, least normal Hessian eigenvalue vs p/((p−1) ln 2) | max \\|finite difference − formula\\| (p ≥ 2) | least cost increase over 8 random kicks of size 10⁻², transverse to the orbit |")
lines.append("|---|---|---|---|---|")
for d in range(3, 9):
    hm = [r for r in two[d]["rows"] if r.get("hess_min_normal")]
    rel = max(abs(r["hess_min_normal"] - r["hess_min_normal_closed"]) / r["hess_min_normal_closed"] for r in hm)
    fd = max(abs(r["hess_fd_along_min"] - r["hess_min_normal_closed"]) for r in hm if r["p"] >= 2)
    inc = min(r["min_increase_random_1e-2"] for r in hm)
    lines.append(f"| {d} | {len(hm)} | {rel:.1e} | {fd:.1e} | {inc:.2e} |")
lines.append("")
lines.append("Source: `twocopy_d<d>.json`, fields `hess_min_normal`, `hess_min_normal_closed`, `hess_fd_along_min`, "
             "`min_increase_random_1e-2` (numerical; the exact statement is Statement 9). The finite-difference column uses "
             "step 10⁻³ along the least eigenvector, so its error is of order the step squared.\n")

lines.append("### Table 5. Three copies\n")
lines.append("| d | p | m₃: proved lower end | m₃: witness min(3, S_p(Ψ_T) + 1) | best found (numerical) | b₃ interval | b₂ of the candidate, 1 − min(2, S_p(Ψ_T))/2 | random starts reaching the best | perturbed pair-plus-single starts reaching the best |")
lines.append("|---|---|---|---|---|---|---|---|---|")
three_max = 0.0
for d in (3, 4, 5):
    path = os.path.join(R, f"threecopy_d{d}.json")
    if not os.path.exists(path):
        continue
    th = load(f"threecopy_d{d}.json")
    three_max = max([three_max] + [abs(r["search_minus_upper"]) for r in th["rows"]])
    for r in th["rows"]:
        if r["p"] in (2.0, 3.5, 4.0, 5.0, 6.0, "inf"):
            lines.append(f"| {d} | {r['p']} | {down(r['lower'])} | {f(r['upper'], 6)} | {f(r['best_found'], 6)} | "
                         f"{interval(r['b3_lo'], r['b3_hi'], r['exact'])} | {f(r['b2_candidate'])} | "
                         f"{r['random_reaching_best']}/{r['n_random']} | {r['perturbed_reaching_best']}/{r['n_perturbed']} |")
lines.append("")
three_resid = f"{three_max:.1e}"
lines.append("Source: `threecopy_d<d>.json`. Lower end: −log₂ ζ₃ (p ≤ 2) or p/(2(p−1)) · (−log₂ ζ₃) (proved, weak). "
             "Witness and best found are rounded to nearest. “Reaching the best”: final value within 10⁻⁹ of the best found. Largest |best found − witness| over all rows and orders: " + three_resid + " (field `search_minus_upper`).\n")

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
for e in ts["binary_rungs"]["rows"]:
    lines.append(f"| two binary rungs, (0.7, 0.3)⊗(0.7, 0.3) + δ(1, −1, −1, 1), δ = {e['delta']:.1e} | {e['p']} | – | – | – | {e['T_p']:.2e} |")
lines.append(f"\nThe house example's T_p vanishes at p = {f(ts['house']['zero_of_T_p'], 6)} (exactly 3, Statement 2). Source: `tsign.json`.\n")

lines.append("### Table 9. At p = ∞ the product point is not a local minimum\n")
lines.append("| d | t | S_∞ of (e₀₁⊗e₀₁ + t e₀₂⊗e₀₂ + t e₁₂⊗e₁₂)/√(1+2t²) |")
lines.append("|---|---|---|")
for d in (3, 4, 8):
    fam = two[d]["pinf_instability"]
    for t, v in zip(fam["t"], fam["S_inf"]):
        lines.append(f"| {d} | {t} | {v:.14f} |")
lines.append("\nSource: `twocopy_d<d>.json`, field `pinf_instability` (closed-form vectors, floating-point evaluation).\n")

open(os.path.join(R, "tables.md"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
