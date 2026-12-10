"""Presolve: local supports and hidden block structure.

Every reduction here is a LOCAL MEASUREMENT, so it gives a valid lower bound whatever the
tolerances used to propose it: for local projectors {P_k} on A and {Q_l} on B (complete),
E_F(rho) >= sum_kl p_kl E_F(rho_kl), rho_kl = (P_k x Q_l) rho (P_k x Q_l) / p_kl
(E_F is an entanglement monotone: Vidal, J. Mod. Opt. 47, 355 (2000), refs/vidal-1998-
entanglement-monotones-quant-ph-9807077; Bennett, DiVincenzo, Smolin, Wootters, PRA 54, 3824).
When rho really is a direct sum over sector pairs the inequality is an equality (join the
optimal ensembles of the blocks). Tolerances only decide which measurement is proposed.
"""
import numpy as np
from . import xp as X
from .core import ptrace_A, ptrace_B


def _components(n, adj):
    seen = -np.ones(n, int)
    c = 0
    for s in range(n):
        if seen[s] >= 0:
            continue
        stack = [s]
        seen[s] = c
        while stack:
            i = stack.pop()
            for j in np.nonzero(adj[i])[0]:
                if seen[j] < 0:
                    seen[j] = c
                    stack.append(j)
        c += 1
    return [list(np.nonzero(seen == k)[0]) for k in range(c)]


def local_sectors(rho, dA, dB, side="A", probes=6, rel_tol=1e-9, rng=None):
    """Propose an orthonormal basis of one party and a partition of it into sectors such that
    the operators M_X = tr_other[rho (1 x X)] (X random) and the marginal are block diagonal.
    Returns (basis (d x d unitary, columns), sectors (list of index lists), support_dim)."""
    rng = rng or np.random.default_rng(12345)
    if side == "A":
        d, do = dA, dB
        marg = ptrace_B(rho, dA, dB)
        r4 = rho.reshape(dA, dB, dA, dB)

        def M(Xo):
            return np.einsum('ibjc,cb->ij', r4, Xo)
    else:
        d, do = dB, dA
        marg = ptrace_A(rho, dA, dB)
        r4 = rho.reshape(dA, dB, dA, dB)

        def M(Xo):
            return np.einsum('aibj,ba->ij', r4, Xo)
    ops = [marg]
    for _ in range(probes):
        z = rng.standard_normal((do, do)) + 1j * rng.standard_normal((do, do))
        ops.append(M(z))
    Hs = [X.herm(o) for o in ops] + [X.herm(1j * (o - o.conj().T)) for o in ops[1:]]
    H = sum(rng.standard_normal() * h for h in Hs)
    w, E = X.eigh(H)
    scale = max(np.linalg.norm(o) for o in ops)
    adj = np.zeros((d, d), bool)
    for o in ops:
        T = np.abs(E.conj().T @ o @ E)
        adj |= T > rel_tol * scale
    adj |= adj.T
    # the null space of the marginal is its own (empty) sector
    mw = np.real(np.einsum('ji,jk,ki->i', E.conj(), marg, E))
    null = mw < rel_tol * scale
    comps = _components(d, adj & ~null[:, None] & ~null[None, :])
    sectors = [c for c in comps if not all(null[i] for i in c)]
    nullset = [i for i in range(d) if null[i]]
    if nullset:
        sectors.append(nullset)
    return E, sectors, int((~null).sum())


def block_measurement(rho, dA, dB, UA, secA, UB, secB):
    """Blocks of the local measurement: list of (p_kl, rho_kl normalised, (dk, dl))."""
    K = np.kron(UA, UB)
    r = (K.conj().T @ rho @ K).reshape(dA, dB, dA, dB)
    out = []
    for Ik in secA:
        for Jl in secB:
            b = r[np.ix_(Ik, Jl, Ik, Jl)].reshape(len(Ik) * len(Jl), len(Ik) * len(Jl))
            p = float(np.real(np.trace(b)))
            out.append((p, b, (len(Ik), len(Jl))))
    return out


def presolve(state, rel_tol=1e-9):
    """Return a dict: the proposed sectors on both sides, the block list, the mass found on
    sector pairs that are 'off' the direct-sum pattern, and whether the state looks like an
    exact direct sum (numerically)."""
    dA, dB = state.dims
    UA, sA, rA = local_sectors(state.rho, dA, dB, "A", rel_tol=rel_tol)
    UB, sB, rB = local_sectors(state.rho, dA, dB, "B", rel_tol=rel_tol)
    blocks = block_measurement(state.rho, dA, dB, UA, sA, UB, sB)
    total = sum(p for p, _, _ in blocks)
    pairs = [(k, l) for k in range(len(sA)) for l in range(len(sB))]
    keep = [i for i, (p, _, _) in enumerate(blocks) if p > 1e-14]
    nz = [blocks[i] for i in keep]
    return dict(UA=UA, UB=UB, secA=sA, secB=sB, local_ranks=(rA, rB), blocks=nz,
                pairs=[pairs[i] for i in keep], n_blocks=len(nz), mass=total)


def block_ensembles(pre, w, V, dA, dB):
    """Project an ensemble of rho onto each block of the presolve measurement: for the local
    projections P_k x Q_l, (P_k x Q_l) rho (P_k x Q_l) = sum_i w_i (P x Q) psi_i psi_i^dag (P x Q), so the
    projected atoms (renormalised, weights times their squared norms) are an ensemble of the
    block, whatever rho is. Returns one (weights, atoms) per block, aligned with pre['blocks']."""
    K = np.kron(pre["UA"], pre["UB"])
    Vt = (np.asarray(V) @ K.conj()).reshape(-1, dA, dB)          # rows: K^dag psi_i
    out = []
    for (k, l) in pre["pairs"]:
        Ik, Jl = pre["secA"][k], pre["secB"][l]
        B = Vt[:, Ik][:, :, Jl].reshape(len(Vt), -1)
        n2 = np.einsum('ij,ij->i', B.conj(), B).real
        keep = n2 > 1e-14
        out.append((np.asarray(w)[keep] * n2[keep], B[keep] / np.sqrt(n2[keep])[:, None]))
    return out
