# Probe: is L^2(nu) on CP^{r-1}, level by level, isometric (up to one constant per level)
# to the contraction-free part of Sym^l V (x) Sym^l Vbar, i.e. operators K on Sym^l V
# with partial trace over one particle = 0, under the Hilbert-Schmidt (Fock) inner product?
# L^2 inner product of symbols computed exactly: <s(K1),s(K2)> = Tr[(K1^dag (x) K2) Pi_{2l}]/D_{2l}.
import itertools, math, numpy as np
rng = np.random.default_rng(1)

def sym_proj(r, n):
    d = r**n
    P = np.zeros((d, d))
    for perm in itertools.permutations(range(n)):
        M = np.zeros((d, d))
        for idx in itertools.product(range(r), repeat=n):
            src = np.ravel_multi_index(idx, (r,)*n)
            dst = np.ravel_multi_index(tuple(idx[p] for p in perm), (r,)*n)
            M[dst, src] = 1
        P += M
    return P / math.factorial(n)

def run(r, l):
    Pl = sym_proj(r, l); P2l = sym_proj(r, 2*l)
    D2l = math.comb(2*l + r - 1, r - 1)
    w, U = np.linalg.eigh(Pl); B = U[:, w > 0.5]          # basis of Sym^l V
    Dl = B.shape[1]
    # operators on Sym^l: K = B k B^dag, k in C^{Dl x Dl}; contraction map: partial trace over particle 1
    def full(k): return B @ k @ B.conj().T
    def ptr1(K):
        K4 = K.reshape(r, r**(l-1), r, r**(l-1))
        return np.einsum('aiaj->ij', K4)
    # linear map k -> ptr1(full(k)) ; kernel = contraction-free
    basis = []
    for a in range(Dl):
        for b in range(Dl):
            e = np.zeros((Dl, Dl), complex); e[a, b] = 1; basis.append(e)
    A = np.array([ptr1(full(e)).ravel() for e in basis]).T
    _, s, Vh = np.linalg.svd(A)
    rank = (s > 1e-10).sum()
    ker = Vh[rank:].conj()                      # rows: coefficient vectors in the e_ab basis
    print(f"r={r} l={l}: dim Sym^l={Dl}, contraction-free dim={ker.shape[0]}, expected D_l^2-D_(l-1)^2={Dl**2-math.comb(l-1+r-1,r-1)**2}")
    Ks = [full(v.reshape(Dl, Dl)) for v in ker]
    def l2(K1, K2): return np.trace(np.kron(K1.conj().T, K2) @ P2l) / D2l
    G_L2 = np.array([[l2(a, b) for b in Ks] for a in Ks])
    G_HS = np.array([[np.trace(a.conj().T @ b) for b in Ks] for a in Ks])
    c = np.trace(G_L2).real / np.trace(G_HS).real
    print("  ratio L2/HS =", c, " max dev from proportional:", np.abs(G_L2 - c*G_HS).max())
    # orthogonality in L^2 to all lower-degree symbols: lifts Pi (K'(x)I) Pi of operators K' on Sym^{l-1}
    if l >= 2:
        Plm = sym_proj(r, l-1); w2, U2 = np.linalg.eigh(Plm); B2 = U2[:, w2 > 0.5]
        mx = 0
        for _ in range(20):
            k = rng.normal(size=(B2.shape[1],)*2) + 1j*rng.normal(size=(B2.shape[1],)*2)
            L = Pl @ np.kron(B2 @ k @ B2.conj().T, np.eye(r)) @ Pl
            for K in Ks[:10]: mx = max(mx, abs(l2(L, K)))
        print("  max |<lower-degree symbol, contraction-free symbol>_L2| =", mx)
    else:
        mx = max(abs(l2(np.eye(r), K)) for K in Ks)
        print("  max |<constant, contraction-free symbol>_L2| =", mx)

for r, l in [(2,1),(2,2),(3,1),(3,2),(2,3)]:
    run(r, l)
