"""Lower endpoints for a binary64 amplitude factor G, rho=GG*/tr(GG*).
Run: bin/light -- .venv/bin/python -B src/al-lower/benchmark.py
Matrix kernels assume binary64 real dot products (no mixed precision). Scalar
entropy inequalities use interval arithmetic. LAPACK outputs are proposals.
"""
import math
import numpy as np
from mpmath.ctx_iv import MPIntervalContext

iv = MPIntervalContext()

iv.dps = 35
UNIT = 2.0**-53
SPIN = np.array([[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]], dtype=float)


def gamma(n):
    if n*UNIT >= .01:
        raise ValueError("matrix too large for this error budget")
    return 2*n*UNIT


def norm(a):
    # Scaled norm avoids underflow; the factor two bounds sum rounding for
    # supported sizes (< 10^8 entries). All public inputs are rescaled.
    return 2*float(np.linalg.norm(a))+1e-140


def mm(a,b):
    if a.ndim != 2 or b.ndim != 2:
        raise ValueError("matrix product required")
    c = a @ b
    error = gamma(8*a.shape[1]+16)*norm(a)*norm(b)+1e-130
    return c, error


def defect(v):
    gram, e = mm(v.conj().T, v)
    return norm(gram-np.eye(len(gram)))+2*e+gamma(8)*max(1,norm(gram))


def polar(a):
    u, _, vh = np.linalg.svd(a, full_matrices=False)
    return u @ vh


def spec_error(a,u,s,vh):
    """Frobenius distance to a matrix with the specified singular/eigenvalues."""
    left, right = defect(u), defect(vh.conj().T)
    if max(left,right) >= .5:
        raise ArithmeticError("unreliable spectral frame")
    us = u*s
    model, e = mm(us,vh)
    return (norm(a-model)+2*e+gamma(32)*(norm(a)+norm(model)+norm(us)*norm(vh))
            +2*(left+right+left*right)*norm(s))


def low(x):
    return float(np.nextafter(float(x.a), -np.inf))


def high(x):
    return float(np.nextafter(float(x.b), np.inf))


def h2(x):
    if x == 0 or x == 1:
        return iv.mpf(0)
    return -(x*iv.ln(x)+(1-x)*iv.ln(1-x))/iv.ln(2)


def iso(d,f):
    """Evaluate the increasing isotropic lower function at a lower overlap."""
    if d < 2 or not np.isfinite(f) or f <= 1/d+2e-15:
        return 0.
    x = iv.mpf(min(f, 1-1e-15))
    if d > 2 and f >= 4*(d-1)/d**2 + 2e-15:
        y = (iv.ln(d) + d*iv.ln(d-1)*(x-1)/(d-2))/iv.ln(2)
    elif d > 2 and abs(f-4*(d-1)/d**2) <= 2e-15:
        return iso(d,f-8e-15)
    else:
        p = ((iv.sqrt((d-1)*x)-iv.sqrt(1-x))**2)/d
        y = h2(p)+p*iv.ln(d-1)/iv.ln(2)
    return max(0.,low(y))


def ef2(c):
    if c <= 0:
        return 0.
    c = iv.mpf(min(c,1.))
    return max(0.,low(h2(c*c/(2*(1+iv.sqrt(1-c*c))))))


def prepare(g):
    g = np.asarray(g, dtype=complex)
    if (g.ndim != 3 or g.shape[0]!=g.shape[1] or g.shape[0]<2 or g.shape[2]<1
            or not g.size < 10**8 or not np.isfinite(g).all()):
        raise ValueError("expected finite d by d by rank amplitudes, d >= 2")
    scale = np.max(np.abs(g))
    if scale == 0 or not 1e-65 < scale < 1e65:
        raise ValueError("nonzero finite-scale factor required")
    # Common power of two does not change the normalised state.
    g = g * 2.**(-math.frexp(float(scale))[1])
    g = g/np.linalg.norm(g)
    return g, gamma(8*g.size+32)+1e-130


def density(g, ge):
    a = g.reshape(-1,g.shape[-1])
    rho,e = mm(a,a.conj().T)
    return rho,e+ge*(2+ge)


def pt(rho,d):
    return rho.reshape(d,d,d,d).transpose(0,3,2,1).reshape(d*d,d*d)


