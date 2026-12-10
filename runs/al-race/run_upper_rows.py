"""Question: on random states, does the upper endpoint U of al-fast settle as the initial number of
atoms (--m, default 2r) grows? (Advisor, after nodes/al-lower.md: 800 rows instead of 400
lowered U on a full-rank d = 20 draw from 1.125 to 0.734.)
Command (one heavy job; each al-fast call runs in its own 12 GB / 8-thread scope):
    .venv/bin/python -u runs/al-race/run_upper_rows.py <instance>:<m>,<m>,... ...
Writes scratch/al-race/upper-rows/<instance>-m<m>/ and runs/al-race/upper-rows.jsonl.
"""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper          # noqa: E402

ROOT = upper.ROOT
LOG = os.path.join(ROOT, "runs", "al-race", "upper-rows.jsonl")
done = set()
if os.path.exists(LOG):
    done = {(json.loads(l)["name"], json.loads(l)["m"]) for l in open(LOG)}
for arg in sys.argv[1:]:
    name, ms = arg.split(":")
    d = int(name.split("-d")[1].split("-")[0])
    spec = [s for s in suite.instances(d) if s["name"] == name][0]
    st, exact = suite.build(spec)
    for m in [int(x) for x in ms.split(",")]:
        if (name, m) in done:
            continue
        wd = os.path.join(ROOT, "scratch", "al-race", "upper-rows", f"{name}-m{m}")
        t0 = time.time()
        try:
            res = upper.run(st, wd, threads=8, tol=1e-4, extra=["--m", str(m), "--max-iters", "500"])
        except Exception as e:
            res = dict(error=str(e)[:500])
        res.update(name=name, d=d, m=m, wall_total=time.time() - t0)
        with open(LOG, "a") as f:
            f.write(json.dumps(res) + "\n")
        print(name, m, res.get("U"), res.get("num_atoms"), res.get("wall_s"), flush=True)
