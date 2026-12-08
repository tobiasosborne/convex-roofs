"""Probes: (a) Br3 factor N, (b) B2 normal-order normalization, (c) A5 ratio identity.
Run: bin/light -- .venv/bin/python council/plan/round-1/scratch-muse/probe1.py
"""
import numpy as np, itertools
rng = np.random.default_rng(20261208)

def kron_all(mats):
    out = np.array([[1.0+0j]])
    for m in mats: out = np.kron(out, m)
    return out

# (a) Br3: Var_{z^{otimes N}}(dG(A)/N) vs Tr(K_A P^{otimes2}) for a single condensate (mu=delta_z)
# Then Var_mu(y_A)=0, so LHS should be Var_P(A)/N. Plan Br3 says second term (=Var/N) "is Tr(K_A Gamma2)".
Z = np.diag([1.,-1.]).astype(complex); I2=np.eye(2,dtype=complex)
z = np.array([np.cos(0.7), np.exp(0.3j)*np.sin(0.7)],dtype=complex)
P = np.outer(z,z.conj())
varP = np.real(np.trace(P@Z@Z) - np.trace(P@Z)**2)
KA = 0.5*(np.kron(Z,I2)-np.kron(I2,Z)) @ (np.kron(Z,I2)-np.kron(I2,Z))
trKA = np.real(np.trace(KA @ np.kron(P,P)))
for N in (2,3,4):
    psi = z.copy()
    for _ in range(N-1): psi = np.kron(psi,z)
    dG = sum(kron_all([Z if i==j else I2 for i in range(N)]) for j in range(N))/N
    m1 = np.real(psi.conj() @ dG @ psi); m2 = np.real(psi.conj() @ dG@dG @ psi)
    print(f"(a) N={N} Var_condensate={m2-m1**2:.12f} VarP/N={varP/N:.12f} Tr(K_A P^2)={trKA:.12f} ratio Tr/Var={trKA/(m2-m1**2):.6f}")

# (b) B2: H_N via subset-average of K2 vs normal-ordered formula on Sym^N(C^2), N=3, random K2 on Sym^2
# Occupation basis Sym^N(C^2): |N-j,j>, j=0..N. a0,a1 annihilation in that basis.
def sym_basis_ops(N):
    dim=N+1
    a=[np.zeros((dim,dim),dtype=complex) for _ in range(2)]
    # basis index j = number in mode1; n0=N-j, n1=j
    # states at level N map to level N-1 under a; need operators within Fock truncated: build a_dag a combos level-preserving.
    # Instead build full Fock up to N with basis (n0,n1), dimension sum_{n<=N}(n+1)
    states=[(n0,n-n0) for n in range(N+1) for n0 in range(n,-1,-1)]  # index by total then n0 desc
    idx={s:i for i,s in enumerate(states)}
    D=len(states)
    ann=[np.zeros((D,D),dtype=complex) for _ in range(2)]
    cre=[np.zeros((D,D),dtype=complex) for _ in range(2)]
    for s,i in idx.items():
        for mode in range(2):
            n=list(s)
            if n[mode]>0:
                t=list(s); c=np.sqrt(n[mode]); t[mode]-=1
                ann[mode][idx[tuple(t)],i]=c
            if sum(s)<N:
                t=list(s); c=np.sqrt(n[mode]+1); t[mode]+=1
                cre[mode][idx[tuple(t)],i]=c
    return states,idx,ann,cre