def realign(rho,d):
    return rho.reshape(d,d,d,d).transpose(0,2,1,3).reshape(d*d,d*d)


def spectral_norm_bounds(rho,e,d):
    vals,v = np.linalg.eigh(pt(rho,d))
    err = spec_error(pt(rho,d),v,vals,v.conj().T)+e
    ptlo = np.abs(vals).sum()*(1-gamma(len(vals)+2))-d*err
    a = realign(rho,d)
    u,s,vh = np.linalg.svd(a,full_matrices=False)
    err = spec_error(a,u,s,vh)+e
    rlo = sum(s)*(1-gamma(len(s)+2))-d*err
    return {"partial_transpose":iso(d,ptlo/d-1e-14),
            "realignment":iso(d,rlo/d-1e-14)}, v[:,0].reshape(d,d)


def aligned(g,ge,unitary,werner=False):
    d,_,r = g.shape
    du = defect(unitary)
    if du > .25:
        raise ValueError("axis must be near a unitary")
    if not werner:
        t,e = mm(unitary.conj().reshape(1,-1),g.reshape(d*d,r))
        tnorm = float(np.linalg.norm(t))
        amplitude = max(0.,tnorm*(1-gamma(8*r+8))/math.sqrt(d)
                        -e-ge*(1+du)-du-1e-14)
        return iso(d,amplitude**2-1e-14)
    # The swap after applying U* to the first subsystem.
    z,e = mm(unitary.conj().T,g.reshape(d,d*r))
    z = z.reshape(d,d,r)
    w = np.vdot(z,z.swapaxes(0,1)).real
    err = (du+(1+du)*ge+e)
    return ef2(-w-err*(2+err)-gamma(8*z.size+8)*norm(z)**2-1e-14)


def entropy_interval(a,error):
    a=(a+a.conj().T)/2
    vals,u=np.linalg.eigh(a)
    err=spec_error(a,u,vals,u.conj().T)+error+gamma(8)*norm(a)
    lows,highs=0.,0.
    def term(x):
        return iv.mpf(0) if x<=0 or x>=1 else -iv.mpf(x)*iv.ln(x)/iv.ln(2)
    for x in vals:
        l=max(0.,min(1.,x-2*err))
        h=min(1.,max(0.,x+2*err))
        bounds=[term(l),term(h)]
        if l <= 1/math.e+1e-15 and h >= 1/math.e-1e-15:
            bounds.append(1/(iv.exp(1)*iv.ln(2)))
        lows+=min(map(low,bounds)); highs+=max(map(high,bounds))
    return lows-gamma(4*len(vals))*max(1,lows),highs+gamma(4*len(vals))*max(1,highs)


def conditional(g,ge):
    d,_,r=g.shape
    a=g.reshape(d*d,r)
    # Use the smaller of the Gram matrix and the physical density.
    b,e=mm(a.conj().T,a) if r<=d*d else mm(a,a.conj().T)
    upper=entropy_interval(b,e+ge*(2+ge))[1]
    result=0.
    for z in [g,g.swapaxes(0,1)]:
        a=z.reshape(d,d*r)
        b,e=mm(a,a.conj().T)
        result=max(result,entropy_interval(b,e+ge*(2+ge))[0]-upper-1e-13)
    return result


def block_value(z,err):
    """Lower probability times exact two-qubit EF for any factor within err."""
    count=z.size
    p=float(np.linalg.norm(z))**2
    dz=err
    # Compress long ensembles to four columns; isometric mixing preserves rho.
    if z.shape[1]>4:
        q,b=np.linalg.qr(z.conj().T,mode="reduced")
        recon,e=mm(q,b)
        dz+=norm(recon-z.conj().T)+e+defect(q)*norm(b)+gamma(8)*norm(z)
        z=b.conj().T
    t,e=mm(z.T,SPIN@z)
    u,s,vh=np.linalg.svd(t,full_matrices=False)
    price_err=spec_error(t,u,s,vh)+e+dz*(2*norm(z)+dz)
    # Error in each of at most four nonzero spin-flip singular values.
    raw=2*s[0]-sum(s)-4*price_err-gamma(32)*norm(s)
    pe=err*(2*math.sqrt(p)+err)+gamma(8*count+64)*max(1,p)
    if raw<=0 or p<=pe:
        return 0.
    return max(0.,(p-pe)*ef2(max(0.,raw/(p+pe)-1e-14))-1e-14)


