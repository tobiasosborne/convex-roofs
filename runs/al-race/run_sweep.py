"""Question: how far from a rotated isotropic or Werner state (d = 20) does the raced interval stay
gold? States: (1 - s) rho_sym + s sigma (sigma Ginibre full rank), half trace distance eps.
L: the race (20 s). U: the transported preparation of al-lower Statement 13, evaluated column by
column (runs/al-race/transport.jsonl, from run_transport.py; run that first); al-fast's U is
recorded too where the suite already has it (no new al-fast runs).
Command (light): bin/light -m 6 -- .venv/bin/python -u runs/al-race/run_sweep.py <d> <eps,eps,...>
Writes runs/al-race/sweep.jsonl.
"""
import json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper, race          # noqa: E402

ROOT = upper.ROOT
LOG = os.path.join(ROOT, "runs", "al-race", "sweep.jsonl")
d = int(sys.argv[1])
done = {json.loads(l)["name"] for l in open(LOG)} if os.path.exists(LOG) else set()
TRP = os.path.join(ROOT, "runs", "al-race", "transport.jsonl")
TR = {json.loads(l)["name"]: json.loads(l)["U_transport"] for l in open(TRP)} if os.path.exists(TRP) else {}
for eps in [float(x) for x in sys.argv[2].split(",")]:
    for cls, extra in (("iso_pert", dict(t=0.5)), ("werner_pert", dict(f=-0.6))):
        name = f"{cls}-d{d}-e{eps}"
        if name in done:
            continue
        spec = dict(cls=cls, name=name, d=d, eps=eps, **extra)
        st, _ = suite.build(spec)
        wd = os.path.join(ROOT, "scratch", "al-race", "upper", name)
        up = upper.load(wd) if os.path.exists(os.path.join(wd, "upper.json")) else None
        U_fast = up[0]["U"] if up else None
        U_tr = TR.get(name)
        cands = [u for u in (U_fast, U_tr) if u is not None]
        if not cands:
            continue
        U = min(cands)
        r = race.race(st, U=U, time_limit=20, use_optimised=True)
        rec = dict(name=name, cls=cls, d=d, eps=eps, U=U, U_alfast=U_fast, U_transport=U_tr, L=r["L"], by=r["by"], gap=U - r["L"],
                   gold=race.gold(r["L"], U), silver=race.silver(r["L"], U),
                   members=r["members"], violation=bool(r["L"] > U + 1e-9))
        with open(LOG, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print(name, f"L={r['L']:.4f} U={U:.4f} gap={U - r['L']:.4f} by={r['by']} gold={rec['gold']}",
              flush=True)
