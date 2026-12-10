"""Reproduce the nine support-cap intervals, one draw at a time under bin/light."""
import argparse
import json
from hashlib import sha256
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy.optimize import linprog,minimize
from benchmark import wishart
from primal import primal_upper
from support_caps import Support,price

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/"runs/al-lower"
def basis(r):
    h=[np.eye(r)[i,:,None]@np.eye(r)[i,None,:] for i in range(r)]
    for i in range(r):
        for j in range(i):
            a=np.zeros((r,r),complex);a[i,j]=1
            h.extend([a+a.conj().T,1j*(a-a.conj().T)])
    return np.asarray(h)

def fit(g,seed,rounds=10):
    """Finite master with continuous trial cuts. It supplies proposals only."""
    d,_,r=g.shape
    sp=Support(g,np.zeros((r,r)))
    v=sp.v
    a=g.reshape(d*d,r)/np.linalg.norm(g)
    t=v.conj().T@a
    rho=t@t.conj().T
    h=basis(r)
    rhs=np.einsum("aij,ji->a",h,rho).real
    rng=np.random.default_rng(seed)
    rays=rng.normal(size=(500,r))+1j*rng.normal(size=(500,r))
    rays=np.concatenate([np.linalg.eigh(rho)[1].T,rays/np.linalg.norm(rays,axis=1)[:,None]])
    def cost(z):
        s=np.linalg.svd((z@v.T).reshape(-1,d,d),compute_uv=False)**2
        return -np.sum(s*np.log2(np.maximum(s,1e-300)),axis=1)
    f=cost(rays)
    for k in range(rounds+1):
        mom=np.einsum("ni,aij,nj->an",rays.conj(),h,rays,optimize=True).real
        lp=linprog(f,A_eq=mom,b_eq=rhs,bounds=(0,None),method="highs",
                   options={"primal_feasibility_tolerance":1e-9,"dual_feasibility_tolerance":1e-9})
        if not lp.success:raise RuntimeError(lp.message)
        w=np.einsum("a,aij->ij",lp.eqlin.marginals,h)
        active=lp.x>1e-10
        cols=rays[active].T*np.sqrt(lp.x[active])
        frame=np.linalg.solve(t,cols)
        if k==rounds:break
        def fun(x):
            z=x[:r]+1j*x[r:]; length=np.linalg.norm(z);z/=length
            u,s,vh=np.linalg.svd((v@z).reshape(d,d),full_matrices=False)
            logs=-np.log2(np.maximum(s*s,1e-300))
            val=logs@(s*s)-np.vdot(z,w@z).real
            b=v.conj().T@((u*(s*logs))@vh).ravel()-w@z-val*z
            return val,2*np.r_[b.real,b.imag]/length
        new=[]
        for z in np.concatenate([rays[active],rays[rng.choice(len(rays),4)]]):
            sol=minimize(fun,np.r_[z.real,z.imag],jac=True,method="L-BFGS-B",
                         options={"maxiter":40,"ftol":1e-13})
            v0=sol.x[:r]+1j*sol.x[r:];v0/=np.linalg.norm(v0)
            if all(abs(np.vdot(v0,b))<1-1e-11 for b in new):new.append(v0)
        if not new:break
        rays=np.vstack([rays,new]);f=np.r_[f,cost(np.array(new))]
    return w,frame

def run(d,r,limit,replay):
    seed=20261210+d*1000+r;g=wishart(d,r,seed)
    file=OUT/f"caps-d{d}-r{r}.npz";start=perf_counter()
    if replay:
        with np.load(file) as rec:w,frame=rec["field"],rec["frame"]
    else:
        w,frame=fit(g,seed)
        np.savez_compressed(file,field=w,frame=frame)
    upper=primal_upper(g,frame)
    prep_seconds=perf_counter()-start
    basis0=Support(g,w).v
    atoms=(basis0.conj().T@g.reshape(d*d,r)@frame).T
    result=price(g,w,target=upper-.04999,max_leaves=limit,anchors=atoms)
    result.pop("ray")
    return dict(d=d,r=r,seed=seed,factor_sha256=sha256(np.ascontiguousarray(g).tobytes()).hexdigest(),
                U=upper,width=upper-result["L"],proposal_and_upper_seconds=prep_seconds,
                record=file.name,split_budget=limit-r,**result)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--limit",type=int,default=20000)
    p.add_argument("--replay",action="store_true")
    p.add_argument("--d",type=int,nargs="+",default=[5,10,20])
    p.add_argument("--r",type=int,nargs="+",default=[2,3,4])
    args=p.parse_args()
    file=OUT/"support-caps.json"
    old=json.loads(file.read_text()) if file.exists() else []
    for r in args.r:
        for d in args.d:
            row=run(d,r,args.limit,args.replay)
            old=[x for x in old if (x["r"],x["d"])!=(r,d)]+[row]
            file.write_text(json.dumps(old,indent=2,allow_nan=False)+"\n")
            print(d,r,row["L"],row["U"],row["splits"],row["seconds"],flush=True)

