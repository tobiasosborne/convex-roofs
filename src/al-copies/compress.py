"""Exact large-order norm on the image of a low-rank spectral correction."""
import argparse,json,math,time
import numpy as np
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import eigsh
from common import OUT
from frontier import law
from cuts import native
from operators import spectral_floor
from matrix_free import modes
from bounds import gamma,norm
from refit import optimize,field_matrix,remove_indices

def lifted_band(z,r,k,N):
    a,aw=modes(r,N);b,bw=modes(r,k);c,cw=modes(r,N-k);m=z.shape[1]
    if len(c)*m>3300 or len(c)*len(b)*m>22_000_000:raise ValueError("compressed Gram exceeds reference budget")
    rng=np.random.default_rng(1285)
    for _ in range(10):
        key=rng.bit_generator.random_raw(r)
        codes=key[a].sum(axis=1,dtype=np.uint64);order=np.argsort(codes);cs=codes[order]
        if np.all(cs[:-1]!=cs[1:]):break
    else:raise ArithmeticError("unresolved occupation hash")
    bc=key[b].sum(axis=1,dtype=np.uint64);cc=key[c].sum(axis=1,dtype=np.uint64)
    index=np.empty((len(c),m,len(b)),np.int32)
    data=np.empty(index.shape,complex)
    for i in range(len(c)):
        ix=order[np.searchsorted(cs,cc[i]+bc)]
        index[i]=ix;data[i]=z.T*(bw*cw[i]/aw[ix])
    ptr=np.arange(0,index.size+1,len(b),dtype=np.int32)
    mat=csc_matrix((data.ravel(),index.ravel(),ptr),shape=(len(a),len(c)*m))
    gram=(mat.conj().T@mat).toarray()
    err=gamma(16*len(a)+128*N)*norm(data)**2
    return -spectral_floor(-gram,err)["lo"]

def run(r,k,N,band,steps):
    start=time.perf_counter();g,w,*_=law(r)
    rec=next(x for x in json.loads((OUT/"levels.json").read_text()) if x["rank"]==r and x["degree"]==k)
    sp,op,er,occ=native(g,w,rec["nodes"]);n=len(op)
    from common import prepare,Support
    if steps:
        a=sp.v.conj().T@prepare(g)[0].reshape(400,r)
        change,h=optimize(op,occ,a@a.conj().T,steps);new=w+change;new=(new+new.conj().T)/2
        sm=field_matrix(new-w,*remove_indices(occ),n).tocoo()
        er+=gamma(64*r+128)*math.sqrt(n)*(1+norm(change))+gamma(16)*(norm(op)+norm(sm.data))
        op[sm.row,sm.col]-=sm.data;sp=Support(g,new)
        np.savez_compressed(OUT/f"band-field-r{r}-k{k}.npz",field=new)
    rng=np.random.default_rng(232)
    val,u=eigsh(op,k=band+1,which="SA",v0=rng.normal(size=n),tol=2e-8,maxiter=3000)
    order=np.argsort(val);val=val[order];u=u[:,order]
    best=None;trials=[]
    for m in sorted(set([1,4,12,band]) & set(range(1,band+1))):
        if math.comb(N-k+r-1,N-k)*m>3300:continue
        ww=np.maximum(0.,val[m]-val[:m]);z=u[:,:m]*np.sqrt(ww)
        cap=lifted_band(z,r,k,N);trials.append([m,float(val[m]),float(cap)])
        if best is None or val[m]-cap>best[0]:best=(val[m]-cap,z,cap,m)
    _,z,cap,m=best;q=z@z.conj().T
    e=er+gamma(16*m+64)*(norm(z)**2+norm(op)+norm(q))
    base=spectral_floor(op+q,e)["lo"]
    native_check=spectral_floor(op,er)["lo"]
    off=sp.mean-sp.mean_error-sp.qerr*3*np.sqrt(20)-2*sp.pad
    return dict(rank=r,degree=k,N=N,side=math.comb(r+N-1,N),band=m,
                gram=math.comb(N-k+r-1,N-k)*m,native_L=off+native_check,
                L=off+max(native_check,base-cap),raw_large_L=off+base-cap,
                trials=trials,refit=steps,seconds=time.perf_counter()-start)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("cases",nargs="+");args=p.parse_args()
    file=OUT/"compressed.json";out=json.loads(file.read_text()) if file.exists() else []
    for case in args.cases:
        vals=list(map(int,case.split(":")));a=run(*vals)
        out=[x for x in out if [x["rank"],x["degree"],x["N"],x["refit"]]!=[a["rank"],a["degree"],a["N"],a["refit"]]]+[a]
        file.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
        print(case,a["native_L"],a["L"],a["seconds"],flush=True)

