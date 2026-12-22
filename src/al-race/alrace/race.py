"""The race: a lower-bound solver in the manner of a mixed-integer solver.

presolve (local sectors) -> cheap closed-form bounds -> optimised members, time given to the
member improving fastest -> stop at tolerance or time limit. Every number that becomes L is a
proved bound (Result.kind == "proved"); searches only choose parameters.

Output of `race`: dict with L, the bound that gave it, its record and payload (the arrays a replay
needs), the time of every member, the errors of the members that failed, and the incumbent history
[(t, L, member)].
"""
import time
import numpy as np

from . import bounds as B
from . import scalar as S
from .core import State
from .presolve import presolve
from . import xp as X


def gold(L, U):
    g = U - L
    return g <= 0.05 or g <= 0.02 * U


def silver(L, U):
    g = U - L
    return g <= 0.2 or g <= 0.1 * U


CHEAP = ["cond", "caf", "frame_iso", "frame_werner", "subspace_overlap", "purity2",
         "wootters_pairs"]


def cheap_members(state, rank=None):
    dA, dB = state.dims
    N = dA * dB
    out = [("cond", B.cond), ("caf", B.caf)]
    if dA == dB:
        out += [("frame_iso", B.frame_iso), ("frame_werner", B.frame_werner)]
    if rank is not None and rank < N:
        out.append(("subspace_overlap", B.subspace_overlap))
        if rank * (rank + 1) // 2 <= 2100:
            out.append(("purity2", B.purity2))
    out.append(("wootters_pairs", B.wootters_pairs))
    if dA == dB and N <= 500:
        from .external import prover_roof
        out.append(("prover_roof", prover_roof))
    return out


def numerical_rank(state, tol=1e-12):
    w = X.eigvalsh(state.rho)
    return int(np.sum(w > tol * w[-1]))


# ---------------------------------------------------------------------------------------------
# optimised members: generators that yield successive proved Results

def gen_frame_werner(state, rng, seeds=()):
    k = 0
    while True:
        k += 1
        yield B.frame_werner(state, starts=8, rng=np.random.default_rng(rng.integers(1 << 30)),
                             seeds=seeds)


def gen_wootters_bases(state, rng, bases=()):
    """Pair projections in many local bases: given ones first (presolve, marginals, atoms)."""
    dA, dB = state.dims
    from .core import ptrace_A, ptrace_B, haar_unitary
    cands = list(bases)
    wa, Ea = X.eigh(ptrace_B(state.rho, dA, dB))
    wb, Eb = X.eigh(ptrace_A(state.rho, dA, dB))
    cands.append((Ea, Eb))
    for UA, UB in cands:
        yield B.wootters_pairs(state, UA=UA, UB=UB)
    while True:
        yield B.wootters_pairs(state, UA=haar_unitary(dA, rng), UB=haar_unitary(dB, rng))


def filter_caf(state, A, side="A"):
    """Two-outcome local filter {K1 = A, K2 = sqrt(1 - A^dag A)} on one side (||A|| <= 1);
    E_F >= p1 caf(rho_1) + p2 caf(rho_2) (LOCC monotonicity). Valid for every contraction A."""
    dA, dB = state.dims
    d = dA if side == "A" else dB
    s = np.linalg.norm(A, 2)
    A = A / (s * (1 + 1e-12)) if s > 1 else A
    w, V = np.linalg.eigh(np.eye(d) - A.conj().T @ A)
    A2 = (V * np.sqrt(np.clip(w, 0, None))) @ V.conj().T
    tot, rec = 0.0, []
    for K in (A, A2):
        KK = np.kron(K, np.eye(dB)) if side == "A" else np.kron(np.eye(dA), K)
        r = KK @ state.rho @ KK.conj().T
        p = float(np.real(np.trace(r)))
        if p <= 1e-13:
            continue
        r = X.herm(r / p)
        try:
            st = State(r, state.dims)
        except ValueError as e:         # the outcome then counts as zero, which is a valid bound
            rec.append((p, 0.0, repr(e)[:200]))
            continue
        v = B.caf(st).value
        tot += p * v
        rec.append((p, v))
    tot *= (1 - 1e-12)
    return B.Result("filter_caf", tot, record=dict(
        statement="E_F >= sum_k p_k co R_m(Lambda(rho_k)) over the outcomes of a local filter",
        source="LOCC monotonicity + Chen-Albeverio-Fei", outcomes=rec, side=side,
        numerics="as caf; probabilities from the computed outcome states, total times 1-1e-12"))


