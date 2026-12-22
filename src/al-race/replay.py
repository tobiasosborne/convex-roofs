"""Question: do the stored certificates of runs/al-race/replay/ give both ends of the graded rows of nodes/al-race.md?

Command (from the repository root; without names, every stored file, one after the other):
  bin/light -- .venv/bin/python -B src/al-race/replay.py [--json FILE] [NAME ...]
Appends one line per instance to FILE when --json is given.

Nothing is searched for. The state is rebuilt from its seed and compared with three stored entries. The upper end is the
cost of the stored ensemble, whose mean is rebuilt and compared with the state (Winter's modulus is added), or of the
transported template of nodes/al-lower.md Statement 13 with the stored axes and parameter. The lower end prices the
stored certificate, by kind:
  caf                      trace norms of the state; nothing is stored
  frame_iso, frame_werner  the stored local unitary V
  chart                    the stored 2 x 2 field W; the cover of the rays of the support is recomputed
  poly                     the stored field W, nodes and number of copies N: one smallest eigenvalue, bounded by Cholesky
  rankone                  the stored axes and (b, c); the ceiling K is recomputed
  log                      the stored Y = Z Z^dag
  blocks                   the stored local measurement, and one of the above for each block
The code that prices is that of the race (alrace, and through it src/al-lower and src/al-copies): this is a replay without
the search, not a second implementation. Reviewer 1 wrote one for part of the rows (scratch/review-al-race/, reviews/al-race.md).
"""
import json
import os
import sys
import time
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alrace import suite, upper, race, bounds as B                          # noqa: E402
from alrace.core import State                                               # noqa: E402
from alrace.replayio import OUT, restore, ensemble                          # noqa: E402


def poly(state, rank, S, W, nodes, N, packed):
    """E_F >= tr(W rho) + lambda_min(lift_N(sum c_n M_n) - W) for the stored field W, given in the stored basis S."""
    from alrace import copies, moments
    C = copies._copies()
    d = state.dims[0]
    Vr, lam, eps = B.support(state, rank)
    lam = np.clip(lam, 0, None)
    factor = (Vr * np.sqrt(lam / lam.sum())).reshape(d, d, rank)
    q, _ = np.linalg.qr(factor.reshape(d * d, rank), mode="reduced")
    T = S.conj().T @ q
    w = T.conj().T @ W @ T
    w = 0.5 * (w + w.conj().T)
    sp, op, er, occ = C["cuts"].native(factor, w, [float(x) for x in nodes])
    for _ in range(2 * len(nodes), N - 1 if packed else N):
        op, er, occ = C["operators"].lift(op, er, occ)
    if packed:
        from scipy.sparse.linalg import LinearOperator, eigsh
        el = C["stream"].Elevation(op, occ)
        h = LinearOperator((el.side,) * 2, matvec=el.apply, dtype=complex)
        v = eigsh(h, k=1, which="SA", v0=np.random.default_rng(349).normal(size=el.side), tol=5e-7,
                  return_eigenvectors=False)[0]
        for dist in (2e-6, 8e-6, 3.2e-5, 1.28e-4):
            try:
                lo = C["stream"].certify(el, v - dist, er)[0]
                break
            except np.linalg.LinAlgError:
                continue
        else:
            raise ArithmeticError("no positive factor for the packed copy")
    else:
        lo = C["operators"].spectral_floor(op, er)["lo"]
    return max(0.0, copies._support_floor(sp, lo, d) - B.winter_continuity(eps, d))


def lower(state, rank, meta, A):
    """Value of the stored certificate; A maps names to arrays."""
    kind = meta["kind"]
    if kind == "caf":
        return B.caf(state).value
    if kind in ("frame_iso", "frame_werner"):
        return getattr(B, kind)(state, V=A["V"]).value
    if kind == "poly":
        return poly(state, rank, A["S"], A["W"], A["nodes"], meta["N"], meta["packed"])
    if kind == "chart":
        from alrace import chart
        T = A["S"].conj().T @ B.support(state, rank)[0]
        return chart.chart_bnb(state, W=T.conj().T @ A["W"] @ T, rank=rank, time_limit=60, tol=1e-5,
                               target=-meta["target"]).value
    if kind == "rankone":
        from alrace import rankone
        return max(0.0, rankone.certify(state.rho, A["U"], A["V"], A["b"], A["c"], state.dims[0])[0])
    if kind == "log":
        from alrace import logtest
        return logtest.log_product(state, Z=restore(A["Z_q"], A["Z_scale"], 10, meta["Z_cols"])).value
    if kind == "blocks":
        from alrace.presolve import block_measurement
        for U in (A["UA"], A["UB"]):
            assert np.linalg.norm(U.conj().T @ U - np.eye(len(U))) < 1e-12
        for sec, n in ((meta["secA"], state.dims[0]), (meta["secB"], state.dims[1])):
            assert sorted(i for s in sec for i in s) == list(range(n))          # a complete measurement
        blocks = block_measurement(state.rho, *state.dims, A["UA"], meta["secA"], A["UB"], meta["secB"])
        total = 0.0
        for m in meta["blocks"]:                    # a block without a certificate counts as zero
            k, l = meta["pairs"][m["index"]]
            p, b, dims = blocks[k * len(meta["secB"]) + l]
            b = b / p
            sub = State(0.5 * (b + b.conj().T), dims)
            pre = f"b{m['index']}_"
            total += p * lower(sub, race.numerical_rank(sub), m, {a[len(pre):]: v for a, v in A.items()
                                                                 if a.startswith(pre)})
        return total * (1 - 1e-12)
    raise ValueError(kind)


