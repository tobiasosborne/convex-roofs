"""Question: with a long budget, how far does the ray-chart branch and bound (alrace.chart) get on
suite instances of small rank, where the 20-second race stops early?
Command (light job): bin/light -- .venv/bin/python -u runs/al-race/run_chart_long.py <seconds> <instance> ...
Writes runs/al-race/chart-long.jsonl; make_tables.py merges a larger proved L into the race table.
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper, chart, race          # noqa: E402

ROOT = upper.ROOT
LOG = os.path.join(ROOT, "runs", "al-race", "chart-long.jsonl")
tl = float(sys.argv[1])
for name in sys.argv[2:]:
    d = int(name.split("-d")[1].split("-")[0])
    spec = [s for s in suite.instances(d) if s["name"] == name][0]
    st, exact = suite.build(spec)
    res, w, V = upper.load(os.path.join(ROOT, "scratch", "al-race", "upper", name))
    U = res["U"]
    r = chart.chart_bnb(st, ensemble=(w, V), time_limit=tl, tol=1e-5,
                        target=-0.5 * 1e-3)
    rec = dict(name=name, d=d, U=U, exact=exact, L=r.value, gap=U - r.value,
               gold=race.gold(r.value, U), silver=race.silver(r.value, U), time_limit=tl,
               **{k: r.record[k] for k in ("rank", "e_low", "e_up", "boxes", "processed", "time")},
               violation=bool(r.value > U + 1e-9 or (exact is not None and r.value > exact + 1e-9)))
    with open(LOG, "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(name, f"U={U:.4f} L={r.value:.4f} gap={U - r.value:.4f} boxes={rec['processed']} "
          f"t={rec['time']:.0f}s", flush=True)