def gen_filter_caf(state, rng):
    dA, dB = state.dims
    from .core import ptrace_A, ptrace_B
    for side, marg in (("A", ptrace_B(state.rho, dA, dB)), ("B", ptrace_A(state.rho, dA, dB))):
        w, V = X.eigh(marg)
        w = np.clip(w, 1e-12, None)
        for a in (0.5, 1.0):
            A = (V * w ** (-a / 2)) @ V.conj().T
            t0 = time.perf_counter()
            r = filter_caf(state, A, side)
            r.time = time.perf_counter() - t0
            yield r
    while True:
        side = "A" if rng.random() < 0.5 else "B"
        d = dA if side == "A" else dB
        Z = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
        A = np.eye(d) + 0.5 * Z / np.sqrt(d)
        t0 = time.perf_counter()
        r = filter_caf(state, A, side)
        r.time = time.perf_counter() - t0
        yield r


# ---------------------------------------------------------------------------------------------

def race(state, U=None, time_limit=30.0, tol=1e-4, recurse=True, ensemble=None,
         use_optimised=True, verbose=False, depth=0, max_chart_rank=3, chart_time=60.0,
         moment_side=2000, heavy_time=0.0):
    t_start = time.perf_counter()
    rng = np.random.default_rng(2026)
    hist, times, results, errors = [], {}, {}, []
    best = B.Result("zero", 0.0, record=dict(statement="E_F >= 0"))

    def offer(name, r):
        nonlocal best
        times[name] = times.get(name, 0.0) + r.time
        if r.kind != "proved":
            return False
        prev = results.get(name)
        if prev is None or r.value > prev.value:
            results[name] = r
        if r.value > best.value:
            best = r
            hist.append((time.perf_counter() - t_start, r.value, name))
            if verbose:
                print(f"  [{time.perf_counter()-t_start:7.2f}s] L = {r.value:.6f} by {name}")
            return True
        return False

    def failed(name, e):           # a member that fails is not the same as one that was not tried
        errors.append(dict(member=name, error=repr(e)[:300]))

    def done():
        if U is not None and U - best.value <= tol * max(1.0, U):
            return True
        return time.perf_counter() - t_start > time_limit

    # presolve
    t0 = time.perf_counter()
    pre = presolve(state)
    times["presolve"] = time.perf_counter() - t0
    dA, dB = state.dims
    nontrivial = pre["n_blocks"] > 1 or pre["local_ranks"] != (dA, dB)
    if recurse and nontrivial and depth == 0:
        # LOCC tree over the proposed sectors; each block raced with the cheap members
        t0 = time.perf_counter()
        tot, parts, certs = 0.0, [], []
        bens = None
        if ensemble is not None:
            from .presolve import block_ensembles
            bens = block_ensembles(pre, ensemble[0], ensemble[1], dA, dB)
        for ib, (p, b, (dk, dl)) in enumerate(pre["blocks"]):
            if min(dk, dl) <= 1 or p <= 1e-14:
                parts.append((p, (dk, dl), 0.0, "product"))
                continue
            try:
                sub = State(X.herm(b / p), (dk, dl))
            except ValueError as e:
                parts.append((p, (dk, dl), 0.0, "refused"))
                failed(f"locc_blocks: block {ib}", e)
                continue
            sub_ens = None
            if bens is not None and len(bens[ib][0]):
                wb, Vb = bens[ib]
                sub_ens = (wb / wb.sum(), Vb)
            rr = race(sub, U=None, time_limit=max(15.0 if sub_ens is not None else 2.0, time_limit * p / 2), tol=tol,
                      recurse=False, depth=depth + 1, use_optimised=use_optimised,
                      ensemble=sub_ens, moment_side=moment_side,
                      heavy_time=max(60.0, heavy_time * p) if heavy_time > 0 else 0.0)
            tot += p * rr["L"]
            parts.append((p, (dk, dl), rr["L"], rr["by"]))
            certs.append((ib, dict(rr["payload"], by=rr["by"])))
            errors.extend(dict(e, member=f"block {ib}: {e['member']}") for e in rr["errors"])
        r = B.Result("locc_blocks", tot * (1 - 1e-12), time=time.perf_counter() - t0, record=dict(
            statement="E_F >= sum_kl p_kl L(rho_kl) over a local projective measurement",
            source="LOCC monotonicity (Vidal 2000); presolve sectors", parts=parts),
            payload=dict(kind="blocks", UA=pre["UA"], UB=pre["UB"], secA=pre["secA"], secB=pre["secB"],
                         pairs=pre["pairs"], blocks=certs))
        offer("locc_blocks", r)

    rank = numerical_rank(state)
    shared = {}
    for name, fn in cheap_members(state, rank):
        if done():
            break
        try:
            if name == "wootters_pairs" and nontrivial:
                r = fn(state, UA=pre["UA"], UB=pre["UB"])
            elif name in ("subspace_overlap", "purity2"):
                r = fn(state, rank=rank)
            else:
                r = fn(state)
        except (ValueError, ArithmeticError) as e:
            failed(name, e)
            continue
        shared.update(r.payload)
        offer(name, r)
        if name in ("frame_iso", "frame_werner"):
            shared["V_iso" if name == "frame_iso" else "V_wer"] = r.payload.get("V")
    if dA == dB and not done():
        r = B.continuity(state, V_iso=shared.get("V_iso"), V_wer=shared.get("V_wer"))
        offer("continuity", r)

    # small rank: the prover's whole-spectrum polynomial floor (al-lower Statement 16), screened
    # by its loss at the atoms of the upper ensemble; degrees 2..8 while the lifted side is small
    if ensemble is not None and 2 <= rank <= 32 and dA == dB and not done():
        import math
        from . import moments
        try:
            S = moments.setup(state, ensemble, rank)
            allow = tol * max(1.0, U) if U is not None else None
            for degree in (8, 6, 4, 2):          # highest feasible degree first
                if done():
                    break
                if math.comb(degree + rank - 1, rank - 1) > moment_side or \
                        math.comb(rank + degree // 2 - 1, degree // 2) ** 2 > 40000:
                    continue
                r = moments.moment_floor(state, ensemble, degree=degree, max_side=moment_side, S=S,
                                         screen_tol=None if U is None else max(U - best.value, allow))
                offer("moment_floor", r)
        except Exception as e:
            failed("moment_floor", e)

    # nodes/al-copies.md, with their own budget `heavy_time` (seconds, on top of time_limit):
    # (i) the copies floor (quadrature or al-lower nodes, refitted field, copies above the degree,
    # packed last copy; purity retune at degree 2), screened by the loss at the atoms;
    # (ii) the cubic with a spectral ceiling (rank 17-40); (iii) the rank-one full-space
    # certificate (any rank). Each runs only while the gap is open and the budget lasts.
    if heavy_time > 0 and dA == dB:
        t_h = time.perf_counter()

        def heavy_left():
            return heavy_time - (time.perf_counter() - t_h)

        def solved():          # the heavy members stop at gold (they are for open instances)
            return U is not None and gold(best.value, U)
        if ensemble is not None and 2 <= rank <= 64:
            from . import copies, moments
            try:
                S = moments.setup(state, ensemble, rank)
            except Exception as e:
                S = None
                failed("copies_floor (setup)", e)
            if S is not None:
                for cfg in copies.race_plan(rank):
                    if solved() or heavy_left() < cfg["est"]:
                        continue
                    try:
                        r = copies.copies_floor(state, ensemble, cfg["degree"], cfg["N"],
                                                refit_iters=cfg["refit"], packed_last=cfg["packed"], S=S,
                                                screen_tol=None if U is None else U - best.value,
                                                node_rule=cfg["nodes"])
                    except Exception as e:
                        failed("copies_floor", e)
                        r = B.Result("copies_floor", 0.0, record=dict(error=str(e)[:300], **cfg))
                    r.record["config"] = cfg
                    offer("copies_floor", r)
                if 17 <= rank <= 40 and not solved() and heavy_left() > 200:
                    try:
                        offer("cubic_floor", copies.cubic_floor(state, ensemble, S=S))
                    except Exception as e:
                        failed("cubic_floor", e)
        if not solved() and heavy_left() > 30:
            from .rankone import rankone_lower
            try:
                offer("rankone", rankone_lower(state, ensemble, fit_iters=12,
                                               time_limit=min(heavy_left(), 300.0), beat=best.value))
            except Exception as e:
                failed("rankone", e)

    # small rank: exact branch and bound on the rays of the support (needs the upper witness)
    if ensemble is not None and 2 <= rank <= max_chart_rank and not done():
        from .chart import chart_bnb
        left = max(1.0, time_limit - (time.perf_counter() - t_start))
        try:
            r = chart_bnb(state, ensemble=ensemble, rank=rank, time_limit=min(left, chart_time),
                          tol=1e-5, target=-tol * max(1.0, U if U is not None else 1.0))
            offer("chart_bnb", r)
        except Exception as e:
            failed("chart_bnb", e)

    # the logarithmic product test with an optimised Y (nodes/al-lower.md Statement 3)
    if dA == dB and dA * dB <= 500 and not done():
        from .logtest import log_product
        left = max(1.0, time_limit - (time.perf_counter() - t_start))
        try:
            offer("log_product", log_product(state, iters=400, time_limit=min(left / 2, 60.0)))
        except Exception as e:
            failed("log_product", e)

    if use_optimised:
        gens = {"filter_caf": gen_filter_caf(state, rng),
                "wootters_bases": gen_wootters_bases(state, rng)}
        if dA == dB:
            gens["frame_werner+"] = gen_frame_werner(state, rng)
        rate = {k: np.inf for k in gens}      # optimism: untried members first
        last = {k: results.get(k.rstrip("+")).value if results.get(k.rstrip("+")) else 0.0
                for k in gens}
        while gens and not done():
            k = max(rate, key=lambda q: rate[q])
            try:
                r = next(gens[k])
            except StopIteration:
                del gens[k], rate[k]
                continue
            r.name = k
            offer(k, r)
            gain = max(r.value - last[k], 0.0)
            last[k] = max(last[k], r.value)
            # improvement per second, with decay so that stalled members lose their turn
            rate[k] = 0.5 * (rate[k] if np.isfinite(rate[k]) else 0.0) + gain / max(r.time, 1e-4) \
                + 1e-9 * (r.value >= best.value)
    heavy = {k: {kk: vv for kk, vv in results[k].record.items() if kk in
                 ("config", "atom_loss", "best_level", "side", "degree", "node_rule", "B", "best", "levels", "fields_refused", "refusals", "retune_error")}
             for k in ("copies_floor", "cubic_floor", "rankone") if k in results}
    return dict(L=best.value, by=best.name, record=best.record, payload=best.payload, errors=errors, times=times, history=hist, heavy=heavy,
                members={k: v.value for k, v in results.items()}, presolve=dict(
                    secA=[len(s) for s in pre["secA"]], secB=[len(s) for s in pre["secB"]],
                    local_ranks=pre["local_ranks"], n_blocks=pre["n_blocks"]),
                rank=rank, total_time=time.perf_counter() - t_start)
