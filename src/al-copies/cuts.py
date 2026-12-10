"""Deflate low bosonic eigenvectors with product-overlap cuts.
The same native certificate gives a spectral lower bound at a much larger copy
order without constructing vectors or matrices at that order.
"""
import argparse,json,math,time
import numpy as np
from scipy.sparse.linalg import eigsh
from common import OUT,Support
from frontier import law
from operators import moment,lift,spectral_floor
from polynomial_price import occupations
from moment_caps import entropy_coeff
from bounds import defect,spec_error,norm,gamma
from scipy.special import comb

def native(g,w,nodes):
    sp=Support(g,w);co=entropy_coeff(nodes);op=-w.copy();occ=None;er=0
    for j,c in enumerate(co,1):
        m,me,occ=moment(sp.v.reshape(g.shape),j)
        er+=abs(c)*me+gamma(16)*(norm(op)+abs(c)*norm(m))
        op+=c*m
        if j<len(co):op,er,occ=lift(op,er,occ)
    return sp,op,er,occ

def split(occ,k):
    total=sum(occ[0]);r=len(occ[0]);where={a:i for i,a in enumerate(occ)}
    a=occupations(r,k);b=occupations(r,total-k)
    idx=np.empty((len(a),len(b)),int);weight=np.empty_like(idx,float)
    for i,aa in enumerate(a):
        for j,bb in enumerate(b):
            c=tuple(x+y for x,y in zip(aa,bb))
            idx[i,j]=where[c];weight[i,j]=math.sqrt(math.prod(math.comb(x,y) for x,y in zip(c,aa))/math.comb(total,k))
    return idx,weight

def clipped(op,er,occ,large_N,rank_limit=45):
    """Select a clipping height on trial values. Validate the winning cut."""
    n=len(op);r=len(occ[0]);k=sum(occ[0]);idx,wt=split(occ,k//2)
    if n<=1000:
        l,u=np.linalg.eigh(op)
        l,u=l[:rank_limit+1],u[:,:rank_limit+1]
    else:
        rng=np.random.default_rng(815)
        l,u=eigsh(op,k=min(n-1,rank_limit+1),which="SA",v0=rng.normal(size=n),tol=1e-8)
        ix=np.argsort(l);l,u=l[ix],u[:,ix]
    caps=[];large=[]
    for col in u.T:
        a=col[idx]*wt;left,s,right=np.linalg.svd(a,full_matrices=False)
        e=spec_error(a,left,s,right)+gamma(32*k+32)*norm(a)
        mu=(s[0]+e)**2*(1+gamma(8))
        caps.append(mu)
        parity=large_N%2
        if k==2:
            val=mu*(large_N-parity)*(large_N+parity+r-2)/(large_N*(large_N-1))
        else:
            theta=(r-1)/(large_N+r-1)
            val=mu+(2*k*(k-1)*theta+4*r*k*(k-1)/(large_N-1))/2*(norm(col)**2)
        large.append(val*(1+gamma(32)))
    caps=np.array(caps);large=np.array(large)
    candidates=sorted(set([1,2,4,8,12,16,24,32,len(l)-1]) & set(range(1,len(l))))
    def proposal(i):
        w=l[i]-l[:i]
        return l[i]-float(w@caps[:i])
    i=max(candidates,key=proposal)
    w=np.maximum(0.,l[i]-l[:i]);z=u[:,:i]*np.sqrt(w)
    q=z@z.conj().T
    # Q = sum w_j |u_j><u_j| uses the literal binary columns. A rounding
    # charge for the scaled Gram also covers addition to the native operator.
    qe=gamma(8*i+64)*(1+norm(z)**2+norm(op)+norm(q))
    base=spectral_floor(op+q,er+qe)["lo"]
    loss=float(w@caps[:i])*(1+gamma(8*i+32))+1e-100
    deviation=float(w@large[:i])*(1+gamma(8*i+32))+1e-100
    return dict(vectors=i,mu0=float(caps[0]),hartree_floor=base-loss,
                large_floor=base-deviation,base=base,cut_cost=loss,large_cost=deviation)

def run(r,degree,large_N):
    start=time.perf_counter()
    levels=json.loads((OUT/"levels.json").read_text())
    row=next(x for x in levels if x["rank"]==r and x["degree"]==degree)
    g,w,*_=law(r);sp,op,er,occ=native(g,w,row["nodes"])
    a=clipped(op,er,occ,large_N)
    offset=sp.mean-sp.mean_error-sp.qerr*(10*np.sqrt(20)+10)-sp.pad
    return dict(rank=r,degree=degree,large_N=large_N,large_side=math.comb(r+large_N-1,large_N),
                hartree_L=offset+a["hartree_floor"],large_L=offset+a["large_floor"],
                seconds=time.perf_counter()-start,**a)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("cases",nargs="+");args=p.parse_args()
    file=OUT/"cuts.json";out=json.loads(file.read_text()) if file.exists() else []
    for case in args.cases:
        r,k,n=map(int,case.split(":"));row=run(r,k,n)
        out=[x for x in out if (x["rank"],x["degree"],x["large_N"])!=(r,k,n)]+[row]
        file.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
        print(case,row["hartree_L"],row["large_L"],flush=True)

