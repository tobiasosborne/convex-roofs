"""Check B1 vector form on cases beyond Opus five: (r,l)=(4,2),(3,3),(2,4).

Independent route: Monte-Carlo over uniform rays (normalised complex Gaussians)
for explicit operators K on Sym^l V in the kernel of one-pair contraction.
Estimate  ||s_l(K)||^2_{L^2(nu)} / ||K||^2_HS  and compare with
c_l = 1/(D_{2l} * binom(2l,l)), D_m = binom(m+r-1, r-1).
Kernel basis for these small cases is built by exact linear algebra on
occupation bases: K is in the kernel iff its symbol is orthogonal (exactly,
by the invariant integral) to all lower-degree symbols; we instead build K
from a traceless one-particle operator power construction and verify the
contraction condition numerically in tensor coordinates on V^{otimes l}.
Simpler explicit family: K = compression to Sym^l of the symmetrised
tensor power of a traceless Hermitian W (l=1) and, for l=2, of
W (x) W - (correction) ... To stay elementary we use random K on the
occupation basis and project onto the kernel of the contraction map
built explicitly from tensor indices.
"""
import itertools
import numpy as np
from math import comb, sqrt

rng = np.random.default_rng(20261208)

def occ_basis(r, l):
    # compositions of l into r parts
    if r == 1:
        yield (l,); return
    for a in range(l + 1):
        for rest in occ_basis(r - 1, l - a):
            yield (a,) + rest

def sym_tensor(r, l, alpha):
    """Unit symmetric tensor for occupation alpha as array on V^l indices."""
    T = np.zeros([r] * l, dtype=complex)
    idx = []
    for i, a in enumerate(alpha):
        idx += [i] * a
    # normalised Dicke: sum over distinct perms / sqrt(#distinct * prod?) use raw tensor
    seen = set(itertools.permutations(idx))
    for p in seen:
        T[p] += 1.0
    return T / np.sqrt(len(seen))

def build(r, l):
    basis = list(occ_basis(r, l))
    tensors = [sym_tensor(r, l, a) for a in basis]  # orthonormal in V^l
    return basis, tensors

def contraction_kernel(r, l, basis, tensors):
    """Map K (matrix in occ basis) -> partial trace over last tensor factor
    pair (one V, one conj V). Represent K as tensor on V^l (x) V^l via
    K = sum K_ab |t_a><t_b|; contraction traces last leg pair."""
    d = len(basis)
    # Build arrays T[a] with indices (i1..il); K tensor indices (i.., j..)
    mats = []
    for a in range(d):
        for b in range(d):
            # contraction over last index pair: sum_m T_a[...,m] conj(T_b[...,m])
            C = np.tensordot(tensors[a], tensors[b].conj(), axes=([l-1],[l-1]))
            mats.append(C.reshape(-1))
    M = np.array(mats).T  # (contracted tensor entries) x d^2 coefficient vec(K)
    # kernel of M acting on vec(K) with K_{ab} coefficients: contracted tensor
    # components are sum_ab K_ab * C_ab ; M rows index tensor entries (as built transposed)
    # Here mats list index = (a,b); M = mats.T so M @ vec(K) with vec order matching list.
    U, S, Vh = np.linalg.svd(M)
    tol = 1e-10
    rank = int((S > tol).sum())
    ker = Vh[rank:].conj().T  # d^2 x kerdim
    return ker

def symbol_values(r, l, tensors, Kmat, zs):
    # z^{otimes l} components in occ basis: <t_a, z^l>
    # compute via tensor contraction for each sample (small sizes)
    vals = []
    zt = []
    for z in zs:
        t = z
        for _ in range(l - 1):
            t = np.tensordot(t, z, axes=0)
        zt.append(t)
    zt = np.array(zt)
    comps = np.array([[np.vdot(ta, t) for ta in tensors] for t in zt])  # samples x d
    # s(K)(z) = <z^l| K |z^l> = sum conj(c_a) K_ab c_b
    return np.einsum('sa,ab,sb->s', comps.conj(), Kmat, comps)

for (r, l) in [(2,1),(4,2),(3,3),(2,4)]:
    basis, tensors = build(r, l)
    d = len(basis)
    Dl = comb(l + r - 1, r - 1)
    assert d == Dl
    ker = contraction_kernel(r, l, basis, tensors)
    kerdim = ker.shape[1]
    expect_dim = Dl**2 - comb(l - 1 + r - 1, r - 1)**2
    # random Hermitian K in kernel: random combo, hermitise in occ basis (stays in kernel? ker is complex-linear, Hermitian part may leave kernel if ker not *-closed; project hermitian part back)
    coeffs = rng.standard_normal(kerdim) + 1j * rng.standard_normal(kerdim)
    vec = ker @ coeffs
    Kmat = vec.reshape(d, d)
    # make Hermitian then re-project onto kernel (kernel is a complex subspace of matrices; its Hermitian elements: take K+K* then project via ker basis orthonormal)
    Kh = (Kmat + Kmat.conj().T) / 2
    v = Kh.reshape(-1)
    v = ker @ (ker.conj().T @ v)
    Kmat = v.reshape(d, d)
    hs = np.linalg.norm(Kmat) ** 2
    # Monte Carlo L2 norm
    n = 60000
    g = (rng.standard_normal((n, r)) + 1j * rng.standard_normal((n, r))) / sqrt(2)
    g /= np.linalg.norm(g, axis=1, keepdims=True)
    vals = symbol_values(r, l, tensors, Kmat, g)
    l2 = np.mean(np.abs(vals) ** 2)
    ratio = l2 / hs
    c = 1.0 / (comb(2*l + r - 1, r - 1) * comb(2*l, l))
    print(f"r={r} l={l} kerdim={kerdim} expect={expect_dim} ratioMC={ratio:.6f} c_l={c:.6f} relerr={(ratio-c)/c:+.3%}")
