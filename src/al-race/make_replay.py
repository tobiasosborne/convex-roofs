"""Question: what must be stored so that both ends of a graded row of nodes/al-race.md can be recomputed
without a search? This script finds the certificates; src/al-race/replay.py checks them and imports nothing from here.

Command (from the repository root; AL_FAST_BIN names the al-fast binary, WORK a directory for full ensembles):
  bin/light -- .venv/bin/python -B src/al-race/make_replay.py ensemble MODE WORK NAME...   (al-fast, 2 threads)
  bin/light -- .venv/bin/python -B src/al-race/make_replay.py pack WORK NAME...            (writes runs/al-race/replay/)
MODE: default (the flags of runs/al-race/run_upper.py) or adaptive (those of run_upper_adaptive.py).

An ensemble is stored through its frame: the rows sqrt(p_i) psi_i are sqrt(rho) y_i with sum y_i y_i^dag = 1 on the
support, and the replay makes the stored y orthonormal again. The mean is therefore rho whatever rounding y suffers,
and y can be kept in a few bits; the price is a slightly larger cost, which the replay computes.
"""
import json
import os
import subprocess
import sys
import time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alrace import suite, upper, race, bounds as B, copies, moments, rankone, chart, external   # noqa: E402
from alrace.replayio import quantise, OUT                                                        # noqa: E402

ADAPT = ["--adaptive-m", "--starts", "1", "--max-iters", "250", "--pricing-rounds", "1", "--pricing-starts", "6",
         "--c32", "--c32-iters", "300", "--no-chart"]


def spec_of(name):
    d = int(name.split("-d")[1].split("-")[0])
    return [s for s in suite.instances(d) if s["name"] == name][0]


def ensemble(mode, work, name):
    st, _ = suite.build(spec_of(name))
    r = race.numerical_rank(st)
    flags = [] if mode == "default" else ["--m", str(2 * r if r < 400 else 400), "--max-m",
                                          str(min(16 * r, 800) if r < 400 else 800)] + ADAPT
    t0 = time.time()
    res = upper.run(st, os.path.join(work, name), threads=2, tol=1e-4, extra=flags, heavy=False)
    z = np.load(os.path.join(work, name, "ensemble.npz"))
    np.savez_compressed(os.path.join(work, name + ".npz"), w=z["w"], V=z["V"],
                        flags=" ".join(["solve", "--threads 2", "--tol 1e-4"] + flags))
    print(f"{name} {mode}: U {res['U']:.6f} atoms {res['num_atoms']} mean off by {res['mean_trace_distance']:.1e}"
          f" {time.time() - t0:.0f} s", flush=True)


def flat(cert, prefix, arrays, meta):
    """Nested certificate -> named arrays and a JSON description."""
    for k, v in cert.items():
        if isinstance(v, np.ndarray):
            arrays[prefix + k] = v
        elif k == "blocks":
            meta["blocks"] = []
            for ib, c in v:
                m = {"index": int(ib)}
                flat(c, f"{prefix}b{ib}_", arrays, m)
                meta["blocks"].append(m)
        elif k in ("secA", "secB", "pairs"):
            meta[k] = [[int(x) for x in s] for s in v]
        elif isinstance(v, (str, bool, int, float)):
            meta[k] = v


def frame_cert(by, payload):
    return dict(kind=by.rstrip("+"), V=payload["V"]) if by.startswith("frame") else payload


def lower_cert(st, name, by, ens):
    """The member that gave L in the race, run once more; returns (value, certificate)."""
    rank = race.numerical_rank(st)
    if by.startswith("frame"):
        r = getattr(B, by.rstrip("+"))(st, starts=8)
        return r.value, frame_cert(by, r.payload)
    if by == "caf":
        return B.caf(st).value, dict(kind="caf")
    if by.startswith("chart_bnb"):
        t = 1e-4 * max(1.0, ens[2])
        r = chart.chart_bnb(st, ensemble=ens[:2], rank=rank, time_limit=60, tol=1e-5, target=-t)
        return r.value, dict(r.payload, target=t)
    if by.startswith("moment_floor"):
        r = moments.moment_floor(st, ens[:2], degree=8, max_side=2000, rank=rank)
    elif by == "copies_floor":
        c = copies.race_plan(rank)[0]
        r = copies.copies_floor(st, ens[:2], c["degree"], c["N"], refit_iters=c["refit"], packed_last=c["packed"],
                                node_rule=c["nodes"], rank=rank)
    elif by == "rankone":
        r = rankone.rankone_lower(st, ens[:2], fit_iters=12, time_limit=300.0)
    elif by == "log_product":
        from alrace import logtest
        r = logtest.log_product(st, iters=400, time_limit=20)
        q, scale = quantise(r.payload["Z"], 10)
        return r.value, dict(kind="log", Z_q=q, Z_scale=scale, Z_cols=int(r.payload["Z"].shape[1]))
    elif by == "locc_blocks":
        x = race.race(st, U=None, time_limit=30, ensemble=ens[:2], use_optimised=False)
        assert x["by"] == "locc_blocks", x["by"]
        c = x["payload"]
        return x["L"], dict(c, blocks=[(i, dict(frame_cert(b["by"], b), by=b["by"])) for i, b in c["blocks"]])
    else:
        raise ValueError(by)
    return r.value, r.payload


