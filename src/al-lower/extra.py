"""Reproduce the three additional portfolio timings on the coder's seeds."""
from pathlib import Path
import json
import time
from benchmark import wishart
from portfolio import ppt_log,two_copy,ppt_relative_entropy_ceiling
from prices import schmidt_resolvent

if __name__=="__main__":
    root=Path(__file__).resolve().parents[2]
    result={}
    for name,r,method in [("log-36",400,lambda g:ppt_log(g,36)),("resolvent",400,schmidt_resolvent),
                          ("PPT_family_ceiling",400,ppt_relative_entropy_ceiling),
                          ("boson64",64,lambda g:two_copy(g,max_symmetric=2080))]:
        g=wishart(20,r,20261210+20000+r)
        start=time.perf_counter(); v=method(g)
        result[name]=dict(value=v,seconds=time.perf_counter()-start,d=20,rank=r)
    (root/"runs/al-lower/extra.json").write_text(json.dumps(result,indent=2)+"\n")
