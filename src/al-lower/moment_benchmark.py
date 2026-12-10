"""Propose entropy interpolation nodes, validate their global price on the rank-four fixtures."""
import argparse,json,time
import numpy as np
from scipy.optimize import minimize
from cap_benchmark import OUT
from benchmark import wishart
from support_caps import Support
from moment_caps import moment_price

def propose(sp,k,atoms,seed):
    rng=np.random.default_rng(seed);r,d=sp.r,sp.d
    z=rng.normal(size=(5000,r))+1j*rng.normal(size=(5000,r))
    z=np.vstack([atoms/np.linalg.norm(atoms,axis=1)[:,None],z/np.linalg.norm(z,axis=1)[:,None]])
    def features(zz):
        xs=d*np.linalg.svd((zz@sp.v.T).reshape(-1,d,d),compute_uv=False)**2
        return np.stack([np.sum(xs**j,axis=1)/d for j in range(1,2*k+1)],axis=1)
    def coeff(nodes):
        powers=np.arange(1,2*k+1)
        x=np.exp(nodes)[:,None]
        rows=np.vstack([x**powers,powers*x**(powers-1)])
        rhs=np.r_[-x[:,0]*np.log2(x[:,0]/d),-np.log2(x[:,0]/d)-1/np.log(2)]
        if np.min(np.diff(np.sort(nodes)))<.02:raise ArithmeticError("coincident nodes")
        return np.linalg.solve(rows,rhs)
    init=np.log(np.linspace(.25,2,k)**2)
    for it in range(3):
        mom=features(z);field=np.sum(z.conj()*(z@sp.w.T),axis=1).real
        def penalty(x):
            try:return -float(np.min(mom@coeff(x)-field))
            except (ArithmeticError,np.linalg.LinAlgError):return 1e5
        fit=minimize(penalty,init,method="Nelder-Mead",options={"maxiter":700,"xatol":1e-5,"fatol":1e-6})
        init=np.sort(fit.x);cf=coeff(init)
        if it==2:break
        def fun(x):
            ray=x[:r]+1j*x[r:];length=np.linalg.norm(ray);ray/=length
            u,s,vh=np.linalg.svd((sp.v@ray).reshape(d,d))
            xs=d*s*s
            val=sum(c*np.sum(xs**j)/d for j,c in enumerate(cf,1))-np.vdot(ray,sp.w@ray).real
            deriv=sum(c*j*xs**(j-1) for j,c in enumerate(cf,1))
            b=sp.v.conj().T@((u*(s*deriv))@vh).ravel()-sp.w@ray
            b-=ray*np.vdot(ray,b).real
            return val,2*np.r_[b.real,b.imag]/length
        cuts=[]
        for i in np.r_[np.argsort(mom@cf-field)[:15],rng.integers(len(z),size=10)]:
            v=z[i]
            sol=minimize(fun,np.r_[v.real,v.imag],jac=True,method="L-BFGS-B",options={"maxiter":45})
            v=sol.x[:r]+1j*sol.x[r:];cuts.append(v/np.linalg.norm(v))
        z=np.vstack([z,cuts])
    return np.exp(init)/d

def replay_roots():
    from primal import primal_upper
    from support_caps import price
    rows=json.loads((OUT/"caps-moments.json").read_text())
    out=[]
    for row in rows:
        if row["degree"]!=8:continue
        d,r=row["d"],row["r"];seed=20261210+d*1000+r
        g=wishart(d,r,seed)
        with np.load(OUT/f"caps-d{d}-r{r}.npz") as rec:
            w,frame=rec["field"],rec["frame"]
        upper=primal_upper(g,frame);start=time.perf_counter()
        ans=price(g,w,target=upper-.05,max_leaves=r,polynomial={"nodes":row["nodes"],"orders":[14]})
        assert ans["L"]<=upper and upper-ans["L"]<=.05
        out.append(dict(d=d,r=r,seed=seed,L=ans["L"],U=upper,width=upper-ans["L"],
                        splits=ans["splits"],price_lower=ans["price_lower"],seconds=time.perf_counter()-start))
    (OUT/"caps-root-replay.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--r",type=int,default=4);p.add_argument("--d",nargs="+",type=int,default=[20,10,5])
    p.add_argument("--degrees",nargs="+",type=int,default=[4,6,8])
    p.add_argument("--root-replay",action="store_true")
    args=p.parse_args();r=args.r
    if args.root_replay:
        replay_roots()
        raise SystemExit(0)
    file=OUT/"caps-moments.json";out=json.loads(file.read_text()) if file.exists() else []
    for d in args.d:
        seed=20261210+d*1000+r
        g=wishart(d,r,seed)
        with np.load(OUT/f"caps-d{d}-r{r}.npz") as f:w,frame=f["field"],f["frame"]
        sp=Support(g,w);atoms=(sp.v.conj().T@g.reshape(d*d,r)@frame).T
        for degree in args.degrees:
            start=time.perf_counter();nodes=propose(sp,degree//2,atoms,seed)
            levels=moment_price(g,w,nodes,sorted(set([degree,10,14])))
            row=dict(d=d,r=r,degree=degree,nodes=list(nodes),levels=levels,seconds=time.perf_counter()-start)
            out=[x for x in out if (x["d"],x["r"],x["degree"])!=(d,r,degree)]+[row]
            file.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
            print(d,degree,nodes,[(x["L"],x["symbol_error"]) for x in levels],flush=True)

