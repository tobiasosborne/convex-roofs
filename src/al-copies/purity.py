"""Retune a degree-two entropy comparison after the purity floor has been priced.
All polynomial, finite-copy or Hartree certificates can supply the purity cap.
"""
import json,numpy as np
from common import OUT,Support
from frontier import law
from moment_caps import entropy_coeff
from bounds import iv,low,high

def retune(lower,nodes,qerr):
    a,b=entropy_coeff(nodes)
    if len(nodes)!=1 or not b<0:raise ValueError("one positive interpolation node required")
    # Recover the guarantee on E[a*tr(sigma)+b*tr(sigma^2)] for exact
    # normalized support rays from the reported untruncated lower endpoint.
    scale=iv.mpf("1.01")
    lip=2*abs(iv.mpf(a))*scale+4*abs(iv.mpf(b))*scale**3
    cap=high((iv.mpf(a)-float(lower)+lip*float(qerr))/(-iv.mpf(b)))
    if cap<=0:raise ArithmeticError("inconsistent purity cap")
    return cap,low(-iv.ln(min(1.,cap))/iv.ln(2))

if __name__=="__main__":
    def read(name):return json.loads((OUT/(name+".json")).read_text())
    levels=read("levels");raw=[]
    for r in [32,64]:
        g,w,*_=law(r);sp=Support(g,w)
        candidates={}
        ns=next(x["nodes"] for x in levels if x["rank"]==r and x["degree"]==2)
        for x in levels:
            if x["rank"]==r and x["degree"]==2:
                for v in x["levels"]:candidates["dense-N"+str(v["level"])]=v["L"]
        for file,key in [("refit","after"),("compressed","L"),("ppt-bands","hartree_L"),("ppt-bands","large_L")]:
            for x in read(file):
                if x["rank"]==r and x["degree"]==2:candidates[file+"-"+key]=x[key]
        for name,val in candidates.items():
            cap,L=retune(val,ns,sp.qerr)
            raw.append(dict(rank=r,source=name,prior=val,purity_cap=cap,L=L))
        print(r,max(x["L"] for x in raw if x["rank"]==r),flush=True)
    (OUT/"retuned.json").write_text(json.dumps(raw,indent=2,allow_nan=False)+"\n")

