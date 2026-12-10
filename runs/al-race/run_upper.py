"""Question: what upper endpoint U does src/al-fast reach on each instance of the al-race suite,
and how far is the mean of its ensemble from the input?
Command (one heavy job; it wraps each al-fast call in its own 12 GB / 8-thread scope):
    .venv/bin/python -u runs/al-race/run_upper.py 3 5 10 20
Writes scratch/al-race/upper/<instance>/{upper.json, ensemble.npz} (untracked; large) and
runs/al-race/upper.jsonl (one line per instance).
"""
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper  # noqa: E402

ROOT = upper.ROOT
OUT = os.path.join(ROOT, "scratch", "al-race", "upper")
LOG = os.path.join(ROOT, "runs", "al-race", "upper.jsonl")
rev = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True,
                     text=True).stdout.strip()

for d in [int(x) for x in sys.argv[1:]]:
    for spec in suite.instances(d):
        wd = os.path.join(OUT, spec["name"])
        if os.path.exists(os.path.join(wd, "upper.json")):
            continue
        st, exact = suite.build(spec)
        t0 = time.time()
        try:
            res = upper.run(st, wd, threads=8, tol=1e-4)
        except Exception as e:  # record and go on
            res = dict(error=str(e)[:500])
        res.update(name=spec["name"], d=d, cls=spec["cls"], exact=exact, git=rev,
                   wall_total=time.time() - t0)
        with open(LOG, "a") as f:
            f.write(json.dumps(res) + "\n")
        print(spec["name"], res.get("U"), res.get("mean_trace_distance"), res.get("wall_s"),
              flush=True)
