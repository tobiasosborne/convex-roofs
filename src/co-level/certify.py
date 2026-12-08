"""Exact checker for the dual certificates of the levels L_N^pol and L_N^S (node co-level).

Question.  Given a witness W (a Hermitian matrix on V with dyadic-rational entries) and a dyadic
rational e, prove in exact arithmetic that the certificate operator

    H_N - dGamma(W)/N - e I          (polynomial level, node bo-lift), or
    M_N - dGamma(W)/N - e I          (Schur level, nodes bo-formation, bo-schur)

is positive semidefinite on Sym^N V, after lowering e by a proved amount.  Then, by the dual
formula of bo-lift (eq. bo-lift-field), every state Gamma on Sym^N V with Gamma^(1) = rho has
Tr(H_N Gamma) >= Tr(W rho) + e_cert, so  L_N >= Tr(W rho) + e_cert,  a certified lower bound.

This module imports nothing from the solver (level.py); it shares no code with it.  It works with
the exact rational values of the floating-point inputs (every float is a dyadic rational).

Method (all steps exact unless marked "hint").
 1. Unnormalised symmetric basis.  For an occupation alpha of the r modes, s_alpha is the sum of
    all words with occupation alpha; <s_alpha|s_beta> = delta N!/alpha!.  For a k-body operator,
        <s_alpha| K (x) I |s_beta> = sum_tau (N-k)!/tau! * Kred[alpha-tau, beta-tau],
    Kred[g,h] = sum of K[u,v] over words u of occupation g and v of occupation h.  These Gram
    entries are rational; positivity of an operator is positivity of its Gram matrix.
 2. The Gram matrix is congruence-scaled by powers of two (close to the orthonormal basis) and
    multiplied by a common denominator: an exact integer Hermitian matrix T.
 3. Hint: a floating-point Cholesky factor of T is rounded to an integer matrix L.
    Exact: R = 2^(2t) T - 2^m L L^dagger is computed in integers (products by float64 limbs whose
    partial sums stay below 2^53, hence exact), and lambda_low(T) >= -max_i sum_j |R_ij| / 2^(2t)
    (Gershgorin), because L L^dagger >= 0.  This shift is converted into a lowering of e.
 4. Schur level: M_N >= (1/N) sum_lambda l_lambda Q_lambda with dyadic l_lambda <= log2 f^lambda
    (proved by series with positive terms), and Q_lambda, Alice's permutation-type projectors on
    Sym^N(A (x) B), built exactly per (Alice weight, Bob weight) block as Lagrange polynomials in
    Z = T_swap + kappa C3 (sum of transpositions and sum of 3-cycles of Alice's slots), which act on
    type lambda by sum of contents and sum of squared contents minus N(N-1)/2 (Jucys-Murphy).  The
    exact identity prod_lambda (Z - z_lambda) = 0 is verified in every block.

Command (used through level.py, and directly by the tests):
    bin/light -- .venv/bin/pytest test/co-level
Checks: test/co-level/test_certify.py (exact identities, refusals, a wrong certificate is rejected).
"""
from __future__ import annotations

import math
from collections import defaultdict
from fractions import Fraction
from itertools import product

import numpy as np

__all__ = ["certify_pol", "certify_formation", "exact_rho", "log2_lower", "schur_projector_ranks"]


# ----------------------------------------------------------------------------- exact inputs

def _frac_array(x):
    """Exact Fractions of the real and imaginary parts of a numeric array."""
    x = np.asarray(x)
    re = np.vectorize(lambda v: Fraction(float(v)), otypes=[object])(np.real(x))
    im = np.vectorize(lambda v: Fraction(float(v)), otypes=[object])(np.imag(x))
    return re, im


def exact_rho(rho):
    """Exact state used by the certificate: Hermitian part of the float input, normalised.

    Returns (re, im, modes): Fraction arrays restricted to the modes whose row is not exactly zero,
    and the list of those modes.  The certificate is a statement about this exact matrix; it equals
    the input when the input is exactly Hermitian with exact trace one.
    """
    re, im = _frac_array(rho)
    re = (re + re.T) / 2
    im = (im - im.T) / 2
    tr = sum(re[i, i] for i in range(re.shape[0]))
    if tr <= 0:
        raise ValueError("rho has non-positive trace")
    re = re / tr
    im = im / tr
    d = re.shape[0]
    modes = [i for i in range(d) if any(re[i, j] != 0 or im[i, j] != 0 for j in range(d))]
    return re[np.ix_(modes, modes)], im[np.ix_(modes, modes)], modes


