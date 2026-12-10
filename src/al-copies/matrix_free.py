"""Symmetric splitting, without a matrix on Sym^N. One actual matvec at each large side."""
import argparse,itertools,json,math,time
import numpy as np
from common import OUT
from frontier import law
from cuts import native
from bounds import gamma,norm

def modes(r,n):
    if n==0:return np.empty((1,0),np.int16),np.ones(1)
    arr=np.fromiter(itertools.combinations_with_replacement(range(r),n),
                    dtype=np.dtype((np.int16,(n,))),count=math.comb(r+n-1,n))
    # Runs of equal mode labels give factorial multiplicities.
    den=np.ones(len(arr));run=np.ones(len(arr),int)
    for j in range(1,n):
        run=np.where(arr[:,j]==arr[:,j-1],run+1,1);den*=run
    return arr,np.sqrt(math.factorial(n)/den)

def apply(op,r,k,N,v):
    a,aw=modes(r,N);b,bw=modes(r,k);c,cw=modes(r,N-k)
    if len(v)!=len(a) or op.shape!=(len(b),len(b)):raise ValueError("occupation dimensions disagree")
    rng=np.random.default_rng(1285)
    for _ in range(10):
        key=rng.bit_generator.random_raw(r)
        codes=key[a].sum(axis=1,dtype=np.uint64)
        order=np.argsort(codes);sorted_codes=codes[order]
        if np.all(sorted_codes[:-1]!=sorted_codes[1:]):break
    else:raise ArithmeticError("occupation labels could not be separated")
    # Integer addition modulo 2^64 is exact and IDs were checked injective.
    bc=key[b].sum(axis=1,dtype=np.uint64);cc=key[c].sum(axis=1,dtype=np.uint64)
    out=np.zeros(len(v),complex)
    for start in range(0,len(c),128):
        sl=slice(start,start+128)
        ix=order[np.searchsorted(sorted_codes,cc[sl,None]+bc)]
        coef=cw[sl,None]*bw/aw[ix]
        y=(coef*v[ix])@op.T
        np.add.at(out,ix.ravel(),(coef*y).ravel())
    # The split is isometric, and elementwise dot errors are bounded by
    # gamma * || |op| ||_F times input norm. Each gather/scatter sum has
    # at most C(N,k) terms, independent of the full operator side.
    err=gamma(64*(len(b)+math.comb(N,k)+N+1))*norm(op)*norm(v)
    return out,err

if __name__=="__main__":
    file=OUT/"large-apply.json";rows=[]
    for r,N in [(32,5),(64,4)]:
        start=time.perf_counter();g,w,*_=law(r)
        row=next(x for x in json.loads((OUT/"levels.json").read_text()) if x["rank"]==r and x["degree"]==2)
        sp,op,e,_=native(g,w,row["nodes"])
        side=math.comb(N+r-1,N);rng=np.random.default_rng(147)
        z=rng.normal(size=side)+1j*rng.normal(size=side);z/=np.linalg.norm(z)
        v,er=apply(op,r,2,N,z)
        val=np.vdot(z,v).real/np.vdot(z,z).real
        upper=val+e+er*2+gamma(8*side+64)*(1+norm(v))
        rows.append(dict(rank=r,N=N,side=side,native_side=len(op),trial_upper=float(upper),
                         matvec_error=er,native_error=e,seconds=time.perf_counter()-start))
        file.write_text(json.dumps(rows,indent=2)+"\n")
        print(r,N,side,upper,flush=True)

