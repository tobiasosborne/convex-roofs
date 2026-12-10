"""Price a Hermitian field on the rays of an exact binary factor's support.

Atlas centers and radii are dyadic. Leaves use a global supporting plane of a
convex function of the amplitude matrix. Numerical floors use the same
binary64 dot-product error model as bounds.py. See Statement 14.
"""
from heapq import heappop, heappush
from itertools import count
from time import perf_counter
import numpy as np
from bounds import defect, gamma, mm, norm, prepare, spec_error
from direct import log2_enclosed, spectral_models

LN2=0.6931471805599453

class Support:
    def __init__(self,factor,field):
        g,ge=prepare(factor)
        d,_,r=g.shape
        self.d,self.r=d,r
        a=g.reshape(d*d,r)
        q,t=np.linalg.qr(a,mode="reduced")
        if t.shape!=(r,r):raise ValueError("independent support columns required")
        p,s,v=np.linalg.svd(t)
        radius=spec_error(t,p,s,v)
        if s[-1]<=radius:raise ValueError("unresolved support rank")
        model,e=mm(q,t)
        # Exact basis is polar(G_exact T^{-1}); the positive normalisation
        # of G does not change it. Distance to Q through its own polar.
        de=defect(q)
        residual=norm(a-model)+e+ge+gamma(8)*(1+norm(a)+norm(model))
        self.qerr=4*(de+residual/(s[-1]-radius))
        if self.qerr>.01:raise ValueError("ill-conditioned support frame")
        self.v=q
        w=np.asarray(field,complex)
        if w.shape!=(r,r) or not np.array_equal(w,w.conj().T) or not np.isfinite(w).all():
            raise ValueError("an exactly Hermitian logical field is required")
        self.w=w
        l,u=np.linalg.eigh(w)
        we=spec_error(w,u,l,u.conj().T)
        self.wmax=l[-1]+we
        self.wn=max(abs(l))+we
        z,ze=mm(q.conj().T,a)
        self.mean=np.vdot(z,w@z).real
        self.mean_error=8*(self.qerr+ze+ge+gamma(16*a.size+64))*(1+self.wn)
        self.pad=gamma(64*(d*d+r+16))*(1+self.wn+d)

    def center_data(self,c):
        # Every row represents the exact normalisation of its chart vector.
        v,w,d=self.v,self.w,self.d
        a=(c@v.T).reshape(-1,d,d)
        u,s,vh,er,du,dv=spectral_models(a)
        log=2*log2_enclosed(np.maximum(s,1e-150))
        coeff=-s*log
        f=np.sum(s*coeff,axis=1)
        b=((u*coeff[:,None,:])@vh).reshape(len(c),-1)@v.conj()
        wc=c@w.T
        slack=f-np.sum(c.conj()*wc,axis=1).real
        tangent=np.linalg.norm(b-wc-slack[:,None]*c,axis=1)
        # Compare the exact tangent plane at polar(U) diag(s) polar(Vh)
        # with these rounded coefficients; no log Lipschitz bound at zero.
        err=(er+du+dv+self.qerr+self.pad+2e-11)*(40*(1+np.sqrt(d)+self.wn))
        return slack,tangent,s,err

    def floors(self,c,delta):
        g,v,s,err=self.center_data(c)
        chord2=2*delta**2/(1+np.sqrt(np.maximum(0,1-delta**2)))
        # Convexity holds on the spectral ball containing both chord ends
        # and the surrogate at the center. A larger B always gives a valid k.
        b=np.minimum(1+err,s[:,0]+np.sqrt(chord2)+err)
        k=2/LN2+2*log2_enclosed(b)
        coefficient=np.maximum(0,g+self.wmax+k+err)
        floor=g-2*delta*v-coefficient*chord2-err
        return np.maximum(-self.wmax-self.pad,floor),g+err

    def eigen_floor(self,c,delta):
        """Loewner log cap and an r-dimensional constrained Rayleigh bound."""
        d,r=self.d,self.r
        if not 0<delta<=1:raise ValueError("positive cap radius required")
        a=(self.v@c).reshape(d,d)
        u,s,vh,er,du,dv=spectral_models(a[None])
        error=float(er[0]+self.qerr+self.pad)
        # Exact T = U_p diag(s^2+delta+inflation) U_p*. Weyl on A A*.
        shift=delta+4*error
        logs=-log2_enclosed(s[0]**2+shift)
        op=(u[0]*logs)@u[0].conj().T
        h=self.v.conj().T@(op@self.v.reshape(d,d*r)).reshape(d*d,r)-self.w
        slack=100*(du[0]+self.qerr+self.pad+1e-11)*(1+np.max(abs(logs))+self.wn)
        h=(h+h.conj().T)/2
        proj=np.outer(c,c.conj())
        ans=-np.inf
        scale=1+self.wn+max(abs(logs))
        for mu in [0.,scale/2,scale,2*scale,8*scale]:
            b=h-mu*proj
            lam,x=np.linalg.eigh(b)
            ans=max(ans,lam[0]-spec_error(b,x,lam,x.conj().T)+mu*(1-delta**2)
                    -slack-(1+mu)*self.pad)
        return ans

