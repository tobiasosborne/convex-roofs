"""Run: the two-copy laboratory, m_2(p, d) = min over unit Ψ in V ⊗ V of S_p(A1A2), V = Λ²(C^d).

Question: for d = 3..8 and p on a grid in (0, 6] plus p = ∞ (refined near the trial threshold),
(i) the least cost found (upper end, numerical: L-BFGS, seeded random starts + structured starts),
(ii) a proved lower end (bounds.py: the exact p = ∞ value, the PPT purity bound, Hölder),
(iii) the binding b_2 = 1 - m_2/2 as an interval, (iv) the two branches: the local minimum reached
from the product start and from the trial start, (v) the overlap of the best vector with the
nearest product vector, (vi) the stability of the product point: smallest Hessian eigenvalue on
the normal space of the orbit (exact formula, hessian.py) and a finite-difference check.
Command (repository root):
  bin/light -- .venv/bin/python -B src/mc-renyi/run_twocopy.py [d ...]
Output: runs/mc-renyi/twocopy_d<d>.json (one file per d)
"""
import json, math, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from scipy.optimize import brentq
from core import (trial_vector, trial_cost_closed, product, singlet_pair, schmidt_probs, renyi,
                  site_entropies, to_tensor)
from search import minimise, tensor_to_x, coeffs_to_tensor, cost_of_x
from bounds import lower_bound_two_copies, L_inf
from hessian import hessian_matrices, hessian_Sp, fd_hessian_check

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REV = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
ZETA2 = {r["d"]: r["zeta_float"] for r in json.load(open(os.path.join(ROOT, "runs/mc-renyi/ppt_lp.json")))["certificates"] if r["n"] == 2}


def trial_threshold(d):
    return brentq(lambda p: trial_cost_closed(d, p) - 2.0, 1.0001, 500.0, xtol=1e-13)


def overlap_nearest_product(x, d):
    """max |<φ1⊗φ2|Ψ>|² over unit φ1, φ2 in V: the largest squared singular value of the k×k
    coefficient matrix C.  For the product of minimisers it is 1; for the trial vector 1/k."""
    k = d * (d - 1) // 2
    m = k * k
    C = (x[:m] + 1j * x[m:]).reshape(k, k)
    s = np.linalg.svd(C / np.linalg.norm(C), compute_uv=False)
    return float(s[0] ** 2)


