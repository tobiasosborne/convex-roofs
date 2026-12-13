# Independent check: does the ensemble average to the same state as the unmodified solver's
# ensemble, and what is its mean entanglement entropy? Uses only numpy; no repo code.
import json, sys, numpy as np
def load(p):
    e = json.load(open(p))
    w = np.array([a["weight"] for a in e])
    V = np.array([a["vector"] for a in e], dtype=float)
    V = V[...,0] + 1j*V[...,1]
    return w, V, np.array([a.get("entropy", np.nan) for a in e])
def rho(w, V): return (V.T * w) @ V.conj()
def cost(w, V, d):
    tot = 0.0; norms=[]
    for wi, v in zip(w, V):
        M = v.reshape(d, d)
        s = np.linalg.svd(M, compute_uv=False)**2
        n = s.sum(); norms.append(n); s = s/n; s = s[s>0]
        tot += wi * float(-(s*np.log2(s)).sum())
    return tot, np.array(norms)
d = 20
wb, Vb, _ = load(sys.argv[1]); wc, Vc, ec = load(sys.argv[2])
rb, rc = rho(wb, Vb), rho(wc, Vc)
print("atoms", len(wb), len(wc), "weights sum", wb.sum(), wc.sum(), "min weight", wc.min())
print("trace", np.trace(rb).real, np.trace(rc).real)
diff = rb - rc
print("||rho_base - rho_cold||_F", np.linalg.norm(diff), " trace norm", np.abs(np.linalg.eigvalsh(diff)).sum())
print("rank/eig range of rho_base", np.linalg.eigvalsh(rb)[[0,-1]])
cb, nb = cost(wb, Vb, d); cc, nc = cost(wc, Vc, d)
print("norms range cold", nc.min(), nc.max())
print("mean entropy: base", cb, " cold", cc, " cold from file", float((wc*ec).sum()))
