"""Finite optimum preparations on the isotropic and Werner lines, blind-axis transport."""
import math
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from bounds import aligned,defect,density,gamma,mm,h2,high,iv,low,norm,polar,prepare,pt
from benchmark import rotated


def prime(d):
    q=max(3,d)
    while any(q%i==0 for i in range(2,math.isqrt(q)+1)):
        q+=1
    return q


def bases(d):
    q=prime(d);j=np.arange(d);fourier=np.exp(2j*np.pi*j[:,None]*j/d)/np.sqrt(d)
    yield 1/(d+1),np.eye(d)
    for a in range(q):
        for b in range(q):
            phase=np.exp(2j*np.pi*((a*j+b*j*j)%q)/q)
            yield d/((d+1)*q*q),phase[:,None]*fourier


def points(d):
    q=prime(d);j=np.arange(d)
    for x in np.eye(d):
        yield 1/(d*(d+1)),x
    for a in range(q):
        for b in range(q):
            yield d/((d+1)*q*q),np.exp(2j*np.pi*((a*j+b*j*j)%q)/q)/np.sqrt(d)


def ensemble(d,family,param):
    """Stream (probability, Schmidt amplitude matrix) in the standard local axes."""
    if family=="isotropic":
        F=param
        if not 0<=F<=1:raise ValueError("invalid fidelity")
        cut=4*(d-1)/d**2
        if Fraction.from_float(float(F))<Fraction(1,d):
            weight=F*d
            for w,x in points(d):
                yield weight*w,np.outer(x,x.conj())
            for w,u in bases(d):
                for i in range(d):
                    for j in range(d):
                        if i!=j:yield (1-weight)*w/(d*(d-1)),np.outer(u[:,i],u[:,j].conj())
            return
        weight=(1-F)/(1-cut) if F>cut and d>2 else 1.
        if weight<1:
            yield 1-weight,np.eye(d)/np.sqrt(d)
        f=min(F,cut)
        a=(np.sqrt(f)+np.sqrt((d-1)*(1-f)))/np.sqrt(d)
        b=(np.sqrt((d-1)*f)-np.sqrt(1-f))/np.sqrt(d*(d-1))
        for w,x in points(d):
            yield w*weight,b*np.eye(d)+(a-b)*np.outer(x,x.conj())
        return
    if family!="Werner" or abs(param)>1:raise ValueError("invalid Werner parameter")
    if param>=0:
        for w,x in points(d):
            yield param*w,np.outer(x,x)
    mass=1-max(param,0.)
    a=np.sqrt((1+np.sqrt(1-min(0.,param)**2))/2);b=min(0.,param)/(2*a)
    for w,u in bases(d):
        for i in range(d):
            for j in range(d):
                if i!=j:
                    z=np.outer(u[:,i],u[:,j])
                    yield mass*w/(d*(d-1)),a*z+b*z.T


def design_size(d,family,p):
    """Upper bound on streamed columns, including any zero-weight columns."""
    q=prime(d)
    if family=="Werner":
        return (q*q+1)*d*(d-1)+(q*q+d if p>=0 else 0)
    if family=="isotropic":
        if Fraction.from_float(float(p))<Fraction(1,d):
            return q*q+d+(q*q+1)*d*(d-1)
        return q*q+d+int(d>2 and p>4*(d-1)/d**2)
    raise ValueError("unknown template")


def ideal_upper(d,family,parameter):
    p=iv.mpf(float(parameter))
    if family=="Werner":
        if parameter>=0:return 0.
        return high(h2((1-iv.sqrt(1-p*p))/2))
    t=Fraction.from_float(float(parameter))
    if t<=Fraction(1,d):return 0.
    if d>2 and t>=Fraction(4*(d-1),d*d):
        return high((iv.ln(d)+d*iv.ln(d-1)*(p-1)/(d-2))/iv.ln(2))
    tail=(iv.sqrt((d-1)*p)-iv.sqrt(1-p))**2/d
    return high(h2(tail)+tail*iv.ln(d-1)/iv.ln(2))