def run(d, n_random, seed0=20261211):
    k = d * (d - 1) // 2
    pT = trial_threshold(d)
    base = [round(0.25 * i, 4) for i in range(1, 25)]
    refine = [round(pT + 0.025 * j, 4) for j in range(-12, 13)]
    grid = sorted(set(base + [p for p in refine if p > 0])) + [math.inf]
    prodT = product([singlet_pair(d), singlet_pair(d)])
    trialT = trial_vector(d)
    x_prod = tensor_to_x(prodT, d, 2)
    x_trial = tensor_to_x(trialT, d, 2)
    AB = hessian_matrices(d)
    rng_fd = np.random.default_rng(seed0 + 7 * d)
    rows = []
    for ip, p in enumerate(grid):
        t0 = time.time()
        seed = seed0 + 1000 * d + ip
        rng = np.random.default_rng(seed)
        starts = [("product", x_prod), ("trial", x_trial)]
        for th in (math.pi / 8, math.pi / 4, 3 * math.pi / 8):
            x = math.cos(th) * x_prod + math.sin(th) * x_trial
            starts.append((f"blend{th:.3f}", x / np.linalg.norm(x)))
        for name, xb in (("product+noise", x_prod), ("trial+noise", x_trial)):
            x = xb + 0.3 * rng.standard_normal(len(xb)) / math.sqrt(len(xb))
            starts.append((name, x / np.linalg.norm(x)))
        for r in range(n_random):
            x = rng.standard_normal(2 * k * k)
            starts.append((f"random{r}", x / np.linalg.norm(x)))
        finals = []
        for name, x0 in starts:
            v, x = minimise(d, 2, p, x0, maxiter=4000)
            finals.append((v, name, x))
        finals.sort(key=lambda t: t[0])
        best, bname, bx = finals[0]
        branch = {nm: v for v, nm, _ in finals if nm in ("product", "trial")}
        lo, which = lower_bound_two_copies(d, p, ZETA2[d])
        trial_val = trial_cost_closed(d, p)
        up = min(best, 2.0, trial_val)
        row = {"p": "inf" if p == math.inf else p,
               "upper": up, "best_found": best, "best_start": bname,
               "lower": min(lo, up), "lower_kind": which,
               "trial_closed": trial_val, "product": 2.0,
               "b2_lo": max(0.0, 1 - up / 2), "b2_hi": max(0.0, 1 - min(lo, up) / 2),
               "branch_product_start": branch.get("product"), "branch_trial_start": branch.get("trial"),
               "n_starts": len(starts), "n_within_1e-6_of_best": sum(1 for v, _, _ in finals if v - best < 1e-6),
               "overlap_best_nearest_product": overlap_nearest_product(bx, d),
               "schmidt_top_best": [float(v) for v in schmidt_probs(coeffs_to_tensor(bx, d, 2), d, 2)[:6]],
               "seed": seed}
        if p != math.inf and p > 1:
            H = hessian_Sp(d, p, AB)
            w, U = np.linalg.eigh(H)
            nz = w > 1e-9
            row["hess_min_normal"] = float(w[nz].min())
            row["hess_min_normal_closed"] = p / ((p - 1) * math.log(2))
            row["hess_zero_modes"] = int((~nz).sum())
            row["hess_min_all"] = float(w.min())
            X = U[:, np.argmax(nz)] @ AB[2]          # eigenvector of the least normal eigenvalue
            row["hess_fd_along_min"] = fd_hessian_check(d, p, X / np.linalg.norm(X), h=1e-3)
            # local check: random normal perturbations of size 1e-2 raise the cost
            c = rng_fd.standard_normal((8, len(AB[2])))
            incs = []
            for ci in c:
                Xr = ci @ AB[2]
                Xr /= np.linalg.norm(Xr)
                xx = (x_prod + 1e-2 * Xr) / math.sqrt(1 + 1e-4)
                incs.append(cost_of_x(xx, d, 2, p) - 2.0)
            row["min_increase_random_1e-2"] = float(min(incs))
        else:
            row["hess_min_normal"] = None
            row["hess_note"] = ("p <= 1: directions that add Schmidt components raise the cost faster than "
                                "any quadratic; no finite Hessian") if p != math.inf else "p = inf: not smooth"
        row["seconds"] = round(time.time() - t0, 1)
        rows.append(row)
        print(d, row["p"], round(best, 6), bname, round(trial_val, 6), "lo", round(row["lower"], 4),
              "ovl", round(row["overlap_best_nearest_product"], 4), row["seconds"], "s", flush=True)
    # best vectors at a few points, for the explainer
    keep = {}
    for p in (2.0, 4.0, 6.0, math.inf):
        v, x = minimise(d, 2, p, x_trial if trial_cost_closed(d, p) < 2 else x_prod)
        k2 = k * k
        keep["inf" if p == math.inf else str(p)] = {"cost": v, "re": [float(a) for a in x[:k2]],
                                                    "im": [float(a) for a in x[k2:]]}
    # thresholds read off the grid
    finite = [r for r in rows if r["p"] != "inf"]
    first_bind = next((r["p"] for r in finite if r["best_found"] < 2 - 1e-9), None)
    out = {"question": "two-copy least Renyi cost on (Lambda^2 C^d)^{tensor 2}; binding b_2 = 1 - m_2/2",
           "command": "bin/light -- .venv/bin/python -B src/mc-renyi/run_twocopy.py " + str(d),
           "git": REV, "d": d, "k": k, "status": "upper ends numerical (costs of explicit vectors); lower ends proved (see lower_kind)",
           "basis": "coefficients C[i,j] in the basis e_i (x) e_j of V (x) V, e_ab = (|ab>-|ba>)/sqrt2, pairs a<b in lexicographic order",
           "trial_threshold_closed": pT, "first_grid_p_with_binding_found": first_bind,
           "stability_threshold": "none: the product point is a strict local minimum (mod its orbit) for every p > 1; smallest normal Hessian eigenvalue p/((p-1) ln 2)",
           "L_inf": L_inf(d), "zeta2": ZETA2[d], "rows": rows, "best_vectors": keep}
    path = os.path.join(ROOT, "runs", "mc-renyi", f"twocopy_d{d}.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path, flush=True)


if __name__ == "__main__":
    ds = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6, 7, 8]
    for d in ds:
        run(d, n_random=10 if d <= 6 else 5)
