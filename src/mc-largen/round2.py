"""What do the review comparisons and the exact Weyl collision test give?
From the repository root: bin/light -- .venv/bin/python -B src/mc-largen/round2.py
Reads the reviewer's previously completed SDP and spectral runs, without re-solving them.
"""
from collections import Counter
import json
import math
from pathlib import Path
import sys
import numpy as np
from checks import limits

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT / "runs/mc-largen"


def entropy(counts):
    total = sum(counts)
    return sum(c*math.log2(total/c) for c in counts if c)/total


def weyl_counts(q, points):
    """Use only occupied secant directions; all others have entropy log2(n)."""
    if len(set(points)) != len(points):
        raise ValueError("the Weyl labels must be distinct")
    directions = set()
    differences = Counter()
    for x, y in points:
        for xx, yy in points:
            a,b = (x-xx)%q, (y-yy)%q
            differences[a,b] += 1
            if a or b:
                directions.add(None if a == 0 else b*pow(a, -1, q)%q)
    smallest = math.log2(len(points))
    for slope in directions:
        bins = Counter(x if slope is None else (y-slope*x)%q for x,y in points)
        smallest = min(smallest, entropy(bins.values()))
    bell = entropy(differences.values())
    return dict(lines_hit=len(directions), bell_entropy=bell, stabiliser_min=smallest,
                stabiliser_bell_surplus=2*smallest-bell)


def comparison():
    review = ROOT / "scratch/review-mc-largen"
    small = json.loads((review/"compare.json").read_text())
    large = json.loads((review/"compare_larger.json").read_text())["rows"]
    finite = json.loads((review/"finite.json").read_text())
    rows = small+large
    ranges = []
    for low, high in [(2,2),(3,6),(8,12)]:
        group = [r for r in rows if low <= r["m"] <= high]
        row = dict(dimensions=sorted({r["m"] for r in group}), draws=len(group))
        for key in ["WJZ","node_ramp"]:
            vals = [r[key] for r in group]
            row[key] = [min(vals), max(vals)]
        ranges.append(row)
    return dict(sdp_source="scratch/review-mc-largen/compare{,_larger}.py and JSON outputs; "
                "CLARABEL defaults, scipy unitary_group seed=100*m+seed", sdp=rows, ranges=ranges,
                direct_ramp=[dict(m=row["m"], seed=row["seed"], **row["ramp"])
                             for row in finite if row["m"] >= 256])


def spectral_figure():
    sys.path.insert(0,str(ROOT/"design/figures"))
    import roofsfig as rf
    rf.use()
    fig,ax = rf.figure(height=1.9)
    a,b = (1-math.sqrt(3))/2, (1+math.sqrt(3))/2
    x = np.unique(np.append(np.linspace(a,b,500),0.))
    y = 2*x+1
    density = 4*np.sqrt(np.maximum(0,(x-a)*(b-x)))*2/(math.pi*y*(4-y))
    ax.fill_between(x,0,density,where=x<=0,color=rf.cat(1),alpha=.5)
    ax.plot(x,density,color=rf.cat(0))
    ax.plot(x,np.clip((1-5*x)/2,0,1),color=rf.cat(2),ls="--")
    ax.axvline(0,color=rf.c("ink"),lw=.6)
    ax.set_xlabel("eigenvalue of the partially transposed projection")
    ax.set_yticks([0,.5,1.])
    ax.text(.58,.8,"density",color=rf.cat(0))
    ax.text(.20,.15,"ramp",color=rf.cat(2))
    rf.save(fig,RUN/"spectrum",formats=("svg",))


def main():
    out = comparison()
    limit = limits()
    out["WJZ_uniform_lower"] = -math.log2(1-(limit["negativity"]/2)**2)
    out["qubit_binding_upper"] = limit["upper"]-limit["ramp_lower"]
    out["weyl"] = []
    for n in (16,17,32):
        q,seed = 1000003, 900+n
        rng = np.random.default_rng(seed)
        points = [tuple(map(int,p)) for p in rng.integers(q,size=(n,2))]
        out["weyl"].append(dict(q=q,n=n,seed=seed,points=points,**weyl_counts(q,points)))
    (RUN/"round2.json").write_text(json.dumps(out,indent=2)+"\n")
    spectral_figure()


if __name__ == "__main__":
    main()
