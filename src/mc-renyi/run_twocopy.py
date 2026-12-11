"""Run: the two-copy laboratory, m_2(p, d) = min over unit Ψ in V ⊗ V of S_p(A1A2), V = Λ²(C^d).

Question: for d = 3..8 and p on a grid in (0, 6] plus p = ∞ (refined near the trial threshold),
(i) a rigorous interval [lower, upper] for m_2(p, d) and hence for b_2 = 1 - m_2/2:
    upper = min(2, S_p(Ψ_T)), the cost of an explicit vector from its closed form (witness);
    lower = a proved inequality (bounds.py); rows where m_2 is known exactly (p = ∞; d = 3, p <= 4)
    get lower = upper = the exact value.  The floating search never moves an endpoint.
(ii) the least cost found by a numerical search (L-BFGS, seeded random starts + structured
    starts), in its own field, with its residual against the witness,
(iii) the two branches: the final objective values from the product start and the trial
    start, (iv) the overlap of the best vector with the nearest product vector, (v) the stability
    of the product point for finite p > 1: least Hessian eigenvalue on the normal space of its
    orbit (exact formula, hessian.py), a finite difference along it, and random kicks transverse
    to the orbit; (vi) at p = ∞, a family showing the product is *not* a local minimum there.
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
from bounds import lower_bound_two_copies, L_inf, exact_two_copies
from hessian import hessian_matrices, hessian_Sp, fd_hessian_check, orbit_tangent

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


def pinf_family(d, t):
    """S_∞ of (e01⊗e01 + t e02⊗e02 + t e12⊗e12)/√(1+2t²): below 2 for every t > 0 (node, Statement 9)."""
    T = product([singlet_pair(d, 0, 1)] * 2) + t * product([singlet_pair(d, 0, 2)] * 2) \
        + t * product([singlet_pair(d, 1, 2)] * 2)
    return renyi(schmidt_probs(T, d, 2), math.inf)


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
    O = orbit_tangent(x_prod, d)                     # orbit directions at the product point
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
        trial_val = trial_cost_closed(d, p)
        up, witness = (2.0, "product") if 2.0 <= trial_val else (trial_val, "trial")
        ex = exact_two_copies(d, p)
        if ex is not None:
            lo, which, up = ex, "exact", ex
        else:
            lo, which = lower_bound_two_copies(d, p, ZETA2[d])
        if best < lo - 1e-9:
            raise AssertionError(f"search value {best} below the proved bound {lo} at d={d}, p={p}")
        row = {"p": "inf" if p == math.inf else p,
               "upper": up, "upper_witness": witness, "lower": lo, "lower_kind": which,
               "exact": ex is not None,
               "best_found": best, "best_start": bname, "search_minus_upper": best - up,
               "trial_closed": trial_val, "product": 2.0,
               "b2_lo": 1 - up / 2, "b2_hi": 1 - lo / 2,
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
            # local check: random perturbations of size 1e-2, transverse to the orbit, raise the cost
            c = rng_fd.standard_normal((8, len(AB[2])))
            incs = []
            for ci in c:
                Xr = ci @ AB[2]
                Xr -= O @ (O.T @ Xr)
                Xr /= np.linalg.norm(Xr)
                xx = (x_prod + 1e-2 * Xr) / math.sqrt(1 + 1e-4)
                incs.append(cost_of_x(xx, d, 2, p) - 2.0)
            row["min_increase_random_1e-2"] = float(min(incs))
        else:
            row["hess_min_normal"] = None
            row["hess_note"] = ("p <= 1: along a fixed unit normal, Schmidt weight opens at quadratic order "
                                "and the entropy increase dominates a quadratic; no finite Hessian; strict local minimum by the k-th moment argument") \
                if p != math.inf else "p = inf: NOT a local minimum (see pinf_instability)"
        row["seconds"] = round(time.time() - t0, 1)
        rows.append(row)
        print(d, row["p"], round(best, 6), bname, round(trial_val, 6), "lo", round(row["lower"], 4),
              "ovl", round(row["overlap_best_nearest_product"], 4), row["seconds"], "s", flush=True)
    # best vectors at a few points, for the explainer: a fresh minimisation started at the analytic
    # candidate (trial vector if it is cheaper than 2, else the product), not the winning iterate
    keep = {}
    for p in (2.0, 4.0, 6.0, math.inf):
        v, x = minimise(d, 2, p, x_trial if trial_cost_closed(d, p) < 2 else x_prod)
        k2 = k * k
        keep["inf" if p == math.inf else str(p)] = {"cost": v, "re": [float(a) for a in x[:k2]],
                                                    "im": [float(a) for a in x[k2:]]}
    # thresholds read off the grid
    finite = [r for r in rows if r["p"] != "inf"]
    first_bind = next((r["p"] for r in finite if r["upper"] < 2), None)
    out = {"question": "two-copy least Renyi cost on (Lambda^2 C^d)^{tensor 2}; binding b_2 = 1 - m_2/2",
           "command": "bin/light -- .venv/bin/python -B src/mc-renyi/run_twocopy.py " + str(d),
           "git": REV, "d": d, "k": k, "status": ("lower and upper are floating-point evaluations of proved bounds: upper = closed-form cost of an explicit vector (upper_witness), lower = proved "
                      "inequality (lower_kind) or the exact value (exact = true); best_found is a floating search result and is never "
                      "used for an endpoint"),
           "basis": "coefficients C[i,j] in the basis e_i (x) e_j of V (x) V, e_ab = (|ab>-|ba>)/sqrt2, pairs a<b in lexicographic order",
           "trial_threshold_closed": pT, "first_grid_p_with_binding_witness": first_bind,
           "stability": ("finite p: the product point is a strict local minimum modulo its orbit for every finite p (proved); "
                         "for 1 < p < inf its least normal Hessian eigenvalue is p/((p-1) ln 2). "
                         "p = inf: it is NOT a local minimum (pinf_instability)"),
           "pinf_instability": {"family": "(e01 x e01 + t e02 x e02 + t e12 x e12)/sqrt(1+2t^2)",
                                "t": [0.1, 0.03, 0.01, 0.001],
                                "S_inf": [pinf_family(d, t) for t in (0.1, 0.03, 0.01, 0.001)]},
           "best_vectors_note": ("re, im: flat lists of length k*k, reshaped row-major to the k x k coefficient matrix C[i, j] "
                                 "in the basis e_i (x) e_j; each vector comes from a fresh minimisation started at the analytic "
                                 "candidate (trial vector if S_p(trial) < 2, else the product), not from the winning search iterate"),
           "L_inf": L_inf(d), "zeta2": ZETA2[d], "rows": rows, "best_vectors": keep}
    path = os.path.join(ROOT, "runs", "mc-renyi", f"twocopy_d{d}.json")
    json.dump(out, open(path, "w"), indent=1)
    print("wrote", path, flush=True)


if __name__ == "__main__":
    ds = [int(a) for a in sys.argv[1:]] or [3, 4, 5, 6, 7, 8]
    for d in ds:
        run(d, n_random=10 if d <= 6 else 5)
