"""Two comparisons quoted in nodes/al-race.md whose logs were not kept in round 1.
  nodes   Question: at 16 copies and degree 8 on random-d20-r4, with the same field, do the quadrature nodes
          (nodes/al-copies.md Statement 3) or al-lower's fitted nodes give the larger L? And how far apart are the two
          implementations of the bound (alrace.moments, alrace.copies) on random-d3-r4 at 12 copies?
  prover  Question: on every instance at d = 3, 5, 10, how far is the prover's value (src/al-lower/interface.py) from ours
          when both use the same inequality?
Command: bin/light -- .venv/bin/python -B -u runs/al-race/run_checks.py nodes|prover3|prover5|prover10
Ensembles come from runs/al-race/replay/. Writes runs/al-race/checks.jsonl (nodes) or prover-cmp.jsonl.
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, bounds as B, copies, moments, external          # noqa: E402
from replay import stored_ensemble                                        # noqa: E402
HERE = os.path.dirname(os.path.abspath(__file__))


def put(f, rec):
    with open(os.path.join(HERE, f), "a") as h:
        h.write(json.dumps(rec) + "\n")
    print(rec, flush=True)


if sys.argv[1] == "nodes":
    for name, N in (("random-d20-r4", 16), ("random-d3-r4", 12)):
        w, V, st, _, _ = stored_ensemble(name)
        S = moments.setup(st, (w, V))
        out = {}
        for rule in ("quadrature", "propose"):
            r = copies.copies_floor(st, (w, V), 8, N, S=S, node_rule=rule)
            out[rule] = dict(L=r.value, nodes=r.record["nodes"], atom_loss=r.record["atom_loss"])
        r = moments.moment_floor(st, (w, V), degree=8, orders=[N], S=S)
        put("checks.jsonl", dict(name=name, degree=8, N=N, copies_floor=out, moment_floor=r.value,
                                 difference_same_nodes=r.value - out["propose"]["L"]))
else:
    d = int(sys.argv[1][6:])
    p = os.path.join(HERE, "prover-cmp.jsonl")       # a size is replaced, not appended twice
    old = [l for l in open(p) if json.loads(l)["d"] != d] if os.path.exists(p) else []
    with open(p, "w") as h:
        h.writelines(old)
    roof = external._roof()
    for spec in suite.instances(d):
        st, _ = suite.build(spec)
        rho = 0.5 * (st.rho + st.rho.conj().T)
        out = roof(rho, (d, d), options={"log_steps": 0, "templates": ()})
        kind = out["lower_proof"].get("kind")
        put("prover-cmp.jsonl", dict(name=spec["name"], d=d, prover=float(out["interval"][0]), kind=kind,
                                     allowance=float(out["lower_continuity_allowance"]), cond=B.cond(st).value, caf=B.caf(st).value, frame_iso=B.frame_iso(st).value,
                                     frame_werner=B.frame_werner(st).value))
