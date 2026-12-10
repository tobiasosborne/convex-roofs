"""Optional curvature closures for support caps (Statement 15).
Full-Schmidt-rank anchors only. Failure to close costs no coverage.
"""
import numpy as np
from bounds import defect, gamma, high, iv, spec_error
from direct import log2_enclosed,spectral_models
from support_caps import LN2

def anchor(sp,ray):
    r,d=sp.r,sp.d
    q,_=np.linalg.qr(np.asarray(ray,complex).reshape(r,1),mode="complete")
    dq=defect(q)
    c=q[:,0]; b=np.concatenate([q[:,1:],1j*q[:,1:]],axis=1)
    g,v,_,center_err=sp.center_data(c[None])
    a=(sp.v@c).reshape(d,d)
    u,s,vh,er,du,dv=spectral_models(a[None])
    s=s[0];u=u[0];vh=vh[0]
    err=float(sp.qerr+dq+er[0]+du[0]+dv[0]+sp.pad+1e-12)
    minimum=s[-1]-4*err
    if minimum<=0:return None
    alpha=minimum/2
    # Uniform derivative bounds for the even C^3 extension on [-2,2].
    m1=18/LN2
    m2=(16+4*abs(float(log2_enclosed(alpha)))*LN2)/LN2
    m3=25/(alpha*LN2)
    third=(np.sqrt(2)*m3+3*m2+np.sqrt(d)*m1+8*sp.wn)*(1+1e-9)
    # D_ij in Schmidt axes; genuine divided differences are bounded from
    # above by the interval endpoints below (including exact repeated values).
    dirs=(sp.v@b).T.reshape(-1,d,d)
    dirs=u.conj().T@dirs@vh.conj().T
    j=dirs*s[None,None,:]+s[None,:,None]*dirs.conj().swapaxes(1,2)
    coeff=np.empty((d,d))
    for i in range(d):
        for k in range(i+1):
            x=iv.mpf(float(s[i]))**2;y=iv.mpf(float(s[k]))**2
            val=1/x if s[i]==s[k] else (iv.ln(x)-iv.ln(y))/(x-y)
            coeff[i,k]=coeff[k,i]=high(val/iv.ln(2))
    ent=-2*log2_enclosed(s)
    form=2*np.einsum("aij,i,bij->ab",dirs.conj(),ent,dirs).real
    form-=np.einsum("aij,ij,bij->ab",j.conj(),coeff,j).real
    form-=2*(b.conj().T@sp.w@b).real
    form-=2*g[0]*np.eye(2*(r-1))
    form=(form+form.T)/2
    lam,z=np.linalg.eigh(form)
    # Ambient Hessian varies by M3 ||dA||, and its two direction slots
    # by 2 M2 ||dD||. The second derivative along a great circle has the
    # additional -DF(A)[A]. The scalar Fisher contraction rounds with
    # ||coeff||_max times the dot-product budget.
    matrix_error=200*r*(1+np.sqrt(d))*(m1+m2+m3+sp.wn+1)*err
    matrix_error+=100*r*gamma(32*d*d+64)*(1+np.max(coeff)+max(abs(ent)))
    h=lam[0]-spec_error(form,z,lam,z.T)-matrix_error
    if h<=0:return None
    radius=min(minimum/4,h/(2*third),.25)*(1-1e-9)
    grad=2*(v[0]+center_err[0]+10*dq*(1+sp.wn+d))
    floor=g[0]-center_err[0]-10*dq*(1+sp.wn+d)-grad**2/h-sp.pad
    return dict(c=c,frame_error=dq+sp.pad,radius=radius,floor=floor,
                hessian_lower=h,third_upper=third,gradient_upper=grad)

def inside_caps(centers,radii,closures,pad):
    floors=np.full(len(radii),-np.inf)
    for a in closures:
        # Residual distance to the anchor ray, avoiding cancellation in 1-|t|².
        c=a["c"]
        t=centers@c.conj()
        dist=np.linalg.norm(centers-t[:,None]*c,axis=1)+4*a["frame_error"]+pad
        # Fubini--Study triangle. sin(x)>=x*(1-x^2/6) here;
        # asin(s)<=s/sqrt(1-s²) avoids a transcendental containment decision.
        def angle(s):
            return s/np.sqrt(np.maximum(1e-24,1-np.minimum(1.,s)**2))
        keep=angle(dist)+angle(radii)+pad<a["radius"]
        floors[keep]=np.maximum(floors[keep],a["floor"])
    return floors

