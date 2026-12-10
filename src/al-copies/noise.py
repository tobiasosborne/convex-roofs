"""White noise around a random pure state. Full-space, symmetry-free rank-one
pricing by a scalar overlap and a single exceptional Schmidt coordinate."""
import json,time
import numpy as np
from common import OUT,fixture,prepare
from direct import log2_enclosed
from bounds import iv,low,high,spec_error,gamma,norm

LN2=.6931471805599453

def conjugate(b,nu=121,nt=96):
    """Upper bound max_q (b.sqrt(q))²-H(q). b is a sorted nonnegative binary vector."""
    b=np.asarray(b,float);d=len(b)
    if b.ndim!=1 or not 2<=d<=10000 or not 2<=nu<=10000 or not 2<=nt<=10000 or np.any(np.diff(b)>0) or min(b)<=0 or not np.isfinite(b).all() or max(b)>20:
        raise ValueError("positive descending bounded singular values required")
    upper=np.linalg.norm(b)*(1+gamma(8*d+16))
    us=np.linspace(0,upper,nu);edges=np.linspace(1/d-1e-14,1,nt+1)
    left,right=edges[:-1],edges[1:];mid=(left+right)/2
    # Positive margins exclude dependence on optimizer or log/exp accuracy
    # during the following slope proposal. Only the envelope calculation is used.
    best=0.
    for u in us[1:]:
        b1=b[1:];k=u*b1*LN2
        qmax=np.minimum(1.,(k/2)**2)*(1+1e-13)
        feasible=(1-right<=qmax.sum()*(1+gamma(8*d+32))+1e-12)
        if not feasible.any():continue
        hi=right[feasible];lo=np.minimum(hi,np.maximum(left[feasible],1-qmax.sum()*(1+gamma(8*d+32))-1e-12))
        t=(lo+hi)/2
        want=1-t;ml=np.full(len(t),-40.);mh=np.full(len(t),512.)
        logk=2*np.log(k)
        def trial(mu):
            rhs=mu[:,None]*LN2-1-logk
            # Invert w-2 log(w), w>=2; only produces trial tangent points.
            x=np.maximum(2.001,rhs+2*np.log(np.maximum(2.,rhs))+2.0)
            for _ in range(5):
                x=np.maximum(2.000001,x-(x-2*np.log(x)-rhs)/(1-2/x))
            return np.minimum(1.,(k/x)**2)
        for _ in range(16):
            mu=(ml+mh)/2;s=trial(mu)
            more=s.sum(axis=1)>want
            ml=np.where(more,mu,ml);mh=np.where(more,mh,mu)
        mu=(ml+mh)/2
        s=np.minimum(trial(mu),qmax*(1-2e-12))
        if np.min(s)<1e-20:raise ArithmeticError("trial tangent outside validated scalar range")
        logs=log2_enclosed(s)
        ratio=u*b1/np.sqrt(s)
        deriv=ratio+logs+1/LN2
        # An upper slope is safe when multiplied by the nonnegative cutoff.
        deriv+=5e-12*(1+ratio+np.abs(logs)+np.abs(mu[:,None]))
        rest=(u*b1*np.sqrt(s)-s/LN2+np.maximum(0.,deriv-mu[:,None])*qmax).sum(axis=1)
        # sqrt tangent and q log q chord on the exceptional interval. Evaluate
        # their affine sum at each end. All scalar logs here use the bounded series.
        sq=np.sqrt(t)
        def end(x):
            return u*b[0]*(x+t)/sq+x*log2_enclosed(x)-mu*x
        candidate=np.max(mu+rest+np.maximum(end(lo),end(hi))-u*u)
        # Overestimates elementary dot and scalar-series errors, including the
        # near-cutoff tangent and the eligibility calculation (nu,nt <= 10000).
        guard=(5e-10+gamma(16*d+64))*(1+d)*(1+upper**2+float(np.max(abs(mu))))
        term_scale=1+upper**2+max(abs(mu))+np.max(abs(deriv-mu[:,None])*qmax)+np.max(abs(u*b1*np.sqrt(s)))
        if gamma(32*d+128)*d*term_scale>guard/4:
            raise ArithmeticError("scalar summation scale exceeds guard")
        best=max(best,float(candidate+guard))
    spacing=max(np.diff(us))*(1+gamma(8))
    return float(best+spacing**2/4+gamma(64)*(1+best+upper**2))

def run(d=20):
    if d!=20:raise ValueError("fixture convention here fixes d=20")
    g,ge=prepare(fixture(1));a=g[:,:,0]
    u,s,v=np.linalg.svd(a);ds=spec_error(a,u,s,v)+ge
    p=s*s;ent=-p@log2_enclosed(np.maximum(p,1e-200))
    # Singular-value homogeneous continuity, normalization and log-series bounds.
    enterror=ds*(10*np.sqrt(d)+10)+1e-10
    samples=[]
    for c in np.r_[.4,np.linspace(.55,1.15,25),1.5,2.,3.]:
        b=s*(c-log2_enclosed(np.maximum(p,1e-200)))/np.sqrt(ent+c)
        b=np.sort(b)[::-1]
        cut=conjugate(b,nu=55,nt=40)
        samples.append((b,cut,c))
    rows=[]
    for noise in [.01,.05,.2]:
        noise0=iv.mpf(str(noise))
        def value(b,penalty):
            dot=low(sum(iv.mpf(float(x))*float(y) for x,y in zip(s,b))-ds*norm(b))
            tr=sum(iv.mpf(float(x))**2 for x in b)
            return low((1-noise0)*max(0,dot)**2+noise0*tr/(d*d)-penalty)
        winners=sorted(samples,key=lambda q:value(*q[:2]),reverse=True)[:3]
        trials=[(b,conjugate(b),c) for b,_,c in winners]
        b,penalty,c=max(trials,key=lambda q:value(*q[:2]))
        lower=value(b,penalty)
        # Phase-twirled product with Schmidt-basis entries sqrt(s_i) has MC
        # block |s><s| and masses s_i s_j off it. Use the exact singular values
        # of the input; the calculated coefficient is rounded DOWN.
        removable=max(0.,min(low(1-noise0),low(noise0/(d*d*(float(s[0])+ds)*(float(s[1])+ds)))))
        upper=high((1-noise0-removable)*(ent+enterror))
        rows.append(dict(noise=noise,L=lower,U=upper,width=upper-lower,
                         pure_entropy_upper=ent+enterror,removed_signal=removable,
                         b=b.tolist(),penalty=penalty,c=c,d=d,seed=20281211))
    return rows

if __name__=="__main__":
    start=time.perf_counter();rows=run()
    (OUT/"white-noise.json").write_text(json.dumps(dict(rows=rows,seconds=time.perf_counter()-start),indent=2)+"\n")
    for x in rows:print(x["noise"],x["L"],x["U"],flush=True)

