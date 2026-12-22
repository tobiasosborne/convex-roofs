"""Question: what validated interval [L, U] does the raced portfolio give on each instance of the
al-race suite, which member gives L, how long each member takes, and what floor the loss at the
atoms puts under each family of entropy minorants?
Command (light job; U must have been computed by run_upper.py first):
    bin/light -m 6 -- .venv/bin/python -u runs/al-race/run_race.py <time_limit_s> <d> [<d> ...]
Writes runs/al-race/race-d<d>.jsonl (one JSON line per instance; environment: TAG names the file, ONLY filters
instances, HEAVY is the budget of the al-copies members, ENS the directory of the ensembles) with git revision and seeds
(the instance seed is a hash of its name; see src/al-race/alrace/suite.py).
"""
import json
import os
import subprocess
import sys
import time
import traceback

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, race, upper, floors, rankone  # noqa: E402

ROOT = upper.ROOT
rev = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True,
                     text=True).stdout.strip()
TL = float(sys.argv[1])
only = os.environ.get("ONLY")
ENS = os.environ.get("ENS", os.path.join(ROOT, "scratch", "al-race"))   # directory of upper/ and upper-adaptive/
HEAVY = float(os.environ.get("HEAVY", "0"))      # budget of the al-copies members, seconds

for d in [int(x) for x in sys.argv[2:]]:
    out = os.path.join(ROOT, "runs", "al-race", f"race{os.environ.get('TAG', '')}-d{d}.jsonl")
    done = set()
    if os.path.exists(out):
        done = {json.loads(l)["name"] for l in open(out)}
    for spec in suite.instances(d):
        if spec["name"] in done or (only and not any(o in spec["name"] for o in only.split(","))):
            continue
        st, exact = suite.build(spec)
        # the checked ensemble with the lowest U: the first pass (upper/), the adaptive
        # al-fast round-2 run (upper-adaptive/), or the coder's stored run (upper/shared-*)
        ups = []
        for sub in ("upper", "upper-adaptive"):
            u = upper.load(os.path.join(ENS, sub, spec["name"]))
            if u:
                ups.append((u[0]["U"], sub, u))
        up = min(ups, key=lambda t: t[0])[2] if ups else None
        U = up[0]["U"] if up else None
        U_src = min(ups, key=lambda t: t[0])[1] if ups else None
        wn = rankone.white_noise_upper(st) if HEAVY > 0 else None
        if wn is not None and (U is None or wn["U"] < U):
            U, U_src = wn["U"], "twirled preparation (al-copies Statement 9 upper)"
        rec = dict(name=spec["name"], cls=spec["cls"], d=d, exact=exact, U=U, U_source=U_src, git=rev,
                   time_limit=TL, heavy_time=HEAVY)
        if wn is not None:
            rec["white_noise_upper"] = wn
        if up:
            rec["upper"] = {k: up[0].get(k) for k in ("U", "U_alfast", "U_recomputed", "mean_trace_distance",
                                                      "winter_allowance", "wall_s", "num_atoms")}
        try:
            r = race.race(st, U=U, time_limit=TL, ensemble=(up[1], up[2]) if up else None,
                          heavy_time=HEAVY)
            rec.update(L=r["L"], by=r["by"], members=r["members"], times=r["times"],
                       history=r["history"], presolve=r["presolve"], rank=r["rank"],
                       total_time=r["total_time"], record=r["record"], heavy=r.get("heavy"), errors=r["errors"])
        except Exception:
            rec["error"] = traceback.format_exc()[-1500:]
        # validation: L never above the exact value nor above U
        viol = []
        if "L" in rec:
            if exact is not None and rec["L"] > exact + 1e-9:
                viol.append(f"L {rec['L']} > exact {exact}")
            if U is not None and rec["L"] > U + 1e-9:
                viol.append(f"L {rec['L']} > U {U}")
            for k, v in rec["members"].items():
                if exact is not None and v > exact + 1e-9:
                    viol.append(f"{k} {v} > exact {exact}")
                if U is not None and v > U + 1e-9:
                    viol.append(f"{k} {v} > U {U}")
        rec["violations"] = viol
        if up and os.environ.get("FLOORS"):
            try:
                t0 = time.time()
                rec["floors"] = floors.floors(up[1], up[2], d, d)
                rec["floors"]["time"] = time.time() - t0
            except Exception:
                rec["floors_error"] = traceback.format_exc()[-800:]
        if U is not None and "L" in rec:
            rec["gap"] = U - rec["L"]
            rec["gold"] = race.gold(rec["L"], U)
            rec["silver"] = race.silver(rec["L"], U)
        with open(out, "a") as f:
            f.write(json.dumps(rec, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
                    + "\n")
        print(f"{spec['name']:28s} L={rec.get('L', float('nan')):.5f} U={U} by={rec.get('by')} "
              f"viol={viol}", flush=True)
