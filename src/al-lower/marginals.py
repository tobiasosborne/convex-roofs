"""Regional formation pricing. Diagnostics return ordinary numerical estimates.
The tree certificate uses binary input matrices, interval logarithms, and spectral
residuals. W is Hermitian in the ambient bipartite basis. The root covers all
rays. Every split covers the parent's entire set of feasible reduced matrices.
"""
import heapq
import itertools
import math
import numpy as np
from bounds import defect, gamma, high, iv, low, mm, norm, spec_error


def entropy(p):
    p=np.asarray(p,dtype=float)
    return -(p*np.log2(np.maximum(p,1e-300))).sum(axis=-1)


def least_at_purity(q,d):
    q=np.clip(np.asarray(q),1/d,1.)
    best=np.ones_like(q)*np.log2(d)
    for u in range(1,d):
        for v in range(1,d-u+1):
            t=(u+v)*q-1
            x=(1+np.sqrt(np.maximum(0,v*t/u)))/(u+v)
            y=(1-u*x)/v
            ent=-u*x*np.log2(x)-v*np.maximum(0,y)*np.log2(np.maximum(1e-300,y))
            best=np.minimum(best,np.where((t>=-1e-13)&(y>=-1e-13),ent,np.inf))
    return best


def tail_minorant(s,q):
    """Entropy chain rule and the order-two entropy of the normalized tail."""
    mass=1-np.asarray(s)
    purity=np.clip((q-s*s)/np.maximum(mass*mass,1e-300),1e-300,1.)
    return entropy(np.stack([s,mass],axis=-1))-mass*np.log2(purity)


def fitted(marginals,tau):
    """A numerical loss diagnostic, in bits, for one strictly positive reference."""
    t,v=np.linalg.eigh(tau)
    if min(t)<=0:
        raise ValueError("the reference must be strictly positive")
    a=v.conj().T@marginals@v
    dif=a-np.diag(t)
    gap=t[:,None]-t
    logs=np.log(t)
    dd=np.divide(logs[:,None]-logs,gap,out=2/(t[:,None]+t),where=np.abs(gap)>1e-13*np.maximum(t[:,None],t))
    cross=-(a.diagonal(axis1=-2,axis2=-1).real @ logs)
    g=(np.abs(dif)**2*dd).sum(axis=(-2,-1))
    chi=(np.abs(dif)**2/t).sum(axis=(-2,-1))
    rel=dif/np.sqrt(t[:,None]*t)
    eta=np.max(np.abs(np.linalg.eigvalsh(rel)),axis=-1)
    h=np.minimum(eta,1-1e-14)
    c=np.where(h<1e-4,.5+h/6+h*h/12,(h+(1-h)*np.log1p(-h))/np.maximum(h*h,1e-300))
    c=np.where(eta<1,c,1.)
    return {"muse":(cross-g)/np.log(2),"gibbs_chi":(cross-np.log1p(chi))/np.log(2),
            "regional":(cross-c*g)/np.log(2),"eta":eta}


def _layout(d):
    return [(i,i,0) for i in range(d-1)]+[(i,j,k) for i in range(d) for j in range(i+1,d) for k in (0,1)]


