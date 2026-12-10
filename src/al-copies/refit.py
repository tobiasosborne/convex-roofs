"""Proximal cutting planes for the one-body multiplier of the polynomial SDP."""
import argparse,json,math,time
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh,LinearOperator
from common import OUT,ROOT,Support,fixture,prepare
from frontier import law
from cuts import native
from operators import lift,spectral_floor
from polynomial_price import occupations
from bounds import gamma,norm
from benchmark import wishart

def remove_indices(occ):
    r=len(occ[0]);n=sum(occ[0]);small=occupations(r,n-1)
    where={a:i for i,a in enumerate(occ)}
    ix=np.empty((len(small),r),int);wt=np.empty_like(ix,float)
    for i,b in enumerate(small):
        for j in range(r):
            a=list(b);a[j]+=1;ix[i,j]=where[tuple(a)];wt[i,j]=math.sqrt(a[j]/n)
    return ix,wt

def field_matrix(dw,ix,wt,side):
    r=dw.shape[0]
    data=wt[:,:,None]*dw*wt[:,None,:]
    rows=np.broadcast_to(ix[:,:,None],data.shape).ravel()
    cols=np.broadcast_to(ix[:,None,:],data.shape).ravel()
    return coo_matrix((data.ravel(),(rows,cols)),shape=(side,side)).tocsr()

def optimize(op,occ,rho,iterations=24):
    ix,wt=remove_indices(occ);side=len(op);r=len(rho)
    base=np.zeros((r,r),complex);step=1.5
    current=base.copy();grads=[];intercepts=[];best=-np.inf;history=[]
    rng=np.random.default_rng(1924);v0=rng.normal(size=side)+1j*rng.normal(size=side)
    for idx in range(iterations):
        f=field_matrix(current,ix,wt,side)
        h=LinearOperator(op.shape,matvec=lambda a:op@a-f@a,dtype=complex)
        values,vecs=eigsh(h,k=min(4,side-2),which="SA",v0=v0,tol=3e-7,maxiter=1800)
        order=np.argsort(values);v0=vecs[:,order[0]]+.002*(rng.normal(size=side)+1j*rng.normal(size=side))
        val=float(values[order[0]]+np.vdot(current,rho).real)
        if val>best:
            best=val;best_w=current.copy()
        history.append(val)
        for j in order:
            v=vecs[:,j];rem=v[ix]*wt
            marg=rem.T@rem.conj()
            grad=rho-marg;grad-=np.trace(grad).real/r*np.eye(r)
            grads.append(grad)
            intercepts.append(float(values[j]+np.vdot(current,rho-grad).real))
        gg=np.array(grads);gc=gg.reshape(len(gg),-1)
        gram=step*(gc@ gc.conj().T).real
        linear=np.array(intercepts)+np.real(gc.conj()@base.ravel())
        def fun(x):return x@linear+.5*x@gram@x,linear+gram@x
        x0=np.zeros(len(gg));x0[np.argmin(linear)]=1
        sol=minimize(fun,x0,jac=True,method="SLSQP",bounds=[(0,1)]*len(gg),
                     constraints=[dict(type="eq",fun=lambda x:x.sum()-1,jac=lambda x:np.ones_like(x))],
                     options={"ftol":2e-10,"maxiter":100})
        current=base+step*np.einsum("a,aij->ij",sol.x,gg)
        current=(current+current.conj().T)/2
        if idx%8==7:
            base=best_w.copy();step*=1.6
    return best_w,history

def run(d,r,k,n,it):
    start=time.perf_counter()
    if r<=4:
        g=wishart(d,r,20261210+d*1000+r)
        rec=np.load(ROOT/f"runs/al-lower/caps-d{d}-r{r}.npz");w=rec["field"]
        tab=json.loads((ROOT/"runs/al-lower/caps-moments.json").read_text())
        nodes=next(x["nodes"] for x in tab if (x["d"],x["r"],x["degree"])==(d,r,k))
    else:
        g,w,*_=law(r);t=json.loads((OUT/"levels.json").read_text())
        nodes=next(x["nodes"] for x in t if x["rank"]==r and x["degree"]==k)
    sp,op,er,occ=native(g,w,nodes)
    for _ in range(k,n):op,er,occ=lift(op,er,occ)
    a=sp.v.conj().T@prepare(g)[0].reshape(d*d,r);rho=a@a.conj().T
    change,h=optimize(op,occ,rho,it);new=w+change;new=(new+new.conj().T)/2
    change=new-w
    indices,weights=remove_indices(occ)
    m=field_matrix(change,indices,weights,len(op))
    # Each entry of the lift sums at most r terms (only the diagonal can
    # repeat); the absolute-valued one-body lift has norm <= || |change| ||.
    err=gamma(64*r+128)*math.sqrt(len(op))*(norm(change)+1)+gamma(16)*(norm(op)+norm(m.data))
    prior=spectral_floor(op,er)
    shifted=op.copy()
    mm=m.tocoo();shifted[mm.row,mm.col]-=mm.data
    after=spectral_floor(shifted,er+err);sp2=Support(g,new)
    def roof(s,a):
        return s.mean-s.mean_error+a["lo"]-s.qerr*(3.1*math.sqrt(d)+1)-2*s.pad
    record=f"field-d{d}-r{r}-k{k}-n{n}.npz"
    np.savez_compressed(OUT/record,field=new)
    return dict(d=d,rank=r,degree=k,N=n,nodes=nodes,record=record,before=roof(sp,prior),
                after=roof(sp2,after),iterations=it,history=h,seconds=time.perf_counter()-start)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("cases",nargs="+",help="d:r:degree:N:iters")
    args=p.parse_args();file=OUT/"refit.json"
    out=json.loads(file.read_text()) if file.exists() else []
    for case in args.cases:
        row=run(*map(int,case.split(":")))
        out=[x for x in out if x["record"]!=row["record"]]+[row]
        file.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
        print(case,row["before"],row["after"],flush=True)

