"""Fit rank-one-plus-local fields by exchange on Schmidt lists; globally replay them."""
import json,numpy as np
from scipy.optimize import minimize
from common import OUT,fixture,prepare
from bounds import iv,low,spec_error,norm
from local_noise import ceiling

def trial_prices(b,c,starts):
    d=len(b);out=[]
    for z in starts:
        def fun(v):
            l=np.linalg.norm(v);x=v/l;p=x*x;h=-np.log2(np.maximum(p,1e-260))
            f=(b@x)**2-p@(c+h)
            g=2*((b@x)*b+x*(-c-h+1/np.log(2.)))
            return -f,-(g-x*(x@g))/l
        sol=minimize(fun,z,jac=True,method="L-BFGS-B",bounds=[(1e-9,1.)]*d,
                     options={"maxiter":55,"ftol":2e-13})
        y=sol.x/np.linalg.norm(sol.x)
        if all(abs(y@x)<1-1e-8 for _,x in out):out.append((-sol.fun,y))
    return sorted(out,reverse=True,key=lambda v:v[0])

def main():
    g,ge=prepare(fixture(1));d=len(g);u,s,w=np.linalg.svd(g[:,:,0])
    ds=spec_error(g[:,:,0],u,s,w)+ge;p=s*s;eps=.2
    old=json.loads((OUT/"local-noise.json").read_text())[-1]
    b=np.array(old["b"]);c=np.array(old["local"])+old["shift"]
    rng=np.random.default_rng(433);axes=np.eye(d);starts=np.r_[.993*axes+.007,s[None,:],np.full((1,d),1/np.sqrt(d))]
    trial=trial_prices(b,c,starts)
    rays=list(axes)+[s]+[v for f,v in trial];pot=(1-eps)*p+eps/d
    proposals=[];best=-np.inf
    for it in range(32):
        x=np.array(rays);q=x*x;H=-np.sum(q*np.log2(np.maximum(q,1e-300)),axis=1)
        slope=2*((1-eps)*(b@s)*s+eps/d**2*b)
        linear=np.r_[slope,-pot];z0=np.r_[b,c]
        # An affine tangent to the state value, with a proximal term.
        def objective(z):return -linear@z+.12*np.sum((z-z0)**2),-linear+.24*(z-z0)
        def constraint(z):return H+q@z[d:]-(x@z[:d])**2
        def jac(z):return np.c_[-2*(x@z[:d])[:,None]*x,q]
        sol=minimize(objective,z0,jac=True,method="SLSQP",
                     bounds=[(.004,2.)]*d+[(-4.,5.)]*d,
                     constraints=[dict(type="ineq",fun=constraint,jac=jac)],
                     options={"maxiter":90,"ftol":3e-10})
        b,c=sol.x[:d],sol.x[d:]
        probe=trial_prices(b,c,np.r_[starts,np.array([v for _,v in trial[:3]])])
        trial=probe
        val=(1-eps)*(b@s)**2+eps*(b@b)/d**2-pot@c-probe[0][0]
        if val>best:
            best=val;proposals.append((val,b.copy(),c.copy()))
        for f,v in probe:
            if f<-.002:continue
            if all(abs(v@y)<1-1e-10 for y in rays):rays.append(v)
    checked=[]
    for v,b,c in proposals[-2:]:
        pen=ceiling(b,c,181,160)
        vals=[]
        for t in (".01",".05",".2"):
            eps=iv.mpf(t)
            ov=low(sum(iv.mpf(float(x))*float(y) for x,y in zip(s,b))-ds*norm(b))
            pc=sum(iv.mpf(float(x))**2*float(y) for x,y in zip(s,c))
            pe=(2+ds)*ds*float(max(abs(c)))
            L=low((1-eps)*(max(0.,ov)**2-pc-pe)+eps*(sum(iv.mpf(float(x))**2 for x in b)/d**2-sum(iv.mpf(float(x)) for x in c)/d)-pen)
            vals.append(L)
        checked.append(dict(noises=[.01,.05,.2],L=vals,b=b.tolist(),local=c.tolist(),penalty=pen,
                            trial_value=v,iterations=it+1,competing_spectra=len(rays)))
        print(vals,flush=True)
    (OUT/"noise-fit.json").write_text(json.dumps(checked,indent=2,allow_nan=False)+"\n")
if __name__=="__main__":main()

