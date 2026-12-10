"""Collect verified endpoints for the seven named draws. No numerical trial floors enter."""
import json,os,tempfile
from common import OUT,ROOT

def read(name):return json.loads((OUT/(name+".json")).read_text())

def collect():
    best={}
    def add(r,L,method,k,N):
        if r not in best or L>best[r]["L"]:
            best[r]=dict(rank=r,L=L,method=method,degree=k,N=N)
    for x in read("levels"):
        for y in x["levels"]:add(x["rank"],y["L"],"dense",x["degree"],y["level"])
    for x in read("stream"):add(x["rank"],x["L"],"packed",x["degree"],x["N"])
    for x in read("compressed"):add(x["rank"],x["L"],"compressed band",x["degree"],x["N"])
    for x in read("caps"):add(x["rank"],x["L"],"two caps",x["degree"],x["N"])
    for x in read("refit"):add(x["rank"],x["after"],"field refit",x["degree"],x["N"])
    for x in read("ppt-bands"):
        add(x["rank"],x["hartree_L"],"PPT band",x["degree"],x["degree"])
        add(x["rank"],x["large_L"],"finite band",x["degree"],x["large_N"])
    for x in read("cubic"):add(x["rank"],x["L"],"cubic",3,3)
    for x in read("retuned"):
        source=x["source"];n=int(source.removeprefix("dense-N")) if source.startswith("dense-N") else 2
        add(x["rank"],x["L"],"retuned "+source,2,n)
    old=json.loads((ROOT/"runs/al-lower/extra.json").read_text())["boson64"]
    add(64,old["value"],"previous purity",2,2)
    result=[]
    for x in sorted(read("atoms"),key=lambda a:a["rank"]):
        y=best[x["rank"]].copy();w=x["U"]-y["L"]
        y.update(U=x["U"],width=w,relative=w/x["U"],seed=x["seed"],frame=x["frame"],
                 classification=("gold" if w<=max(.05,.02*x["U"]) else "silver" if w<=max(.2,.1*x["U"]) else "wider"))
        result.append(y)
    return result

def plot(rows):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    rank=np.array([v["rank"] for v in rows]);width=np.array([v["width"] for v in rows])
    U=np.array([v["U"] for v in rows]);q=read("quadrature")["frontier"]
    fig,ax=plt.subplots(figsize=(7.1,3.8),layout="constrained")
    off=np.arange(len(rank))
    ax.plot(off,width,"o-",color="#26252d",label="Validated width",linewidth=2,zorder=4)
    for k,color in zip((2,4,6,8),("#ae5733","#99742c","#3a8292","#51669b")):
        loss=[next(t["atom_loss"] for t in q if t["rank"]==r and t["degree"]==k) for r in rank]
        ax.plot(off,loss,".-",color=color,label=f"Atom loss, degree {k}",linewidth=1)
    ax.plot(off,np.maximum(.05,U*.02),"--",color="#888888",label="Gold threshold")
    ax.set_xticks(off,rank);ax.set_xlabel("Support rank (one draw per rank)")
    ax.set_ylabel("Bits, logarithmic scale");ax.set_yscale("log")
    ax.spines[["top","right"]].set_visible(False)
    ax.legend(ncol=2,fontsize=8,frameon=False)
    fig.savefig(OUT/"frontier.png",dpi=180);plt.close(fig)

if __name__=="__main__":
    rows=collect();(OUT/"frontier.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
    pure=read("white-noise")["rows"];local=read("local-noise");fitted=read("noise-fit");mixed=read("mixed-upper")
    combined=[]
    for j,(p,q,m) in enumerate(zip(pure,local,mixed)):
        if len({p["noise"],q["noise"],m["noise"]})!=1:raise ValueError("noise levels must match")
        candidates=[(p["L"],"white-noise.json",j),(q["L"],"local-noise.json",j)]
        for i,x in enumerate(fitted):
            if x["noises"][j]!=p["noise"]:raise ValueError("field evaluated on the wrong noise level")
            candidates.append((x["L"][j],"noise-fit.json",i))
        for i,x in enumerate(read("noise-refined")):
            candidates.append((x["L"][j],"noise-refined.json",i))
        lower,winner,index=max(candidates)
        upper,upperfile=min((p["U"],"white-noise.json"),(m["U"],"mixed-upper.json"))
        combined.append(dict(noise=p["noise"],L=lower,U=upper,width=upper-lower,
                             lower_record=winner,lower_index=index,upper_record=upperfile))
    (OUT/"fullrank.json").write_text(json.dumps(combined,indent=2,allow_nan=False)+"\n")
    with tempfile.TemporaryDirectory(dir=OUT) as work:
        os.environ["MPLCONFIGDIR"]=work
        plot(rows)
    for r in rows:print(r["rank"],r["L"],r["U"],r["width"],r["method"],flush=True)

