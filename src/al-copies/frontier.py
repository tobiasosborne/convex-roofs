"""Prepare the finite laws and record atom losses before any bosonic pricing."""
import argparse,json,subprocess,tempfile,time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import solve_sylvester
from common import ROOT,OUT,fixture,Support,prepare
from atom_checks import read
from primal import primal_upper
from bounds import polar
from moment_caps import entropy_coeff

def preparation(r,m=None):
    g=fixture(r);seed=20281210+r;d=20
    with tempfile.TemporaryDirectory(dir=OUT) as tmp:
        inp=Path(tmp)/"draw.json";ens=Path(tmp)/"atoms.json"
        inp.write_text(json.dumps(dict(family="random",d=d,rank=r,parameters=dict(seed=seed))))
        cmd=[str(ROOT/"src/al-fast/target/release/al-fast"),"solve",str(inp),"--threads","1",
             "--tol","1e-6","--starts","1","--m",str(m or 2*r),"--max-iters","200",
             "--no-adaptive-m","--pricing-rounds","1","--pricing-starts","4",
             "--no-chart","--ensemble-out",str(ens)]
        answer=json.loads(subprocess.check_output(cmd,text=True))
        w,physical=read(ens)
    a=prepare(g)[0].reshape(d*d,r)
    proposal=np.linalg.lstsq(a,physical.T*np.sqrt(w),rcond=None)[0]
    frame=polar(proposal)
    sp=Support(g,np.zeros((r,r)))
    atoms=(a@frame).T.copy()
    masses=np.linalg.norm(atoms,axis=1)**2
    rays=atoms/np.sqrt(masses[:,None])
    z=rays@sp.v.conj()
    u,s,v=np.linalg.svd(rays.reshape(-1,d,d))
    spec=s*s
    b=((u*(-s*np.log2(np.maximum(spec,1e-300)))[:,None,:])@v).reshape(-1,d*d)@sp.v.conj()
    rhs=(b.T*masses)@z.conj()
    rho=(z.T*masses)@z.conj()
    field=solve_sylvester(rho,rho,rhs+rhs.conj().T)
    field=(field+field.conj().T)/2
    path=OUT/f"r{r}-law.npz"
    np.savez_compressed(path,frame=frame,field=field)
    return g,z,spec,masses,field,dict(rank=r,seed=seed,atoms=len(frame.T),frame=path.name,
        U=primal_upper(g,frame),solver_cost=answer.get("U"),solver_iterations=answer.get("iterations"))

def scalar_coeff(nodes,d):
    k=len(nodes)*2
    powers=np.arange(1,k+1);x=d*np.asarray(nodes)[:,None]
    rows=np.vstack([x**powers,powers*x**(powers-1)])
    rhs=np.r_[-x[:,0]*np.log2(x[:,0]/d),-np.log2(x[:,0]/d)-1/np.log(2)]
    return np.linalg.solve(rows,rhs)

def atom_table(spec,masses):
    d=spec.shape[1];masses=masses/masses.sum()
    avg=-np.sum(masses[:,None]*spec*np.log2(np.maximum(spec,1e-300)))
    table=[]
    for degree in [2,4,6,8]:
        powers=np.arange(1,degree+1)
        moments=np.einsum("i,ijk->k",masses,(d*spec[:,:,None])**powers)/d
        def loss(logs):
            nodes=np.exp(logs)/d
            if len(nodes)>1 and min(np.diff(np.sort(logs)))<.03:return 1e4
            try:return avg-moments@scalar_coeff(nodes,d)
            except np.linalg.LinAlgError:return 1e4
        if degree==2:
            nodes=np.array([np.sum(masses[:,None]*spec**2)])
        else:
            start=np.log(np.linspace(.3,np.sqrt(d*spec.max()*.92),degree//2)**2)
            result=minimize(loss,start,method="Nelder-Mead",options={"maxiter":1200,"xatol":1e-7,"fatol":1e-10})
            nodes=np.sort(np.exp(result.x))/d
        co=entropy_coeff(nodes)
        atom_loss=avg-np.sum(masses[:,None]*np.polynomial.polynomial.polyval(spec,np.r_[0,co]))
        table.append(dict(degree=degree,nodes=list(nodes),atom_loss=float(atom_loss)))
    return table

def law(r):
    g=fixture(r)
    rec=np.load(OUT/f"r{r}-law.npz");f=rec["frame"];w=rec["field"]
    a=prepare(g)[0].reshape(400,r)@f
    masses=np.linalg.norm(a,axis=0)**2
    rays=(a/np.sqrt(masses)).T
    sp=Support(g,w)
    return g,w,rays@sp.v.conj(),masses,np.linalg.svd(rays.reshape(-1,20,20),compute_uv=False)**2

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--r",type=int,nargs="+",default=[5,6,8,12,16,32,64]);args=p.parse_args()
    file=OUT/"atoms.json";rows=json.loads(file.read_text()) if file.exists() else []
    for r in args.r:
        t=time.perf_counter();g,z,s,m,w,row=preparation(r)
        row["atom_table"]=atom_table(s,m);row["seconds"]=time.perf_counter()-t
        rows=[x for x in rows if x["rank"]!=r]+[row]
        file.write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
        print(r,row["U"],[x["atom_loss"] for x in row["atom_table"]],flush=True)

