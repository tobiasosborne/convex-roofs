"""Stream and validate transported design columns. Binary64 dot-product model."""
from itertools import islice
import numpy as np
from bounds import defect, gamma, high, iv, norm, polar, prepare
from design import ensemble

def log2_enclosed(x):
    """Absolute error <= 1e-12*(1+abs(result)), for positive binary64 x.
    frexp is exact. On [1,2], |(m-1)/(m+1)| <= 1/3; 18 atanh terms.
    """
    m,e=np.frexp(x)
    y=(2*m-1)/(2*m+1)
    p=y*y
    h=np.zeros_like(y)
    for k in reversed(range(18)):
        h=1/(2*k+1)+p*h
    return (e-1)+2*y*h/0.6931471805599453

def fro(a):
    return np.sqrt(np.sum(np.abs(a)**2,axis=(-2,-1)))

def spectral_models(a):
    """Nominal SVD, distance to polar-frame model, and both frame defects."""
    u,s,v=np.linalg.svd(a,full_matrices=False)
    d=a.shape[-1]
    eps=gamma(8*d+32)
    adj=lambda q:q.swapaxes(-1,-2).conj()
    du=2*fro(adj(u)@u-np.eye(d))+4*eps*d
    dv=2*fro(v@adj(v)-np.eye(d))+4*eps*d
    if np.max(du+dv)>=.1:
        raise ArithmeticError("spectral frames failed replay")
    length=np.linalg.norm(s,axis=-1)
    residual=2*fro(a-(u*s[:,None,:])@v)
    err=residual+(du+dv+du*dv+8*eps*d)*length+1e-140
    return u,s,v,err,du,dv

def direct_upper(factor,family,p,axes,*,right=None,batch_size=384):
    """Upper bound for normalized G times the exact polar of generated binary Q.
    The input may be supplied in any square amplitude gauge. The returned recipe
    fixes the batch size because it forms part of the binary proposal.
    """
    g,ge=prepare(factor)
    d,_,r=g.shape
    if d*d!=r or not np.isfinite(p) or not (
            family=="Werner" and -1<p<1 or family=="isotropic" and 0<p<1):
        raise ValueError("full-rank square template required")
    if batch_size<1 or batch_size>4096:
        raise ValueError("batch size outside replay range")
    u=polar(axes)
    if family=="isotropic":
        phi=u.ravel()/np.sqrt(d)
        scale=np.sqrt((r-1)/(1-p))
        root=scale*np.eye(r)+(1/np.sqrt(p)-scale)*np.outer(phi,phi.conj())
    else:
        swap=np.kron(u,u.conj().T).reshape(r,d,d).swapaxes(1,2).reshape(r,r)
        a=np.sqrt(d*(d+1)/(1+p)); b=np.sqrt(d*(d-1)/(1-p))
        root=(a+b)/2*np.eye(r)+(a-b)/2*swap
    if right is not None:
        root=np.asarray(right)@root
    columns=ensemble(d,family,p)
    gram=np.zeros((r,r),complex); grerr=0.; squares=0.; cost=0.; count=0; blocks=0
    while entries:=list(islice(columns,batch_size)):
        w,z=zip(*entries)
        q=root@((u@np.asarray(z)).reshape(len(w),r).T*np.sqrt(w))
        if not np.isfinite(q).all():
            raise ArithmeticError("nonfinite design frame")
        gram+=q@q.conj().T
        qnorm=norm(q)
        grerr+=(gamma(8*len(w)+24)+gamma(8))*qnorm**2+gamma(8)*norm(gram)
        y=(g.reshape(r,r)@q).T.reshape(-1,d,d)
        _,s,_,err,_,_=spectral_models(y)
        er=2*np.linalg.norm(err)+gamma(8*r+32)*norm(g)*qnorm
        squares+=er**2
        masses=s*s; col=masses.sum(axis=1)
        positive=np.maximum(masses,1e-300)
        logs=log2_enclosed(np.maximum(col[:,None],1e-300))-log2_enclosed(positive)
        # Rounding of masses, sums and the two bounded log series. Underflow
        # contributes < 1e-290 per term in the supported, normalized design.
        le=4e-12*(1+np.abs(log2_enclosed(positive))+np.abs(log2_enclosed(np.maximum(col[:,None],1e-300))))
        part=np.sum(masses*(np.maximum(0,logs)+le))+masses.size*1e-290
        cost+=part*(1+gamma(8*masses.size+32))
        count+=len(w); blocks+=1
    de=(norm(gram-np.eye(r))+grerr+gamma(16)*(1+norm(gram)))*(1+gamma(8*blocks+32))
    if de>=.1:raise ArithmeticError("template coisometry failed replay")
    err=(de+ge*(1+de)+np.sqrt(squares))*(1+gamma(8*blocks+32))
    upper=high(iv.mpf(cost)*(1+gamma(8*blocks+32))+4*iv.sqrt(d)/(iv.exp(1)*iv.ln(2))*(1+err)*err)
    return dict(U=upper,columns=count,gram_defect=de,amplitude_error=err,batch_size=batch_size)

