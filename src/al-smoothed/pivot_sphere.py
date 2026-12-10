"""Basis changes on two nondegenerate qubit quadratics, counted by lower-facet intersections."""
from pathlib import Path
import json
import numpy as np
from scipy.spatial import ConvexHull


def count(points,cost):
    h=ConvexHull(np.column_stack([points,cost]))
    facets=h.simplices[h.equations[:,-2]<-1e-12]
    systems=np.concatenate([points[facets].transpose(0,2,1),np.ones((len(facets),1,4))],axis=1)
    inv=np.linalg.inv(systems)
    a=inv[:,:,3];b=inv[:,:,0]
    with np.errstate(divide="ignore",invalid="ignore"):
        t=-a/b
    lo=np.maximum(-.5,np.where(b>0,t,-np.inf).max(axis=1))
    hi=np.minimum(.5,np.where(b<0,t,np.inf).min(axis=1))
    return max(0,int(np.sum(hi>lo+1e-10))-1)


if __name__=="__main__":
    rng=np.random.default_rng(815);data={}
    for m in [64,128,256,512,1024]:
        vals=[]
        for _ in range(24):
            p=rng.normal(size=(m,3));p/=np.linalg.norm(p,axis=1)[:,None]
            x,y,z=p.T
            vals.append([count(p,x*x+y*y/2),count(p,y*y/2+z*z)])
        data[m]={"draws":24,"moving_fixed_mean":np.mean(vals,axis=0).tolist(),
                 "standard_error":(np.std(vals,axis=0,ddof=1)/np.sqrt(len(vals))).tolist()}
    path=Path(__file__).resolve().parents[2]/"runs/al-smoothed/pivot-sphere.json"
    path.write_text(json.dumps(data,indent=2)+"\n")
