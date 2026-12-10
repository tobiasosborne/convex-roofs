"""Prepare an entire noisy law in its individual Schmidt axes."""
import json,sys,time
import numpy as np
from scipy.optimize import minimize
from noise_data import OUT,save,cols,entropy_law,signal,iv,low,high,spec_error,norm,gamma
from noise_upper import completed
from direct import log2_enclosed

def one(amplitude,uncertainty,t,local):
    d=len(amplitude);u,s,w=np.linalg.svd(amplitude)
    de=spec_error(amplitude,u,s,w)+uncertainty
    size=np.linalg.norm(s);mh=high((iv.mpf(size)*(1+gamma(8*d+32))+de)**2)
    if size<=4*de:return high(iv.mpf(mh)*iv.ln(d)/iv.ln(2)),None
    s=s/size;ds=2*de/(size-de)+gamma(16*d+32)
    p=s*s;Hup=high(-sum(iv.mpf(float(x))**2*iv.ln(iv.mpf(float(x))**2)/iv.ln(2) for x in s if x>0)
             +3*np.sqrt(d)*ds+1e-12)
    ph=iv.mpf(str(t));h=low((1-ph)**(2 if local else 1));hup=high((1-ph)**(2 if local else 1))
    i,j=np.triu_indices(d,1)
    # Strictly downward capacities for actual unknown Schmidt probabilities.
    plo=np.maximum(s-ds-1e-14,0.)**2*(1-1e-13)
    if local:bud=np.maximum(0,(t*(1-t)*(plo[i]+plo[j])/d+t*t/d**2)*(1-2e-13)-1e-16)
    else:bud=np.full(len(i),low(ph/(d*d)))
    base=np.sqrt(s[i]*s[j]);best=high(iv.mpf(hup)*Hup);record=None
    for frac in (.045,.10,.18,.27,.40,.65,1.):
        a=max(0.,min(h,t*frac))
        if a==0:continue
        bound=np.sqrt(bud/a);x0=np.minimum(base,bound)
        def fun(x):
            mat=completed(s,x);u,v,w=np.linalg.svd(mat);q=v*v
            lp=-np.log2(np.maximum(q/q.sum(),1e-300));grad=2*(u*(v*lp))@w
            return float(q@lp),grad[i,j]+grad[j,i]
        opt=minimize(fun,x0,jac=True,method="L-BFGS-B",bounds=np.stack([bound*0,bound],axis=1),
                     options={"maxiter":28,"ftol":2e-10,"maxcor":5})
        x=opt.x
        a=min(a,float(np.min(bud[x>0]/x[x>0]**2))*(1-2e-13)) if np.any(x>0) else a
        f=entropy_law(completed(s,x).reshape(-1,1),ds)
        val=high((iv.mpf(hup)-a)*Hup+iv.mpf(a)*f)
        if val<best:best=val;record=dict(a=a,profile=x.tolist())
    return high(iv.mpf(mh)*best),record

def run(k):
    if k==1:
        from common import fixture,prepare
        g,e=prepare(fixture(1));y=g.reshape(400,1)
    else:
        a,e,f=signal(k);y,e=cols(a,e,f)
    out=[];start=time.perf_counter()
    for local in (False,True):
        for t in (.01,.05,.2):
            vals=[one(q.reshape(20,20),e,t,local) for q in y.T]
            upper=high(sum(iv.mpf(x[0]) for x in vals))
            out.append(dict(rank=k,noise=t,local=local,U=upper,preparations=[a[1] for a in vals]))
            print(k,local,t,round(upper,6),flush=True)
    save(f"upper-{k}.json",dict(rows=out,seconds=time.perf_counter()-start))
if __name__=="__main__":
    for k in sys.argv[1:]:run(int(k))

