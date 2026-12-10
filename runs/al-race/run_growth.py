"""Question: how many boxes does the ray-chart branch and bound (alrace.chart) need to bring a
random rank-r state at d x d to silver and to gold, as d and r grow?
Command (light job): bin/light -- .venv/bin/python -u runs/al-race/run_growth.py <time_limit> [d:r ...]
Upper endpoint and witness from src/al-fast (1 thread, no scope: these are d <= 6 instances).
Writes runs/al-race/growth.jsonl (one line per (d, r, seed)).
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper, chart, race          # noqa: E402
from alrace.core import State                          # noqa: E402

ROOT = upper.ROOT
LOG = os.path.join(ROOT, "runs", "al-race", "growth.jsonl")
tl = float(sys.argv[1])
cases = [tuple(int(x) for x in a.split(":")) for a in sys.argv[2:]]
done = set()
if os.path.exists(LOG):
    for line in open(LOG):
        j = json.loads(line); done.add((j["d"], j["r"], j["seed"], j["time_limit"]))
for d, r, *sd in cases:
    seed = sd[0] if sd else 0
    if (d, r, seed, tl) in done:
        continue
    name = f"growth-d{d}-r{r}-s{seed}"
    rng = suite._rng(name)
    st = State(suite.ginibre(d * d, r, rng), (d, d), name)
    wd = os.path.join(ROOT, "scratch", "al-race", "upper", name)
    if not os.path.exists(os.path.join(wd, "upper.json")):
        upper.run(st, wd, threads=1, tol=1e-5, heavy=False)
    res, w, V = upper.load(wd)
    U = res["U"]
    a_gold = max(0.05, 0.02 * U); a_silver = max(0.2, 0.1 * U)
    t0 = time.time()
    B = chart.RayBnB(st, ensemble=(w, V))
    seeds = np.asarray(V) @ B.Vr.conj()
    L, info = B.run(time_limit=tl, tol=1e-5, seeds=seeds, target=-0.9e-3)
    trWr = info["trWrho"]
    def first(a):            # boxes processed when L first within allowance a of U
        for n, glob, up, t in info["history"]:
            if U - (trWr + glob) <= a:
                return n, t
        return None, None
    ns, ts = first(a_silver); ng, tg = first(0.9 * a_gold)
    n2, t2 = first(1e-2); n3, t3 = first(1e-3)
    out = dict(name=name, d=d, r=r, seed=seed, time_limit=tl, U=U, L=L, gap=U - L,
               gold=race.gold(L, U), silver=race.silver(L, U), trWrho=trWr,
               e_low=info["e_low"], e_up=info["e_up"], processed=info["processed"],
               boxes=info["boxes"], time=info["time"], silver_at=ns, silver_t=ts,
               gold_at=ng, gold_t=tg, gap01_at=n2, gap01_t=t2, gap001_at=n3, gap001_t=t3, mean_trace_distance=res.get("mean_trace_distance"),
               history=[h for i, h in enumerate(info["history"]) if i % 10 == 0][-200:])
    with open(LOG, "a") as f:
        f.write(json.dumps(out) + "\n")
    print(name, f"U={U:.4f} L={L:.4f} gap={U-L:.4f} silver@{ns} gold@{ng} boxes={info['processed']} t={info['time']:.0f}s",
          flush=True)
