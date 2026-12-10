"""Check the coder's stored ensemble for the shared full-rank draw (al-fast round 2,
runs/al-fast/coder20_u_curve.json, ensemble scratch/al-fast/coder20-best-ensemble.json) against
the input as rebuilt here (src/al-lower benchmark.wishart, seed 20281610): rebuild the mean,
compare in trace norm, recompute the cost, add Winter's modulus. Stores it in our format under
scratch/al-race/upper/shared-d20-r400/ so the race uses it as its upper ensemble.
Command (light job, about 3 GB): bin/light -m 6 -- .venv/bin/python -u runs/al-race/check_shared.py
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper          # noqa: E402

ROOT = upper.ROOT
t0 = time.time()
spec = [s for s in suite.instances(20) if s["name"] == "shared-d20-r400"][0]
st, _ = suite.build(spec)
E = json.load(open(os.path.join(ROOT, "scratch", "al-fast", "coder20-best-ensemble.json")))
if isinstance(E, dict):
    E = E.get("atoms") or E.get("ensemble")
w = np.array([a["weight"] for a in E])
V = np.array([[complex(*x) for x in a["vector"]] for a in E])
del E
chk = upper.check(st, w, V)
run = json.load(open(os.path.join(ROOT, "runs", "al-fast", "coder20_u_curve.json")))
res = dict(U_alfast=run["result"]["U"], time_s=run["result"].get("time_s"), wall_s=None,
           threads=run["metadata"]["threads"], tol=1e-4, num_atoms=len(w),
           source="runs/al-fast/coder20_u_curve.json (the coder's 59-minute adaptive run; not rerun)",
           check_seconds=time.time() - t0, **chk)
wd = os.path.join(ROOT, "scratch", "al-race", "upper", "shared-d20-r400")
os.makedirs(wd, exist_ok=True)
np.savez_compressed(os.path.join(wd, "ensemble.npz"), w=w, V=V)
json.dump(res, open(os.path.join(wd, "upper.json"), "w"), indent=1)
print(json.dumps(res, indent=1))
