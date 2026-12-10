"""The fixed benchmark suite of waves/algorithm-01-lower.md.

Every instance is rebuilt deterministically from (class, d, parameter, seed); nothing is stored
but this code. `instances(d)` lists them; `build(spec)` returns (State, exact or None).
The seed of an instance is a hash of its name, so adding instances never changes others.
"""
import hashlib
import numpy as np
from .core import State, haar_unitary, local
from . import scalar as S


def _rng(name):
    h = int(hashlib.sha256(name.encode()).hexdigest()[:12], 16)
    return np.random.default_rng(h)


def iso(d, F):
    N = d * d
    v = np.eye(d).reshape(-1) / np.sqrt(d)
    P = np.outer(v, v).astype(complex)
    return F * P + (1 - F) * (np.eye(N) - P) / (N - 1)


def swap(d):
    N = d * d
    Fm = np.zeros((N, N), dtype=complex)
    for a in range(d):
        for b in range(d):
            Fm[a * d + b, b * d + a] = 1
    return Fm


def werner(d, f):
    N = d * d
    Fm = swap(d)
    ps = (1 + f) / 2
    return ps * (np.eye(N) + Fm) / 2 / (d * (d + 1) / 2) + (1 - ps) * (np.eye(N) - Fm) / 2 / (d * (d - 1) / 2)


def ginibre(N, r, rng):
    G = rng.standard_normal((N, r)) + 1j * rng.standard_normal((N, r))
    rho = G @ G.conj().T
    return rho / np.trace(rho).real


def rotate(rho, d, rng):
    return local(rho, haar_unitary(d, rng), haar_unitary(d, rng))


def perturb(rho, eps, rng):
    """(1 - s) rho + s sigma, sigma Ginibre full rank, s so that the trace distance is eps."""
    N = rho.shape[0]
    sig = ginibre(N, N, rng)
    t = 0.5 * np.abs(np.linalg.eigvalsh(sig - rho)).sum()
    s = eps / t
    return (1 - s) * rho + s * sig


def embed_blocks(d, sectorsA, sectorsB, blocks, weights):
    """Direct sum of blocks on locally orthogonal sectors (index lists), dims d x d."""
    N = d * d
    rho = np.zeros((N, N), dtype=complex)
    for IA, IB, b, w in zip(sectorsA, sectorsB, blocks, weights):
        idx = np.array([a * d + bb for a in IA for bb in IB])
        rho[np.ix_(idx, idx)] += w * b
    return rho


def tiles():
    """The 3x3 bound-entangled state of the 'tiles' unextendible product basis (Bennett et al.,
    PRL 82, 5385 (1999)): rho = (1 - sum of the 5 UPB projectors)/4. PPT, entangled."""
    e = np.eye(3)
    s = 1 / np.sqrt(2)
    vecs = [np.kron(e[0], s * (e[0] - e[1])), np.kron(s * (e[0] - e[1]), e[2]),
            np.kron(e[2], s * (e[1] - e[2])), np.kron(s * (e[1] - e[2]), e[0])]
    sv = (e[0] + e[1] + e[2]) / np.sqrt(3)
    vecs.append(np.kron(sv, sv))
    P = sum(np.outer(v, v) for v in vecs)
    return ((np.eye(9) - P) / 4).astype(complex)


def thermal(d, beta, rng, terms=3):
    def gue(n):
        z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
        return (z + z.conj().T) / (2 * np.sqrt(n))
    H = sum(np.kron(gue(d), gue(d)) for _ in range(terms))
    H = H + 0.3 * (np.kron(gue(d), np.eye(d)) + np.kron(np.eye(d), gue(d)))
    w, V = np.linalg.eigh(H)
    p = np.exp(-beta * (w - w[0]))
    p /= p.sum()
    return (V * p) @ V.conj().T


def shared_draw(d, r, seed):
    """The Wishart draw of the Rust fixture (al-fast `random --d d --rank r --seed seed`),
    reproduced by the prover's port `benchmark.wishart` (src/al-lower, imported, not edited)."""
    import os
    import sys
    here = os.path.join(os.path.dirname(__file__), "..", "..", "al-lower")
    if here not in sys.path:
        sys.path.insert(0, here)
    from benchmark import wishart
    a = np.asarray(wishart(d, r, seed), complex).reshape(d * d, r)
    return a @ a.conj().T


