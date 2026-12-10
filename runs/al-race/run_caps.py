"""Question: how high can the logarithmic product test (T = I - Y^Gamma) go on each suite instance?
Its ceiling is the relative entropy of entanglement with respect to PPT states (reviews/al-lower-F.md);
we evaluate the prover's explicit ceiling D(rho || (1-p) rho + p I/n) (src/al-lower/portfolio.py,
ppt_relative_entropy_ceiling; p the smallest weight making the comparison state PPT).
Command (light): bin/light -- .venv/bin/python -u runs/al-race/run_caps.py 3 5 10 20
Writes runs/al-race/caps.jsonl.
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, external          # noqa: E402
external._roof()                            # puts src/al-lower on the path
from portfolio import ppt_relative_entropy_ceiling   # noqa: E402  (the prover's)

OUT = os.path.join(os.path.dirname(__file__), "caps.jsonl")
with open(OUT, "w") as f:
    for d in [int(x) for x in sys.argv[1:]]:
        for spec in suite.instances(d):
            st, _ = suite.build(spec)
            w, v = np.linalg.eigh(st.rho)
            factor = (v * np.sqrt(np.clip(w, 0, None))).reshape(d, d, d * d)
            cap, p = ppt_relative_entropy_ceiling(factor)
            f.write(json.dumps(dict(name=spec["name"], d=d, cap=cap, p=p)) + "\n")
            print(spec["name"], round(cap, 4), flush=True)
