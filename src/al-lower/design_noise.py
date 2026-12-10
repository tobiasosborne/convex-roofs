"""Near-symmetry transfer on full-rank d=20 inputs, with both axes and parameters fitted blind."""
import json
from pathlib import Path
import numpy as np
from bounds import density,prepare
from benchmark import rotated,wishart
from design import fit,certificate


if __name__=="__main__":
    root=Path(__file__).resolve().parents[2];out=[]
    d=20;n=d*d;r=400
    noise,_=density(*prepare(wishart(d,r,20281610)))
    for family,param in [("Werner",-.6),("isotropic",2/3)]:
        base,_=density(*prepare(rotated(d,family,param,51243)))
        scale=float(np.abs(np.linalg.eigvalsh(base-noise)).sum()/2)
        for t in [.001,.01,.1]:
            fraction=t/scale
            rho=(1-fraction)*base+fraction*noise
            s,v=np.linalg.eigh(rho)
            g=((v*np.sqrt(s))@v.conj().T).reshape(d,d,n)
            fitted,axis=fit(g,family)
            interval=certificate(g,family,fitted,axis)
            out.append(dict(d=d,family=family,target_half_trace_distance=t,
                            mixture_fraction=fraction,template_parameter=fitted,
                            width=interval["U"]-interval["L"],**interval))
    (root/"runs/al-lower/design-noise.json").write_text(json.dumps(out,indent=2)+"\n")
