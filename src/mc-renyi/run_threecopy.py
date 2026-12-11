"""Run: three copies of the laboratory, m_3(p, d) = min over unit Ψ in V^{⊗3} of S_p(A1A2A3).

Question: does binding grow per site?  Compare b_3 = 1 - m_3/3 with b_2 = 1 - m_2/2.
Candidates: the product of three minimisers (cost 3), the trial vector on two sites times a
minimiser on the third (cost m_2(trial) + 1), seeded random starts.  Upper ends numerical.
Lower ends: p <= 2: -log2 ζ_3 (proved, ppt_lp.json); p > 2: Tr σ^p <= (Tr σ²)^{p/2} gives
S_p >= p/(2(p-1)) · (-log2 ζ_3) (proved, weak).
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
    order = {2: [0, 1, 2, 3, 4, 5], 1: [0, 1, 4, 5, 2, 3], 0: [4, 5, 0, 1, 2, 3]}[where]
    return np.transpose(T, np.argsort(order))


def run(d, n_random, seed0=20261211):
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
        for r in range(n_random):
            x = rng.standard_normal(2 * k ** 3)
            starts.append((f"random{r}", x / np.linalg.norm(x)))
        finals = []
        for nm, x0 in starts:
            v, x = minimise(d, 3, p, x0, maxiter=3000)
            finals.append((v, nm, x))
        finals.sort(key=lambda t: t[0])
        best, bname, bx = finals[0]
        m2 = min(2.0, trial_cost_closed(d, p))
        L = -math.log2(ZETA3[d])
        lo = L if p <= 2 else (L * p / (2 * (p - 1)) if p < math.inf else L / 2)
        T = coeffs_to_tensor(bx, d, 3)
        Sj, leg, Tcorr = site_entropies(T, d, 3, p)
        pairs = pair_entropies(T, d, 3, p)
        row = {"p": "inf" if p == math.inf else p, "upper": min(best, 3.0, m2 + 1.0), "best_found": best,
               "best_start": bname, "lower": min(lo, best), "candidate_pair_plus_single": m2 + 1.0,
               "b3_lo": max(0.0, 1 - min(best, 3.0, m2 + 1) / 3), "b3_hi": max(0.0, 1 - min(lo, best) / 3),
               "b2_numerical": 1 - m2 / 2,
               "best_site_entropies": Sj, "best_pair_entropies": {f"{i}{j}": v for (i, j), v in pairs.items()},
               "best_T": Tcorr, "schmidt_top_best": [float(v) for v in schmidt_probs(T, d, 3)[:6]],
               "values_by_start": {nm: v for v, nm, _ in finals if not nm.startswith("random")},
               "random_best": min(v for v, nm, _ in finals if nm.startswith("random")),
               "n_starts": len(starts), "seed": seed, "seconds": round(time.time() - t0, 1)}
        rows.append(row)
        print(d, row["p"], round(best, 6), bname, "pair+single", round(m2 + 1, 6), "random best",
              round(row["random_best"], 6), row["seconds"], "s", flush=True)
    out = {"question": "three-copy least Renyi cost on (Lambda^2 C^d)^{tensor 3}; per-site binding b_3 = 1 - m_3/3 against b_2",
           "command": "bin/light -- .venv/bin/python -B src/mc-renyi/run_threecopy.py " + str(d),
           "git": REV, "d": d, "status": "upper ends numerical; lower ends proved but weak", "zeta3": ZETA3[d], "rows": rows}
    path = os.path.join(ROOT, "runs", "mc-renyi", f"threecopy_d{d}.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path, flush=True)


if __name__ == "__main__":
    ds = [int(a) for a in sys.argv[1:]] or [3, 4]
    for d in ds:
        run(d, n_random=8 if d == 3 else 5)
