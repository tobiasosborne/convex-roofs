"""The portfolio of lower bounds on the entanglement of formation E_F.

Every bound is a pure function   bound(state, **options) -> Result
with no global state. Result.value is a PROVED lower bound on E_F(rho) for the input matrix,
up to the stated floating-point allowance (subtracted, never added); Result.record says which
inequality, its source, its hypotheses, how floating point was handled, and the parameters
needed to check it again (large arrays, such as a field, go to
Result.payload; src/al-race/replay.py stores and replays them). A number that is not proved is returned with kind="search" and is
never used as L.

Costs f. Unless a record says otherwise a bound holds only for f = entropy (E_F).
"""
from dataclasses import dataclass, field
import time
import numpy as np

from . import xp as X
from . import scalar as S
from .core import (ptrans_B, realign, ptrace_A, ptrace_B, entropy_bits, State)

U = 2.0 ** -53


@dataclass
class Result:
    name: str
    value: float
    kind: str = "proved"          # "proved" or "search"
    time: float = 0.0
    record: dict = field(default_factory=dict)
    payload: dict = field(default_factory=dict)   # things other bounds may reuse (not printed)


def _timed(fn):
    def wrap(state, **kw):
        t0 = time.perf_counter()
        r = fn(state, **kw)
        r.time = time.perf_counter() - t0
        return r
    wrap.__name__ = fn.__name__
    wrap.__doc__ = fn.__doc__
    return wrap


# ----------------------------------------------------------------------------------------------
# helpers with rounding rules

def entropy_lower_upper(ev):
    """Entropy of a computed spectrum ev with per-eigenvalue allowance e: returns (lo, hi).
    For |x - y| <= e <= 1/e: |eta(x) - eta(y)| <= eta(e) with eta(t) = -t log2 t."""
    ev = np.asarray(ev, float)
    n = ev.shape[-1]
    return ev, n


def entropy_interval(A):
    """Von Neumann entropy (bits) of a Hermitian PSD matrix A (trace about one) with an interval
    from the eigenvalue allowance e: each eigenvalue is within e of an exact one; eta is
    -t log2 t, which moves by at most eta(e) when its argument moves by e <= 1/e."""
    w = X.eigvalsh(X.herm(A))
    e = float(X.eig_err(A)) + float(np.abs(np.clip(w, None, 0)).max(initial=0))
    s = float(entropy_bits(w))
    de = len(w) * float(-e * np.log2(e)) if e > 0 else 0.0
    return s - de, s + de


def trace_norm_lower(M, hermitian=True):
    """Lower bound on ||M||_1 from LAPACK: computed values minus n times the allowance."""
    if hermitian:
        v = X.eigvalsh(X.herm(M))
    else:
        v = X.svdvals(M)
    e = float(X.eig_err(M))
    return float(np.abs(v).sum() - len(v) * e), e


def winter_continuity(eps, d):
    """Winter, Commun. Math. Phys. 347, 291 (2016), Corollary 4 (refs/winter-2015-tight-continuity-
    1507.07775): if (1/2)||rho - sigma||_1 <= eps then |E_F(rho) - E_F(sigma)| <= delta log2 d +
    (1 + delta) h2(delta / (1 + delta)), delta = sqrt(eps (2 - eps)), d the smaller local dimension."""
    eps = float(min(max(eps, 0.0), 1.0))
    if eps == 0:
        return 0.0
    dl = np.sqrt(eps * (2 - eps))
    return float(dl * np.log2(d) + (1 + dl) * S.h2(dl / (1 + dl)))


# ----------------------------------------------------------------------------------------------
# 1. conditional entropy

