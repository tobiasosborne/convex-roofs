"""Fit and independently reprice local-penalty fields for correlated or local noise."""
import json,time,sys
import numpy as np
from scipy.optimize import minimize
from noise_data import OUT,ROOT,save,prepare,fixture,gamma
from remainders import physical,dephased_means
from atlas import field_means
from noise_data import mean
from noise_fit import trial_prices
from local_noise import ceiling

def fit(M,pot,s,seed):
    d=len(s);b=np.array(seed['b']);c=np.array(seed['local'])+seed['penalty']
    axes=np.eye(d);starts=np.r_[.993*axes+.007,s[None,:],np.full((1,d),1/np.sqrt(d))]
    rays=list(axes)+[s];best=-np.inf;saveprop=None;trial=trial_prices(b,c,starts)
    for it in range(28):
        for f,v in trial:
            if all(abs(v@a)<1-1e-10 for a in rays):rays.append(v)
        x=np.array(rays);q=x*x;H=-np.sum(q*np.log2(np.maximum(q,1e-300)),axis=1)
        slope=np.r_[2*M@b,-pot];z0=np.r_[b,c]
        def fun(z):return -slope@z+.15*np.sum((z-z0)**2),-slope+.30*(z-z0)
        def constraint(z):return H+q@z[d:]-(x@z[:d])**2
        def jac(z):return np.c_[-2*(x@z[:d])[:,None]*x,q]
        sol=minimize(fun,z0,jac=True,method='SLSQP',bounds=[(.002,2.4)]*d+[(-4.,5.)]*d,
             constraints=[dict(type='ineq',fun=constraint,jac=jac)],options=dict(maxiter=70,ftol=3e-10))
        b,c=sol.x[:d],sol.x[d:]
        probe=trial_prices(b,c,np.r_[starts,np.array([v for _,v in trial[:3]])])
        trial=probe
        val=b@M@b-pot@c-probe[0][0]
        if val>best:best=val;saveprop=(b.copy(),c.copy())
    return saveprop

def run(kind,t=.2):
    start=time.perf_counter();a,e=prepare(fixture(1));d=len(a);u,s,w=np.linalg.svd(a[:,:,0]);x=a.reshape(d*d,1)
    rho=x@x.conj().T;M4=rho.reshape(d,d,d,d);A=np.einsum('abcb->ac',M4);B=np.einsum('abad->bd',M4);I=np.eye(d)
    if kind=='local':R=(1-t)**2*rho+t*(1-t)*(np.kron(A,I)+np.kron(I,B))/d+t*t*np.eye(d*d)/d**2
    else:
        mask=np.eye(d);R=(M4*((1-t)+t*mask[:,None,:,None])*((1-t)+t*mask[None,:,None,:])).reshape(d*d,d*d)
    diag=np.array([np.outer(u[:,i],w[i,:]).ravel() for i in range(d)]).T
    M=(diag.conj().T@R@diag).real;M=(M+M.T)/2
    R4=R.reshape(d,d,d,d);A=np.einsum('abcb->ac',R4);B=np.einsum('abad->bd',R4)
    pot=(np.diag(u.conj().T@A@u)+np.diag(w.conj()@B@w.T)).real/2
    seed=json.loads((ROOT/'runs/al-copies/noise-refined.json').read_text())[0]
    b,c=fit(M,pot,s,seed);price=ceiling(b,c,181,450)
    W,er=physical(u,w,b,c,price)
    m=field_means(W,x,e)-er if kind=='local' else dephased_means(W,x,e)-er
    L=[mean(m,tau,True) for tau in (.01,.05,.2)]
    save('trained-'+kind+'.json',dict(kind=kind,noises=[.01,.05,.2],L=L,b=b.tolist(),local=c.tolist(),penalty=price,grid=[181,450],seconds=time.perf_counter()-start))
    print(kind,L,time.perf_counter()-start,flush=True)
if __name__=='__main__':
    for s in sys.argv[1:]:run(s)

