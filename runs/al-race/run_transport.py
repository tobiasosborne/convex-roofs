"""Question: on near-symmetric states at d = 20, what upper endpoint does the transported finite
preparation of nodes/al-lower.md Statement 13 give, evaluated column by column (the prover's
src/al-lower/direct.py, direct_upper; template axes and parameter fitted from the data by
src/al-lower/design.py, fit)? Compared in make_tables.py with al-fast's U.
Command (light): bin/light -m 6 -- .venv/bin/python -u runs/al-race/run_transport.py 20 <eps,...>
Writes runs/al-race/transport.jsonl.
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "src", "al-race"))
from alrace import suite, external          # noqa: E402
external._roof()                            # puts src/al-lower on the path
from design import fit                      # noqa: E402  (the prover's)
from direct import direct_upper             # noqa: E402  (the prover's)

OUT = os.path.join(os.path.dirname(__file__), "transport.jsonl")
d = int(sys.argv[1])
done = {json.loads(l)["name"] for l in open(OUT)} if os.path.exists(OUT) else set()
FAM = {"iso_pert": "isotropic", "werner_pert": "Werner", "iso_rot": "isotropic", "werner_rot": "Werner"}
if sys.argv[2] == "rot":       # the rotated symmetric instances of the suite (full-rank templates only)
    specs = [s for s in suite.instances(d) if s["cls"] in ("iso_rot", "werner_rot")
             and s.get("f") not in (-1.0, 1.0)]
else:
    specs = []
    for eps in [float(x) for x in sys.argv[2].split(",")]:
        specs += [dict(cls="iso_pert", name=f"iso_pert-d{d}-e{eps}", d=d, eps=eps, t=0.5),
                  dict(cls="werner_pert", name=f"werner_pert-d{d}-e{eps}", d=d, eps=eps, f=-0.6)]
for spec in specs:
    if True:
        cls, name, family = spec["cls"], spec["name"], FAM[spec["cls"]]
        eps = spec.get("eps", 0.0)
        if name in done:
            continue
        st, _ = suite.build(spec)
        w, v = np.linalg.eigh(st.rho)
        G = (v * np.sqrt(np.clip(w, 0, None))) @ v.conj().T          # Hermitian square root
        factor = G.reshape(d, d, d * d)
        t0 = time.time()
        p, axes = fit(factor, family)
        out = direct_upper(factor, family, p, axes)
        rec = dict(name=name, cls=cls, d=d, eps=eps, U_transport=float(out["U"]), template=p,
                   columns=out["columns"], amplitude_error=float(out["amplitude_error"]),
                   time=time.time() - t0)
        with open(OUT, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print(name, round(rec["U_transport"], 5), rec["columns"], round(rec["time"], 1), flush=True)