@_timed
def cond(state: State, **kw):
    """E_F >= max(S(rho_A) - S(rho), S(rho_B) - S(rho), 0).

    Proof: for any ensemble {p_i, psi_i} of rho, the Holevo quantity of the ensemble on AB is
    S(rho) - sum p_i S(psi_i) = S(rho); on A it is S(rho_A) - sum p_i S(psi_i,A); the Holevo
    quantity does not increase under the partial trace (it is a mutual information with a
    classical register, monotone under local channels). So sum p_i S(psi_i,A) >= S(rho_A) - S(rho).
    Holds for f = entropy only."""
    dA, dB = state.dims
    sAB = entropy_interval(state.rho)
    sA = entropy_interval(ptrace_B(state.rho, dA, dB))
    sB = entropy_interval(ptrace_A(state.rho, dA, dB))
    v = max(sA[0] - sAB[1], sB[0] - sAB[1], 0.0)
    return Result("cond", v, record=dict(
        statement="E_F >= S(rho_X) - S(rho), X = A, B (Holevo quantity monotone under partial trace)",
        source="standard; nodes/al-race.md, bound 1",
        numerics="eigenvalue allowance 8 n u ||.||_F; entropy moved by n * eta(allowance)",
        S_A=sA, S_B=sB, S_AB=sAB, costs="entropy only"))


# ----------------------------------------------------------------------------------------------
# 2. Chen-Albeverio-Fei

def _cut_local_rank(state, m):
    """rho projected onto the top-m eigenvectors of a reduced state of rank <= m, renormalised, and
    a bound on half its trace distance to rho. Refuses m below both local ranks. A rank counts the
    eigenvalues above the eigenvalue allowance."""
    if isinstance(m, bool) or not isinstance(m, (int, np.integer)) or m < 1:
        raise ValueError(f"caf: m must be a positive integer, got {m!r}")
    dA, dB = state.dims
    ranks = []
    for side, marg in (("A", ptrace_B(state.rho, dA, dB)), ("B", ptrace_A(state.rho, dA, dB))):
        w, V = X.eigh(X.herm(marg))
        e = float(X.eig_err(marg))
        ranks.append(int(np.sum(w > e)))
        if ranks[-1] <= m:
            P = V[:, -m:] @ V[:, -m:].conj().T
            K = np.kron(P, np.eye(dB)) if side == "A" else np.kron(np.eye(dA), P)
            rho = X.herm(K @ state.rho @ K)
            tail = float(np.clip(w[:-m], 0, None).sum()) + len(w) * e
            return rho / np.trace(rho).real, float(np.sqrt(tail))
    raise ValueError(f"caf: m = {m} is below the local ranks {tuple(ranks)}")


@_timed
def caf(state: State, m=None, **kw):
    """Chen, Albeverio, Fei, PRL 95, 210501 (2005), Theorem, Eqs. (6)-(11)
    (refs/chen-2005-eof-lower-bound-quant-ph-0511155): E_F(rho) >= co R_m(Lambda),
    Lambda = max(||rho^Gamma||_1, ||R(rho)||_1), m = min(dA, dB), R_m as in scalar.py.

    Hypotheses: (H1) for pure psi with Schmidt probabilities mu, ||psi^Gamma||_1 = ||R(psi)||_1 =
    (sum sqrt mu)^2 (CAF Eq. (4)); (H2) both norms are convex; (H3) co R_m is convex and
    nondecreasing on [1, m] (it is convex, >= 0 and vanishes at 1). We use the validated lower
    envelope of scalar.iso_envelope in place of co R_m, which needs neither the explicit form of
    CAF Eq. (12) (stated there as proved only for m = 2, 3) nor Terhal-Vollbrecht Lemma 2.
    m may be smaller than min(dA, dB) only when a reduced state has rank <= m (then every pure
    state in the support has at most m Schmidt probabilities); a smaller m is refused. The state is
    then projected onto the top-m eigenvectors of that reduced state, and Winter's Cor. 4 is paid
    for the weight t cut off (half trace distance <= sqrt t). The race never passes m."""
    dA, dB = state.dims
    rho, cut = state.rho, 0.0
    if m is None:
        m = min(dA, dB)
    elif m < min(dA, dB):
        rho, cut = _cut_local_rank(state, m)
    l1, e1 = trace_norm_lower(ptrans_B(rho, dA, dB), hermitian=True)
    l2, e2 = trace_norm_lower(realign(rho, dA, dB), hermitian=False)
    lam = max(l1, l2, 1.0)
    v = max(S.iso_lower(m, lam) - winter_continuity(cut, min(dA, dB)), 0.0)
    return Result("caf", v, record=dict(
        statement="E_F >= co R_m(max(||rho^Gamma||_1, ||R(rho)||_1))",
        source="Chen-Albeverio-Fei PRL 95 210501 (2005), Theorem, Eqs. (6)-(11)",
        hypotheses="pure-state identity CAF Eq.(4); convexity of trace norms; envelope from "
                   "Terhal-Vollbrecht Eqs.(13)-(17) (all two-value candidates), see scalar.py",
        numerics="trace norms: LAPACK values minus n * 8 n u ||.||_F; envelope on a grid of 2e5 "
                 "points using monotonicity of R_m, minus 1e-12",
        pt_norm=l1, realign_norm=l2, Lambda=lam, m=m, costs="entropy only (R_m is for entropy)"))


