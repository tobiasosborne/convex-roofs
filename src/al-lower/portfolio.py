"""Additional independent formation fields. Command: bin/light -- .venv/bin/python -B src/al-lower/benchmark.py
All proposed spectral frames are rechecked. Rectangular generic-cost primitives distinguish
the checks a caller must supply from entropy-specific scalar formulas.
"""
import numpy as np
from bounds import iv
from bounds import (prepare,density,pt,norm,mm,defect,spec_error,low,high,gamma,iso,ef2)


def comparison(statistic_lower, pure_minorant):
    """Caller supplies a checked lower statistic and an increasing convex pure minorant."""
    return pure_minorant(statistic_lower)


def continuity(reference_lower, trace_distance_upper, modulus):
    if trace_distance_upper < 0:
        raise ValueError("negative distance")
    return low(iv.mpf(reference_lower)-modulus(iv.mpf(trace_distance_upper)))


def entropy_modulus(d):
    return lambda x: (iv.ln(d)/iv.ln(2)+3*iv.sqrt(2*d))*iv.sqrt(x)


def entropy_cap(h,d):
    if h>=1:
        return 0.
    h=max(h,1/d)
    # Work with binary endpoints; rounding the cap UP weakens the bound.
    x=iv.mpf(min(1.,h+2e-15))
    from fractions import Fraction
    exact=Fraction.from_float(min(1.,h+2e-15))
    k=exact.denominator//exact.numerator
    rem=1-k*x
    val=-k*x*iv.ln(x)
    if low(rem)>0:
        val-=rem*iv.ln(rem)
    return max(0.,low(val/iv.ln(2)))


def subspace(factor):
    g,ge=prepare(factor)
    d,_,r=g.shape
    a=g.reshape(d*d,r)
    if r>=d*d:
        return 0.
    q,s,vh=np.linalg.svd(a,full_matrices=False)
    residual=spec_error(a,q,s,vh)+ge
    if min(s)<=2*residual:
        return 0.
    # Projection onto the true range differs from the polar-Q projector in
    # operator norm by at most residual / sigma_min(true factor).
    err=residual/(min(s)-residual)
    proj,e=mm(q,q.conj().T)
    matrix=pt(proj,d)
    values,v=np.linalg.eigh(matrix)
    # Partial transpose is Frobenius-isometric. Projector error has rank <=2r.
    cap=values[-1]+np.sqrt(2*r)*err+3*defect(q)*np.sqrt(r)+e+spec_error(matrix,v,values,v.conj().T)
    return entropy_cap(float(cap)+1e-13,d)


def target_price(schmidt,alpha,positive_weights):
    """Certified sorted-simplex minorant of the price of alpha |xi><xi|.
    Caller supplies upper bounds on descending Schmidt amplitudes of xi.
    """
    t=np.asarray(schmidt,dtype=float); z=np.asarray(positive_weights,dtype=float)
    if (t.ndim!=1 or z.shape!=t.shape or np.min(z)<=0 or np.min(t)<0
            or not np.isfinite(t).all() or not np.isfinite(z).all() or alpha<0):
        raise ValueError("invalid target or positive weights")
    ts=[iv.mpf(float(i)) for i in t]; zs=[iv.mpf(float(i)) for i in z]
    multiplier=sum(x*y for x,y in zip(ts,zs))
    slope=iv.mpf(0); scores=[]
    for k,(x,y) in enumerate(zip(ts,zs),1):
        slope+=x/y
        scores.append(low(iv.ln(k)/iv.ln(2)-alpha*multiplier*slope/k))
    return max(-float(alpha),min(scores))


def target_field(factor,target):
    g,ge=prepare(factor)
    d,_,r=g.shape
    x=np.asarray(target,dtype=complex)
    if x.shape!=(d,d) or not np.isfinite(x).all() or np.linalg.norm(x)==0:
        raise ValueError("nonzero finite target matrix required")
    x=x/np.linalg.norm(x)
    xe=gamma(8*x.size+32)
    u,s,vh=np.linalg.svd(x)
    err=spec_error(x,u,s,vh)+xe
    t=np.minimum(1.,s+2*err)
    out,e=mm(x.conj().reshape(1,-1),g.reshape(d*d,r))
    overlap=max(0.,np.linalg.norm(out)*(1-gamma(8*r+32))-xe-ge-e-1e-14)**2
    best=0.
    for alpha in [1.,2.,4.,8.,16.]:
        for power in [0.,.5,1.]:
            p=target_price(t,alpha,np.maximum(t,1e-15)**power)
            best=max(best,low(iv.mpf(alpha)*max(0.,overlap-1e-14)+p))
    return best