def instances(d):
    out = []
    for t in (0.1, 0.5, 0.9):
        out.append(("iso_rot", f"iso_rot-d{d}-t{t}", dict(t=t)))
    for f in (-0.2, -0.6, -1.0):
        out.append(("werner_rot", f"werner_rot-d{d}-f{f}", dict(f=f)))
    for eps in (1e-3, 1e-2, 1e-1):
        out.append(("iso_pert", f"iso_pert-d{d}-e{eps}", dict(t=0.5, eps=eps)))
        out.append(("werner_pert", f"werner_pert-d{d}-e{eps}", dict(f=-0.6, eps=eps)))
    for r in (2, 4, 8, 16, 32, 64, d * d):
        if r <= d * d and not (r == 64 and d * d == 64):
            out.append(("random", f"random-d{d}-r{r}", dict(r=r)))
    out.append(("blocks", f"blocks-d{d}-a", dict(kind="a")))
    if d >= 5:
        out.append(("blocks", f"blocks-d{d}-b", dict(kind="b")))
    out.append(("filtered", f"filtered-d{d}-s0.3", dict(s=0.3)))
    out.append(("filtered", f"filtered-d{d}-s1.0", dict(s=1.0)))
    out.append(("ppt", f"ppt-d{d}", dict()))
    for p in (0.2, 0.5, 0.9):
        out.append(("noise", f"noise-d{d}-p{p}", dict(p=p)))
    for beta in (0.5, 2.0, 8.0):
        out.append(("thermal", f"thermal-d{d}-b{beta}", dict(beta=beta)))
    if d == 20:
        # the shared full-rank draw of al-lower, al-fast round 2 and al-copies (seed 20281610)
        out.append(("shared", "shared-d20-r400", dict(seed=20281610, r=400)))
    return [dict(cls=c, name=n, d=d, **p) for c, n, p in out]


def build(spec):
    """Returns (State, exact value or None)."""
    d, cls, name = spec["d"], spec["cls"], spec["name"]
    rng = _rng(name)
    N = d * d
    exact = None
    if cls == "iso_rot":
        F = 1 / d + (1 - 1 / d) * spec["t"]
        rho = rotate(iso(d, F), d, rng)
        exact = S.iso_exact(d, F)
    elif cls == "werner_rot":
        rho = rotate(werner(d, spec["f"]), d, rng)
        exact = S.werner_exact(spec["f"])
    elif cls == "iso_pert":
        F = 1 / d + (1 - 1 / d) * spec["t"]
        rho = perturb(rotate(iso(d, F), d, rng), spec["eps"], rng)
    elif cls == "werner_pert":
        rho = perturb(rotate(werner(d, spec["f"]), d, rng), spec["eps"], rng)
    elif cls == "random":
        rho = ginibre(N, spec["r"], rng)
    elif cls == "blocks":
        if spec["kind"] == "a":
            a = d // 2 if d > 3 else 2
            secA = [list(range(a)), list(range(a, d))]
            b1 = iso(a, 1 / a + (1 - 1 / a) * 0.6)
            b2 = werner(d - a, -0.8) if d - a >= 2 else np.ones((1, 1), complex)
            e2 = S.werner_exact(-0.8) if d - a >= 2 else 0.0
            rho = embed_blocks(d, secA, secA, [b1, b2], [0.5, 0.5])
            exact = 0.5 * S.iso_exact(a, 1 / a + (1 - 1 / a) * 0.6) + 0.5 * e2
        else:
            # three sectors on A paired with three on B, unequal sizes; isotropic blocks
            s1 = d // 2
            s2 = (d - s1) // 2
            s3 = d - s1 - s2
            sizes = [s1, s2, s3]
            cuts = np.cumsum([0] + sizes)
            sec = [list(range(cuts[i], cuts[i + 1])) for i in range(3)]
            Fs = [0.8, 0.5, 0.9]
            ws = [0.5, 0.3, 0.2]
            bl, ex = [], 0.0
            for s, F, w in zip(sizes, Fs, ws):
                FF = 1 / s + (1 - 1 / s) * F if s > 1 else 1.0
                bl.append(iso(s, FF) if s > 1 else np.ones((1, 1), complex))
                ex += w * (S.iso_exact(s, FF) if s > 1 else 0.0)
            rho = embed_blocks(d, sec, sec, bl, ws)
            exact = ex
        rho = rotate(rho, d, rng)
    elif cls == "filtered":
        F = 1 / d + (1 - 1 / d) * 0.5
        s = spec["s"]
        A = np.eye(d) + s * (rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))) / np.sqrt(2 * d)
        Bf = np.eye(d) + s * (rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))) / np.sqrt(2 * d)
        K = np.kron(A, Bf)
        rho = K @ iso(d, F) @ K.conj().T
        rho /= np.trace(rho).real
    elif cls == "ppt":
        k = d // 3
        if k == 0:
            raise ValueError("ppt needs d >= 3")
        secs = [list(range(3 * i, 3 * i + 3)) for i in range(k)]
        ws = np.ones(k) / k
        rho = embed_blocks(d, secs, secs, [tiles()] * k, ws)
        rho = rotate(rho, d, rng)
    elif cls == "noise":
        psi = rng.standard_normal(N) + 1j * rng.standard_normal(N)
        psi /= np.linalg.norm(psi)
        rho = spec["p"] * np.outer(psi, psi.conj()) + (1 - spec["p"]) * np.eye(N) / N
    elif cls == "thermal":
        rho = thermal(d, spec["beta"], rng)
    elif cls == "shared":
        rho = shared_draw(d, spec["r"], spec["seed"])
    else:
        raise ValueError(cls)
    rho = 0.5 * (rho + rho.conj().T)
    rho = rho / np.trace(rho).real
    return State(rho, (d, d), name=name, meta=dict(spec)), exact
