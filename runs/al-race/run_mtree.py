"""Question (advisor, after nodes/al-lower.md Statement 11): how many leaves does an adaptive tree
on REDUCED MATRICES need for silver and gold on random rank-r states at d = 2, 3, 4, and how does
that compare with the tree on rays (alrace.chart, runs/al-race/growth.jsonl)?
Command (light job): bin/light -- .venv/bin/python -u runs/al-race/run_mtree.py <seconds> d:r ...
Uses the same random states and upper ensembles as run_growth.py. Writes runs/al-race/mtree.jsonl.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper, mtree, race          # noqa: E402
from alrace.core import State                          # noqa: E402

ROOT = upper.ROOT
LOG = os.path.join(ROOT, "runs", "al-race", "mtree.jsonl")
tl = float(sys.argv[1])
for a in sys.argv[2:]:
    d, r = (int(x) for x in a.split(":"))
    name = f"growth-d{d}-r{r}-s0"
    st = State(suite.ginibre(d * d, r, suite._rng(name)), (d, d), name)
    wd = os.path.join(ROOT, "scratch", "al-race", "upper", name)
    if not os.path.exists(os.path.join(wd, "upper.json")):
        upper.run(st, wd, threads=1, tol=1e-5, heavy=False)
    res, w, V = upper.load(wd)
    U = res["U"]
    T = mtree.MarginalTree(st, ensemble=(w, V))
    L, info = T.run(time_limit=tl, target=-0.9e-3)
    trWr = info["trWrho"]

    def first(allow):
        for n, live, glob, t in info["history"]:
            if U - (trWr + glob) <= allow:
                return n, t
        return None, None
    a_g, a_s = max(0.05, 0.02 * U), max(0.2, 0.1 * U)
    rec = dict(name=name, d=d, r=r, time_limit=tl, U=U, L=L, gap=U - L,
               gold=race.gold(L, U), silver=race.silver(L, U), leaves=info["leaves"],
               processed=info["processed"], time=info["time"],
               silver_at=first(a_s)[0], gold_at=first(0.9 * a_g)[0], gap01_at=first(1e-2)[0],
               gap001_at=first(1e-3)[0], gold_t=first(0.9 * a_g)[1],
               history=info["history"][::max(1, len(info["history"]) // 200)])
    with open(LOG, "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(name, f"U={U:.4f} L={L:.4f} gap={U-L:.4f} silver@{rec['silver_at']} gold@{rec['gold_at']} "
          f"processed={rec['processed']} t={rec['time']:.0f}s", flush=True)