def _log_score(g,ge,z,scales):
    """For exact binary Z, Y=ZZ* is positive by construction."""
    d,_,r=g.shape
    y,ye=mm(z,z.conj().T)
    x=pt(y,d)
    vals,v=np.linalg.eigh(x)
    err=spec_error(x,v,vals,v.conj().T)+ye
    a,e=mm(v.conj().T,g.reshape(d*d,r))
    weights=(np.abs(a)**2).sum(axis=1)
    de=defect(v)+(1+defect(v))*ge+e
    we=de*(2+de)+gamma(8*r+24)*max(1.,norm(a)**2)
    best=0.
    for t in scales:
        margin=1-t*(vals[-1]+err)
        if margin<=1e-5:
            continue
        # Functional calculus in the nearby polar spectral frame; the
        # logarithm's operator Lipschitz bound is 1/min_eigenvalue.
        logs=[iv.ln(1-iv.mpf(float(t))*iv.mpf(float(vv)))/iv.ln(2) for vv in vals]
        radius=max(max(abs(low(h)),abs(high(h))) for h in logs)
        value=sum(float(w)*h for w,h in zip(weights,logs))
        best=max(best,low(value-we*radius-2*t*err/margin-1e-12))
    return best


def ppt_log(factor,steps=6,*,record=False):
    g,ge=prepare(factor)
    d=g.shape[0]
    rho,_=density(g,ge)
    vals,v=np.linalg.eigh(pt(rho,d))
    idx=vals<0
    if not idx.any():
        return (0.,np.zeros((d*d,1),complex),0.) if record else 0.
    best=0.; best_y=None; direction=None; step=0.
    for vals0 in [np.ones(idx.sum()),-vals[idx]/max(-vals[idx])]:
        z=v[:,idx]*np.sqrt(vals0)
        x=pt(z@z.conj().T,d)
        ev,u=np.linalg.eigh(x)
        wt=np.real(np.diag(u.conj().T@rho@u))
        # The line objective is concave. Include the arbitrarily short steps
        # required near the PPT boundary. Only _log_score accepts a proposal.
        lo,hi=0.,.999/max(ev[-1],1e-12)
        for _ in range(52):
            mid=(lo+hi)/2
            if np.sum(-wt*ev/(1-mid*ev))>0:lo=mid
            else:hi=mid
        t=(lo+hi)/2
        val=_log_score(g,ge,z,[t])
        if val>best:
            best=val;best_y=t*(z@z.conj().T);direction=z;step=t
    if best_y is None:
        return (0.,np.zeros((d*d,1),complex),0.) if record else 0.
    y=best_y
    proposals=[]
    for _ in range(steps):
        ev,u=np.linalg.eigh(np.eye(d*d)-pt(y,d))
        if min(ev)<=0:
            break
        # Derivative of log in an eigenbasis; near ties use its limit.
        diff=ev[:,None]-ev
        divided=np.divide(np.log(ev)[:,None]-np.log(ev),diff,
                          out=2/(ev[:,None]+ev),where=np.abs(diff)>1e-10)
        gradient=-pt(u@(divided*(u.conj().T@rho@u))@u.conj().T,d)
        old=np.real(np.diag(u.conj().T@rho@u)) @ np.log(ev)
        for rate in [1.,.25,.0625,.015625]:
            a,b=np.linalg.eigh(y+rate*d*d*gradient)
            keep=a>1e-12
            z=b[:,keep]*np.sqrt(a[keep])
            trial=z@z.conj().T
            lam,vec=np.linalg.eigh(np.eye(d*d)-pt(trial,d))
            if lam[0]>1e-5 and (np.real(np.diag(vec.conj().T@rho@vec))@np.log(lam))>old+1e-9:
                y=trial; proposals=[z]; break
        else:
            break
    if proposals:
        val=_log_score(g,ge,proposals[0],[1.])
        if val>best:
            best=val;direction=proposals[0];step=1.
    return (best,direction,float(step)) if record else best