def frame_of(st, w, V, rank):
    """y_i with sqrt(p_i) psi_i = sqrt(rho) y_i, in a basis S of the support (S = None at full rank)."""
    lam, E = np.linalg.eigh(st.rho)
    lam, E = lam[-rank:], E[:, -rank:]
    V = V / np.linalg.norm(V, axis=1)[:, None]
    Y = (np.sqrt(w)[:, None] * V) @ E.conj() / np.sqrt(lam)          # rows, coordinates in E
    return (Y @ E.T, None) if rank == len(st.rho) else (Y, E)


def pack(work, name):
    t0 = time.time()
    spec = spec_of(name)
    st, exact = suite.build(spec)
    rec = [json.loads(l) for l in open(os.path.join(upper.ROOT, "runs/al-race", f"race-v2-d{spec['d']}.jsonl"))]
    rec = [r for r in rec if r["name"] == name][0]
    by = rec["by"]
    # moment_floor was merged after the race where its value is larger (make_tables.py)
    meta = dict(name=name, rank=race.numerical_rank(st), node_L=rec["L"], by=by)
    arrays, ens = {}, None
    p = os.path.join(work, name + ".npz")
    if os.path.exists(p):
        z = np.load(p)
        ens = (z["w"], z["V"], rec["U"])
        rank = meta["rank"]
        Y, S = frame_of(st, z["w"], z["V"], rank)
        up = dict(kind="ensemble", atoms=len(Y), command="al-fast " + str(z["flags"]))
        if Y.size > 20000:
            up["bits"] = int(os.environ.get("BITS", "10"))
            arrays["up_Y_q"], arrays["up_Y_scale"] = quantise(Y, up["bits"])
            if S is not None:
                arrays["up_S_q"], arrays["up_S_scale"] = quantise(S, 12)
        else:
            arrays["up_Y"] = Y
            if S is not None:
                arrays["up_S"] = S
        meta["upper"] = up
    elif spec["cls"].startswith(("iso", "werner")):
        external._roof()
        from design import fit
        fam = "isotropic" if spec["cls"].startswith("iso") else "Werner"
        lam, E = np.linalg.eigh(st.rho)
        G = (E * np.sqrt(np.clip(lam, 0, None))) @ E.conj().T
        t, axes = fit(G.reshape(spec["d"], spec["d"], -1), fam)
        arrays["up_axes"] = axes
        meta["upper"] = dict(kind="template", family=fam, parameter=t)
    else:
        raise SystemExit(f"no ensemble for {name} in {work}")
    L, cert = lower_cert(st, name, by, ens)
    meta["found_L"], meta["lower"] = float(L), {}
    flat(cert, "lo_", arrays, meta["lower"])
    meta["fingerprint"] = [float(np.real(st.rho[0, 0])), float(np.real(st.rho[0, 1])), float(np.imag(st.rho[-1, 0]))]
    meta["git"] = subprocess.run(["git", "-C", upper.ROOT, "rev-parse", "--short", "HEAD"], capture_output=True,
                                 text=True).stdout.strip()
    os.makedirs(OUT, exist_ok=True)
    np.savez_compressed(os.path.join(OUT, name + ".npz"), meta=json.dumps(meta), **arrays)
    print(f"{name}: found L {L:.6f} (record {rec['L']:.6f}, {by}), "
          f"{os.path.getsize(os.path.join(OUT, name + '.npz')) / 1e3:.0f} kB, {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "ensemble":
        for n in sys.argv[4:]:
            ensemble(sys.argv[2], sys.argv[3], n)
    else:
        for n in sys.argv[3:]:
            pack(sys.argv[2], n)
