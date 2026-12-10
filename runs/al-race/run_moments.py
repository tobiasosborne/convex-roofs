"""Question (advisor, after nodes/al-lower.md Statement 16): where on the fixed suite does the
whole-spectrum polynomial floor (alrace.moments, the prover's moment_caps) reach gold and
silver, as the rank grows? Every instance with numerical rank <= RMAX (default 32), all four
sizes; degrees 8, 6, 4, 2 (highest first, stop at gold) as far as the side C(r+N-1, N) <= MAX_SIDE
(default 2000), N >= degree;
the atom-loss screen first (a degree whose loss exceeds the silver allowance is not priced).
Command (light, 6 GB): bin/light -m 6 -- .venv/bin/python -u runs/al-race/run_moments.py 3 5 10 20
Writes runs/al-race/moments.jsonl.
"""
import json, math, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, upper, moments, race          # noqa: E402

ROOT = upper.ROOT
OUT = os.path.join(ROOT, "runs", "al-race", "moments.jsonl")
RMAX = int(os.environ.get("RMAX", 32)); MAX_SIDE = int(os.environ.get("MAX_SIDE", 2000))
prev = [json.loads(l) for l in open(OUT)] if os.path.exists(OUT) else []
done = {(j["name"], j["degree"]) for j in prev}
gold_done = {j["name"] for j in prev if j.get("gold")}
RMIN = int(os.environ.get("RMIN", 2))
for d in [int(x) for x in sys.argv[1:]]:
    for spec in suite.instances(d):
        st, exact = suite.build(spec)
        rank = race.numerical_rank(st)
        if rank > RMAX or rank < max(2, RMIN) or spec["name"] in gold_done:
            continue
        up = upper.load(os.path.join(ROOT, "scratch", "al-race", "upper", spec["name"]))
        if up is None:
            continue
        U = up[0]["U"]
        a_s = max(0.2, 0.1 * U)
        try:
            S = moments.setup(st, (up[1], up[2]), rank)
        except Exception as e:
            print(spec["name"], "setup refused:", str(e)[:100], flush=True)
            continue
        for degree in (8, 6, 4, 2):            # highest feasible degree first; stop at gold
            if (spec["name"], degree) in done:
                continue
            if math.comb(degree + rank - 1, rank - 1) > MAX_SIDE:
                continue
            # the symbol of tr(sigma^degree) has (number of half-degree occupations)^2 coefficient
            # matrices and a Gram product over their pairs; above this the build takes hours
            if math.comb(rank + degree // 2 - 1, degree // 2) ** 2 > 40000:
                continue
            t0 = time.time()
            try:
                r = moments.moment_floor(st, (up[1], up[2]), degree=degree, max_side=MAX_SIDE,
                                         screen_tol=a_s, S=S)
                rec = dict(name=spec["name"], cls=spec["cls"], d=d, rank=rank, degree=degree, U=U,
                           exact=exact, L=r.value, gap=U - r.value, gold=race.gold(r.value, U),
                           silver=race.silver(r.value, U), atom_loss=r.record.get("atom_loss"),
                           screened_out=r.record.get("screened_out", False),
                           order=r.record.get("order"), side=r.record.get("side"),
                           time=time.time() - t0,
                           violation=bool(r.value > U + 1e-9 or (exact is not None and r.value > exact + 1e-9)))
            except Exception as e:
                rec = dict(name=spec["name"], cls=spec["cls"], d=d, rank=rank, degree=degree, U=U,
                           error=str(e)[:300], time=time.time() - t0)
            with open(OUT, "a") as f:
                f.write(json.dumps(rec) + "\n")
            if rec.get("gold"):
                print(spec["name"], degree, "gold", round(rec["L"], 5), round(U, 5), flush=True)
                break
            print(spec["name"], degree, {k: (round(v, 5) if isinstance(v, float) else v) for k, v in rec.items()
                                          if k in ("rank", "L", "U", "gap", "atom_loss", "side", "time", "error", "screened_out")},
                  flush=True)