def two_copy(factor,w=None,max_symmetric=650, *, polygon=False, copy_cut=None):
    """Dense small-rank dual price; the full matrix supplies a spectral floor.
    W is in the left singular vector support basis. No Lanczos Ritz value is used as a floor.
    """
    g,ge=prepare(factor)
    d,_,r=g.shape
    if r*(r+1)//2>max_symmetric:
        raise ValueError("dense symmetric-square budget exceeded")
    a=g.reshape(d*d,r)
    v,s,vh=np.linalg.svd(a,full_matrices=False)
    er=spec_error(a,v,s,vh)+ge
    if min(s)<=2*er:
        return 0.
    # A true range isometry is within this Frobenius distance of v, up to gauge.
    de=3*np.sqrt(r)*er/(min(s)-er)+2*defect(v)*np.sqrt(r)
    basis=v.reshape(d,d,r)
    pairs=[(i,j) for i in range(r) for j in range(i,r)]
    # Tr_B |i><k| flattened as rows (i,k) and columns (a,c).
    q=basis.transpose(2,0,1).reshape(r*d,d)
    x,ex=mm(q.conj(),q.T)
    x=x.reshape(r,d,r,d).transpose(0,2,1,3)
    y,ey=mm(x.reshape(r*r,d*d),x.swapaxes(2,3).reshape(r*r,d*d).T)
    kernel=y.reshape(r,r,r,r).transpose(0,2,1,3)
    i,j=np.array(pairs).T
    denom=np.sqrt(2*(1+(i==j).astype(int)))
    mat=np.zeros((len(pairs),len(pairs)),complex)
    for p,q0 in [(i,j),(j,i)]:
        for k,l in [(i,j),(j,i)]:
            mat+=kernel[p[:,None],q0[:,None],k,l]
    mat/=denom[:,None]*denom
    # Tensor lift norm error plus contractions and final symmetrisation.
    err=8*de*(1+de)**3+4*(ey+ex*(2*norm(x)+ex))+gamma(64)*norm(mat)
    if w is None:
        w=np.zeros((r,r),complex)
    w=np.asarray(w,dtype=complex)
    if w.shape!=(r,r) or not np.array_equal(w,w.conj().T):
        raise ValueError("W must be Hermitian on the support")
    lift=(w[i[:,None],i]*(j[:,None]==j)+w[i[:,None],j]*(j[:,None]==i)
          +w[j[:,None],i]*(i[:,None]==j)+w[j[:,None],j]*(i[:,None]==i))/(denom[:,None]*denom)
    # For -log q optimise the tangent exactly after introducing the scaled
    # field H, giving -log2(maxlambda(M-lift(H))+tr(H rho)).
    h=mat-lift
    if copy_cut is not None:
        # Positive partial-transpose symbol on every condensate; adding it
        # can tighten the maximum estimate when the extraneous top state is NPT.
        cut=np.asarray(copy_cut,dtype=complex)
        if cut.ndim!=2 or cut.shape[0]!=r*r:
            raise ValueError("copy cut must factor a positive r² by r² matrix")
        c,ce=mm(cut,cut.conj().T)
        c=pt(c,r).reshape(r,r,r,r)
        correction=np.zeros_like(h)
        for ia,ja in [(i,j),(j,i)]:
            for ib,jb in [(i,j),(j,i)]:
                correction+=c[ia[:,None],ja[:,None],ib,jb]
        h+=correction/(denom[:,None]*denom)
        err+=4*ce+gamma(64)*(norm(correction)+norm(h))
    ev,u=np.linalg.eigh(h)
    # Expectation in this true isometry's frame differs by <= ||H|| times
    # the state or frame error. Its approximate density is diag(s^2).
    expectation=np.real(np.diag(w))@(s*s)
    cap=float(ev[-1]+expectation+err+spec_error(h,u,ev,u.conj().T)
              +(10*de+8*er+gamma(8*r+64))*norm(w)+1e-13)
    if cap<=0:
        raise ArithmeticError("nonpositive purity cap")
    if polygon:
        return purity_polygon(cap,d)
    return max(0.,low(-iv.ln(iv.mpf(cap))/iv.ln(2)))

def purity_polygon(cap,d):
    """Lower convex envelope of minimal entropy at fixed collision probability."""
    if cap>=1:
        return 0.
    q=iv.mpf(max(1/d,cap)+2e-15)
    vals=[0.]
    for j in range(1,d):
        a,b=iv.mpf(1)/j,iv.mpf(1)/(j+1)
        slope=(iv.ln(j+1)-iv.ln(j))/((a-b)*iv.ln(2))
        vals.append(low(iv.ln(j)/iv.ln(2)+slope*(a-q)))
    return max(vals)
def ppt_relative_entropy_ceiling(factor):
    """Upper bound on the best PPT-relative-entropy lower method, not on formation."""
    g,ge=prepare(factor)
    d,_,r=g.shape
    rho,e=density(g,ge)
    a=pt(rho,d)
    val,v=np.linalg.eigh(a)
    s=max(0.,-val[0]+spec_error(a,v,val,v.conj().T)+e+1e-14)
    n=d*d
    p=min(1.,s/(s+1/n)+1e-12)
    l,u=np.linalg.eigh(rho)
    er=spec_error(rho,u,l,u.conj().T)+e+1e-14
    def term(x):
        if x<=0:
            return 0.
        x=iv.mpf(x)
        return high(x*iv.ln(x/((1-iv.mpf(p))*x+iv.mpf(p)/n))/iv.ln(2))
    bounds=[max(term(max(0.,x-2*er)),term(min(1.,x+2*er))) for x in l]
    return float(sum(bounds)+gamma(4*n+16)*max(1.,sum(map(abs,bounds)))),p
