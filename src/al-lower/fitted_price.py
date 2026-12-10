"""Small-rank dense two-copy test of a fitted full-marginal entropy minorant."""
import numpy as np
from bounds import defect,mm,iv,low,high,norm,gamma,spec_error,prepare


def fitted_price(factor,spectrum,axes,w=None,limit=128):
    """The actual reference uses polar(axes) and positive, possibly unnormalised eigenvalues.
    W is in a range frame close to the left singular frame; return a global roof lower bound.
    """
    g,ge=prepare(factor)
    d,_,r=g.shape
    if r*(r+1)//2>limit or r>d*d:
        raise ValueError("small dense support required")
    t=np.asarray(spectrum,float); axes=np.asarray(axes,complex)
    if t.shape!=(d,) or min(t)<=0 or not np.isfinite(t).all() or axes.shape!=(d,d):
        raise ValueError("positive reference spectrum and square axes required")
    ad=defect(axes)
    if ad>=.1:
        raise ValueError("reference axes must approximate a unitary")
    a=g.reshape(d*d,r)
    v,s,vh=np.linalg.svd(a,full_matrices=False)
    er=spec_error(a,v,s,vh)+ge
    if min(s)<=2*er:
        return 0.
    de=3*np.sqrt(r)*er/(min(s)-er)+2*defect(v)*np.sqrt(r)
    v,ve=mm(axes.conj().T,v.reshape(d,d*r))
    de=2*de+ve+2*ad*np.sqrt(r)+gamma(32)*(1+de+ve)
    v=v.reshape(d,d,r)
    w=np.zeros((r,r),complex) if w is None else np.asarray(w,complex)
    if w.shape!=(r,r) or not np.array_equal(w,w.conj().T):
        raise ValueError("Hermitian support field required")
    unit=np.eye(r)
    base=np.zeros((r,r),complex)
    op=np.zeros((r*r,r*r),complex)
    error=0.
    for j in range(d):
        x=iv.mpf(float(t[j]))
        for k in range(d):
            y=iv.mpf(float(t[k]))
            coeff=high(((iv.ln(x)-iv.ln(y))/(x-y) if x!=y else 1/x)/iv.ln(2))
            c,e=mm(v[j].conj().T,v[k])
            e+=de*(2+de)
            # Upper rounding of coeff is safe on condensates since its
            # symbol is |sigma_jk|², regardless of its sign on general pairs.
            z=np.kron(c,c.conj().T)
            op+=coeff*z
            error+=coeff*(2*norm(c)+e)*e+gamma(32)*(abs(coeff)*norm(z)+norm(op))
            if j==k:
                scalar=low(-iv.ln(x)/iv.ln(2))
                base+=scalar*c
                error+=abs(scalar)*e+gamma(16)*(abs(scalar)*norm(c)+norm(base))
    base-=w
    op=.5*(np.kron(unit,base)+np.kron(base,unit))-op
    error+=gamma(32)*(norm(op)+norm(base)+norm(w))
    i,j=np.triu_indices(r); k=i*r+j; l=j*r+i
    scale=np.sqrt(2*(1+(i==j).astype(int)))
    h=(op[np.ix_(k,k)]+op[np.ix_(k,l)]+op[np.ix_(l,k)]+op[np.ix_(l,l)])/(scale[:,None]*scale)
    ev,u=np.linalg.eigh(h)
    error+=spec_error(h,u,ev,u.conj().T)+gamma(64)*norm(op)
    expected=np.diag(w).real@(s*s)
    error+=(10*de+8*er+gamma(8*r+64))*norm(w)+1e-13
    return max(0.,low(1/iv.ln(2)+float(ev[0])+float(expected)-error))