# ----------------------------------------------------------------------------------------------
# 3. frames: isotropic and Werner overlaps after a local unitary

def _phi_v(V):
    d = V.shape[0]
    return V.reshape(-1) / np.sqrt(d)


def _unitarity_defect(V):
    return float(np.linalg.norm(V.conj().T @ V - np.eye(V.shape[0])))


def frame_search(Q, d, maximize=True, starts=6, iters=300, rng=None, seeds=()):
    """Heuristic search over unitaries V of <Phi_V|Q|Phi_V>, Phi_V = vec(V)/sqrt(d).
    Polar iteration V <- polar(mat((Q + c) vec V)) (monotone for PSD Q + c). Any V is valid."""
    rng = rng or np.random.default_rng(0)
    Qs = Q if maximize else -Q
    w, vecs = X.eigh(Qs)
    c = -w[0] + 1e-9
    Qp = Qs + c * np.eye(Q.shape[0])
    cands = [X.polar(vecs[:, -1].reshape(d, d))]
    cands += [X.polar(s) for s in seeds]
    for _ in range(starts):
        z = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
        cands.append(X.polar(z))
    best, bestV = -np.inf, None
    for V in cands:
        val = -np.inf
        for it in range(iters):
            v = _phi_v(V)
            nv = np.real(v.conj() @ Qp @ v)
            if nv - val < 1e-14 * max(1.0, abs(nv)):
                val = nv
                break
            val = nv
            V = X.polar((Qp @ v).reshape(d, d))
        if val > best:
            best, bestV = val, V
    return bestV


@_timed
def frame_iso(state: State, starts=6, rng=None, seeds=(), V=None, **kw):
    """For every unitary V: E_F(rho) >= co R_d(d <Phi_V|rho|Phi_V>) (twirl over U x conj(U) after
    the local unitary V^dagger x 1; Terhal-Vollbrecht Lemma 1 with Eqs. (7)-(8), envelope as in
    caf). Dominated by caf, since d <Phi_V|rho|Phi_V> <= ||rho^Gamma||_1 (CAF text before Eq.(5)
    and al-lower Statement 2); kept to measure that domination. Square local spaces only."""
    dA, dB = state.dims
    if dA != dB:
        raise ValueError("frame_iso needs dA == dB")
    d = dA
    if V is None:           # a given V (a replay) is priced as it is
        V = frame_search(state.rho, d, True, starts=starts, rng=rng, seeds=seeds)
    v = _phi_v(V)
    F = float(np.real(v.conj() @ state.rho @ v))
    err = 4 * _unitarity_defect(V) + 8 * d * d * U * float(np.linalg.norm(state.rho))
    Fl = F - err
    val = S.iso_lower(d, d * Fl)
    return Result("frame_iso", val, record=dict(
        statement="E_F >= co R_d(d <Phi_V|rho|Phi_V>) for any unitary V",
        source="Terhal-Vollbrecht PRL 85, 2625 (2000), Lemma 1; local-unitary invariance",
        numerics="V from polar factor; allowance 4||V^dag V - 1||_F + 8 d^2 u ||rho||_F on F",
        F=F, costs="entropy only"), payload=dict(V=V))