def _price_box(w,d,b,layout,box,fit_cuts=False):
    # First d-1 diagonals are independent. Off-diagonal coordinates are Re and Im.
    c=box.mean(axis=1); half=(box[:,1]-box[:,0])/2
    m=np.zeros((d,d),dtype=complex)
    for x,(i,j,k) in zip(c,layout):
        m[i,j]+=x*(1j if k else 1)
        if i!=j:
            m[j,i]=m[i,j].conjugate()
    m[-1,-1]=1-np.sum(c[:d-1])
    # Product-box Frobenius radius, including the dependent last diagonal.
    h=math.sqrt(np.sum(half[:d-1]**2)+np.sum(half[:d-1])**2+2*np.sum(half[d-1:]**2))
    h=h*(1+gamma(8*len(c)+32))+gamma(8*d+32)*(2*d+1)
    s,v=np.linalg.eigh(m)
    e=spec_error(m,v,s,v.conj().T)
    if s[0]+h+e < -gamma(16)*(1+abs(s[0])+h+e):
        return math.inf
    caps=[max(1e-15,high(iv.mpf(float(x))+h+e)) for x in s]
    # The upper bracket is defined in the exact polar frame of v.
    k=np.array([low(-iv.ln(t)/iv.ln(2)) for t in caps])
    m0,me=mm(v*k,v.conj().T)
    me+=(4*defect(v)+gamma(32))*max(1.,norm(k))*norm(v)**2
    operator=np.kron(m0,np.eye(b))-w
    vals,u=np.linalg.eigh(operator)
    err=spec_error(operator,u,vals,u.conj().T)+me+gamma(16)*(1+norm(w)+norm(operator))
    floor=low(iv.mpf(float(vals[0]))-err)
    if not fit_cuts:
        return floor
    # Subgradient only proposes the multipliers. Each proposal is replayed.
    ray=u[:,0].reshape(d,b)
    rho=ray@ray.conj().T
    obs=np.array([rho[i,j].imag if k else rho[i,j].real for i,j,k in layout])
    direction=obs-np.clip(obs,box[:,0],box[:,1])
    for step in (1.,4.):
        mu=step*direction
        corr=np.zeros((d,d),complex)
        allowance=iv.mpf(0)
        for t,(i,j,k),(lo,hi) in zip(mu,layout,box):
            allowance+=iv.mpf(float(t))*float(hi if t>=0 else lo)
            if i==j:
                corr[i,i]=t
            else:
                corr[i,j]+=t*(.5j if k else .5)
                corr[j,i]=corr[i,j].conjugate()
        trial=operator+np.kron(corr,np.eye(b))
        ev,vv=np.linalg.eigh(trial)
        extra=spec_error(trial,vv,ev,vv.conj().T)+gamma(32)*(1+norm(trial)+norm(corr))
        floor=max(floor,low(iv.mpf(float(ev[0]))-err-extra-allowance))
    return floor


def marginal_price(w,d,b,splits=0,*,fit_cuts=False):
    """A replayable global price floor for the *ambient* W. Dyadic split records.
    A field on a known proper support can first be extended, or the one-copy
    logarithm compressed to an independently verified support frame.
    """
    w=np.asarray(w,dtype=complex)
    if d<2 or b<1 or w.shape!=(d*b,d*b) or not np.isfinite(w).all() or not np.array_equal(w,w.conj().T):
        raise ValueError("finite Hermitian ambient field required")
    if splits<0 or int(splits)!=splits:
        raise ValueError("nonnegative integral split budget required")
    layout=_layout(d)
    root=np.array([(0.,1.) if i==j else (-.5,.5) for i,j,_ in layout])
    vals,u=np.linalg.eigh(w)
    base=low(-iv.mpf(float(vals[-1]))-spec_error(w,u,vals,u.conj().T))
    leaves=[(base,0,root)]
    serial=itertools.count(1)
    for _ in range(int(splits)):
        lower,_,box=heapq.heappop(leaves)
        widths=box[:,1]-box[:,0]
        j=int(np.argmax(widths))
        mid=box[j].mean()
        if mid in box[j]:
            heapq.heappush(leaves,(lower,next(serial),box))
            break
        for side in (0,1):
            child=box.copy()
            child[j,side]=mid
            value=_price_box(w,d,b,layout,child,fit_cuts)
            if value!=math.inf:
                heapq.heappush(leaves,(max(lower,value),next(serial),child))
    return leaves[0][0],{"split_budget":int(splits),"live_leaves":len(leaves),"ambient_dims":[d,b],"fit_cuts":bool(fit_cuts)}
