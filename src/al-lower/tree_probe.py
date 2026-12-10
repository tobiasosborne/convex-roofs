"""What the first reduced-state splits prove on the solver's extracted d=20 field."""
from pathlib import Path
import json
import time
import numpy as np
from atom_checks import read
from benchmark import wishart
from bounds import prepare
from marginals import marginal_price


if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    w,z=read(root/"scratch/al-lower/coder20-atoms.json")
    w=w/w.sum(); z=z/np.linalg.norm(z,axis=1)[:,None]
    d=20; m=z.reshape(-1,d,d)
    u,s,vh=np.linalg.svd(m,full_matrices=False)
    derivative=((u*(-np.log2(np.maximum(s*s,1e-300))*s)[:,None,:])@vh).reshape(len(w),-1)
    target=wishart(d,400,20281610);g,_=prepare(target);g=g.reshape(400,400)
    rho=g@g.conj().T
    mean=(z.T*w)@z.conj()
    raw=np.linalg.solve(mean,((derivative.T*w)@z.conj()).conj().T).conj().T
    field=(raw+raw.conj().T)/2
    field[np.diag_indices_from(field)]=field.diagonal().real
    rows=[]
    for splits in [0,7]:
        start=time.perf_counter()
        floor,rec=marginal_price(field,d,d,splits)
        rows.append(dict(splits=splits,seconds=time.perf_counter()-start,price_floor=floor,
                         candidate=float(np.vdot(rho,field).real+floor),live=rec["live_leaves"]))
    data=dict(field_norm=float(np.linalg.norm(field,2)),unshifted=float(np.vdot(rho,field).real),
              smallest_input_eigenvalue=float(np.linalg.eigvalsh(rho)[0]),rows=rows,
              note="field and trace expectation are numerical proposals; tree price has spectral error allowance")
    (root/"runs/al-lower/tree-probe.json").write_text(json.dumps(data,indent=2)+"\n")
