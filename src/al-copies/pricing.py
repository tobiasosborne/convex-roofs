"""Price one law by a trace polynomial. The option --cases uses rank:degree:comma-separated copy orders.
By default a design passes the gate of safeguard.py first, and the result goes to screened.json.
With --archived the historical proposal is replayed without the gate, into levels.json."""
import argparse,json,subprocess,time
import numpy as np
from common import OUT,ROOT,Support
from frontier import law
from operators import lift,spectral_floor
from cuts import native
from moment_caps import entropy_coeff
from moment_benchmark import propose

def gate_inputs(r,sp,w):
    """Spectra of the 16 lowest-price trial rays, and the synthetic spectra under the support ceiling."""
    from safeguard import stress
    from cubic import ceiling
    samples=trial_rays(r,128,92583)
    trial=np.linalg.svd((samples@sp.v.T).reshape(-1,20,20),compute_uv=False)**2
    scores=-(trial*np.log2(np.maximum(trial,1e-300))).sum(axis=1)-np.sum(samples.conj()*(samples@w.T),axis=1).real
    cap=min(1.,ceiling(sp.v,20)+4*sp.qerr)
    pool=stress(20);pool=pool[pool.max(axis=1)<=cap]
    extra=np.stack([np.r_[p,np.full(19,(1-p)/19)] for p in np.linspace(.05,max(.05,cap),5)])
    return trial[np.argsort(scores)[:16]],np.vstack([pool,extra]),cap

def run(r,degree,orders,width=.2):
    if min(orders)<degree:raise ValueError("a copy order below the degree prices a truncated polynomial")
    start=time.perf_counter()
    g,w,z,masses,spec=law(r);sp=Support(g,w)
    if degree==2:
        nodes=[float(np.sum(masses[:,None]*spec**2)/masses.sum())]
    else:
        nodes=propose(sp,degree//2,z,20281210+r).tolist()
    selection=None;built=None
    if width is not None:
        from safeguard import select
        from portfolio import subspace
        trials,offlaw,_=gate_inputs(r,sp,w)
        def native_error(ns):
            nonlocal built
            built=None;built=native(g,w,ns)
            return built[2]
        selection=select(spec,masses,trials,nodes,width,native_error,offlaw)
        if selection["nodes"] is None:
            return dict(rank=r,degree=degree,screen=selection,L=subspace(g),levels=[],seconds=time.perf_counter()-start)
        nodes=selection["nodes"]
    co=entropy_coeff(nodes);k=len(co)
    atom_pol=np.sum(np.polynomial.polynomial.polyval(spec,np.r_[0,co]),axis=1)
    atom_ent=-np.sum(spec*np.log2(np.maximum(spec,1e-300)),axis=1)
    loss=float((atom_ent-atom_pol)@masses/masses.sum())
    # Every explicit ray gives an upper price. Extra optimization is purely diagnostic.
    sample=np.r_[z,trial_rays(r,2000,881)]
    s=np.linalg.svd((sample@sp.v.T).reshape(-1,20,20),compute_uv=False)**2
    field=np.sum(sample.conj()*(sample@w.T),axis=1).real
    trial_pol=float(np.min(np.sum(np.polynomial.polynomial.polyval(s,np.r_[0,co]),axis=1)-field))
    trial_ent=float(np.min(-np.sum(s*np.log2(np.maximum(s,1e-300)),axis=1)-field))
    _,op,er,occ=built or native(g,w,nodes)
    built=None;ans=[]
    for n in range(k,max(orders)+1):
        if n in orders:
            floor=spectral_floor(op,er)
            L=sp.mean-sp.mean_error+floor["lo"]-sp.qerr*(10*np.sqrt(20)+10)-2*sp.pad
            ans.append(dict(level=n,side=len(op),L=max(0.,float(L)),**floor))
        if n<max(orders):op,er,occ=lift(op,er,occ)
    return dict(rank=r,degree=k,screen=selection,nodes=nodes,loss=loss,trial_pol=trial_pol,trial_entropy=trial_ent,
                trace=sp.mean,levels=ans,seconds=time.perf_counter()-start)

def trial_rays(r,n,seed):
    rng=np.random.default_rng(seed);z=rng.normal(size=(n,r))+1j*rng.normal(size=(n,r))
    return z/np.linalg.norm(z,axis=1)[:,None]

def git(*a):
    return subprocess.run(["git","--no-optional-locks",*a],cwd=ROOT,capture_output=True,text=True,check=True).stdout.strip()

def screened(cases,width):
    """One entry per requested case, with what was asked, the gate's record and the code version."""
    file=OUT/"screened.json";rows=json.loads(file.read_text())["rows"] if file.exists() else []
    for case in cases:
        r,k,ns=case.split(":");x=run(int(r),int(k),list(map(int,ns.split(","))),width)
        x=dict(case=case,width=width,commit=git("rev-parse","--short","HEAD"),
               uncommitted_source=bool(git("status","--porcelain","--","src/al-copies","src/al-lower")),**x)
        rows=[o for o in rows if (o["case"],o["width"])!=(case,width)]+[x]
        file.write_text(json.dumps(dict(command="src/al-copies/pricing.py --width W --cases CASE",d=20,
            law_seed="20281210+rank",node_seed="20281210+rank",trial_ray_seed=92583,rows=rows),indent=2,allow_nan=False)+"\n")
        print(case,x["screen"]["method"],x["degree"],[y["L"] for y in x["levels"]] or x["L"],x["seconds"],flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cases",nargs="+",default=["5:6:6,10","6:6:6,9","8:4:4,6","12:4:4","16:4:4","32:2:2","64:2:2"])
    p.add_argument("--archived",action="store_true",help="replay the fixed historical proposal");p.add_argument("--width",type=float,default=.2);args=p.parse_args()
    if not args.archived:
        screened(args.cases,args.width);raise SystemExit
    file=OUT/"levels.json";out=json.loads(file.read_text()) if file.exists() else []
    for case in args.cases:
        r,k,ns=case.split(":");row=run(int(r),int(k),list(map(int,ns.split(","))),None)
        out=[o for o in out if (o["rank"],o["degree"],[a["level"] for a in o["levels"]])!=(int(r),int(k),[a["level"] for a in row["levels"]])]+[row]
        file.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
        print(case,[x["L"] for x in row["levels"]],row["seconds"],flush=True)