@_timed
def frame_werner(state: State, starts=6, rng=None, seeds=(), V=None, **kw):
    """For every unitary V: E_F(rho) >= eps2(max(0, -w)), w = tr(rho F_V),
    F_V = (V x 1) F (V^dag x 1) the swap rotated on A (Vollbrecht-Werner PRA 64, 062307, Eq. (56)
    with the pure-state inequality before it, applied to (V^dag x 1) rho (V x 1)).
    Since F_V^Gamma = d |Phi_V><Phi_V| (partial transpose on B), w = d <Phi_V|rho^Gamma|Phi_V>, and
    the search minimises that. Square local spaces only."""
    dA, dB = state.dims
    if dA != dB:
        raise ValueError("frame_werner needs dA == dB")
    d = dA
    G = ptrans_B(state.rho, d, d)
    if V is None:           # a given V (a replay) is priced as it is
        V = frame_search(G, d, False, starts=starts, rng=rng, seeds=seeds)
    v = _phi_v(V)
    w = d * float(np.real(v.conj() @ G @ v))
    err = d * (4 * _unitarity_defect(V) + 8 * d * d * U * float(np.linalg.norm(G)))
    c = -(w + err)
    val = float(S.eps2(max(0.0, c))) if c > 0 else 0.0
    return Result("frame_werner", val, record=dict(
        statement="E_F >= eps2(-tr(rho F_V)) for any unitary V",
        source="Vollbrecht-Werner PRA 64 062307 (2001), Eq. (56) and Sec. IV.C",
        numerics="allowance d(4||V^dag V - 1||_F + 8 d^2 u ||rho^Gamma||_F) on w",
        w=w, costs="entropy only"), payload=dict(V=V))


# ----------------------------------------------------------------------------------------------
# 4. subspace bounds (support of rho)

def support(state: State, rank=None, tol=1e-12):
    """Split rho = rho_r + rest with rho_r the part on the top-r eigenvectors. Returns
    (Vr (N x r), lam (r,), eps) with eps >= (1/2)||rho - rho_r / tr rho_r||_1."""
    w, V = state.eig()
    if rank is None:
        rank = int(np.sum(w > tol * max(w[-1], 1e-300)))
    rank = max(rank, 1)
    lam = w[::-1][:rank]
    Vr = V[:, ::-1][:, :rank]
    rest = float(np.abs(w[::-1][rank:]).sum())
    t = float(lam.sum())
    eps = 0.5 * (rest + abs(1 - t) + rest) + float(X.eig_err(state.rho)) * len(w)
    return Vr, lam, eps


def min_entropy_cap(h):
    """Least entropy of a probability vector with every entry <= h: k = floor(1/h) entries h and
    one entry 1 - k h (minimum of a concave function on a polytope is at a vertex)."""
    h = float(min(max(h, 0.0), 1.0))
    if h >= 1:
        return 0.0
    k = int(np.floor(1.0 / h))
    rest = max(1.0 - k * h, 0.0)
    return float(entropy_bits(np.array([h] * k + [rest])))


@_timed
def subspace_overlap(state: State, rank=None, **kw):
    """Every pure psi in the support V has largest Schmidt probability
    mu_max = max_{a,b} |<ab|psi>|^2 <= max_{a,b} <ab|Pi_V|ab> = max <a b*|Pi_V^Gamma|a b*>
    <= lambda_max(Pi_V^Gamma) =: h. So S(psi_A) >= H_min(h) := min{H(mu) : mu_i <= h} and
    E_F(rho_r) >= H_min(h); with Winter's continuity for the cut-off part."""
    dA, dB = state.dims
    Vr, lam, eps = support(state, rank)
    P = Vr @ Vr.conj().T
    G = ptrans_B(P, dA, dB)
    h = float(X.eigvalsh(X.herm(G))[-1] + X.eig_err(G))
    v = min_entropy_cap(h) - winter_continuity(eps, min(dA, dB))
    return Result("subspace_overlap", max(v, 0.0), record=dict(
        statement="E_F >= min{H(mu): mu_i <= lambda_max(Pi_V^Gamma)} - Winter(eps)",
        source="nodes/al-race.md, bound 3 (elementary); Winter CMP 2016 Cor. 4 for the cut",
        numerics="h rounded up by the eigenvalue allowance", h=h, rank=Vr.shape[1], eps=eps,
        costs="any Schur-concave f, with H replaced by f"))


