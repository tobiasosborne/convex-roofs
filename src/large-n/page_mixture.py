"""Two saddles and nothing else? (explore/large-n, prediction 1, finite-size form).

Question: on the house example, is the least coherence C(Γ) over bosonic blocks with one-particle
state ρ^{⊗n} (runs/large-n/page_house.json) reached, up to a small amount per block, by mixing
the two explicit sources (the formation condensate Γ_F and the random-phase gas Γ_R)?  Mixing
two blocks gains at most one bit per block, C(λΓ1 + (1-λ)Γ2) ≥ λC(Γ1) + (1-λ)C(Γ2) - h2(λ), so
"two saddles, no third" predicts: optimum ≥ min(C(Γ_F), C(Γ_R)) - O(1) bits, and best mixture ≈ optimum.
Also recorded: the excess over nN·d of the optimum and of each source, and their ratio.

Exact command:  bin/light -- .venv/bin/python src/large-n/page_mixture.py
Reads runs/large-n/page_house.json; writes runs/large-n/page_mixture.json.  Numerical (bounded
scalar minimisation in λ, xatol 1e-10).
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import sys

from scipy.optimize import minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import page_house as PH  # noqa: E402


def main():
    src = os.path.join(HERE, "..", "..", "runs", "large-n", "page_house.json")
    data = json.load(open(src))
    x, z = data["x"], data["z"]
    rho = PH.house_state(x, z)
    rows = []
    for r in data["rows"]:
        n, N = r["n"], r["N"]
        if r["fock_dim"] > 900 or N == 1:
            continue
        P = PH.Problem(rho, n, N)
        GF, GR = P.formation_source(x, z), P.random_phase_source()
        f = lambda lam: P.coherence(lam * GF + (1 - lam) * GR)
        res = minimize_scalar(f, bounds=(0, 1), method="bounded", options={"xatol": 1e-10})
        cF, cR = f(1.0), f(0.0)
        best = min(res.fun, cF, cR)
        opt = r["q_opt_per_use"] * n * N
        row = {"n": n, "N": N, "C_formation": cF, "C_random_phase": cR, "best_mixture": best,
               "best_lambda": float(res.x), "C_opt": opt,
               "mixture_minus_opt_bits_per_block": best - opt,
               "min_source_minus_opt_bits_per_block": min(cF, cR) - opt,
               "excess_over_Nnd_opt": opt - N * n * data["d"],
               "excess_formation": cF - N * n * data["d"],
               "excess_random_phase": cR - N * n * data["d"],
               "excess_ratio_opt_over_min_source": (opt - N * n * data["d"]) / (min(cF, cR) - N * n * data["d"]),
               "log2_N_factorial": math.log2(math.factorial(N)),
               "nN_times_F_minus_d": n * N * (data["E_C"] - data["d"])}
        rows.append(row)
        print({k: round(v, 5) if isinstance(v, float) else v for k, v in row.items()}, flush=True)
    out = {"question": __doc__.split("\n\n")[1], "source": "runs/large-n/page_house.json",
           "command": "bin/light -- .venv/bin/python src/large-n/page_mixture.py",
           "commit": subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                                    cwd=HERE).stdout.strip(), "x": x, "z": z, "rows": rows}
    json.dump(out, open(os.path.join(HERE, "..", "..", "runs", "large-n", "page_mixture.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