def _dyadic_int(fr_arrays):
    """Write Fraction arrays (dyadic) as integer arrays over one common power-of-two denominator."""
    den = 1
    for a in fr_arrays:
        for v in a.flat:
            q = v.denominator
            if q & (q - 1):
                raise ValueError("non-dyadic rational where a float was expected")
            den = max(den, q)
    ints = [np.vectorize(lambda v: int(v * den), otypes=[object])(a) for a in fr_arrays]
    return ints, den


# ----------------------------------------------------------------------------- combinatorics

def _occs(r, n):
    """All occupations (tuples of r nonnegative integers summing to n)."""
    if r == 1:
        return [(n,)]
    out = []
    for a in range(n, -1, -1):
        for rest in _occs(r - 1, n - a):
            out.append((a,) + rest)
    return out


def _fact_prod(occ):
    p = 1
    for a in occ:
        p *= math.factorial(a)
    return p


def _multinomial(occ):
    return math.factorial(sum(occ)) // _fact_prod(occ)


def _word_occ(word, r):
    c = [0] * r
    for x in word:
        c[x] += 1
    return tuple(c)


# ----------------------------------------------------------------------------- Gram matrices

def _kred_dense(Kint, k, r):
    """Kred[(g,h)] = sum of K[u,v] over words u with occupation g, v with occupation h (exact ints)."""
    words = list(product(range(r), repeat=k))
    occ = [_word_occ(w, r) for w in words]
    red = defaultdict(int)
    for iu, u in enumerate(occ):
        row = Kint[iu]
        for iv, v in enumerate(occ):
            x = row[iv]
            if x:
                red[(u, v)] += x
    return {key: val for key, val in red.items() if val}


def _gram_from_kred(red, k, r, N):
    """Integer Gram entries <s_alpha| K (x) I_{N-k} |s_beta> from Kred (dict) -> dict."""
    gram = defaultdict(int)
    fN = math.factorial(N - k)
    for tau in _occs(r, N - k):
        w = fN // _fact_prod(tau)
        for (g, h), x in red.items():
            a = tuple(t + gi for t, gi in zip(tau, g))
            b = tuple(t + hi for t, hi in zip(tau, h))
            gram[(a, b)] += w * x
    return gram


# ----------------------------------------------------------------------------- exact PSD test

def _limbs(X, b, nl):
    sign = np.sign(X)
    a = np.abs(X)
    mask = (1 << b) - 1
    return [(sign * ((a >> (b * j)) & mask)).astype(np.float64) for j in range(nl)]