def certificate(factor,family,p,axes,*,right=None):
    """Full-rank symmetric template. Any axes with small polar defect are valid."""
    g,ge=prepare(factor);d,_,r=g.shape;n=d*d
    if r!=n or family not in ("isotropic","Werner"):
        raise ValueError("a square amplitude factor and supported template are required")
    if not ((family=="Werner" and -1<p<1) or (family=="isotropic" and 0<p<1)):
        raise ValueError("the transported template must be full rank")
    u=np.asarray(axes,complex);du=defect(u)
    if du>=.1:raise ValueError("axes must approximate a unitary")
    x=iv.mpf(float(p))
    if family=="isotropic":
        c=iv.sqrt((1-x)/(n-1));s=iv.sqrt(x)-c
        phi=u.ravel()/np.sqrt(d)
        op=np.outer(phi,phi.conj())
        de=4*du+gamma(32)*(2+norm(op))
    else:
        plus=iv.sqrt((1+x)/(d*(d+1)));minus=iv.sqrt((1-x)/(d*(d-1)))
        c=(plus+minus)/2;s=(plus-minus)/2
        op=np.kron(u,u.conj().T).reshape(n,d,d).swapaxes(1,2).reshape(n,n)
        de=4*d*du+gamma(32)*(2+norm(op))
    root=low(c)*np.eye(n)+low(s)*op
    er=(high(c)-low(c))*d+(high(s)-low(s))*norm(op)+abs(low(s))*de
    candidate=g.reshape(n,n)
    if right is not None:
        right=np.asarray(right,complex)
        if right.shape!=(n,n) or defect(right)>=.1:
            raise ValueError("right frame must approximate a unitary")
        candidate,ce=mm(candidate,right)
        ge+=ce+(1+ge)*defect(right)
    delta=norm(candidate-root)+ge+er+gamma(32)*(2+norm(root))
    upper=high(ideal_upper(d,family,p)+4*iv.sqrt(d)/(iv.exp(1)*iv.ln(2))*delta)
    lower=aligned(g,ge,u,family=="Werner")
    return dict(L=lower,U=upper,root_distance_upper=float(delta),ideal_value_upper=ideal_upper(d,family,p))


def fit(factor,family):
    """Propose axes and a parameter from the data alone, leaving correctness to replay."""
    g,ge=prepare(factor);d,_,r=g.shape
    rho,_=density(g,ge)
    _,v=np.linalg.eigh(pt(rho,d) if family=="Werner" else rho)
    axis=polar(v[:,0 if family=="Werner" else -1].reshape(d,d))
    if family=="isotropic":
        param=np.linalg.norm(axis.conj().ravel()@g.reshape(d*d,r))**2/d
        return float(np.clip(param,1e-10,1-1e-10)),axis
    h=(axis.conj().T@g.reshape(d,d*r)).reshape(d,d,r)
    return float(np.clip(np.vdot(h,h.swapaxes(0,1)).real,-1+1e-10,1-1e-10)),axis


def transported(factor,family,p,axes,*,right=None):
    """Numerical realisation of the algebraically defined preparation, one atom at a time."""
    g,_=prepare(factor);d,_,r=g.shape;n=d*d
    if r!=n:raise ValueError("square amplitude factor required")
    g=g.reshape(n,n);u=polar(axes)
    if right is not None:g=g@polar(right)
    if family=="isotropic":
        phi=u.ravel()/np.sqrt(d)
        scale=np.sqrt((n-1)/(1-p));invroot=scale*np.eye(n)+(1/np.sqrt(p)-scale)*np.outer(phi,phi.conj())
    else:
        swap=np.kron(u,u.conj().T).reshape(n,d,d).swapaxes(1,2).reshape(n,n)
        a=np.sqrt(d*(d+1)/(1+p));b=np.sqrt(d*(d-1)/(1-p))
        invroot=(a+b)/2*np.eye(n)+(a-b)/2*swap
    lift=g@invroot
    for prob,z in ensemble(d,family,p):
        if prob==0:continue
        col=lift@(u@z).ravel()
        nrm=np.linalg.norm(col)
        if nrm>0:yield prob*nrm*nrm,col.reshape(d,d)/nrm


if __name__=="__main__":
    root=Path(__file__).resolve().parents[2];out=[];axes={}
    for d in [3,5,10,20]:
        for name,param in [("isotropic",2/3),("Werner",-.6)]:
            seed=51223+d;g=rotated(d,name,param,seed)
            fitted,u=fit(g,name)
            tag=f"{name}-{d}";axes[tag]=u
            out.append(dict(d=d,family=name,parameter=param,template_parameter=fitted,seed=seed,axis=tag,**certificate(g,name,fitted,u)))
    np.savez_compressed(root/"runs/al-lower/design-axes.npz",**axes)
    (root/"runs/al-lower/design-intervals.json").write_text(json.dumps(out,indent=2)+"\n")
