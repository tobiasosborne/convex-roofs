"""Question: for each suite instance, how much of the gap U - L must any lower bound of a given
family leave open at the atoms of the upper ensemble ("loss at the atoms",
explore/lower-bounds/advisor-atom-loss.md)? Recomputes the floors with the current
alrace.floors (the race runs at d = 3, 5, 10 used an earlier version of the K-region floor).
Command (light job): bin/light -- .venv/bin/python -u runs/al-race/run_floors.py 3 5 10 20
Writes runs/al-race/floors-d<d>.jsonl.
"""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper, floors          # noqa: E402

ROOT = upper.ROOT
for d in [int(x) for x in sys.argv[1:]]:
    out = os.path.join(ROOT, "runs", "al-race", f"floors-d{d}.jsonl")
    done = {json.loads(l)["name"] for l in open(out)} if os.path.exists(out) else set()
    for spec in suite.instances(d):
        if spec["name"] in done:
            continue
        up = upper.load(os.path.join(ROOT, "scratch", "al-race", "upper", spec["name"]))
        if up is None:
            continue
        t0 = time.time()
        f = floors.floors(up[1], up[2], d, d)
        rec = dict(name=spec["name"], cls=spec["cls"], d=d, U_upper=up[0]["U"], time=time.time() - t0,
                   **f)
        with open(out, "a") as fh:
            fh.write(json.dumps(rec, default=lambda o: o.tolist() if hasattr(o, "tolist") else
                                str(o)) + "\n")
        print(spec["name"], {k: (round(v, 4) if isinstance(v, float) else v) for k, v in f.items()},
              flush=True)