def twoboson_matrix(Vr, dA, dB):
    """M on Sym^2(V): <v_i v_j|F_A|v_k v_l> = tr(Psi_i^dag Psi_l Psi_j^dag Psi_k), symmetrised.
    Returns (Msym (s x s), pairs (s x 2), norms) in the orthonormal basis e_ii, (e_ij+e_ji)/sqrt2."""
    r = Vr.shape[1]
    Psi = Vr.T.reshape(r, dA, dB)
    Xt = np.einsum('iab,lac->ilbc', Psi.conj(), Psi)              # (r, r, dB, dB)
    A = Xt.reshape(r * r, dB * dB)
    Bm = np.swapaxes(Xt, 2, 3).reshape(r * r, dB * dB)
    G = A @ Bm.T                                                    # G[(i,l),(j,k)]
    M = G.reshape(r, r, r, r).transpose(0, 2, 3, 1)                # M[i,j,k,l]
    iu, ju = np.triu_indices(r)
    c = np.where(iu == ju, 1.0, 1 / np.sqrt(2))
    # <e_ij| M |e_kl> with e_ij = c_ij (|ij> + |ji>) for i<j, |ii> for i=j
    I, J = iu[:, None], ju[:, None]
    K, L = iu[None, :], ju[None, :]
    Ms = M[I, J, K, L] + M[J, I, K, L] + M[I, J, L, K] + M[J, I, L, K]
    Ms = Ms * (c[:, None] * c[None, :])
    # diagonal-diagonal entries were counted four times, mixed ones twice
    fi = np.where(iu == ju, 0.5, 1.0)
    Ms = Ms * (fi[:, None] * fi[None, :])
    return X.herm(Ms), (iu, ju, c)


@_timed
def purity2(state: State, rank=None, max_sym=2100, **kw):
    """Every pure psi in V has tr psi_A^2 = <psi psi|F_A|psi psi> <= P := lambda_max(F_A on Sym^2 V)
    (psi x psi lies in Sym^2 V), and S(psi_A) >= -log2 tr psi_A^2 (Jensen). So E_F >= -log2 P,
    minus Winter's continuity for the cut-off part. Dense in dimension r(r+1)/2."""
    dA, dB = state.dims
    Vr, lam, eps = support(state, rank)
    r = Vr.shape[1]
    if r * (r + 1) // 2 > max_sym:
        raise ValueError(f"purity2: Sym^2 dimension {r*(r+1)//2} > max_sym {max_sym}")
    Ms, _ = twoboson_matrix(Vr, dA, dB)
    P = float(X.eigvalsh(Ms)[-1] + X.eig_err(Ms))
    v = -np.log2(min(P, 1.0)) - winter_continuity(eps, min(dA, dB))
    return Result("purity2", max(float(v), 0.0), record=dict(
        statement="E_F >= -log2 lambda_max(F_A restricted to Sym^2(supp rho)) - Winter(eps)",
        source="Jensen; two-copy swap trick (al-simplex reviewer's 'purity'); nodes/al-race.md",
        numerics="lambda_max rounded up by the eigenvalue allowance", P=P, rank=r, eps=eps,
        costs="entropy and any f >= -log2 purity (e.g. Renyi-alpha, alpha <= 2)"),
        payload=dict(Ms=Ms))


# ----------------------------------------------------------------------------------------------
# 5. continuity from the aligned symmetric state

def _twirl_iso(rho, V, d):
    """The isotropic state with the same overlap with Phi_V, rotated back by V."""
    v = _phi_v(V)
    F = float(np.real(v.conj() @ rho @ v))
    P = np.outer(v, v.conj())
    N = d * d
    return F * P + (1 - F) * (np.eye(N) - P) / (N - 1), F


def _twirl_werner(rho, V, d):
    """The Werner state with the same tr(rho F_V), rotated back."""
    N = d * d
    Fm = np.zeros((N, N))
    for a in range(d):
        for b in range(d):
            Fm[a * d + b, b * d + a] = 1
    K = np.kron(V, np.eye(d))
    FV = K @ Fm @ K.conj().T
    w = float(np.real(np.trace(rho @ FV)))
    Ps, Pa = (np.eye(N) + FV) / 2, (np.eye(N) - FV) / 2
    ps = (1 + w) / 2
    return ps * Ps / (d * (d + 1) / 2) + (1 - ps) * Pa / (d * (d - 1) / 2), w


