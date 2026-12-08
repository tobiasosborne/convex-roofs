"""Finite-temperature marginal fitting on projective space by adaptive importance sampling."""
import math
from dataclasses import dataclass
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
from scipy.special import gammaln, logsumexp, ndtri
from scipy.stats import qmc
from models import unit,haar,hermitian_basis,features,coords


def distances(z,rays):
    return np.sqrt(np.maximum(0,1-np.minimum(1,abs(z@rays.conj().T)**2)))


def local_minimize(z,fun):
    d=len(z)
    def objective(x):
        u=x[:d]+1j*x[d:]
        length=np.linalg.norm(u)
        ray=u/length
        value,h=fun(ray)
        tangent=(h-ray*np.vdot(ray,h).real)*2/length
        return float(value),np.r_[tangent.real,tangent.imag]
    sol=minimize(objective,np.r_[z.real,z.imag],jac=True,method='L-BFGS-B',
                 options={'ftol':2e-15,'gtol':3e-9,'maxiter':160,'maxls':32})
    return unit(sol.x[:d]+1j*sol.x[d:]),sol.fun


def chart(center,u):
    q=u.shape[-1]//2
    return unit(center+(u[...,:q]+1j*u[...,q:])@null_space(center.conj()[None,:]).T)


def hessian(center,energy,step=0.00012):
    n=2*(len(center)-1)
    eye=np.eye(n)*step
    # Vectorizing finite differences makes the Hessian independent of optimizer history.
    deltas=[np.zeros(n)]+list(eye)+list(-eye)
    mixed=[]
    for i in range(n):
        for j in range(i):
            mixed.append((i,j))
            deltas.extend((eye[i]+eye[j],eye[i]-eye[j],-eye[i]+eye[j],-eye[i]-eye[j]))
    vals=energy(chart(center,np.asarray(deltas)))
    H=np.diag((vals[1:n+1]+vals[n+1:2*n+1]-2*vals[0])/step**2)
    for k,(i,j) in enumerate(mixed):
        a,b,c,d=vals[1+2*n+4*k:1+2*n+4*(k+1)]
        H[i,j]=H[j,i]=(a-b-c+d)/(4*step**2)
    return H


@dataclass
class Mode:
    ray: np.ndarray
    value: float
    H: np.ndarray


def discover(cost,costgrad,W,tau,rng,warm,starts,prune):
    d=len(W)
    def fun(z):
        f,h=costgrad(z)
        wz=W@z
        return f-np.vdot(z,wz).real,h-wz
    def energy(z):
        return cost(z)-np.einsum('bi,bi->b',z.conj(),z@W.T).real
    unique=[]
    for z in [*warm,*haar(rng,starts,d)]:
        v,val=local_minimize(z,fun)
        if all(1-min(1,abs(np.vdot(u,v))**2)>2e-8 for u,_ in unique):
            unique.append((v,val))
    unique.sort(key=lambda t:t[1])
    modes=[]
    for z,val in unique:
        if prune and val>unique[0][1]+max(16*tau,1e-8):
            continue
        H=hessian(z,energy)
        if np.linalg.eigvalsh(H)[0]>-1e-6:
            modes.append(Mode(z,val,H))
    if not modes:
        raise ArithmeticError('Could not locate any local minimum')
    return modes