def stored_ensemble(name):
    """(weights, vectors, state, meta) of a stored ensemble; also used by the tests."""
    z = np.load(os.path.join(OUT, name + ".npz"))
    meta = json.loads(str(z["meta"]))
    d = int(name.split("-d")[1].split("-")[0])
    st, _ = suite.build([s for s in suite.instances(d) if s["name"] == name][0])
    r0 = st.rho
    here = np.array([r0[0, 0].real, r0[0, 1].real, r0[-1, 0].imag])
    if np.abs(here - meta["fingerprint"]).max() > 1e-13:
        raise SystemExit(f"{name}: the state rebuilt from its seed is not the stored one")
    up, rank = meta["upper"], meta["rank"]
    if up["kind"] != "ensemble":
        return None, None, st, meta, z
    if "bits" in up:
        S = restore(z["up_S_q"], z["up_S_scale"], 12, rank) if "up_S_q" in z else None
        Y = restore(z["up_Y_q"], z["up_Y_scale"], up["bits"], len(r0) if S is None else rank)
    else:
        Y, S = z["up_Y"], (z["up_S"] if "up_S" in z else None)
    w, V = ensemble(r0, rank, Y, S)
    return w, V, st, meta, z


def replay(name):
    t0 = time.time()
    w, V, st, meta, z = stored_ensemble(name)
    d = st.dims[0]
    if w is not None:
        chk = upper.check(st, w, V)
        U, how = chk["U"], f"{len(w)} atoms, mean off by {chk['mean_trace_distance']:.0e}"
    else:
        from alrace import external
        external._roof()
        from design import certificate
        from direct import direct_upper
        up = meta["upper"]
        lam, E = np.linalg.eigh(st.rho)
        G = ((E * np.sqrt(np.clip(lam, 0, None))) @ E.conj().T).reshape(d, d, d * d)
        if "_rot" in name:                     # rho is the template itself, up to rounding
            U, how = float(certificate(G, up["family"], up["parameter"], z["up_axes"])["U"]), "symmetric state itself"
        else:
            o = direct_upper(G, up["family"], up["parameter"], z["up_axes"])
            U, how = float(o["U"]), f"transported template, {o['columns']} columns"
    t1 = time.time()
    L = lower(st, meta["rank"], meta["lower"], {k[3:]: z[k] for k in z.files if k.startswith("lo_")})
    exact = suite.build([s for s in suite.instances(d) if s["name"] == name][0])[1]
    if L > U + 1e-9 or (exact is not None and (L > exact + 1e-9 or U < exact - 1e-9)):
        raise SystemExit(f"{name}: violation, L {L}, U {U}, exact {exact}")
    grade = "gold" if race.gold(L, U) else ("silver" if race.silver(L, U) else "-")
    return dict(name=name, L=float(L), U=float(U), grade=grade, node_L=meta["node_L"], by=meta["by"], upper=how,
                seconds_upper=round(t1 - t0, 1), seconds_lower=round(time.time() - t1, 1),
                bytes=os.path.getsize(os.path.join(OUT, name + ".npz")))


if __name__ == "__main__":
    args = sys.argv[1:]
    out = None
    if args and args[0] == "--json":
        out, args = args[1], args[2:]
    for n in args or sorted(f[:-4] for f in os.listdir(OUT) if f.endswith(".npz")):
        r = replay(n)
        print(f"{n:24s} [{r['L']:.6f}, {r['U']:.6f}] {r['grade']:6s} node L {r['node_L']:.6f} by {r['by']}; {r['upper']}; "
              f"{r['seconds_upper']} + {r['seconds_lower']} s, {r['bytes'] / 1e3:.0f} kB", flush=True)
        if out:
            with open(out, "a") as f:
                f.write(json.dumps(r) + "\n")
