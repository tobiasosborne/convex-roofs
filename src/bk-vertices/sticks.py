"""Question: does Statement 4 of nodes/bk-vertices.md hold, with the preparations built exactly as in its proof?
Command (repository root): bin/light -- .venv/bin/python src/bk-vertices/sticks.py
All numbers numerical (double precision), seed 20261222. Shares no code with scratch/book-polygon/."""
import numpy as np, itertools
from scipy.optimize import minimize
rng=np.random.default_rng(20261222)
cg=lambda *s:rng.normal(size=s)+1j*rng.normal(size=s)
Yp=np.array([[0,-1j],[1j,0]]); J=np.kron(Yp,Yp)
def takagi(A):
    """unitary X with X^T A X = diag(s): the induction of the proof, by fixed vectors of v -> conj(Av)/s"""
    n=len(A); X=np.zeros((n,0),complex); Q=np.eye(n,dtype=complex); s=[]
    while Q.shape[1]:
        B=Q.T@A@Q; w,U=np.linalg.eigh(B.conj().T@B); v=U[:,-1]; l=np.sqrt(max(w[-1],0))
        if l>1e-12:
            z=v+np.conj(B@v)/l
            if np.linalg.norm(z)<1e-3: z=1j*v
            v=z/np.linalg.norm(z)
        s.append(l); X=np.c_[X,Q@v]
        full,_=np.linalg.qr(np.c_[v,np.eye(len(v))]); Q=Q@full[:,1:len(v)]
    return np.array(s),X
def close(s):
    """angles a with |sum s e^{ia}| = max(0,s1-rest): greedy signs, straight, bisection, as in the proof"""
    n=len(s)
    if s[0]>=s[1:].sum(): return np.r_[0,np.full(n-1,np.pi)]
    sg=[1.];c=s[1]
    for q in s[2:]:
        e=-1. if c>0 else 1.; sg.append(e); c+=e*q
    a0=np.where(np.array(sg)>0,0,np.pi); lo,hi=0.,1.       # angles (1-u)a0: u=0 small, u=1 straight
    val=lambda u:(s[1:]*np.exp(1j*(1-u)*a0)).sum()
    for _ in range(200):
        mid=(lo+hi)/2
        if abs(val(mid))<s[0]: lo=mid
        else: hi=mid
    return np.r_[np.angle(val(hi))+np.pi,(1-hi)*a0]
def zero_diag(M):
    n=len(M); B=np.eye(n); out=[]
    while B.shape[1]>1:
        w,v=np.linalg.eigh(B.T@M@B); c,d=np.sqrt(max(w[-1],0)),np.sqrt(max(-w[0],0)); e=(c*v[:,0]+d*v[:,-1])
        nn=np.linalg.norm(e); e=e/nn if nn>0 else v[:,0]
        out.append(B@e); q,_=np.linalg.qr(np.c_[e,np.eye(len(e))]); B=B@q[:,1:len(e)]
    return np.array(out+[B[:,0]]).T
F=lambda P,T:abs(np.einsum('ik,ij,jk->k',P,T,P))
mx=dict(tak=0,sv=0,cov=0,cost=0,flat=0,low=0); ng=nz=0
for trial in range(200):
    d=int(rng.integers(2,7)) if trial%2==0 else 4; r=int(rng.integers(1,d+1)); n=r+int(rng.integers(0,2))
    T=J if d==4 and trial%2 else (lambda a:a+a.T)(cg(d,d))
    V=cg(d,r)@np.diag(np.exp((trial%4>1)*rng.normal(size=r)))@cg(r,n)
    if trial%4<2:                                         # nearly equal weights, T unitary: the sticks can close
        U0,_=np.linalg.qr(cg(d,d)); U1,_=np.linalg.qr(cg(n,n)); V=U0[:,:r]*rng.uniform(.6,1,r)@U1[:r]
        if T is not J: U2,_=np.linalg.qr(cg(d,d)); T=U2.T@U2
    V/=np.linalg.norm(V); rho=V@V.conj().T
    A=V.T@T@V; s,X=takagi(A); W=V@X; g=max(0,s[0]-s[1:].sum())
    mx['tak']=max(mx['tak'],abs(W.T@T@W-np.diag(s)).max()); mx['sv']=max(mx['sv'],abs(s-np.linalg.svd(A)[1]).max())
    if n>1:
        E=np.array(list(itertools.product([1,-1],repeat=n))).T; Ps=W@(np.exp(.5j*close(s))[:,None]*E)/2**(n/2)
        mx['cov']=max(mx['cov'],abs(Ps@Ps.conj().T-rho).max()); mx['cost']=max(mx['cost'],abs(F(Ps,T)*2**n-g).max())
    if g>1e-9:
        ng+=1; Y=W*np.r_[1,np.full(n-1,1j)]; M=np.diag(np.r_[s[0],-s[1:]])-g*(Y.conj().T@Y).real; Z=Y@zero_diag(M)
        mx['flat']=max(mx['flat'],abs(F(Z,T)-g*(abs(Z)**2).sum(0)).max(),abs(Z@Z.conj().T-rho).max())
    else: nz+=1
    for _ in range(20):                                   # random preparations never cheaper
        Qm,_=np.linalg.qr(cg(n+3,n+3)); mx['low']=max(mx['low'],g-F(np.c_[V,np.zeros((d,3))]@Qm,T).sum())
print('entangled',ng,'closing',nz,mx)
e=0
for _ in range(300):                                      # Wootters' numbers
    V=cg(4,4)*np.exp(rng.normal(size=4)); V/=np.linalg.norm(V); rho=V@V.conj().T
    e=max(e,abs(np.sort(np.linalg.svd(V.T@J@V)[1])**2-np.sort(np.linalg.eigvals(rho@J@rho.conj()@J).real)).max())
print('sticks^2 against the spectrum of rho rho~:',e)
z,x=.3,.6; I=np.eye(2);Zp=np.diag([1.,-1]);Xp=np.array([[0,1.],[1,0]]); rho=(I+z*Zp+x*Xp)/2
w,U=np.linalg.eigh(rho); V=U*np.sqrt(w)@U.T; sv=np.linalg.svd(V@Xp@V)[1]; ev,O=np.linalg.eigh(V@Xp@V)
print('circle: sticks',sv,'formula',(np.sqrt(1-z*z)+x)/2,(np.sqrt(1-z*z)-x)/2,'eigenvalues',ev)
P=V@O@np.array([[1,1],[1,-1]])/np.sqrt(2); print('sign vectors: weights',(P**2).sum(0),'normalised cost',F(P,Xp)/(P**2).sum(0),'mean cost',F(P,Xp).sum())
M=np.diag(ev)-x*(O.T@rho@O); Zf=V@O@zero_diag(M); nn=(Zf**2).sum(0); print('equal cost: weights',nn,'cost',F(Zf,Xp)/nn,'Bloch',[(float(q[0]**2-q[1]**2)/k,float(2*q[0]*q[1])/k) for q,k in zip(Zf.T,nn)])