@_timed
def continuity(state: State, V_iso=None, V_wer=None, **kw):
    """E_F(rho) >= E_F(sigma) - Winter(eps) for sigma the aligned isotropic or Werner state
    (whose E_F is the validated envelope value: caf for isotropic, eps2 for Werner, exact on
    those states) and eps >= (1/2)||rho - sigma||_1."""
    dA, dB = state.dims
    if dA != dB:
        raise ValueError("continuity needs dA == dB")
    d = dA
    best, rec = 0.0, {}
    for kind, V in (("iso", V_iso), ("werner", V_wer)):
        if V is None:
            continue
        V = X.polar(V)
        if kind == "iso":
            sig, F = _twirl_iso(state.rho, V, d)
            Es = S.iso_lower(d, d * (F - 1e-12))
        else:
            sig, w = _twirl_werner(state.rho, V, d)
            Es = float(S.eps2(max(0.0, -(w + 1e-12))))
        tn, e = trace_norm_lower(state.rho - sig)
        eps = 0.5 * (tn + 2 * len(sig) * e)
        v = Es - winter_continuity(eps, d)
        rec[kind] = dict(E_sigma=Es, eps=eps, value=v)
        best = max(best, v)
    return Result("continuity", best, record=dict(
        statement="E_F(rho) >= E_F(sigma) - Winter(eps), sigma aligned isotropic/Werner",
        source="Winter CMP 347, 291 (2016), Cor. 4; TV Lemma 1; VW Eq. (56)",
        numerics="trace distance rounded up by n * allowance; sigma's E_F rounded down",
        parts=rec, costs="entropy only"))


# ----------------------------------------------------------------------------------------------
# 6. local projections: two-qubit blocks (Wootters) and general sectors

def sector_blocks(rho, dA, dB, UA, UB, partA, partB):
    """Blocks (P_k x Q_l) rho (P_k x Q_l) in the local bases UA, UB (columns), sectors given as
    lists of index lists. Returns list of (k, l, block (unnormalised), sizes)."""
    K = np.kron(UA, UB)
    r = (K.conj().T @ rho @ K).reshape(dA, dB, dA, dB)
    out = []
    for k, Ik in enumerate(partA):
        for l, Jl in enumerate(partB):
            b = r[np.ix_(Ik, Jl, Ik, Jl)].reshape(len(Ik) * len(Jl), len(Ik) * len(Jl))
            out.append((k, l, b, (len(Ik), len(Jl))))
    return out


def pairs(d):
    P = [[2 * i, 2 * i + 1] for i in range(d // 2)]
    if d % 2:
        P.append([d - 1])
    return P


@_timed
def wootters_pairs(state: State, UA=None, UB=None, **kw):
    """Local projective measurement onto two-dimensional sectors {span(u_{2i}, u_{2i+1})} on each
    side (bases UA, UB arbitrary). E_F is an entanglement monotone (does not increase on average
    under a local measurement with the outcome kept: Vidal, J. Mod. Opt. 47, 355 (2000), refs/
    vidal-1998-entanglement-monotones-quant-ph-9807077; Bennett et al. PRA 54, 3824 (1996)):
    E_F(rho) >= sum_kl p_kl E_F(rho_kl). Each 2x2 block by Wootters Eq. (10); 1 x n blocks are 0."""
    dA, dB = state.dims
    UA = np.eye(dA) if UA is None else UA
    UB = np.eye(dB) if UB is None else UB
    bl = sector_blocks(state.rho, dA, dB, UA, UB, pairs(dA), pairs(dB))
    four = np.array([b for (_, _, b, sz) in bl if sz == (2, 2)])
    if len(four) == 0:
        return Result("wootters_pairs", 0.0)
    p = np.real(np.trace(four, axis1=1, axis2=2))
    C, err = S.concurrence(four)           # homogeneous: C(block) = p * C(block / p)
    Cn = np.where(p > 0, np.clip(C - err, 0, None) / np.where(p > 0, p, 1), 0)
    v = float(np.sum(np.clip(p, 0, None) * S.wootters_E(Cn))) * (1 - 1e-12)
    return Result("wootters_pairs", v, record=dict(
        statement="E_F >= sum over pair sectors p_kl E_Wootters(rho_kl)",
        source="LOCC monotonicity (Vidal 2000; Bennett et al. 1996); Wootters PRL 80 2245, Eq.(10)",
        numerics="concurrence lowered by the allowance of scalar.concurrence; times (1 - 1e-12)",
        costs="entropy only (Wootters' formula)"), payload=dict(UA=UA, UB=UB))
