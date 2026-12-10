"""What fraction of the coder's gap is closed on the same Wishart draws?
Command: bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python src/al-lower/benchmark.py
The upper values are comparator data from al-fast, not re-certified here.
"""
import json
import math
import subprocess
import time
from pathlib import Path
import numpy as np
from bounds import search, prepare, density, aligned, conditional, spectral_norm_bounds, polar
from portfolio import ppt_log, two_copy, target_field, subspace

ROOT=Path(__file__).resolve().parents[2]
MASK=2**64-1


def wishart(d,r,seed):
    # The Rust fixture uses xoshiro256++ with splitmix seeding, column-major.
    s=[]
    for _ in range(4):
        seed=(seed+0x9e3779b97f4a7c15)&MASK
        z=seed
        z=((z^(z>>30))*0xbf58476d1ce4e5b9)&MASK
        z=((z^(z>>27))*0x94d049bb133111eb)&MASK
        s.append(z^(z>>31))
    def rot(x,k):
        return ((x<<k)|(x>>(64-k)))&MASK
    def uniform():
        out=(rot((s[0]+s[3])&MASK,23)+s[0])&MASK
        t=(s[1]<<17)&MASK
        s[2]^=s[0]; s[3]^=s[1]; s[1]^=s[2]; s[0]^=s[3]; s[2]^=t; s[3]=rot(s[3],45)
        return ((out>>11)+.5)*2**-53
    a=np.empty((d*d,r),complex,order="F")
    for j in range(r):
        for i in range(d*d):
            mag=math.sqrt(-math.log(uniform())); theta=math.tau*uniform()
            a[i,j]=complex(mag*math.cos(theta),mag*math.sin(theta))
    return a.reshape(d,d,r)


def rotated(d,family,parameter,seed):
    rng=np.random.default_rng(seed)
    def unitary():
        z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        return np.linalg.qr(z)[0]
    a,b=unitary(),unitary()
    n=d*d
    if family=="isotropic":
        phi=(a@b.T).ravel()/math.sqrt(d)
        other=(1-parameter)/(n-1)
        root=math.sqrt(other)*np.eye(n)+(math.sqrt(parameter)-math.sqrt(other))*np.outer(phi,phi.conj())
    else:
        left=np.kron(a,b)
        swap=left.reshape(n,d,d).swapaxes(1,2).reshape(n,n) @ left.conj().T
        plus=math.sqrt((1+parameter)/(d*(d+1)))
        minus=math.sqrt((1-parameter)/(d*(d-1)))
        root=(plus+minus)/2*np.eye(n)+(plus-minus)/2*swap
    return root.reshape(d,d,n)


def measure(g,scope):
    ans={}; times={}
    def timed(name,fn):
        start=time.perf_counter();val=fn()
        times[name]=time.perf_counter()-start
        if isinstance(val,dict):
            ans.update(val)
        else:
            ans[name]=float(val)
    d,_,r=g.shape
    timed("axis_norms_blocks",lambda:search(g,tries=2))
    if scope=="random":
        timed("ppt_log",lambda:ppt_log(g,steps=6 if r==d*d else 1))
        if r<d*d:
            timed("subspace",lambda:subspace(g))
        if r*(r+1)//2<=650:
            timed("two_copy",lambda:two_copy(g))
        timed("target",lambda:target_field(g,g[:,:,0]))
    return ans,times


def main():
    directory=ROOT/"runs/al-lower"
    random_rows=json.loads((ROOT/"runs/al-fast/random_ladder.json").read_text())["cases"]
    formula=json.loads((ROOT/"runs/al-fast/formula_ladder.json").read_text())["cases"]
    result={"command":__doc__.splitlines()[1], "base_revision":subprocess.check_output(
        ["git","-C",str(ROOT),"rev-parse","HEAD"],text=True).strip(),"cases":[]}
    def save(row):
        result["cases"].append(row)
        path=directory/"bench.json"
        tmp=path.with_suffix(".tmp")
        tmp.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        tmp.replace(path)
        print(row["case"],max(row["bounds"].values()),flush=True)
    for row in sorted(random_rows,key=lambda row:(row["d"]!=20 or row["rank"]!=400,row["d"],row["rank"])):
        d,r=row["d"],row["rank"]
        if not (d==20 and (r<=64 or r==400) or d in (3,5,10) and r==d*d):
            continue
        seed=20261210+d*1000+r
        g=wishart(d,r,seed)
        s=np.linalg.svd(g.reshape(d*d,r),compute_uv=False)
        smallest=float(s[-1]**2/(s@s))
        if abs(smallest-row["lambda_min"])>2e-11:
            raise RuntimeError("Wishart reproduction failed")
        bounds,times=measure(g,"random")
        save(dict(case=f"wishart-{d}-{r}",d=d,r=r,seed=seed,lambda_min=smallest,
                  U=row["U"],prior_L=row["L_proved"],bounds=bounds,seconds=times))
    for d in [3,5,10,20]:
        for family,key,param,label in [("isotropic","fidelity","2/3",2/3),
                                      ("Werner","swap_mean","-3/5",-.6)]:
            row=next(x for x in formula if x["d"]==d and x["family"]==family and x["parameters"][key]==param)
            seed=51223+d
            g=rotated(d,family,label,seed)
            bounds,times=measure(g,"rotated")
            save(dict(case=f"rotated-{family}-{d}",d=d,r=d*d,seed=seed,U=row["U"],
                      exact=row["exact"],prior_L=max(bounds["conditional"],bounds["unaligned_iso"],
                      bounds["unaligned_werner"]),bounds=bounds,seconds=times))


if __name__=="__main__":
    main()
