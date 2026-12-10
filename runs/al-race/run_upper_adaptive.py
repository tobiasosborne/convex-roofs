"""Recompute U with al-fast round 2 (adaptive number of atoms, default on) for the classes whose
upper side was flagged as unsettled, with a hard cap of 10 minutes per instance.
Command (one job; al-fast in a 12 GB scope with 3 threads):
    .venv/bin/python -u runs/al-race/run_upper_adaptive.py <instance> ...
Writes scratch/al-race/upper-adaptive/<instance>/ and runs/al-race/upper-adaptive.jsonl.
The ensemble is checked here (mean rebuilt against the INPUT, cost recomputed, Winter's modulus
added), as for every other U in this node. A run that hits the cap is recorded as such; U then
stays at its earlier value.
"""
import json, os, subprocess, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper          # noqa: E402

ROOT = upper.ROOT
LOG = os.path.join(ROOT, "runs", "al-race", "upper-adaptive.jsonl")
CAP = 600
THREADS = int(os.environ.get("THREADS", "3"))
done = set()
if os.path.exists(LOG):
    done = {json.loads(l)["name"] for l in open(LOG)}
for name in sys.argv[1:]:
    if name in done:
        continue
    d = int(name.split("-d")[1].split("-")[0])
    spec = [s for s in suite.instances(d) if s["name"] == name][0]
    st, _ = suite.build(spec)
    r = int(np.sum(np.linalg.eigvalsh(st.rho) > 1e-12))
    wd = os.path.join(ROOT, "scratch", "al-race", "upper-adaptive", name)
    os.makedirs(wd, exist_ok=True)
    inp, ens = os.path.join(wd, "in.json"), os.path.join(wd, "ens.json")
    upper.write_instance(st, inp)
    # start at 2r atoms; double while U falls (al-fast's own rule); full rank: one doubling only
    m0 = 2 * r if r < 400 else 400
    mmax = min(16 * r, 6400) if r < 400 else 800
    cmd = ["timeout", "-s", "KILL", str(CAP), "systemd-run", "--user", "--scope", "-q",
           "-p", "MemoryMax=12G", "-p", "MemorySwapMax=0", "--",
           upper.BIN, "solve", inp, "--threads", str(THREADS), "--tol", "1e-4", "--m", str(m0),
           "--adaptive-m", "--max-m", str(mmax), "--starts", "1", "--max-iters", "250",
           "--pricing-rounds", "1", "--pricing-starts", "6", "--c32", "--c32-iters", "300",
           "--no-chart", "--ensemble-out", ens]
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True)
    wall = time.time() - t0
    res = dict(name=name, d=d, rank=r, m0=m0, max_m=mmax, threads=THREADS, cap_s=CAP, wall_s=wall,
               cli=" ".join(cmd[cmd.index(upper.BIN):]))
    if p.returncode != 0 or not os.path.exists(ens):
        res["error"] = "cap reached" if wall >= CAP - 1 else p.stderr[-800:]
    else:
        out = json.loads(p.stdout)
        E = json.load(open(ens))
        w = np.array([a["weight"] for a in E])
        V = np.array([[complex(*x) for x in a["vector"]] for a in E])
        np.savez_compressed(os.path.join(wd, "ensemble.npz"), w=w, V=V)
        os.remove(ens)
        chk = upper.check(st, w, V)
        res.update(U_alfast=out["U"], num_atoms=len(w), m_curve=out.get("m_curve"), **chk)
    if os.path.exists(inp):
        os.remove(inp)
    with open(LOG, "a") as f:
        f.write(json.dumps(res) + "\n")
    print(name, res.get("U"), res.get("U_alfast"), res.get("num_atoms"), round(wall), res.get("error", ""), flush=True)
