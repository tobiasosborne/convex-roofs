"""Question: does the rank-16 plan of bound 11 (degree 4, field refitted at 4 copies, 5 copies, side 15 504, packed),
which round 2 left out at d = 5 and 10 on a time estimate, raise a grade there?
Command (1.5 GB, about five minutes per size): bin/light -m 6 -- .venv/bin/python -B -u runs/al-race/run_rank16.py ENS_DIR 5|10
ENS_DIR holds random-d<d>-r16.npz, made by  src/al-race/make_replay.py ensemble default ENS_DIR random-d<d>-r16.
Appends to runs/al-race/rank16.jsonl; make_tables.py merges it.
"""
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper, copies, race          # noqa: E402

name = f"random-d{sys.argv[2]}-r16"
st, _ = suite.build([s for s in suite.instances(int(sys.argv[2])) if s["name"] == name][0])
z = np.load(os.path.join(sys.argv[1], name + ".npz"))
U = upper.check(st, z["w"], z["V"])["U"]
c = copies.race_plan(16)[0]
r = copies.copies_floor(st, (z["w"], z["V"]), c["degree"], c["N"], refit_iters=c["refit"], packed_last=c["packed"],
                        node_rule=c["nodes"], rank=16)
rev = subprocess.run(["git", "-C", upper.ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
rec = dict(name=name, d=int(sys.argv[2]), rank=16, L=r.value, U=U, atoms=len(z["w"]), ensemble="al-fast " + str(z["flags"]),
           gold=race.gold(r.value, U), silver=race.silver(r.value, U), time=r.time, config=c, git=rev, record=r.record)
with open(os.path.join(upper.ROOT, "runs", "al-race", "rank16.jsonl"), "a") as f:
    f.write(json.dumps(rec, default=lambda x: x.item()) + "\n")
print(name, "L", r.value, "U", U, "gold", rec["gold"], "silver", rec["silver"], [round(l["L"], 6) for l in r.record["levels"]], round(r.time), "s")
