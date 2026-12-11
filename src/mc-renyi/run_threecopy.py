"""Run: three copies of the laboratory, m_3(p, d) = min over unit Ψ in V^{⊗3} of S_p(A1A2A3).

Question: does binding grow per site?  Compare b_3 = 1 - m_3/3 with b_2 = 1 - m_2/2.
Rigorous interval for m_3: upper = min(3, S_p(Ψ_T) + 1), the closed-form cost of an explicit vector
(product of three minimisers, or the trial vector on two sites times a minimiser on the third);
lower: p <= 2: -log2 ζ_3 (proved, ppt_lp.json); p > 2: Tr σ^p <= (Tr σ²)^{p/2} gives
S_p >= p/(2(p-1)) · (-log2 ζ_3) (proved, weak).  The search (structured starts, perturbed
pair-plus-single starts, seeded Gaussian starts) is numerical and kept in its own fields.
Command (repository root):
  bin/light -- .venv/bin/python -B src/mc-renyi/run_threecopy.py [d ...]
Output: runs/mc-renyi/threecopy_d<d>.json
"""
import json, math, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from core import trial_vector, trial_cost_closed, product, singlet_pair, schmidt_probs, site_entropies, pair_entropies
from search import minimise, tensor_to_x, coeffs_to_tensor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REV = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
ZETA3 = {r["d"]: r["zeta_float"] for r in json.load(open(os.path.join(ROOT, "runs/mc-renyi/ppt_lp.json")))["certificates"] if r["n"] == 3}


def placed_trial(d, where):
    """trial vector on two sites and a minimiser on the remaining one; `where` = the lone site."""
    T2 = trial_vector(d)               # axes a1 b1 a2 b2
    s = singlet_pair(d)
    T = np.multiply.outer(T2, s)       # axes a1 b1 a2 b2 a3 b3, lone site 3
    # output axis j is axis order[j] of T: the lone rung (axes 4, 5 of T) goes to site `where`
    order = {2: [0, 1, 2, 3, 4, 5], 1: [0, 1, 4, 5, 2, 3], 0: [4, 5, 0, 1, 2, 3]}[where]
    return np.transpose(T, order)


def run(d, n_random, n_pert, seed0=20261211):
    k = d * (d - 1) // 2
    grid = [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0, 8.0, math.inf]
    s = singlet_pair(d)
    named = {"product3": product([s, s, s])}
    for w in (0, 1, 2):
        named[f"trial12_single{w}"] = placed_trial(d, w)
    rows = []
    for ip, p in enumerate(grid):
        t0 = time.time()
        seed = seed0 + 100 * d + ip
        rng = np.random.default_rng(seed)
        starts = [(nm, tensor_to_x(T, d, 3)) for nm, T in named.items()]
        for w in (0, 1, 2):
            for r in range(n_pert):
                x = tensor_to_x(named[f"trial12_single{w}"], d, 3)
                x = x + 0.2 * rng.standard_normal(len(x)) / math.sqrt(len(x))
                starts.append((f"pair_single{w}_perturbed{r}", x / np.linalg.norm(x)))
        for r in range(n_random):
            x = rng.standard_normal(2 * k ** 3)
            starts.append((f"random{r}", x / np.linalg.norm(x)))
        finals = []
        for nm, x0 in starts:
            v, x = minimise(d, 3, p, x0, maxiter=3000)
            finals.append((v, nm, x))
        finals.sort(key=lambda t: t[0])
        best, bname, bx = finals[0]
        tr = trial_cost_closed(d, p)
        up, witness = (3.0, "product3") if tr + 1 >= 3.0 else (tr + 1, "trial_plus_single")
        L = -math.log2(ZETA3[d])
        lo = L if p <= 2 else (L * p / (2 * (p - 1)) if p < math.inf else L / 2)
        lo = min(lo, up) if abs(lo - up) < 1e-12 else lo        # equal analytically: d = 3, p <= 2
        if best < lo - 1e-9:
            raise AssertionError(f"search value {best} below the proved bound {lo}")
        T = coeffs_to_tensor(bx, d, 3)
        Sj, leg, Tcorr = site_entropies(T, d, 3, p)
        pairs = pair_entropies(T, d, 3, p)
        row = {"p": "inf" if p == math.inf else p, "upper": up, "upper_witness": witness, "lower": lo,
               "exact": lo == up, "best_found": best, "best_start": bname, "search_minus_upper": best - up,
               "trial_plus_single": tr + 1.0,
               "b3_lo": 1 - up / 3, "b3_hi": 1 - lo / 3,
               "b2_candidate": 1 - min(2.0, tr) / 2,
               "best_site_entropies": Sj, "best_pair_entropies": {f"{i}{j}": v for (i, j), v in pairs.items()},
               "best_T": Tcorr, "schmidt_top_best": [float(v) for v in schmidt_probs(T, d, 3)[:6]],
               "values_by_start": {nm: v for v, nm, _ in finals if not nm.startswith("random")},
               "random_best": min(v for v, nm, _ in finals if nm.startswith("random")),
               "random_reaching_best": sum(1 for v, nm, _ in finals if nm.startswith("random") and v - best < 1e-9),
               "n_random": n_random,
               "perturbed_best": min(v for v, nm, _ in finals if "perturbed" in nm),
               "perturbed_reaching_best": sum(1 for v, nm, _ in finals if "perturbed" in nm and v - best < 1e-9),
               "n_perturbed": 3 * n_pert,
               "n_starts": len(starts), "seed": seed, "seconds": round(time.time() - t0, 1)}
        row["values_by_start"] = {nm: v for v, nm, _ in finals if nm in named}
        rows.append(row)
        print(d, row["p"], round(best, 6), bname, "witness", round(up, 6), "random best",
              round(row["random_best"], 6), row["random_reaching_best"], row["perturbed_reaching_best"], row["seconds"], "s", flush=True)
    out = {"question": "three-copy least Renyi cost on (Lambda^2 C^d)^{tensor 3}; per-site binding b_3 = 1 - m_3/3 against b_2",
           "command": "bin/light -- .venv/bin/python -B src/mc-renyi/run_threecopy.py " + str(d),
           "git": REV, "d": d,
           "status": ("upper = closed-form cost of an explicit vector (upper_witness), lower = proved (weak); both stored as floating-point evaluations of proved bounds. "
                      "best_found and the start counts are numerical. b2_candidate = 1 - min(2, S_p(trial))/2. It equals the true b_2 where m_2 = min(2, S_p(trial)) (numerical except p = inf and d = 3, p <= 4)"),
           "zeta3": ZETA3[d], "rows": rows}
    path = os.path.join(ROOT, "runs", "mc-renyi", f"threecopy_d{d}.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path, flush=True)


if __name__ == "__main__":
    ds = [int(a) for a in sys.argv[1:]] or [3, 4, 5]
    for d in ds:
        run(d, n_random=48 if d <= 4 else 24, n_pert=8 if d <= 4 else 4)
