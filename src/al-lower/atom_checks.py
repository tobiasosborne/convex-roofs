"""Numerical loss at the preparation, independent of global pricing. See runs README in node."""
from pathlib import Path
import json
import numpy as np
from marginals import entropy,least_at_purity,tail_minorant,fitted

ROOT=Path(__file__).resolve().parents[2]


def read(path):
    if path.suffix==".npz":
        with np.load(path) as a:
            return a["w"],a["V"]
    a=json.loads(path.read_text())
    v=np.array([row["vector"] for row in a])
    return np.array([row["weight"] for row in a]),v[:,:,0]+1j*v[:,:,1]


def measure(w,v):
    w=w/w.sum()
    d=int(np.sqrt(v.shape[1]))
    a=(v/np.linalg.norm(v,axis=1)[:,None]).reshape(-1,d,d)
    rho=a@a.conj().transpose(0,2,1)
    p=np.maximum(0,np.linalg.eigvalsh(rho))
    s=p[:,-1]; q=(p*p).sum(axis=1)
    cost=entropy(p)
    flat=rho.reshape(len(w),-1)
    gram=(flat@flat.conj().T).real
    dist=np.maximum(0,q[:,None]+q-2*gram)
    centres=[int(w.argmax())]; near=dist[centres[0]].copy()
    out={"atoms":len(w),"U":float(w@cost),"top":float(w@s),"purity":float(w@q),
         "loss_purity":float(w@(cost-least_at_purity(q,d))),
         "loss_top_tail":float(w@(cost-tail_minorant(s,q))),"reference_groups":{}}
    for k in [1,2,4,8]:
        if k>=d:
            continue
        tail=p[:,:-k]; mass=tail.sum(axis=1)
        qtail=(tail**2).sum(axis=1)/np.maximum(mass**2,1e-300)
        lower=entropy(p[:,-k:])-mass*np.log2(np.maximum(1e-300,mass*qtail))
        out[f'loss_keep_{k}']=float(w@(cost-lower))
    for size in [1,4,16,64,len(w)]:
        if size>len(w):
            continue
        while len(centres)<size:
            j=int(np.argmax(near))
            if near[j]<=1e-14:
                break
            centres.append(j)
            near=np.minimum(near,dist[j])
        groups=np.argmin(dist[centres],axis=0)
        loss={k:0. for k in ("muse","gibbs_chi","regional")}
        for j in np.unique(groups):
            mask=groups==j
            wg=w[mask]
            centre=np.einsum("i,ijk->jk",wg/wg.sum(),rho[mask])
            # Choose a common, fitted positive reference for each assigned group.
            best={k:np.inf for k in loss}
            for shrink in [1e-9,.005,.05,.25,.5,.9,1.]:
                t=(1-shrink)*centre+shrink*np.eye(d)/d
                vals=fitted(rho[mask],t)
                for k in loss:
                    best[k]=min(best[k],float(wg@(cost[mask]-vals[k])))
            for k in loss:
                loss[k]+=best[k]
        out["reference_groups"][str(size)]=loss
    return out


if __name__=="__main__":
    files={f"lab-{name}":ROOT/f"scratch/al-race/upper/{name}/ensemble.npz"
           for name in ["random-d5-r25","random-d10-r100","random-d10-r8"]}
    files["coder-random-d20-r400"]=ROOT/"scratch/al-lower/coder20-atoms.json"
    files["coder-random-d20-expanded"]=ROOT/"scratch/al-lower/coder20-expanded.json"
    out={k:measure(*read(path)) for k,path in files.items() if path.exists()}
    (ROOT/"runs/al-lower/atom-loss.json").write_text(json.dumps(out,indent=2)+"\n")
