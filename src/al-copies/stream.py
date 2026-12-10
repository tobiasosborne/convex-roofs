"""Price one more copy with a packed block-column Cholesky certificate.

Only the native matrix, lower-triangular factor and a handful of strips are live.
The check uses bounded earlier-column updates and replays the last factor/solve.
"""
import argparse,json,math,time
import numpy as np
from scipy.linalg import cholesky,solve_triangular
from scipy.linalg.blas import zgemm
from scipy.sparse.linalg import LinearOperator,eigsh
from common import OUT,Support,prepare
from frontier import law
from cuts import native
from operators import lift
from polynomial_price import occupations
from refit import optimize,remove_indices,field_matrix
from bounds import gamma,norm

class Elevation:
    def __init__(self,op,occ):
        self.op=op
        r=len(occ[0]); n=sum(occ[0])+1
        self.occ=occupations(r,n)
        where={a:i for i,a in enumerate(self.occ)}
        ix=[];wt=[]
        for i in range(r):
            index=[];weights=[]
            for a in occ:
                b=list(a);b[i]+=1;index.append(where[tuple(b)])
                weights.append(math.sqrt(b[i]/n))
            ix.append(index);wt.append(weights)
        self.ix=np.array(ix);self.wt=np.array(wt)
        self.side=len(self.occ)
        self.rev=np.full((r,self.side),-1,int)
        for i in range(r):self.rev[i,self.ix[i]]=np.arange(len(occ))
        self.assembly_error=gamma(64*r+128)*r*norm(op)
    def apply(self,z):
        y=(self.wt*z[self.ix])@self.op.T
        out=np.zeros(self.side,complex)
        for ix,w,v in zip(self.ix,self.wt,y):out[ix]+=w*v
        return out
    def panel(self,start,end):
        h=np.zeros((self.side-start,end-start),complex,order="F")
        for rev,w in zip(self.rev,self.wt):
            rows=np.flatnonzero(rev[start:]>=0);cols=np.flatnonzero(rev[start:end]>=0)
            a=rev[rows+start];b=rev[cols+start]
            h[np.ix_(rows,cols)]+=self.op[np.ix_(a,b)]*w[a,None]*w[b]
        return h

def certify(elevation,shift,op_error,block=192):
    """For the computed positive factor, bound H-shift*I - L L* in Frobenius norm."""
    n=elevation.side;panels=[];local2=0.;lnorm2=0.;on=norm(elevation.op)
    for i in range(0,n,block):
        end=min(i+block,n);b=end-i
        schur=elevation.panel(i,end)
        schur[np.arange(b),np.arange(b)]-=shift
        for start,L in panels:
            tail=L[i-start:];head=L[i-start:end-start]
            schur=zgemm(-1.,tail,head,beta=1.,c=schur,trans_b=2,overwrite_c=True)
        diag=cholesky(schur[:b],lower=True,check_finite=False)
        panel=np.empty_like(schur,order="F")
        panel[:b]=diag
        if n>end:
            panel[b:]=solve_triangular(diag,schur[b:].conj().T,lower=True,check_finite=False).conj().T
        # The lower triangle of diagonal tiles and all entries below it define H.
        # Discard upper diagonal noise inherited from the Schur products.
        residual=panel@diag.conj().T-schur
        residual[:b]=np.tril(residual[:b])
        local2+=float(np.linalg.norm(residual))**2
        lnorm2+=norm(panel)**2
        panels.append((i,panel))
    # For every panel update the elementwise GEMM/accumulation error is bounded
    # by gamma(16n+128) times |L||L|* plus |H| and the shift diagonal. Taking
    # the Frobenius norm costs at most ||L||_F^2; ||H||_F <= sqrt(n)||op||_F.
    err=(3*math.sqrt(local2)+gamma(32*n+256)*(lnorm2+math.sqrt(n)*(on+abs(shift)+1))
         +elevation.assembly_error+op_error)
    return float(shift-err*(1+gamma(8*n+64))-1e-100),float(err)

def run(r,k,at,steps):
    start=time.perf_counter();g,w,*_=law(r)
    rec=next(x for x in json.loads((OUT/"levels.json").read_text()) if (x["rank"],x["degree"])==(r,k))
    path=OUT/f"band-field-r{r}-k{k}.npz"
    if path.exists():w=np.load(path)["field"]
    sp,op,er,occ=native(g,w,rec["nodes"])
    for _ in range(k,at):op,er,occ=lift(op,er,occ)
    if steps:
        a=sp.v.conj().T@prepare(g)[0].reshape(400,r)
        change,h=optimize(op,occ,a@a.conj().T,steps);new=w+change;new=(new+new.conj().T)/2
        sm=field_matrix(new-w,*remove_indices(occ),len(op)).tocoo()
        er+=gamma(64*r+128)*math.sqrt(len(op))*(1+norm(change))+gamma(16)*(norm(op)+norm(sm.data))
        op[sm.row,sm.col]-=sm.data;sp=Support(g,new);w=new
    name=f"stream-field-r{r}-k{k}-n{at+1}.npz"
    np.savez_compressed(OUT/name,field=w)
    elev=Elevation(op,occ)
    rng=np.random.default_rng(349)
    h=LinearOperator((elev.side,)*2,matvec=elev.apply,dtype=complex)
    v=eigsh(h,k=1,which="SA",v0=rng.normal(size=elev.side),tol=5e-7,return_eigenvectors=False)[0]
    dist=2e-6
    for _ in range(8):
        shift=v-dist
        try:
            lo,err=certify(elev,shift,er)
            break
        except np.linalg.LinAlgError:dist*=4
    else:raise ArithmeticError("no shift factored")
    L=sp.mean-sp.mean_error-sp.qerr*3*math.sqrt(20)-2*sp.pad+lo
    return dict(rank=r,degree=k,N=at+1,side=elev.side,record=name,nodes=rec["nodes"],L=L,
                shift=shift,enclosure_error=err,trial=float(v),refit=steps,seconds=time.perf_counter()-start)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("cases",nargs="+");args=p.parse_args()
    file=OUT/"stream.json";rows=json.loads(file.read_text()) if file.exists() else []
    for case in args.cases:
        x=run(*map(int,case.split(":")))
        rows=[a for a in rows if (a["rank"],a["degree"],a["N"])!=(x["rank"],x["degree"],x["N"])]+[x]
        file.write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
        print(case,x["side"],x["L"],x["seconds"],flush=True)

