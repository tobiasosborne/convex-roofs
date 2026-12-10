"""Separate the three losses. Local minimisation only supplies upper pure prices.
A posteriori spectral intervals replay the winning ray with bounded dot products.
"""
import json,numpy as np
from scipy.optimize import minimize
from common import OUT,Support
from frontier import law
from moment_caps import entropy_coeff
from bounds import iv,low,high,norm,gamma,spec_error
from pricing import trial_rays

def evaluate(sp,coeff,z):
    z=np.asarray(z,complex);length=np.linalg.norm(z)
    if not np.isfinite(length) or length<=0:raise ValueError("a finite nonzero ray is required")
    z=z/length
    d,r=sp.d,sp.r
    a=(sp.v@z).reshape(d,d);u,s,w=np.linalg.svd(a)
    err=spec_error(a,u,s,w)+gamma(32*r+64)*(1+norm(sp.v))
    value=iv.mpf(0)
    for v in s:
        x=iv.mpf([max(0.,low(iv.mpf(float(v))-err)),high(iv.mpf(float(v))+err)])**2
        y=iv.mpf(0)
        for c in reversed(coeff):y=(y+float(c))*x
        value+=y
    wval=np.vdot(z,sp.w@z).real
    we=gamma(64*r+128)*(1+norm(sp.w))
    return high(value-float(wval)+we)

def run(r,rec):
    g,w,z,m,s=law(r)
    if "record" in rec:w=np.load(OUT/rec["record"])["field"]
    sp=Support(g,w);co=np.asarray(rec["coeff"] if "coeff" in rec else entropy_coeff(rec["nodes"]))
    der=co*np.arange(1,len(co)+1)
    def fun(x):
        a=x[:r]+1j*x[r:];rad=np.linalg.norm(a);a/=rad
        v=(sp.v@a).reshape(20,20)
        u,t,h=np.linalg.svd(v,full_matrices=False)
        vals=np.polynomial.polynomial.polyval(t*t,np.r_[0,co])
        dp=np.polynomial.polynomial.polyval(t*t,der)
        grad=sp.v.conj().T@((u*(t*dp))@h).ravel()-w@a
        cost=vals.sum()-np.vdot(a,w@a).real
        grad=(grad-a*np.vdot(a,grad).real)/rad
        return float(cost),2*np.r_[grad.real,grad.imag]
    best=np.inf
    rays=np.r_[z,trial_rays(r,8,603)]
    for v in rays:
        x=np.r_[v.real,v.imag]
        sol=minimize(fun,x,jac=True,method="L-BFGS-B",options={"maxiter":85,"ftol":2e-13})
        if sol.fun<best:best=sol.fun;z0=sol.x[:r]+1j*sol.x[r:]
    eu=evaluate(sp,co,z0)
    pol=np.polynomial.polynomial.polyval(s,np.r_[0,co]).sum(axis=1)
    ent=-np.sum(s*np.log2(s),axis=1)
    l=rec["L"] if "L" in rec else max(a["L"] for a in rec["levels"])
    rawmean=sp.mean
    # True-basis and shifted minorant convention changes differences by the
    # input-frame allowance, included when reporting the upper relaxation loss.
    er=sp.mean_error+sp.qerr*3*np.sqrt(20)+2*sp.pad
    return dict(rank=r,degree=len(co),field_record=rec.get("record","r%d-law.npz"%r),
                coeff=co.tolist(),ray_re=z0.real.tolist(),ray_im=z0.imag.tolist(),roof_L=l,
                atom_loss=float(m@(ent-pol)/m.sum()),pure_price_upper=eu,
                field_loss_lower_estimate=float(m@pol/m.sum()-rawmean-eu),
                copy_or_certificate_loss_upper=max(0.,eu+rawmean+er-l))
if __name__=="__main__":
    def read(name):
        p=OUT/(name+".json")
        return json.loads(p.read_text()) if p.exists() else []
    levels=read("levels");other=read("stream")+read("cubic")
    rows=[]
    for r in [5,6,8,12,16,32,64]:
        options=[(max(v["L"] for v in x["levels"]),x) for x in levels if x["rank"]==r]
        options += [(x["L"],x) for x in other if x["rank"]==r]
        _,rec=max(options,key=lambda pair:pair[0])
        x=run(r,rec);rows.append(x)
        print(r,x["atom_loss"],x["field_loss_lower_estimate"],x["copy_or_certificate_loss_upper"],flush=True)
    (OUT/"probes.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")

