"""Gauss-Radau nodes: optimal for the supplied empirical average loss in exact arithmetic."""
import json
import numpy as np
from common import OUT
from frontier import law
from moment_caps import entropy_coeff

def radau(spec,mass,j,guard=0.):
    if not 0<=guard<1 or j<1:raise ValueError("invalid design")
    spec=np.asarray(spec,float);mass=np.asarray(mass,float)
    if np.any(spec<0) or np.any(mass<0) or not np.isfinite(spec).all() or not np.isfinite(mass).all():
        raise ValueError("nonnegative finite spectrum and weights required")
    x=spec.ravel();w=(mass[:,None]*spec).ravel()
    mask=w>0;x=x[mask];w=w[mask]
    if not len(w):raise ValueError("positive spectral mass required")
    w=w/w.sum()*(1-guard)
    if guard:
        xx=(1+np.cos(np.pi*(np.arange(64)+.5)/64))/2
        x=np.r_[x,xx];w=np.r_[w,np.full(len(xx),guard/len(xx))]
    if len(np.unique(x))<=j:return np.unique(x)
    # Compression of multiplication by x to polynomials of degree < j.
    q=np.sqrt(w);q/=np.linalg.norm(q);basis=[q]
    for _ in range(1,j):
        v=x*basis[-1]
        for repeat in range(2):
            for z in basis:v-=z*np.dot(z,v)
        length=np.linalg.norm(v)
        if length<1e-28:raise ArithmeticError("unresolved quadrature rank")
        basis.append(v/length)
    q=np.stack(basis,axis=1)
    return np.linalg.eigvalsh(q.T@(x[:,None]*q))

def precise_nodes(s,j):
    from mpmath import mp
    with mp.workdps(145):
        x=[mp.mpf(float(t)) for t in s.ravel()];w=[t/sum(x) for t in x]
        # Evaluate the Jacobi matrix in a reorthogonalized Krylov basis.
        q=mp.matrix([mp.sqrt(t) for t in w]);basis=[q]
        for k in range(1,j):
            y=mp.matrix([t*u for t,u in zip(x,basis[-1])])
            for v in basis:y-=v*(v.T*y)[0]
            basis.append(y/mp.norm(y))
        T=mp.matrix([[sum(t*a*b for t,a,b in zip(x,v,z)) for z in basis] for v in basis])
        eig=mp.eigsy(T,eigvals_only=True)
        return [mp.nstr(t,135) for t in eig]

def weak_loss(s,nodes):
    from mpmath import mp
    with mp.workdps(145):
        k=2*len(nodes);M=[];rhs=[]
        for t in nodes:
            x=mp.mpf(t) if isinstance(t,str) else mp.mpf(float(t))
            M.extend([[x**i for i in range(1,k+1)],[i*x**(i-1) for i in range(1,k+1)]])
            rhs.extend([-x*mp.log(x,2),-mp.log(x,2)-1/mp.log(2)])
        c=mp.lu_solve(M,rhs)
        def delta(q):
            x=mp.mpf(float(q))
            return -x*mp.log(x,2)-mp.fsum(c[j]*x**(j+1) for j in range(k))
        return float(mp.fsum(delta(q) for q in s.ravel()))

def loss(spec,masses,nodes):
    phi=-np.sum(spec*np.log2(np.maximum(spec,1e-300)),axis=1)
    poly=np.polynomial.polynomial.polyval(spec,np.r_[0,entropy_coeff(nodes)]).sum(axis=1)
    return float((phi-poly)@masses/masses.sum())

if __name__=="__main__":
    out=[]
    for r in [5,6,8,12,16,32,64]:
        *_,m,s=law(r)
        for k in (2,4,6,8):
            n=radau(s,m,k//2)
            out.append(dict(rank=r,degree=k,nodes=n.tolist(),atom_loss=loss(s,m,n)))
    weak=[]
    for t in (1e-2,1e-4,1e-6):
        s=np.array([np.r_[1-t,t*np.arange(1,20)/190]])
        for guard in (0.,.001):
            for k in (4,8):
                n=radau(s,np.ones(1),k//2,guard)
                # Search diagnostics. One off-law ray is already enough to expose overshoot.
                alt=np.array([np.r_[.4,np.full(19,.6/19)]])
                snap=np.array([min(s.ravel(),key=lambda x:abs(x-v)) if np.min(abs(s-v))<3e-15 else v for v in n])
                precise=precise_nodes(s,k//2) if guard==0 else None
                weak.append(dict(tail=t,degree=k,guard=guard,nodes=n.tolist(),
                                 precise_atom_loss=weak_loss(s,precise) if precise else None,
                                 snapped_atom_loss=weak_loss(s,snap),
                                 atom_loss=weak_loss(s,n),other_ray_loss=weak_loss(alt,n)))
    (OUT/"quadrature.json").write_text(json.dumps(dict(frontier=out,weak=weak),indent=2,allow_nan=False)+"\n")

