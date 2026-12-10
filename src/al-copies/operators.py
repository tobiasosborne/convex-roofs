"""Small-degree moment contractions and a posteriori shifted-Cholesky floor."""
import ctypes,math,subprocess,tempfile
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.linalg import cholesky
from scipy.sparse.linalg import eigsh
from common import ROOT
from bounds import gamma,norm,mm
from moment_caps import weights
from polynomial_price import occupations

@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory() as tmp:
        dll=Path(tmp)/"collect.so"
        subprocess.run(["cc","-O2","-std=c99","-shared","-fPIC",str(Path(__file__).with_name("scatter.c")),"-o",str(dll)],check=True)
        lib=ctypes.CDLL(str(dll))
    fn=lib.collect
    fn.argtypes=[ctypes.c_int]*5+[ctypes.c_void_p]*6+[ctypes.c_double]*2+[ctypes.c_void_p]*2
    fn.restype=None
    return fn

def moment(amp,k):
    d,_,r=amp.shape
    if amp.shape[1]!=d or k<1 or not np.isfinite(amp).all():raise ValueError("finite square amplitudes and positive order required")
    growth=np.maximum(1.01,np.linalg.norm(amp.reshape(d*d,r),axis=0)*(1+gamma(8*d*d+32))+1e-140)
    zero=(0,)*r; polys={(zero,zero):(np.eye(d),0.)}
    for step in range(k):
        nxt={}
        for (a,b),(old,e) in polys.items():
            for i in range(r):
                aa=list(a);bb=list(b);(aa if step%2==0 else bb)[i]+=1
                key=tuple(aa),tuple(bb)
                v=amp[:,:,i] if step%2==0 else amp[:,:,i].conj().T
                prod,err=mm(old,v);err+=growth[i]*e
                if key in nxt:
                    x,xi=nxt[key];err+=xi+gamma(8)*(norm(x)+norm(prod));prod+=x
                nxt[key]=prod,err*(1+gamma(16))
        polys=nxt
    occ=occupations(r,k);where={a:j for j,a in enumerate(occ)}
    aa=sorted({a for a,b in polys});bb=sorted({b for a,b in polys})
    ia={a:i for i,a in enumerate(aa)};ib={b:i for i,b in enumerate(bb)}
    ix=np.array([[where[tuple(x+y for x,y in zip(a,b))] for b in bb] for a in aa],np.int32)
    ab=np.array([(ia[a],ib[b]) for a,b in polys],np.int32)
    c=np.ascontiguousarray([v.ravel() for v,e in polys.values()],complex)
    ce=np.array([e for v,e in polys.values()])
    del polys,nxt
    cn=2*np.linalg.norm(c,axis=1)+1e-140
    size=len(occ);wt=weights(occ)
    mat=np.zeros((size,size),complex);err=np.zeros_like(mat.real,order="C")
    block=min(128,max(1,2**19//len(c)))
    ct=c.T
    scatter=kernel(); mult=math.comb(k,k//2)**2
    ptr=lambda x:x.ctypes.data
    for start in range(0,len(c),block):
        gram=np.ascontiguousarray(c[start:start+block].conj()@ct)
        scatter(size,len(c),start,len(gram),len(bb),ptr(ab),ptr(ix),ptr(wt),ptr(gram),
                ptr(ce),ptr(cn),gamma(8*d*d+32),gamma(4*mult+64),ptr(mat),ptr(err))
    er=norm(err)*(1+gamma(4*mult+32))+gamma(8)*norm(mat)
    del err
    for i in range(size):
        mat[i,i]=mat[i,i].real
        pair=(mat[i,:i]+mat[:i,i].conj())/2
        mat[i,:i]=pair;mat[:i,i]=pair.conj()
    return mat,er,occ

def lift(mat,error,occ):
    """One-copy elevation, with bounded temporary storage."""
    r=len(occ[0]);n=sum(occ[0])+1
    new=occupations(r,n);where={a:i for i,a in enumerate(new)}
    out=np.zeros((len(new),len(new)),complex)
    for i in range(r):
        inds=[];coef=[]
        for a in occ:
            b=list(a);b[i]+=1;inds.append(where[tuple(b)]);coef.append(math.sqrt(b[i]/n))
        ix=np.array(inds);wt=np.array(coef)
        for start in range(0,len(ix),128):
            s=slice(start,start+128)
            out[np.ix_(ix[s],ix)]+=wt[s,None]*mat[s,:]*wt
    return out,error+gamma(24*r+64)*(1+norm(mat))*r,new

def spectral_floor(mat,op_error=0.,seed=53):
    """No eigenpair-ordering assumption. Reconstruct L L* stripe by stripe."""
    n=len(mat)
    rng=np.random.default_rng(seed)
    if n<=12:
        lam,vec=np.linalg.eigh(mat);v=vec[:,0]
    else:
        _,vec=eigsh(mat,k=1,which="SA",v0=rng.normal(size=n),tol=2e-7,maxiter=3000);v=vec[:,0]
    upper=float(np.vdot(v,mat@v).real/np.vdot(v,v).real)
    step=max(1e-7,1e-7*abs(upper))
    for _ in range(25):
        shift=upper-step
        trial=np.array(mat,order="F",copy=True)
        trial.flat[::n+1]-=shift
        try:
            chol=cholesky(trial,lower=True,check_finite=False,overwrite_a=True)
            break
        except np.linalg.LinAlgError:step*=4
    else:raise ArithmeticError("could not propose a positive factor")
    del trial
    # Diagonal cancellation and dot errors charged against Frobenius norms.
    sq=0.
    for i in range(0,n,96):
        end=min(n,i+96);s=slice(i,end)
        a=chol[s,:end]@chol[:end,:end].conj().T-mat[s,:end]
        a[np.arange(len(a)),np.arange(i,end)]+=shift
        sq+=2*np.linalg.norm(a)**2
    cn=norm(chol);mn=norm(mat)
    er=2*np.sqrt(sq)+gamma(8*n+64)*cn**2+gamma(16)*(mn+np.sqrt(n)*abs(shift))+1e-100
    er*=1+gamma(8*n+64)
    ray_err=gamma(16*n+64)*(mn+abs(upper)+1)
    return dict(lo=float(shift-er-op_error),hi=float(upper+ray_err+op_error),
                shift=shift,factor_error=er,operator_error=op_error)

