import numpy as np
from scipy.linalg import expm
rng = np.random.default_rng(20261208)

# 1) B1 qubit l=1: E[y_Z^2]=1/3, c1=1/6, Tr Z^2=2
z = rng.normal(size=(200000,2)) + 1j*rng.normal(size=(200000,2))
z /= np.linalg.norm(z,axis=1,keepdims=True)
y = np.abs(z[:,0])**2 - np.abs(z[:,1])**2
print(f"B1 E[y_Z^2]={np.mean(y**2):.5f} exact 0.33333 c1*TrZ2={1/6*2:.5f}")

# 2) Z1 qubit K=tZ: sinh t/t vs MC
for t in [0.0, 1.3]:
    mc = np.mean(np.exp(t*y))
    exact = 1.0 if t==0 else np.sinh(t)/t
    print(f"Z1 t={t} MC={mc:.5f} sinh/t={exact:.5f}")

# 3) Gottlieb Prop.4 is a LIMIT n->infty at beta/n, not finite-n identity.
# H=C^2, T=0, V = diag(0,1,1,0) on HxH (symmetric: V(x*y)=V(y*x) checks basis order 00,01,10,11)
# cost on ray P: Tr(V(PxP))/2 . For P with pop p=|z0|^2: PxP diag entries p^2,p(1-p),p(1-p),(1-p)^2
# Tr(V PxP)=2p(1-p), /2 = p(1-p). Limit 1-marginal = int P * exp(-beta p(1-p)) dnu / norm.
# By symmetry limit 1-marginal is I/2 exactly (density depends only on p, symmetric p<->1-p, phases uniform).
# So use 2-marginal instead: limit G2 = int PxP w(p) dnu /Z ; finite n=2 Gibbs 2-marginal = Gibbs state itself.
# Compare <00|G2|00>: limit = E[p^2 w]/E[w]; finite n=2: Gibbs on Sym^2 with Hn = (1/(n-1)) V12 restricted.
beta=2.0
p = np.abs(z[:,0])**2
w = np.exp(-beta*p*(1-p))
lim00 = np.mean(p**2*w)/np.mean(w)
print(f"Gottlieb limit <00|G2|00> MC={lim00:.5f} (beta=0 would be 1/3)")
# finite n Gibbs on symmetric subspace basis |00>, (|01>+|10>)/sqrt2, |11>: V eigenvalues 0,1,0
for n in [2,3,5,10,50]:
    # general n: occupation j = # of 1s, j=0..n. Hn eigenvalue: (1/(n-1))* (#pairs unlike) = j*(n-j)/(n-1)
    # Gibbs at beta/n over Sym^n occupation basis (each occupation vector once)
    js = np.arange(n+1)
    E = js*(n-js)/(n-1)
    wt = np.exp(-(beta/n)*E); wt/=wt.sum()
    # 2-marginal <00|.|00> for occupation j: prob both sampled particles are 0 = C(n-j,2)/C(n,2)
    from math import comb
    vals = np.array([comb(n-int(j),2)/comb(n,2) if n-j>=2 else 0.0 for j in js])
    print(f"  finite n={n}: <00|Gamma_n(beta/n)^(2)|00>={np.sum(wt*vals):.5f}  diff to limit={np.sum(wt*vals)-lim00:+.5f}")