for (r,k,N) in [(2,2,3),(2,2,4)]:
    # K_k on Sym^k(C^2) occupation basis alpha=(k-j,j), j=0..k
    dimk=k+1
    X=rng.standard_normal((dimk,dimk))+1j*rng.standard_normal((dimk,dimk)); Kk=X+X.conj().T
    states,idx,ann,cre = sym_basis_ops(N)
    # normal-order formula: H=1/(N)_k sum_{|a|=|b|=k} k! K_{ab}/sqrt(a!b!) (a_dag)^a a^b
    from math import factorial
    def multi(mode_ops, powers):
        out=np.eye(len(states),dtype=complex)
        for mode,p in enumerate(powers):
            for _ in range(p): out = out @ mode_ops[mode]
        return out
    # (a_dag)^alpha means prod (a_dag_i)^{alpha_i}; a^beta similar; total op = prod_dag @ prod_ann? Formula (a^dag)^alpha a^beta as operator product
    Hno=np.zeros((len(states),len(states)),dtype=complex)
    alphas=[(k-j,j) for j in range(k+1)]
    fall=1
    for t in range(k): fall*= (N-t)
    for ia,al in enumerate(alphas):
        for ib,be in enumerate(alphas):
            coef = factorial(k)*Kk[ia,ib]/np.sqrt(factorial(al[0])*factorial(al[1])*factorial(be[0])*factorial(be[1]))
            Hno += coef * (multi(cre,al) @ multi(ann,be))
    Hno/=fall
    # restrict to total=N sector indices
    sec=[idx[s] for s in states if sum(s)==N]
    Hno_sec=Hno[np.ix_(sec,sec)]
    # subset average: compare symbols <z;N|H|z;N> against <z;k|Kk|z;k> for random z (suffices by B1 uniqueness)
    def cond_state(zz,NN):
        # vector in sym occupation basis |NN-j,j>: sqrt(binom) z0^{NN-j} z1^j ; ordering must match sec ordering
        v=[]
        from math import comb
        secstates=[s for s in states if sum(s)==NN]
        for (n0,n1) in secstates:
            v.append(np.sqrt(comb(NN,n1))*zz[0]**n0*zz[1]**n1)
        return np.array(v)
    errs=[]
    for trial in range(5):
        zz=rng.standard_normal(2)+1j*rng.standard_normal(2); zz/=np.linalg.norm(zz)
        vN=cond_state(zz,N); vk=cond_state(zz,k)
        # NOTE cond_state for k uses secstates of level N? fix: build directly
        from math import comb
        vk=np.array([np.sqrt(comb(k,j))*zz[0]**(k-j)*zz[1]**j for j in range(k+1)])
        # ordering of Hno_sec rows: secstates sorted n0 desc => j asc, matches vN construction order? states list: for total N, n0 from N down to 0 => n1=j asc. good.
        errs.append(abs(vN.conj()@Hno_sec@vN - vk.conj()@Kk@vk))
    print(f"(b) N={N} k={k} max symbol err normal-order vs Kk symbol = {max(errs):.3e}")

# (c) A5 identity numeric: random rho,A,B,C>0 on C^3; check roof formula value <= sampled ensemble costs and = eigen ensemble cost
r=3
X=rng.standard_normal((r,r))+1j*rng.standard_normal((r,r)); rho=X@X.conj().T; rho/=np.trace(rho)
def randH():
    Y=rng.standard_normal((r,r))+1j*rng.standard_normal((r,r)); return Y+Y.conj().T
A,B=randH(),randH()
Y=rng.standard_normal((r,r))+1j*rng.standard_normal((r,r)); C=Y@Y.conj().T+0.5*np.eye(r)
# sqrt rho via eigh
w,U=np.linalg.eigh(rho); sq=U@np.diag(np.sqrt(w))@U.conj().T; isq=U@np.diag(1/np.sqrt(w))@U.conj().T
D=sq@C@sq; E=sq@A@sq
# solve DX+XD=2E in eigenbasis of D
dw,DU=np.linalg.eigh(D); Et=DU.conj().T@E@DU
Xt=np.array([[2*Et[i,j]/(dw[i]+dw[j]) for j in range(r)] for i in range(r)]); Xsol=DU@Xt@DU.conj().T
pred=np.real(np.trace(rho@B)-np.trace(D@Xsol@Xsol))
def fval(z):
    P=np.outer(z,z.conj()); return np.real(np.trace(P@B)-np.trace(P@A)**2/np.trace(P@C))
# eigen ensemble of Xsol: subnormalized sqrt(rho) u_i
xw,XU=np.linalg.eigh(Xsol)
cost=0.; bary=np.zeros((r,r),dtype=complex)
for i in range(r):
    vec=sq@XU[:,i]; p=np.real(vec.conj()@vec); zz=vec/np.sqrt(p); cost+=p*fval(zz); bary+=p*np.outer(zz,zz.conj())
print(f"(c) A5 predicted roof={pred:.12f} eigen-ensemble cost={cost:.12f} bary err={np.max(np.abs(bary-rho)):.3e}")
# random ensembles should cost >= pred
worst=1e9
for trial in range(200):
    # random ensemble via HJW: random unitary mixing
    m=6
    Zc=rng.standard_normal((m,m))+1j*rng.standard_normal((m,m)); Q_,_=np.linalg.qr(Zc)
    # subnormalized vectors: columns? Use sqrt(rho) * rows of isometry: v_i = sqrt(rho) @ conj(Q[i,:r]) ??? simpler: random weights+rays then filter? Use meas3 map from I/r ensemble.
    # Take random orthonormal basis rays q_i in C^r with equal weights 1/r (ensemble of I/r if basis) -- use m=r basis
    m=r; Zc=rng.standard_normal((m,m))+1j*rng.standard_normal((m,m)); Q_,_=np.linalg.qr(Zc)
    cst=0.
    for i in range(m):
        q=Q_[:,i]; Qp=np.outer(q,q.conj()); wt=r*np.real(np.trace(rho@Qp))/m  # xi weight 1/m, forward weight r*Tr*xi
        vec=sq@q; zz=vec/np.linalg.norm(vec); cst+=wt*fval(zz)
    worst=min(worst,cst)
print(f"(c) min random basis-ensemble cost over 200 = {worst:.12f} (must be >= pred)")
