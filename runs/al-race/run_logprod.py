"""Question: what does the logarithmic product test with an optimised Y (alrace.logtest) give on the
random, noise and thermal instances (the race files at d = 3..20 predate this member)?
Command (light): bin/light -- .venv/bin/python -u runs/al-race/run_logprod.py 3 5 10 20
Writes runs/al-race/logprod.jsonl; make_tables.py merges it as the member 'log_product'.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, logtest          # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "logprod.jsonl")
done = {json.loads(l)["name"] for l in open(OUT)} if os.path.exists(OUT) else set()
for d in [int(x) for x in sys.argv[1:]]:
    for spec in suite.instances(d):
        if spec["cls"] not in ("random", "noise", "thermal", "filtered", "ppt") or spec["name"] in done:
            continue
        st, _ = suite.build(spec)
        r = logtest.log_product(st, iters=400, time_limit=120)
        with open(OUT, "a") as f:
            f.write(json.dumps(dict(name=spec["name"], d=d, value=r.value, time=r.time,
                                    search=r.record["search_value"],
                                    iterations=r.record["iterations"], winner=r.record["winner"])) + "\n")
        print(spec["name"], round(r.value, 5), round(r.time, 1), flush=True)