def blocks(g,ge,u,v,attenuation=None):
    """Full local pair measurement; apply optional local diagonal success filters."""
    d,_,r=g.shape
    du,dv=defect(u),defect(v)
    if max(du,dv)>.25:
        raise ValueError("local bases must be near isometries")
    a,e1=mm(u.conj().T,g.reshape(d,d*r))
    b,e2=mm(v.conj().T,a.reshape(d,d,r).swapaxes(0,1).reshape(d,d*r))
    b=b.reshape(d,d,r).swapaxes(0,1)
    err=(1+dv)*(e1+du+(1+du)*ge)+dv+e2
    if attenuation is not None:
        aa,bb=attenuation
        if any(np.shape(z)!=(d,) or np.min(z)<0 or np.max(z)>1 for z in (aa,bb)):
            raise ValueError("filter amplitudes must be contractions")
        b=b*aa[:,None,None]*bb[None,:,None]
        err+=gamma(12)*norm(b)
    score=0.
    for i in range(0,d-1,2):
        for j in range(0,d-1,2):
            score+=block_value(b[i:i+2,j:j+2].reshape(4,r),err)
    return max(0.,score*(1-gamma(d*d+8))-1e-14)


def search(factor, dense_limit=500, tries=3):
    g,ge=prepare(factor)
    d,_,r=g.shape
    eye=np.eye(d,dtype=complex)
    result={"conditional":conditional(g,ge),"unaligned_iso":aligned(g,ge,eye),
            "unaligned_werner":aligned(g,ge,eye,True)}
    cols=g.reshape(d*d,r)
    if r<=d*d:
        _,w=np.linalg.eigh(cols.conj().T@cols)
        top=(cols@w[:,-1]).reshape(d,d)
    else:
        _,w=np.linalg.eigh(cols@cols.conj().T)
        top=w[:,-1].reshape(d,d)
    seeds=[top]+[g[:,:,i] for i in range(min(tries,r))]
    if d*d<=dense_limit:
        rho,e=density(g,ge)
        norms,negative=spectral_norm_bounds(rho,e,d)
        result.update(norms)
        seeds.append(negative)
        # Partial transpose on B gives a rotated |Phi> with amplitude A B* in
        # tensor coordinates; the Werner alignment is its polar matrix.
        axis=polar(negative)
        result["aligned_werner"]=max(aligned(g,ge,u,True) for u in
                                     (axis,axis.conj(),axis.T,axis.conj().T,eye))
    result["aligned_iso"]=max(aligned(g,ge,polar(s)) for s in seeds)
    result["blocks"]=blocks(g,ge,eye,eye)
    result["filtered_blocks"]=0.
    result["filtered_twirl"]=0.
    for s in seeds:
        u,sv,vh=np.linalg.svd(s)
        v=vh.T
        result["blocks"]=max(result["blocks"],blocks(g,ge,u,v))
        # One successful attenuation branches into a new full twirl; discarded
        # outcomes receive zero. Uniform attenuation can always be omitted.
        aa=np.sqrt(np.minimum(1.,np.median(sv)/np.maximum(sv,1e-100)))
        result["filtered_blocks"]=max(result["filtered_blocks"],blocks(g,ge,u,v,(aa,aa)))
        z,e1=mm(u.conj().T,g.reshape(d,d*r))
        z,e2=mm(v.conj().T,z.reshape(d,d,r).swapaxes(0,1).reshape(d,d*r))
        z=z.reshape(d,d,r).swapaxes(0,1)*aa[:,None,None]*aa[None,:,None]
        de=(1+defect(v))*(e1+defect(u)+(1+defect(u))*ge)+defect(v)+e2+gamma(12)*norm(z)
        p=float(np.linalg.norm(z))**2
        pe=de*(2*math.sqrt(p)+de)+gamma(8*z.size+32)
        if p>2*pe:
            result["filtered_twirl"]=max(result["filtered_twirl"],(p-pe)*aligned(
                z/math.sqrt(p), 3*de/math.sqrt(p)+2*pe/p+gamma(12),eye)-1e-14)
    if "aligned_werner" not in result:
        result["aligned_werner"]=max(aligned(g,ge,polar(s),True) for s in seeds)
    return {k:float(v) for k,v in result.items()}
