"""Price sum_i h(p_i) through a supplied trace-polynomial minorant.
The caller supplies coefficients known to minorize the cost globally, or uses
the even-Hermite constructor with its stated derivative premise.
"""
import json,numpy as np
from common import OUT,Support
from frontier import law
from operators import moment,lift,spectral_floor
from bounds import iv,low,gamma,norm

def even_minorant(nodes,h,dh):
    k=2*len(nodes)
    if not k or len(set(nodes))!=len(nodes) or min(nodes)<=0:
        raise ValueError("distinct positive nodes required")
    rows=[];rhs=[]
    for t in nodes:
        x=iv.mpf(float(t));rows.extend([[x**i for i in range(1,k+1)],
                                        [i*x**(i-1) for i in range(1,k+1)]])
        rhs.extend([h(x),dh(x)])
    c=iv.lu_solve(iv.matrix(rows),iv.matrix(rhs))
    return np.array([low(c[i]) for i in range(k)])

def price_trace(factor,field,coeff,N,ambient_lipschitz=None):
    """Price a supplied trace-polynomial minorant on normalized states.
    For nearly isometric input, the default bounds the polynomial's gradient
    on the radius-1.01 amplitude ball. A tighter constant is accepted for the
    polynomial, or for an extension of the target which dominates it there.
    """
    sp=Support(factor,field);r,d=sp.r,sp.d
    if ambient_lipschitz is None:
        ambient_lipschitz=sum(2*j*abs(c)*1.01**(2*j-1) for j,c in enumerate(coeff,1))*(1+gamma(8*len(coeff)+32))
    if not np.isfinite(ambient_lipschitz) or ambient_lipschitz<0 or not 1<=len(coeff)<=N:raise ValueError("unsupported polynomial or modulus")
    op=-sp.w.copy();er=0.;occ=None
    for j in range(1,N+1):
        if j<=len(coeff):
            m,me,occ=moment(sp.v.reshape(d,d,r),j)
            c=float(coeff[j-1])
            er+=abs(c)*me+gamma(16)*(norm(op)+abs(c)*norm(m))
            op+=c*m
        if j<N:op,er,occ=lift(op,er,occ)
    lo=spectral_floor(op,er)["lo"]
    return float(sp.mean-sp.mean_error+lo-sp.qerr*ambient_lipschitz-2*sp.pad)

if __name__=="__main__":
    from bounds import prepare
    from primal import _preparation_columns
    # T_2 = 1-tr(sigma^2). On unnormalized columns use the homogeneous
    # extension mass - sum singular^4/mass, globally Lipschitz on collections.
    g,w,z,m,s=law(5)
    frame=np.load(OUT/"r5-law.npz")["frame"]
    a,er,d=_preparation_columns(g,frame,0.)
    phi=0.;rounding=0.
    from direct import spectral_models
    _,sv,_,ae,_,_=spectral_models(a.T.reshape(-1,d,d))
    for ss in sv:
        p=ss**2;t=p.sum()
        if t>0:phi+=t-p@p/t
    err=er+2*np.linalg.norm(ae)
    # Gradient of mass*(1-purity) has norm <= 8||column||.
    upper=float(phi+8*(1+err)*err+gamma(64*a.size)*(1+abs(phi)))
    # Fit the exact quadratic cost on the same law, then replay.
    from scipy.linalg import solve_sylvester
    sp=Support(g,np.zeros((5,5)))
    physical=(z@sp.v.T).reshape(-1,d,d);u,ss,vh=np.linalg.svd(physical)
    pp=ss**2;q=np.sum(pp**2,axis=1)
    b=((u*(ss*(1+q[:,None]-2*pp))[:,None,:])@vh).reshape(len(z),-1)@sp.v.conj()
    rho=(z.T*m)@z.conj();rhs=(b.T*m)@z.conj()
    field=solve_sylvester(rho,rho,rhs+rhs.conj().T);field=(field+field.conj().T)/2
    lower=price_trace(g,field,[1.,-1.],6,8.)
    np.savez_compressed(OUT/"tsallis-field.npz",field=field)
    (OUT/"other-cost.json").write_text(json.dumps(dict(cost="Tsallis alpha=2 (unscaled)",
       d=d,rank=5,N=6,L=lower,U=upper,frame="r5-law.npz",field="tsallis-field.npz"),indent=2)+"\n")

