"""Exact preparation defined by a polar coisometry; validated upper cost.
Replay from the root with bin/light -- .venv/bin/python -B src/al-lower/primal.py.
Pass 'fit' once to create the frame from the al-fast JSON ensemble.
"""
import json
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np
from bounds import defect,entropy_interval,gamma,high,low,iv,mm,prepare
from benchmark import wishart
from atom_checks import read

ROOT=Path(__file__).resolve().parents[2]


def _preparation_columns(factor,frame,external_error):
    g,ge=prepare(factor)
    if not np.isfinite(external_error) or external_error<0:
        raise ValueError('external factor error must be finite and nonnegative')
    ge+=external_error
    d,_,r=g.shape
    frame=np.asarray(frame,dtype=complex)
    if frame.ndim!=2 or frame.shape[0]!=r or frame.shape[1]<r or not np.isfinite(frame).all():
        raise ValueError("finite coisometry proposal required")
    de=defect(frame.conj().T)
    if de>=.5:
        raise ValueError("coisometry defect exceeds the replay range")
    # Exact ensemble columns are those of G_normalised times polar(frame).
    z,e=mm(g.reshape(d*d,r),frame)
    err=e+ge+(1+ge)*de+gamma(8)*(1+ge+de+e)
    return z,err,d


def primal_upper(factor,frame,*,external_error=0.):
    z,err,d=_preparation_columns(factor,frame,external_error)
    # Uniform Frechet bound on the homogeneous entropy of the entire ensemble.
    # The Frobenius defect is paid once, rather than once for every column.
    total=4*iv.sqrt(d)/(iv.exp(1)*iv.ln(2))*(1+iv.mpf(err))*err
    for col in z.T:
        length=np.linalg.norm(col)
        radius=gamma(8*d*d+16)*length+1e-130
        mass=iv.mpf(float(length))+radius
        if length<=2*radius:
            total+=mass*mass*iv.ln(d)/iv.ln(2)
            continue
        a=col.reshape(d,d)/length
        vec_error=2*radius/(length-radius)+gamma(16)
        m,me=mm(a,a.conj().T)
        en=entropy_interval(m,me+vec_error*(2+vec_error))[1]
        total+=mass*mass*en
    return high(total)


def _competitor(q,d):
    # Decreasing collision entropy envelope: an explicit feasible spectrum
    # at a slightly smaller purity is sufficient for an upper bound.
    q=Fraction(int(max(0.,q)*2**28),2**28)
    if q<=Fraction(1,d):
        return high(iv.ln(d)/iv.ln(2))
    n=(q.denominator+q.numerator-1)//q.numerator
    if n==1 or n*q==1:
        return high(iv.ln(n)/iv.ln(2))
    y=iv.mpf(q.numerator)/q.denominator
    x=(1+iv.sqrt((n*y-1)/(n-1)))/n
    t=1-(n-1)*x
    if low(t)<=0:
        return high(iv.ln(n)/iv.ln(2))
    return high(-((n-1)*x*iv.ln(x)+t*iv.ln(t))/iv.ln(2))


def purity_obstruction(factor,frame):
    """Lower enclosure on loss of *every* purity-only minorant on this exact preparation."""
    z,err,d=_preparation_columns(factor,frame,0.)
    loss=iv.mpf(0)
    for col in z.T:
        length=np.linalg.norm(col)
        rad=err+gamma(8*d*d+16)*length+1e-130
        if length<=2*rad:continue
        v=col.reshape(d,d)/length
        dv=2*rad/(length-rad)+gamma(16)
        m,e=mm(v,v.conj().T)
        e+=dv*(2+dv)
        sl=entropy_interval(m,e)[0]
        qlo=max(0.,np.linalg.norm(m)*(1-gamma(8*d*d+32))-e)**2*(1-gamma(16))
        mass=iv.mpf(float(length))-rad
        loss+=mass*mass*max(0.,low(iv.mpf(sl)-_competitor(qlo,d)))
    return max(0.,low(loss))


if __name__=="__main__":
    expanded="expanded" in sys.argv
    stem="coder20-expanded" if expanded else "coder20"
    path=ROOT/f"runs/al-lower/{stem}-frame.npz"
    g=wishart(20,400,20281610)
    if "fit" in sys.argv:
        w,v=read(ROOT/("scratch/al-lower/coder20-expanded.json" if expanded else "scratch/al-lower/coder20-atoms.json"))
        a=g.reshape(400,400)
        h=v.T*np.sqrt(w)
        u,s,vh=np.linalg.svd(a.conj().T@h,full_matrices=False)
        np.savez_compressed(path,frame=u@vh)
    with np.load(path) as a:
        upper=primal_upper(g,a["frame"])
        obstruction=purity_obstruction(g,a["frame"])
    from portfolio import ppt_log,_log_score
    lp=ROOT/'runs/al-lower/coder20-field.npz'
    if 'fit' in sys.argv and not expanded:
        _,z,t=ppt_log(g,36,record=True)
        np.savez_compressed(lp,z=z,step=t)
    gg,ge=prepare(g)
    with np.load(lp) as a:
        lower=_log_score(gg,ge,a['z'],[float(a['step'])])
    out=dict(d=20,rank=400,seed=20281610,U=upper,L=lower,purity_only_loss_lower=obstruction,
             input="wishart binary factor, normalized exactly", factor_sha256=sha256(np.ascontiguousarray(g).tobytes()).hexdigest(),
             upper_record=path.name, lower_record=lp.name)
    (ROOT/f"runs/al-lower/{stem}-interval.json").write_text(json.dumps(out,indent=2)+"\n")