class Proposal:
    """Haar mixed with angular-chart Student distributions; q is relative to Haar."""
    def __init__(self,modes,tau,d,energy=None):
        self.d=d; self.n=2*(d-1); self.df=5
        self.mix=np.r_[.12,np.full(len(modes),.88/len(modes))]
        self.parts=[]
        for mode in modes:
            lam,U=np.linalg.eigh(mode.H)
            lengths=np.sqrt(np.clip(1.35*tau/np.maximum(lam,1e-11),.0000008,.65))
            if energy is not None:
                # A quartic well has a finite thermal width even if its quadratic
                # approximation is singular. Measure both sides along each Hessian axis.
                dirs=np.concatenate((U.T,-U.T))
                hi=np.full(2*self.n,.92)
                lo=np.zeros_like(hi)
                for _ in range(13):
                    mid=(hi+lo)/2
                    above=energy(chart(mode.ray,dirs*mid[:,None]))-mode.value>tau/2
                    hi=np.where(above,mid,hi)
                    lo=np.where(above,lo,mid)
                lengths=1.15*(hi[:self.n]+hi[self.n:])/2
            scale=U*lengths
            self.parts.append((mode.ray,null_space(mode.ray.conj()[None,:]),scale,U/lengths,np.sum(np.log(lengths))))
    def sample(self,rng,n,method):
        mix=self.mix
        if method=='iid':
            c=rng.choice(len(mix),n,p=mix)
        else:
            ns=np.floor(n*mix).astype(int)
            ns[np.argsort(-(n*mix-ns))[:n-sum(ns)]]+=1
            mix=ns/n
            c=np.repeat(np.arange(len(ns)),ns)
        def normals(nk,dim):
            if method=='iid':
                return rng.normal(size=(nk,dim))
            points=qmc.Sobol(dim,scramble=True,seed=int(rng.integers(2**30))).random_base2(int(np.ceil(np.log2(nk))))[:nk]
            return ndtri(np.clip(points,1e-14,1-1e-14))
        z=np.empty((n,self.d),complex)
        raw=normals(np.count_nonzero(c==0),2*self.d)
        z[c==0]=unit(raw[:,:self.d]+1j*raw[:,self.d:])
        tconst=gammaln((self.df+self.n)/2)-gammaln(self.df/2)-self.n/2*np.log(self.df*np.pi)
        hconst=gammaln(self.d)-(self.d-1)*np.log(np.pi)
        q=(self.d-1)
        for k,(v,F,S,_,_) in enumerate(self.parts):
            nk=np.count_nonzero(c==k+1)
            raw=normals(nk,self.n+self.df)
            t=(raw[:,:self.n]@S.T)/np.sqrt(np.mean(raw[:,self.n:]**2,axis=1))[:,None]
            z[c==k+1]=unit(v+(t[:,:q]+1j*t[:,q:])@F.T)
        logs=[np.full(n,np.log(mix[0]))]
        for k,(v,F,_,whiten,ldet) in enumerate(self.parts):
            den=z@v.conj()
            den=np.where(abs(den)<1e-70,1e-70+0j,den)
            u=(z@F.conj())/den[:,None]
            t=np.c_[u.real,u.imag]@whiten
            lg=tconst-ldet-(self.df+self.n)/2*np.log1p(np.sum(t*t,axis=1)/self.df)
            logs.append(np.log(mix[k+1])+lg-hconst+self.d*np.log1p(np.sum(abs(u)**2,axis=1)))
        return z,logsumexp(np.array(logs),axis=0)


def stats(base,Delta,theta):
    l=base+Delta@theta
    Z=logsumexp(l)
    w=np.exp(l-Z)
    mu=w@Delta
    C=(Delta.T*w)@Delta-np.outer(mu,mu)
    return Z,w,mu,C


def fit_theta(base,Delta,initial):
    theta=initial.copy()
    for _ in range(60):
        val,_,g,H=stats(base,Delta,theta)
        if np.linalg.norm(g)<1e-10: break
        direction=np.linalg.solve(H+np.eye(len(g))*1e-12,g)
        decrement=g@direction
        step=1.
        while step>1e-8:
            cand=theta-step*direction
            if logsumexp(base+Delta@cand)<=val-1e-4*step*decrement+1e-13: break
            step*=.5
        theta-=step*direction
    return theta


def anneal(rho,cost,costgrad,temperatures,seed,ntrain,ntest,starts,method="sobol",shape="hessian",prune=False):
    """Yields an independently evaluated Gibbs law per temperature. No truth rays are inputs."""
    rng=np.random.default_rng(seed)
    d=len(rho); basis=hermitian_basis(d); target=coords(rho,basis)
    W=np.zeros_like(rho); warm=[]
    def proposal_for(modes,tau):
        def energy(z):
            return cost(z)-np.einsum('bi,bi->b',z.conj(),z@W.T).real
        return Proposal(modes,tau,d,energy if shape=='contour' else None)
    for tau in temperatures:
        # The second pass rebuilds proposals at the fitted marginal potential.
        for _ in range(2):
            modes=discover(cost,costgrad,W,tau,rng,warm,starts,prune)
            proposal=proposal_for(modes,tau)
            z,lq=proposal.sample(rng,ntrain,method)
            Delta=features(z,basis)-target
            theta=fit_theta(-cost(z)/tau-lq,Delta,coords(W,basis)/tau)
            W=np.einsum('a,aij->ij',tau*theta,basis)
            warm=[a.ray for a in modes]
        modes=discover(cost,costgrad,W,tau,rng,warm,starts+10,prune)
        prop=proposal_for(modes,tau)
        z,lq=prop.sample(rng,ntest,method)
        Delta=features(z,basis)-target
        _,w,g,C=stats(-cost(z)/tau-lq,Delta,coords(W,basis)/tau)
        yield dict(tau=tau,W=W,modes=modes,z=z,w=w,C=C,rho_error=np.linalg.norm(g),
                   ess=1/np.sum(w*w),ntest=ntest)
        warm=[a.ray for a in modes]