def _exact_xyT(X, Y):
    """Exact integer X @ Y.T for int64 arrays with entries below 2^52 (object array result)."""
    D = X.shape[1]
    b = (52 - max(1, math.ceil(math.log2(max(D, 2))))) // 2
    nl = -(-52 // b)
    Xl = _limbs(X, b, nl)
    Yl = _limbs(Y, b, nl)
    out = np.zeros((X.shape[0], Y.shape[0]), dtype=object)
    for s in range(2 * nl - 1):
        acc = np.zeros((X.shape[0], Y.shape[0]), dtype=np.int64)
        for j in range(nl):
            l = s - j
            if 0 <= l < nl:
                acc += np.rint(Xl[j] @ Yl[l].T).astype(np.int64)  # exact: partial sums < 2^52
        out = out + acc.astype(object) * (1 << (b * s))
    return out


def _to_float_scaled(Tobj, m):
    sh = max(0, m - 60)
    if sh:
        Tobj = Tobj // (1 << sh)  # hint only
    return np.vectorize(float, otypes=[float])(Tobj) * 2.0 ** (sh - m)


def _psd_shift(Tre, Tim, t=50):
    """Return an exact Fraction eps >= 0 with T = Tre + i Tim >= -eps I, or None.

    T must be exactly Hermitian (checked).  Uses a rounded floating Cholesky factor as a hint and
    an exact integer residual with a Gershgorin bound."""
    D = Tre.shape[0]
    if np.any(Tre != Tre.T) or np.any(Tim != -Tim.T):
        raise AssertionError("certificate Gram matrix is not exactly Hermitian")
    cplx = any(v != 0 for v in Tim.flat)
    maxdiag = max(abs(int(v)) for v in np.diagonal(Tre))
    if maxdiag == 0:
        return None
    m = maxdiag.bit_length()
    Af = _to_float_scaled(Tre, m)
    if cplx:
        Af = Af + 1j * _to_float_scaled(Tim, m)
    try:
        L = np.linalg.cholesky(Af)
    except np.linalg.LinAlgError:
        return None
    if not np.all(np.isfinite(L)):
        return None
    Lr = np.rint(np.real(L) * 2.0 ** t).astype(np.int64)
    Li = np.rint(np.imag(L) * 2.0 ** t).astype(np.int64)
    Pre = _exact_xyT(Lr, Lr)
    Pim = None
    if cplx:
        Pre = Pre + _exact_xyT(Li, Li)
        Pim = _exact_xyT(Li, Lr) - _exact_xyT(Lr, Li)
    scale_T = 1 << (2 * t)
    scale_P = 1 << m
    Rre = Tre * scale_T - Pre * scale_P
    rows = np.abs(Rre).sum(axis=1)
    if cplx:
        Rim = Tim * scale_T - Pim * scale_P
        rows = rows + np.abs(Rim).sum(axis=1)
    return Fraction(int(max(rows)), scale_T)


def _certify_gram(gram_re, gram_im, occs, N, e, Le):
    """Given Gram dicts of L_e*(H - dGamma(W)/N) (integers; L_e a positive integer) on the
    occupations `occs`, and dyadic e, return (e_cert, eps_info) with  H - dGamma(W)/N - e_cert I >= 0
    proved, or (None, info)."""
    D = len(occs)
    idx = {o: i for i, o in enumerate(occs)}
    fN = math.factorial(N)
    # scaling exponents s_a <= 0 with 2^(2 s_a) N!/a! in (1/4, 1]
    mult = [fN // _fact_prod(o) for o in occs]
    s = [-(((M - 1).bit_length() + 1) // 2) for M in mult]
    smin = min(s)
    sig = [x - smin for x in s]
    # integer matrix T = 2^(sig_a + sig_b) * (L_e*G_H - L_e*G_W/N - e L_e G_I) * e_den
    e = Fraction(e)
    eden = e.denominator
    Tre = np.zeros((D, D), dtype=object)
    Tim = np.zeros((D, D), dtype=object)
    for (a, b), v in gram_re.items():
        i, j = idx[a], idx[b]
        Tre[i, j] += v * eden
    for (a, b), v in gram_im.items():
        i, j = idx[a], idx[b]
        Tim[i, j] += v * eden
    for i in range(D):
        Tre[i, i] -= e.numerator * Le * mult[i]
    for i in range(D):
        for j in range(D):
            sh = sig[i] + sig[j]
            if sh:
                Tre[i, j] = Tre[i, j] << sh
                if Tim[i, j]:
                    Tim[i, j] = Tim[i, j] << sh
    eps_T = _psd_shift(Tre, Tim)
    if eps_T is None:
        return None, {"reason": "floating Cholesky of the certificate matrix failed"}
    Q = Le * eden * (1 << (-2 * smin))  # B = S G S = T / Q
    eps_B = eps_T / Q
    g = min(Fraction(M, 1 << (-2 * x)) for M, x in zip(mult, s))  # min diag of S G_I S
    e_cert = e - eps_B / g
    return e_cert, {"eps_gershgorin": float(eps_B / g), "D": D}


def _onebody_gram_int(Wre_int, Wim_int, r, N):
    """Integer Gram dicts of W (x) I_{N-1} (W as integer arrays)."""
    gre = _gram_from_kred(_kred_dense(Wre_int, 1, r), 1, r, N)
    gim = _gram_from_kred(_kred_dense(Wim_int, 1, r), 1, r, N)
    return gre, gim


def _trace_W_rho(Wre, Wim, rre, rim):
    """Re Tr(W rho) exactly (W, rho Hermitian Fraction arrays)."""
    r = Wre.shape[0]
    tot = Fraction(0)
    for i in range(r):
        for j in range(r):
            # (W rho)_{ii} = sum_j W_ij rho_ji ; real part
            tot += Wre[i, j] * rre[j, i] - Wim[i, j] * rim[j, i]
    return tot


# ----------------------------------------------------------------------------- polynomial level

def certify_pol(k, K, rho, W, e, N):
    """Exact check of  H_N - dGamma(W)/N - e I >= 0  on Sym^N V (V = modes touched by rho).

    k, K: the polynomial cost (K on V_full^{(x)k}, floats; its exact Hermitian part is used).
    rho: the float input state (its exact normalised Hermitian part is used, see exact_rho).
    W: r x r Hermitian witness on the support modes, dyadic floats.  e: Fraction (dyadic).
    Returns dict(ok, lower (Fraction), e_cert, trWrho, info)."""
    rre, rim, modes = exact_rho(rho)
    r = len(modes)
    d = np.asarray(rho).shape[0]
    K = np.asarray(K)
    # restrict K to words in the support modes
    words = list(product(modes, repeat=k))
    flat = [sum(w[j] * d ** (k - 1 - j) for j in range(k)) for w in words]
    Kres = K[np.ix_(flat, flat)]
    Kre, Kim = _frac_array(Kres)
    Kre, Kim = (Kre + Kre.T) / 2, (Kim - Kim.T) / 2
    Wre, Wim = _frac_array(W)
    if np.any(Wre != Wre.T) or np.any(Wim != -Wim.T):
        raise ValueError("witness W is not exactly Hermitian")
    (Kre_i, Kim_i), qK = _dyadic_int([Kre, Kim])
    (Wre_i, Wim_i), qW = _dyadic_int([Wre, Wim])
    # the Gram matrix of W (x) I_{N-1} on symmetric vectors is that of dGamma(W)/N
    Le = math.lcm(qK, qW)
    cK, cW = Le // qK, Le // qW
    gHre = _gram_from_kred(_kred_dense(Kre_i, k, r), k, r, N)
    gHim = _gram_from_kred(_kred_dense(Kim_i, k, r), k, r, N)
    gWre, gWim = _onebody_gram_int(Wre_i, Wim_i, r, N)
    gre = defaultdict(int)
    gim = defaultdict(int)
    for key, v in gHre.items():
        gre[key] += cK * v
    for key, v in gHim.items():
        gim[key] += cK * v
    for key, v in gWre.items():
        gre[key] -= cW * v
    for key, v in gWim.items():
        gim[key] -= cW * v
    occs = _occs(r, N)
    e_cert, info = _certify_gram(gre, gim, occs, N, e, Le)
    trw = _trace_W_rho(Wre, Wim, rre, rim)
    if e_cert is None:
        return {"ok": False, "lower": None, "e_cert": None, "trWrho": trw, "info": info,
                "modes": modes}
    return {"ok": True, "lower": trw + e_cert, "e_cert": e_cert, "trWrho": trw, "info": info,
            "modes": modes}


# ----------------------------------------------------------------------------- Schur level

def log2_lower(f, P=60):
    """Integer a with a / 2^P <= log2(f), for an integer f >= 1 (proved by positive series)."""
    if f < 1:
        raise ValueError("f must be a positive integer")
    if f == 1:
        return 0
    k = f.bit_length() - 1
    g = Fraction(f, 1 << k)  # in [1, 2)
    y = (g - 1) / (g + 1)
    J = 40
    ln_g = Fraction(0)
    p = y
    for j in range(J):
        ln_g += p / (2 * j + 1)
        p *= y * y
    ln_g *= 2  # lower bound: all omitted terms are >= 0
    third = Fraction(1, 3)
    ln2 = Fraction(0)
    p = third
    for j in range(J):
        ln2 += p / (2 * j + 1)
        p *= third * third
    ln2 = 2 * (ln2 + p / (2 * J + 1) * Fraction(9, 8))  # upper bound: tail <= first omitted / (1-1/9)
    val = k + ln_g / ln2
    return math.floor(val * (1 << P))


def _partitions(n, maxrows, maxpart=None):
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    if maxrows == 0:
        return
    for first in range(min(n, maxpart), 0, -1):
        for rest in _partitions(n - first, maxrows - 1, first):
            yield (first,) + rest


def _hook_dim(lam):
    """f^lambda by the hook length formula."""
    n = sum(lam)
    conj = [sum(1 for x in lam if x > j) for j in range(lam[0])] if lam else []
    h = 1
    for i, row in enumerate(lam):
        for j in range(row):
            h *= (row - j - 1) + (conj[j] - i - 1) + 1
    return math.factorial(n) // h


def _contents(lam):
    return [j - i for i, row in enumerate(lam) for j in range(row)]


def _dominates(lam, mu):
    """lam dominates mu (both partitions of the same n; mu need not be sorted)."""
    mu = sorted(mu, reverse=True)
    a = b = 0
    for i in range(max(len(lam), len(mu))):
        a += lam[i] if i < len(lam) else 0
        b += mu[i] if i < len(mu) else 0
        if a < b:
            return False
    return True


def _perm_red(dA, dB, perm):
    """Kred for the operator permuting Alice's parts of len(perm) pairs: slot j's Alice letter goes
    to slot perm[j].  Integer dict keyed by (occ(u), occ(v)) with u = P v."""
    k = len(perm)
    d = dA * dB
    red = defaultdict(int)
    for v in product(range(d), repeat=k):
        al = [x // dB for x in v]
        bo = [x % dB for x in v]
        newal = [0] * k
        for j in range(k):
            newal[perm[j]] = al[j]
        u = tuple(newal[j] * dB + bo[j] for j in range(k))
        red[(_word_occ(u, d), _word_occ(v, d))] += 1
    return red


def _schur_blocks(dA, dB, N, modes, P=60, check=True):
    """Exact Gram matrix of M_N^- = (1/N) sum_lambda l_lambda Q_lambda on Sym^N(span modes).

    Returns (gram dict over pairs of occupations of the support modes -> Fraction, ranks) where
    ranks[lambda] = total rank of Q_lambda over the blocks touched (full blocks)."""
    d = dA * dB
    r = len(modes)
    cand_all = list(_partitions(N, min(dA, dB)))
    ell = {lam: Fraction(log2_lower(_hook_dim(lam), P), 1 << P) for lam in cand_all}
    tval = {lam: sum(_contents(lam)) for lam in cand_all}
    cval = {lam: sum(c * c for c in _contents(lam)) - N * (N - 1) // 2 for lam in cand_all}
    kap = 4 * N ** 3 + 4  # Z = T + C3 / kap ; Y = kap * N! * Z has integer eigenvalues
    fN = math.factorial(N)
    yval = {lam: fN * (kap * tval[lam] + cval[lam]) for lam in cand_all}
    # Gram of T (sum of transpositions) and C3 (sum of 3-cycles) on the full Sym^N(A B)
    gT = defaultdict(int)
    gC = defaultdict(int)
    if N >= 2:
        g2 = _gram_from_kred(_perm_red(dA, dB, (1, 0)), 2, d, N)
        for key, v in g2.items():
            gT[key] += math.comb(N, 2) * v
    if N >= 3:
        red3 = _perm_red(dA, dB, (1, 2, 0))
        for key, v in _perm_red(dA, dB, (2, 0, 1)).items():
            red3[key] += v
        g3 = _gram_from_kred(red3, 3, d, N)
        for key, v in g3.items():
            gC[key] += math.comb(N, 3) * v

    def weights(occ):
        m = tuple(sum(occ[i * dB + a] for a in range(dB)) for i in range(dA))
        n = tuple(sum(occ[i * dB + a] for i in range(dA)) for a in range(dB))
        return m, n

    # support occupations embedded in the full mode list
    sup = []
    for o in _occs(r, N):
        full = [0] * d
        for x, p in zip(o, modes):
            full[p] = x
        sup.append((o, tuple(full)))
    need = defaultdict(list)
    for o, full in sup:
        need[weights(full)].append((o, full))
    allocc = _occs(d, N)
    byblock = defaultdict(list)
    for occ in allocc:
        w = weights(occ)
        if w in need:
            byblock[w].append(occ)
    gram = {}
    ranks = defaultdict(int)
    for w, tabs in byblock.items():
        mA, nB = w
        cands = [lam for lam in cand_all if _dominates(lam, mA) and _dominates(lam, nB)]
        ys = [yval[lam] for lam in cands]
        if len(set(ys)) != len(ys):
            raise ValueError("content invariants do not separate the permutation types here "
                             f"(dA={dA}, dB={dB}, N={N}); outside the validated range")
        s = len(tabs)
        ix = {o: i for i, o in enumerate(tabs)}
        Y = np.zeros((s, s), dtype=object)
        for i, a in enumerate(tabs):
            fa = _fact_prod(a)
            for j, b in enumerate(tabs):
                v = kap * gT.get((a, b), 0) + gC.get((a, b), 0)
                if v:
                    Y[i, j] = v * fa  # = kap*N!*[Z]_{ab} since [Z] = (a!/N!) Gram
        I = np.zeros((s, s), dtype=object)
        for i in range(s):
            I[i, i] = 1
        facs = [Y - y * I for y in ys]
        p = len(facs)
        pre = [I]
        for F in facs:
            pre.append(pre[-1].dot(F))
        if check and any(x != 0 for x in pre[-1].flat):
            raise AssertionError(f"minimal polynomial check failed in block {w}")
        suf = [I]
        for F in reversed(facs):
            suf.append(F.dot(suf[-1]))
        suf = suf[::-1]  # suf[i] = prod_{j >= i}
        for i, lam in enumerate(cands):
            num = pre[i].dot(suf[i + 1])
            den = 1
            for j, mu in enumerate(cands):
                if j != i:
                    den *= ys[i] - ys[j]
            # operator matrix [Q] = num / den ; Gram(Q)_{ab} = (N!/a!) [Q]_{ab}
            rk = sum(num[t, t] for t in range(s))  # trace of [Q], times den
            ranks[lam] += Fraction(rk, den)
            coeff = ell[lam] / (N * den)
            if not coeff:
                continue
            # accumulate exact Fractions on the support tables only
            for o, full in need[w]:
                i_a = ix[full]
                ga = Fraction(fN, _fact_prod(full))
                for o2, full2 in need[w]:
                    v = num[i_a, ix[full2]]
                    if v:
                        gram[(o, o2)] = gram.get((o, o2), Fraction(0)) + coeff * ga * v
    return gram, dict(ranks), ell


def schur_projector_ranks(dA, dB, N):
    """Total rank of each Alice-type projector Q_lambda on the full Sym^N(A (x) B) (for tests)."""
    _, ranks, _ = _schur_blocks(dA, dB, N, list(range(dA * dB)))
    return ranks


def certify_formation(rho, dA, dB, W, e, N, P=60):
    """Exact check of  M_N^- - dGamma(W)/N - e I >= 0  on Sym^N V, V = span of the product basis
    vectors touched by rho, where M_N^- <= M_N (dyadic lower bounds of the logarithms).

    Returns dict(ok, lower (Fraction), e_cert, trWrho, info)."""
    rre, rim, modes = exact_rho(rho)
    r = len(modes)
    gM, _, _ = _schur_blocks(dA, dB, N, modes, P)
    Wre, Wim = _frac_array(W)
    if np.any(Wre != Wre.T) or np.any(Wim != -Wim.T):
        raise ValueError("witness W is not exactly Hermitian")
    (Wre_i, Wim_i), qW = _dyadic_int([Wre, Wim])
    # common denominator of the M-gram
    den = 1
    for v in gM.values():
        den = math.lcm(den, v.denominator)
    Le = math.lcm(den, qW)
    cW = Le // qW  # Gram of W (x) I_{N-1} = Gram of dGamma(W)/N
    gre = defaultdict(int)
    gim = defaultdict(int)
    for key, v in gM.items():
        gre[key] += int(v * Le)
    gWre, gWim = _onebody_gram_int(Wre_i, Wim_i, r, N)
    for key, v in gWre.items():
        gre[key] -= cW * v
    for key, v in gWim.items():
        gim[key] -= cW * v
    occs = _occs(r, N)
    e_cert, info = _certify_gram(gre, gim, occs, N, e, Le)
    trw = _trace_W_rho(Wre, Wim, rre, rim)
    if e_cert is None:
        return {"ok": False, "lower": None, "e_cert": None, "trWrho": trw, "info": info,
                "modes": modes}
    return {"ok": True, "lower": trw + e_cert, "e_cert": e_cert, "trWrho": trw, "info": info,
            "modes": modes}
