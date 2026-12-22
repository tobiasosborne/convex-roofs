"""Question: which test of the gate decides each frontier design, and does the default path of
pricing.py reproduce the frontier table, and to how many decimals?
Reads levels.json, frontier.json and screened.json; computes no endpoint; writes gate.json.
Command: bin/light -- .venv/bin/python -B src/al-copies/gate_report.py [ranks]
Named ranks are recomputed and the other designs kept, so that the work can be split."""
import json,math,sys,time
from common import OUT,Support
from frontier import law
from cuts import native
from pricing import gate_inputs,git
from safeguard import check

WIDTH=.2
# Which program computes the table's row; only pricing.py contains the gate.
PROGRAM={"dense":"pricing.py","packed":"stream.py","cubic":"cubic.py","retuned ppt-bands-hartree_L":"ppt.py, then purity.py"}
def read(name):return json.loads((OUT/(name+".json")).read_text())

def design(r,k,rec):
    start=time.perf_counter()
    g,w,z,masses,spec=law(r);sp=Support(g,w)
    trials,offlaw,cap=gate_inputs(r,sp,w);nodes=rec["nodes"]
    full=check(nodes,spec,masses,trials,WIDTH,offlaw)
    er=native(g,w,nodes)[2]
    return dict(rank=r,degree=k,nodes=nodes,support_ceiling=cap,native_error=er,
                archived_operator_error=rec["levels"][0]["operator_error"],
                arithmetic_ok=bool(er<=WIDTH/4),loss_ok=full["ok"],mean_atom_loss=full["mean_atom_loss"],
                largest_ray_loss=full["largest_ray_loss"],largest_offlaw_loss=full["largest_offlaw_loss"],
                warning=full["warning"],accepted=bool(full["ok"] and er<=WIDTH/4),
                seconds=time.perf_counter()-start)

if __name__=="__main__":
    levels=read("levels");wanted=list(map(int,sys.argv[1:])) or [5,6,8,12,16,32,64]
    old=read("gate")["designs"] if (OUT/"gate.json").exists() else []
    rows=[x for x in old if x["rank"] not in wanted]
    for r,k in [(5,8),(6,8),(8,6),(12,4),(16,4),(32,2),(64,2)]:
        if r not in wanted:continue
        rec=next(x for x in levels if (x["rank"],x["degree"])==(r,k))
        rows.append(design(r,k,rec));print(rows[-1],flush=True)
    rows.sort(key=lambda x:x["rank"])
    done={x["rank"]:x for x in (read("screened")["rows"] if (OUT/"screened.json").exists() else []) if x["width"]==WIDTH}
    table=[]
    for x in read("frontier"):
        s=done.get(x["rank"])
        if s is None:table.append(dict(rank=x["rank"],missing=True));continue
        best=max([y["L"] for y in s["levels"]] or [s["L"]]);w=x["U"]-best
        table.append(dict(rank=x["rank"],case=s["case"],method=s["screen"]["method"],degree=s["degree"] if s["levels"] else None,
            guard=s["screen"]["trials"][-1]["guard"] if s["levels"] else None,L=best,frontier_L=x["L"],
            frontier_method=x["method"],U=x["U"],width=w,relative=w/x["U"],difference=best-x["L"],
            agreeing_decimals=max(0,min(15,math.floor(-math.log10(max(abs(best-x["L"]),1e-15))))),
            reproduces=bool(abs(best-x["L"])<1e-6),warning=s["screen"]["trials"][-1].get("warning") if s["levels"] else None,
            frontier_program=PROGRAM[x["method"]],frontier_program_has_gate=PROGRAM[x["method"]]=="pricing.py"))
    (OUT/"gate.json").write_text(json.dumps(dict(command="src/al-copies/gate_report.py",width=WIDTH,
        commit=git("rev-parse","--short","HEAD"),uncommitted_source=bool(git("status","--porcelain","--","src/al-copies","src/al-lower")),
        designs=rows,default_path=table),indent=2,allow_nan=False)+"\n")
    for t in table:print(t)
