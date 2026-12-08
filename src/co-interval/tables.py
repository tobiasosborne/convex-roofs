"""co-interval / tables.py -- interval widths on random 2×3 and 3×3 states.

Question.  How wide are the certified intervals of roof_interval (linear entropy
f = 1 - Tr σ_A^2, a degree-2 polynomial cost) and formation_interval (E_F, bits) on twenty
Hilbert--Schmidt random states of full rank of each size, as a function of the level N and of
the number of rays n, and where does the time go?

Law of the states: ρ = G G†/Tr(G G†), G a d×d matrix of independent standard complex Gaussians,
numpy default_rng(seed), seed = 1000·d + i, i = 0..19 (interval.random_state).
Rays: seeded (seed 0) invariant-measure rays, half replaced by products of invariant rays of A and
B (interval.random_rays), plus the eigenvectors of ρ.  co-grid's certified net is attempted first
and refuses every state (h^2 < λ_min is out of reach), so the upper bound comes from co-grid's LP
and exact repair on the ray set; there is no grid lower bound.

Each number is re-proved by interval_certify.py (independent of co-level and co-grid):
a level value is certified when its field W passes the PSD proof; an upper value when the
ensemble's exact mean and its rigorous cost bound pass.  The CSV says which.

Command (one size per process, run both):
  bin/light -m 6 -- .venv/bin/python src/co-interval/tables.py --size 2x3
  bin/light -m 6 -- .venv/bin/python src/co-interval/tables.py --size 3x3
  .venv/bin/python src/co-interval/tables.py --summary
Output: runs/co-interval/raw_<size>.csv, runs/co-interval/widths.csv, runs/co-interval/README.md
(sidecar with parameters, versions and git revision).
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import interval as I  # noqa: E402

RUNS = HERE.parent.parent / "runs" / "co-interval"
# {parameter: number of states (the first ones) on which it is run}
CONFIG = {
    "2x3": dict(dA=2, dB=3, levels_pol={2: 20, 3: 20, 4: 5}, levels_S={2: 20, 3: 20, 4: 3},
                rays={100: 20, 1000: 20, 10000: 20}, refine={1000: 3}),
    "3x3": dict(dA=3, dB=3, levels_pol={2: 20, 3: 5}, levels_S={2: 20, 3: 3},
                rays={100: 20, 1000: 20, 10000: 5}, refine={}),
}
LEVEL_METHOD = "eig"     # co-level's spectral method: same bounds, ~4x faster than its SDP here
N_STATES = 20
FIELDS = ["cost", "size", "seed", "side", "param", "value", "certified_here", "certified_sibling",
          "source", "seconds", "extra"]


def run_size(size, n_states, refine_n):
    cfg = CONFIG[size]
    dA, dB = cfg["dA"], cfg["dB"]
    d = dA * dB
    out = RUNS / f"raw_{size}.csv"
    RUNS.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, FIELDS)
        w.writeheader()
        for i in range(n_states):
            seed = 1000 * d + i
            rho = I.random_state(d, seed)
            lmin = float(np.linalg.eigvalsh(rho)[0])
            for cost_name in ("linear_entropy", "formation"):
                if cost_name == "linear_entropy":
                    cost = I.linear_entropy_cost(dA, dB)
                    call = lambda bud: I.roof_interval(cost, rho, budget=bud)          # noqa: E731
                    levels = [N for N, m in cfg["levels_pol"].items() if i < m]
                else:
                    call = lambda bud: I.formation_interval(rho, dA, dB, budget=bud)    # noqa: E731
                    levels = [N for N, m in cfg["levels_S"].items() if i < m]
                # lower side: one level at a time (times per level)
                for N in levels:
                    t0 = time.time()
                    r = call(dict(levels=(N,), grid="none", level_method=LEVEL_METHOD))
                    dt = time.time() - t0
                    ent = r["levels"][0]
                    chk = ent.get("check", {})
                    w.writerow(dict(cost=cost_name, size=size, seed=seed, side="lower", param=f"N={N}",
                                    value=repr(chk.get("lower", float("nan"))),
                                    certified_here=chk.get("certified", False),
                                    certified_sibling=ent["certified"], source="level",
                                    seconds=f"{dt:.2f}",
                                    extra=json.dumps(dict(co_level=ent["lower"], t_level=round(ent["time"], 2),
                                                          method=ent.get("method"), D=chk.get("D"),
                                                          margin=chk.get("margin"), lambda_min=lmin))))
                    fh.flush()
                # upper side
                plan = [(n, False) for n, m in cfg["rays"].items() if i < m]
                if cost_name == "linear_entropy" and refine_n:
                    plan += [(n, True) for n, m in cfg["refine"].items() if i < m]
                for nn, refine in plan:
                    t0 = time.time()
                    r = call(dict(levels=(), n_rays=nn, grid="auto", refine=refine,
                                  bipartite=(dA, dB)))
                    dt = time.time() - t0
                    g = r["grid"]
                    chk = g.get("check", {})
                    w.writerow(dict(cost=cost_name, size=size, seed=seed, side="upper",
                                    param=f"n={nn}" + ("+refine" if refine else ""),
                                    value=repr(chk.get("upper", float("nan"))),
                                    certified_here=bool(np.isfinite(chk.get("upper", np.inf))),
                                    certified_sibling=g.get("certified"), source=g["mode"],
                                    seconds=f"{dt:.2f}",
                                    extra=json.dumps(dict(co_grid=g.get("upper"), repair_t=g.get("repair_t"),
                                                          repair_t_here=chk.get("t"), exact_mean=chk.get("exact_mean"), times=g.get("times"),
                                                          refine_new=g.get("refine_new"),
                                                          net_refusal=(g.get("net_refusal") or "")[:80]))))
                    fh.flush()
            print(size, i, "done", flush=True)


def summary():
    rows = []
    for size in CONFIG:
        p = RUNS / f"raw_{size}.csv"
        if p.exists():
            rows += list(csv.DictReader(open(p)))
    out = []
    for cost in ("linear_entropy", "formation"):
        for size in CONFIG:
            R = [r for r in rows if r["cost"] == cost and r["size"] == size]
            if not R:
                continue
            seeds = sorted({r["seed"] for r in R})
            lows = sorted({r["param"] for r in R if r["side"] == "lower"}, key=lambda s: int(s[2:]))
            ups = sorted({r["param"] for r in R if r["side"] == "upper"}, key=lambda s: (int(s[2:].split("+")[0]), s))
            val = {(r["seed"], r["side"], r["param"]): (float(r["value"]), r["certified_here"] == "True", float(r["seconds"]))
                   for r in R}
            for lp in lows:
                for up in ups:
                    ws, allcert, lv, uv = [], True, [], []
                    for s in seeds:
                        if (s, "lower", lp) not in val or (s, "upper", up) not in val:
                            continue
                        L, cl, _ = val[(s, "lower", lp)]
                        U, cu, _ = val[(s, "upper", up)]
                        if cost == "formation":
                            L = max(L, 0.0)          # E_F ≥ 0 is the trivial certified lower bound
                        ws.append(U - L); lv.append(L); uv.append(U)
                        allcert &= cl and cu
                    if not ws:
                        continue
                    out.append(dict(cost=cost, size=size, level=lp, rays=up, n_states=len(ws),
                                    width_median=f"{statistics.median(ws):.4g}", width_min=f"{min(ws):.4g}",
                                    width_max=f"{max(ws):.4g}", lower_median=f"{statistics.median(lv):.4g}",
                                    upper_median=f"{statistics.median(uv):.4g}",
                                    all_certified=allcert))
            # time per item
            for side, params in (("lower", lows), ("upper", ups)):
                for p_ in params:
                    ts = [val[(s, side, p_)][2] for s in seeds if (s, side, p_) in val]
                    out.append(dict(cost=cost, size=size, level=p_ if side == "lower" else "",
                                    rays=p_ if side == "upper" else "", n_states=len(ts),
                                    width_median="", width_min="", width_max="",
                                    lower_median="", upper_median="",
                                    all_certified=f"time median {statistics.median(ts):.2f}s max {max(ts):.2f}s"))
    with open(RUNS / "widths.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    print(f"wrote {RUNS / 'widths.csv'} ({len(out)} rows)")


def sidecar(args):
    rev = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                         cwd=HERE.parent.parent).stdout.strip()
    import cvxpy, scipy  # noqa: E401
    meta = dict(command=" ".join(sys.argv), git=rev, numpy=np.__version__, scipy=scipy.__version__,
                cvxpy=cvxpy.__version__, config=CONFIG, n_states=args.states,
                state_law="Hilbert-Schmidt, full rank: G G^dag / Tr, G complex Ginibre d×d, "
                          "numpy default_rng(1000 d + i)",
                rays="interval.random_rays(d, n, seed=0, bipartite=(dA, dB)) + eigenvectors of rho",
                date=time.strftime("%Y-%m-%d %H:%M"))
    (RUNS / f"meta_{args.size}.json").write_text(json.dumps(meta, indent=1, default=str))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", choices=list(CONFIG))
    ap.add_argument("--states", type=int, default=N_STATES)
    ap.add_argument("--no-refine", action="store_true")
    ap.add_argument("--summary", action="store_true")
    a = ap.parse_args()
    if a.summary:
        summary()
    else:
        RUNS.mkdir(parents=True, exist_ok=True)
        sidecar(a)
        run_size(a.size, a.states, not a.no_refine)
        summary()
