"""Inputs, exact-law convention, and finite preparation/expectation replays."""
from pathlib import Path
import sys,json
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"src/al-copies"))
from common import prepare,fixture
from bounds import iv,low,high,norm,gamma,spec_error,defect,mm
from direct import spectral_models,log2_enclosed
OUT=ROOT/"runs/al-noise"
def save(name,value):
    (OUT/name).write_text(json.dumps(value,indent=2,allow_nan=False)+"\n")
def save_field(name,**arrays):
    """Keep the matrices behind a lower end, so that replay.py can price them without the search."""
    np.savez_compressed(OUT/name,**arrays)
def signal(r):
    g=fixture(r);a,e=prepare(g)
    file=ROOT/(f"runs/al-lower/caps-d20-r{r}.npz" if r in [2,3,4] else f"runs/al-copies/r{r}-law.npz")
    f=np.load(file)["frame"];return a.reshape(400,r),e,f
def entropy_law(y,error=0.):
    """Upper bound homogeneous entropy for exact columns within Frobenius error."""
    d=int(np.sqrt(y.shape[0]));total=0.;ssq=0.;parts=0
    for i in range(0,y.shape[1],256):
        a=y[:,i:i+256].T.reshape(-1,d,d)
        _,s,_,e,_,_=spectral_models(a);p=s*s;m=p.sum(axis=1)
        log=log2_enclosed(np.maximum(m[:,None],1e-300))-log2_enclosed(np.maximum(p,1e-300))
        total+=float(np.sum(p*(np.maximum(0.,log)+2e-10)))+a.size*1e-285
        ssq+=float(e@e);parts+=1
    er=high(iv.mpf(error)+2*iv.sqrt(ssq)+gamma(16*parts+64)*(1+norm(y)))
    return high(iv.mpf(total)*(1+gamma(8*y.size+32))+4*iv.sqrt(d)/(iv.exp(1)*iv.ln(2))*(norm(y)/2+er+gamma(16*y.size+32))*er)
def cols(a,e,f):
    y,err=mm(a,f)
    de=defect(f.conj().T)
    if de>=.5:raise ValueError("unresolved row frame")
    return y,err+e+(1+e)*de
def gradient_field(a,f,c,transverse=1.):
    """Any binary output is allowed. Fit entropy gradients on the supplied law."""
    k=a.shape[1];d=int(np.sqrt(len(a)));v,_=np.linalg.qr(a);z=a@f
    m=np.sum(abs(z)**2,axis=0);x=(z/np.sqrt(m)).T
    u,s,h=np.linalg.svd(x.reshape(-1,d,d));p=s*s
    gr=((u*(-s*np.log2(np.maximum(p,1e-300)))[:,None,:])@h).reshape(len(x),-1).T
    coord=v.conj().T@x.T
    rho=(coord*m)@coord.conj().T
    target=((gr+c*x.T)*m)@coord.conj().T@np.linalg.inv(rho)
    h=v.conj().T@target;h=(h+h.conj().T)/2
    ell,q=np.linalg.eigh(h)
    if min(ell)<=0:raise ValueError("failed positive fit")
    return (v@h+transverse*(target-v@(v.conj().T@target)))@(q/np.sqrt(ell))@q.conj().T
def comp_means(B,a,err=0.):
    """Lower expectations for signal, white, and singly replaced parties."""
    d=int(np.sqrt(len(B)));g=a.reshape(d,d,-1);t=B.reshape(d,d,-1)
    ga=np.einsum("abk,cbk->ac",g,g.conj());gb=np.einsum("abk,ack->bc",g,g.conj())
    ba=np.einsum("abk,cbk->ac",t,t.conj());bb=np.einsum("abk,ack->bc",t,t.conj())
    bound=(gamma(128*max(d*d,a.shape[1],B.shape[1])+256)+4*err)*(1+norm(B)**2)*(1+norm(a)**2)
    return np.array([np.linalg.norm(B.conj().T@a)**2,np.vdot(ba,ga).real/d,
                     np.vdot(bb,gb).real/d,np.linalg.norm(B)**2/d**2])-bound
def mean(m,p,local):
    t=iv.mpf(str(p))
    return low((1-t)**2*float(m[0])+t*(1-t)*(float(m[1])+float(m[2]))+t**2*float(m[3])) if local else low((1-t)*float(m[0])+t*float(m[3]))

