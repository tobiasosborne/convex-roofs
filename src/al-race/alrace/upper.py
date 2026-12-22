"""The upper side: run src/al-fast on an instance, then check its ensemble ourselves.

The al-fast review (reviews/al-fast.md, blocker 1) found that the solver silently cuts
eigenvalues below 1e-12 and renormalises, so its U refers to the cut state. We therefore
never take al-fast's L, and for U we rebuild the mean of the returned ensemble, compare it with
the INPUT in trace norm (delta), and recompute the cost from the vectors. The upper endpoint
reported is U_checked = recomputed cost + Winter(delta/2) (Winter CMP 2016, Cor. 4), so a cut is
visible and paid for. All of this is floating point (numerical, not certified).
"""
import json
import os
import subprocess
import time
import numpy as np

from .core import entanglement
from .bounds import winter_continuity

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
BIN = os.environ.get("AL_FAST_BIN") or os.path.join(ROOT, "src", "al-fast", "target", "release", "al-fast")


def write_instance(state, path):
    rho = state.rho
    obj = {"kind": "formation", "dims": list(state.dims),
           "rho": [[[float(x.real), float(x.imag)] for x in row] for row in rho]}
    with open(path, "w") as f:
        json.dump(obj, f)


def run(state, workdir, threads=8, tol=1e-4, extra=(), heavy=True):
    os.makedirs(workdir, exist_ok=True)
    inp = os.path.join(workdir, "in.json")
    ens = os.path.join(workdir, "ens.json")
    write_instance(state, inp)
    cmd = [BIN, "solve", inp, "--threads", str(threads), "--tol", str(tol),
           "--ensemble-out", ens] + list(extra)
    if heavy:
        cmd = ["systemd-run", "--user", "--scope", "-q", "-p", "MemoryMax=12G",
               "-p", "MemorySwapMax=0", "--"] + cmd
    t0 = time.time()
    p = subprocess.run(cmd, capture_output=True, text=True)
    wall = time.time() - t0
    if p.returncode != 0:
        raise RuntimeError(f"al-fast failed: {p.stderr[-2000:]}")
    out = json.loads(p.stdout)
    E = json.load(open(ens))
    w = np.array([a["weight"] for a in E])
    V = np.array([[complex(*x) for x in a["vector"]] for a in E])
    np.savez_compressed(os.path.join(workdir, "ensemble.npz"), w=w, V=V)
    os.remove(ens)
    os.remove(inp)
    chk = check(state, w, V)
    res = dict(U_alfast=out["U"], time_s=out.get("time_s"), wall_s=wall, threads=threads, tol=tol,
               num_atoms=len(w), alfast_rank=out.get("rank"), alfast_lambda_min=out.get("lambda_min"),
               **chk)
    json.dump(res, open(os.path.join(workdir, "upper.json"), "w"), indent=1)
    return res


def check(state, w, V):
    dA, dB = state.dims
    nrm = np.linalg.norm(V, axis=1)
    Vn = V / nrm[:, None]
    M = (Vn.T * w) @ Vn.conj()
    delta = float(np.abs(np.linalg.eigvalsh(M - state.rho)).sum())
    S = entanglement(Vn, dA, dB)
    cost = float((w * S).sum())
    wsum = float(w.sum())
    corr = winter_continuity(delta / 2 + abs(1 - wsum), min(dA, dB))
    return dict(U_recomputed=cost, mean_trace_distance=delta, weight_sum=wsum,
                winter_allowance=corr, U=cost + corr, min_weight=float(w.min()))


def load(workdir):
    p = os.path.join(workdir, "upper.json")
    if not os.path.exists(p):
        return None
    res = json.load(open(p))
    z = np.load(os.path.join(workdir, "ensemble.npz"))
    return res, z["w"], z["V"]
