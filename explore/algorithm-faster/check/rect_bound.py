# Independent test of the delegate's rectangular bound: for Q = sum_j |vec C_j><vec C_j|,
# is its returned number >= sup over unit product vectors of <u(x)v|Q|u(x)v> ?
# Lower estimate of the sup by alternating maximisation (many starts); also the elementary
# bound min(lmax(sum C C^*), lmax(sum C^* C)) for comparison.
import sys, importlib.util, numpy as np
sys.argv = [sys.argv[0]]
spec = importlib.util.spec_from_file_location("pl", "scratch/algorithm-faster/proto_lower.py")
pl = importlib.util.module_from_spec(spec); spec.loader.exec_module(pl)
rng = np.random.default_rng(7)
def prod_sup(cs, starts=40, its=200):
    m, n1, n2 = cs.shape; best = 0
    for _ in range(starts):
        v = rng.normal(size=n2) + 1j*rng.normal(size=n2); v /= np.linalg.norm(v)
        for _ in range(its):
            A = np.einsum("jab,b->ja", cs, v)           # C_j v
            w, U = np.linalg.eigh(A.T @ A.conj()); u = U[:, -1]   # maximise sum |u^* C_j v|^2... 
            B = np.einsum("a,jab->jb", u.conj(), cs)    # u^* C_j
            w2, V = np.linalg.eigh(B.T.conj() @ B) ; v = V[:, -1].conj()
            v = v / np.linalg.norm(v)
        val = float(np.sum(np.abs(np.einsum("a,jab,b->j", u.conj(), cs, v))**2))
        best = max(best, val)
    return best
worst = np.inf; rows = []
for trial in range(30):
    n1 = int(rng.integers(2, 7)); n2 = int(rng.integers(n1, 12)); m = int(rng.integers(1, 9))
    cs = rng.normal(size=(m, n1, n2)) + 1j*rng.normal(size=(m, n1, n2))
    cs *= rng.exponential(size=(m, 1, 1))
    out = pl.rect_upper_map(cs)
    ub = float(out[0]) if isinstance(out, (tuple, list)) else float(out)
    lo = prod_sup(cs)
    c1 = np.linalg.eigvalsh(np.einsum("jab,jcb->ac", cs, cs.conj()))[-1]
    c2 = np.linalg.eigvalsh(np.einsum("jab,jac->bc", cs.conj(), cs))[-1]
    rows.append((ub/lo, min(c1, c2)/lo)); worst = min(worst, ub/lo)
r = np.array(rows)
print("trials", len(r), " min ratio delegate/sup-estimate", r[:,0].min(), " max", r[:,0].max())
print("elementary min(c1,c2)/sup-estimate: min", r[:,1].min(), " max", r[:,1].max())
print("delegate bound below elementary bound in", int((r[:,0] < r[:,1]).sum()), "of", len(r))