def geometry(r,pivot,x,h):
    """Cover dyadic coordinate boxes, discarding only disjoint unit disks."""
    mask=np.arange(r)!=pivot
    nearest=np.maximum(abs(x)-h,0)
    near2=nearest[:,::2]**2+nearest[:,1::2]**2
    keep=np.max(near2,axis=1)<=1+gamma(16)
    c=np.ones((len(x),r),complex)
    c[:,mask]=x[:,::2]+1j*x[:,1::2]
    c/=np.linalg.norm(c,axis=1)[:,None]
    radius=np.linalg.norm(h,axis=1)/np.sqrt(1+near2.sum(axis=1))
    return c,np.minimum(1,radius*(1+gamma(32*r))+gamma(32*r)),keep

def price(factor,field,*,target=None,max_leaves=20000,batch=64,eigen=True,anchors=(),polynomial=None):
    """A stopped tree returns a global floor. target is an absolute roof L.
    No leaf below the target is ever discarded. Batched expansion can perform
    redundant work but leaves the covering invariant intact.
    """
    sp=Support(factor,field);r=sp.r
    if r<2 or batch<1 or max_leaves<r:raise ValueError("invalid tree budget or rank")
    n=2*(r-1); heap=[]; counter=count(); checked=0;inc=np.inf; best=None;start=perf_counter()
    from cap_curvature import anchor,inside_caps
    closures=[a for z in anchors if (a:=anchor(sp,z)) is not None]
    improved=0
    meanlo=sp.mean-sp.mean_error
    def add(p,x,h,parent,root=False):
        nonlocal checked,inc,best,improved
        centers,radii,keep=geometry(r,p,x,h)
        if not keep.any():return
        x,h,centers,radii,parent=x[keep],h[keep],centers[keep],radii[keep],parent[keep]
        f,u=sp.floors(centers,radii)
        if closures:
            local=inside_caps(centers,radii,closures,sp.pad)
            improved+=int(np.sum(local>np.maximum(f,parent)))
            f=np.maximum(f,local)
        for i in range(len(f)):
            floor=max(f[i],parent[i])
            if root and eigen:floor=max(floor,sp.eigen_floor(centers[i],radii[i]))
            if u[i]<inc:inc=float(u[i]);best=centers[i].copy()
            heappush(heap,(float(floor),next(counter),p,x[i],h[i]))
        checked+=len(f)
    global_floor=-np.inf
    if polynomial is not None:
        from moment_caps import moment_price
        global_floor=max(x["price_lower"] for x in moment_price(factor,field,**polynomial))
    for p in range(r):
        add(p,np.zeros((1,n)),np.ones((1,n)),np.array([global_floor]),True)
    splits=0
    while splits<max_leaves-r and (target is None or meanlo+heap[0][0]<target):
        entries=[heappop(heap) for _ in range(min(batch,len(heap),max_leaves-r-splits))]
        splits+=len(entries)
        for p in range(r):
            items=[entry for entry in entries if entry[2]==p]
            if not items:continue
            x=np.stack([e[3] for e in items]);h=np.stack([e[4] for e in items])
            j=np.argmax(h,axis=1);i=np.arange(len(x))
            h[i,j]/=2
            left=x.copy();right=x.copy()
            left[i,j]-=h[i,j];right[i,j]+=h[i,j]
            if np.any((left[i,j]==x[i,j])|(right[i,j]==x[i,j])):
                raise ArithmeticError("dyadic chart precision exhausted")
            add(p,np.concatenate([left,right]),np.tile(h,(2,1)),np.tile([e[0] for e in items],2))
    floor=heap[0][0]
    return dict(L=max(0.,float(meanlo+floor-sp.pad)),price_lower=floor,price_upper=inc,
                ray=best,mean_lower=meanlo,splits=splits,live=len(heap),centers=checked,
                curvature_anchors=len(closures),curvature_improvements=improved,seconds=perf_counter()-start)

