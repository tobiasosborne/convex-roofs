"""Positive-map upper test for the product overlap of a whole deflated band.
At native degree two, the star-Gram bound also encloses a finite large-N
Hamiltonian without allocating any N-body vectors.
"""
import argparse,json,math,time
import numpy as np
from scipy.linalg import eigvalsh
from common import OUT
from frontier import law
from cuts import native,split
from bounds import defect,spec_error,norm,gamma
from operators import spectral_floor

def upper_map(cs,steps=6):
    """For symmetric C_l, Q^Gamma acts on matrices as X -> sum C_l X^T C_l*.
    Weighted order-unit tests upper-bound its largest eigenvalue."""
    n=cs.shape[1];adj=cs.conj().transpose(0,2,1);ident=np.eye(n)
    x=ident.copy().astype(complex);choices=[]
    for it in range(steps):
        y=(cs@x.T@adj).sum(axis=0);y=(y+y.conj().T)/2
        # Computed eigenvalues only rank proposals; final pencil replay below.
        c=float(eigvalsh(y,x,subset_by_index=[n-1,n-1],check_finite=False)[0])
        choices.append((c,x.copy(),y))
        y=y/max(1e-30,np.trace(y).real/n)
        x=.55*x+.40*y+.05*ident;x=(x+x.conj().T)/2
    c,x,y=min(choices,key=lambda a:a[0])
    x=(x+x.conj().T)/2
    xl,xu=np.linalg.eigh(x);xe=spec_error(x,xu,xl,xu.conj().T)
    if xl[0]<=xe:raise ArithmeticError("order unit not positive")
    mat=(y+y.conj().T)/2-c*x
    v,u=np.linalg.eigh(mat)
    # Error for both products and summing all Kraus terms in operator norm.
    er=gamma(64*(n+len(cs)+4))*norm(cs)**2*norm(x)+gamma(32)*(norm(y)+(1+abs(c))*norm(x))
    return float(c+max(0.,v[-1]+spec_error(mat,u,v,u.conj().T)+er)/(xl[0]-xe)+gamma(64)*(1+abs(c)))

def star_upper(cs):
    """Certified norm of the Gram block between two overlapping pairs."""
    m,r,_=cs.shape
    # S[a,k,b,l] = sum_i conj(Ca[i,l])*Cb[i,k]. S is Hermitian.
    mat=np.einsum("ail,bik->akbl",cs.conj(),cs,optimize=True).reshape(m*r,m*r)
    mat=(mat+mat.conj().T)/2
    error=gamma(16*r+64)*norm(cs)**2
    if len(mat)>2100:
        # Scalar Schur row-norm bound, requiring no large eigensolve.
        return float(np.max(np.sum(abs(mat),axis=1))*(1+gamma(8*len(mat)+32))+error)
    ev,u=np.linalg.eigh(mat)
    return float(max(abs(ev))+spec_error(mat,u,ev,u.conj().T)+error)

def run(r,k,large_N,maxband=32):
    from scipy.sparse.linalg import eigsh
    t=time.perf_counter();g,w,*_=law(r)
    rec=next(x for x in json.loads((OUT/"levels.json").read_text()) if x["rank"]==r and x["degree"]==k)
    sp,op,er,occ=native(g,w,rec["nodes"]);n=len(op);ix,wt=split(occ,k//2)
    if n<=maxband+3 or n<=600:
        vals,vec=np.linalg.eigh(op)
    else:
        rng=np.random.default_rng(16)
        vals,vec=eigsh(op,k=min(n-1,maxband+1),which="SA",tol=2e-8,v0=rng.normal(size=n))
        order=np.argsort(vals);vals=vals[order];vec=vec[:,order]
    caps=[]
    for m in sorted(set([1,4,12,24,maxband]) & set(range(1,min(maxband+1,n)))):
        ww=np.maximum(0.,vals[m]-vals[:m]);z=vec[:,:m]*np.sqrt(ww)
        cs=np.ascontiguousarray(z.T[:,ix]*wt[None])
        cc=upper_map(cs,steps=4)
        # Treat these literal binary Kraus matrices as approximations of the
        # exact split of the binary native columns z. Partial transpose
        # preserves Frobenius norm; the cap error is uniform across dimensions.
        split_err=gamma(32*k+32)*norm(z)**2
        caps.append((vals[m]-cc,cc+split_err,z,cs,m))
    _,c,z,cs,m=max(caps,key=lambda x:x[0])
    q=z@z.conj().T
    qe=gamma(16*m+64)*(norm(z)**2+norm(op)+norm(q))
    base=spectral_floor(op+q,er+qe)["lo"]
    gram=z.conj().T@z;l,u=np.linalg.eigh(gram)
    qnorm=l[-1]+spec_error(gram,u,l,u.conj().T)+gamma(8*n+32)*norm(z)**2
    if k==2:
        star=star_upper(cs)+gamma(32*k+32)*norm(z)**2
        star_cap=(qnorm+(large_N-2)*star)/(large_N-1)
        df_cap=c+np.sqrt(r-1)/(2*(large_N-1))*qnorm
    else:
        star=None;star_cap=qnorm
        e=min(2.,2*k*(k-1)*(r-1)/(large_N+r-1)+4*r*k*(k-1)/(large_N-1))
        df_cap=c+e*qnorm/2
    large_cap=min(qnorm,star_cap,df_cap)*(1+gamma(128))+1e-100
    offset=sp.mean-sp.mean_error-sp.qerr*(3.1*np.sqrt(20)+1)-2*sp.pad
    return dict(rank=r,degree=k,large_N=large_N,large_side=math.comb(r+large_N-1,large_N),
                hartree_L=offset+base-c,large_L=offset+base-large_cap,band=m,
                native_shift=base,ppt_cap=c,large_cap=large_cap,star=star,clip_norm=qnorm,
                seconds=time.perf_counter()-t)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("cases",nargs="+");args=p.parse_args()
    file=OUT/"ppt-bands.json";out=json.loads(file.read_text()) if file.exists() else []
    for case in args.cases:
        vals=list(map(int,case.split(":")));row=run(*vals)
        out=[x for x in out if (x["rank"],x["degree"],x["large_N"])!=tuple(vals[:3])]+[row]
        file.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
        print(case,row["hartree_L"],row["large_L"],flush=True)

