"""Question: can a pure state be found that breaks a stored whole-space field, that is Phi(X)-<X,field X> < 0
for a unit 20x20 matrix X? A search, so only evidence: the smallest value found is no bound on the slack. Shares the field assembly with replay.py, nothing with the pricing.
One input per kind of field: white noise at 1% and local noise at 20%, or the thermal state. Seed 77, 38 to 44 starts.
Command: nice -n 10 bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python -B src/al-noise/attack_fields.py <case> ..."""
import sys,time
import numpy as np
from scipy.optimize import minimize
import replay as R
def value(xr,W):
    X=xr.view(complex).reshape(20,20);n=np.vdot(X,X).real;U,s,V=np.linalg.svd(X);p=np.maximum(s*s/n,1e-300);l=-np.log2(p)
    ent=float(p@l);w=(W@X.ravel()).reshape(20,20);q=np.vdot(X,w).real/n
    g=2*((U*(s*l))@V-ent*X-w+q*X)/n
    return ent-q,np.ascontiguousarray(g.ravel()).view(float)
def attack(W,starts,maxiter=250):
    best=(np.inf,None)
    for x in starts:
        x=x/np.linalg.norm(x);r=minimize(value,np.ascontiguousarray(x.ravel()).view(float),args=(W,),jac=True,method='L-BFGS-B',options=dict(maxiter=maxiter))
        if r.fun<best[0]:best=(float(r.fun),r.x)
    return best
def starts(case,rng):
    c=lambda *s:rng.normal(size=s)+1j*rng.normal(size=s)
    f,*a=R.CASES[case]
    if case.startswith('thermal'):v=np.load(R.OUT/'thermal-model.npz')['frame'][:,:4 if case=='thermal90' else 8]
    else:
        k=int(''.join(t for t in case if t.isdigit())[0]);v=np.linalg.qr(R.signal(k)[0])[0]
    k=v.shape[1];out=[v[:,i] for i in range(k)]+[v@c(k) for _ in range(8)]
    out+=[v@(z/np.linalg.norm(z))+.2*(e/np.linalg.norm(e)) for z,e in ((c(k),c(400)) for _ in range(6))]
    out+=[np.outer(c(20),c(20)).ravel() for _ in range(6)]+[c(400) for _ in range(4)]
    for z in out[:4]:
        U,s,V=np.linalg.svd(z.reshape(20,20));out=out+[((U[:,:j]*s[:j])@V[:j]).ravel() for j in (1,2,5)]
    return out
if __name__=='__main__':
    x0=np.random.default_rng(0).normal(size=800);W0=np.random.default_rng(1).normal(size=(400,400));W0=W0+W0.T
    v,g=value(x0,W0);h=np.random.default_rng(2).normal(size=800);assert abs((value(x0+1e-5*h,W0)[0]-value(x0-1e-5*h,W0)[0])/2e-5-g@h)<1e-6
    for case in sys.argv[1:]:
        t=time.time();rng=np.random.default_rng(77);rows,fields=R.replay(case);seen=[]
        for r,W in zip(rows,fields):
            if (r.get('noise',.01),r.get('local',False)) not in ((.01,False),(.2,True)):continue
            b,_=attack(W,starts(case,rng));seen.append(dict(noise=r.get('noise'),local=r.get('local'),smallest_value_found=b,starts=len(starts(case,rng))));print(case,seen[-1],f'{time.time()-t:.0f}s',flush=True)
        R.save(f'attack-{case}.json',dict(case=case,seed=77,rows=seen))
