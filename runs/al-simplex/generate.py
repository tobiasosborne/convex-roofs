"""Generate exact-answer fixtures, certified reference records, and implicit large states.
Command (from repository root): bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/python runs/al-simplex/generate.py
"""
import json
import random
import subprocess
import sys
import time
from pathlib import Path
import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0,str(ROOT/"src/al-simplex"))
from reference import roof

Q = s.Rational


def h(x):
    return sum(-t*s.log(t,2) for t in (x,1-x) if t!=0)


def record(name,model,tol,expected=None):
    start = time.perf_counter()
    result = roof(model,tol)
    seconds = time.perf_counter()-start
    if expected is not None:
        assert float(s.Rational(result["L"]))-1e-14<=float(expected)<=float(s.Rational(result["U"]))+1e-14
    return dict(name=name,instance=model,tolerance=tol,
                exact=None if expected is None else str(expected),
                exact_numeric=None if expected is None else float(expected),
                certificate=result,seconds_solver_and_verifier=round(seconds,6))


def model(dims,weights,vs,**kw):
    return dict(kind="formation",dims=dims,preparation=[[str(w),v] for w,v in zip(weights,vs)],**kw)


def small():
    out = []
    def add(name,d,t,e=None):
        out.append(record(name,d,t,e))
        print(name,out[-1]["certificate"]["method"],out[-1]["seconds_solver_and_verifier"],flush=True)
    add("rebit-quadratic",dict(kind="bloch",mean=["1/3","1/5"],terms=[[1,[2,0]]]),"1/100",Q(1,9))
    for k,target,truth in [(3,["0","0"],-1),(3,["3/4","1/10"],-Q(9,16)),
                            (4,["1/8","-1/4"],-1),(4,["4/5","0"],8*Q(4,5)**4-8*Q(4,5)**2+1)]:
        terms = [[4,[3,0]],[-3,[1,0]]] if k==3 else [[8,[4,0]],[-8,[2,0]],[1,[0,0]]]
        add(f"rebit-harmonic-{k}-{len(out)}",dict(kind="bloch",mean=target,terms=terms),"1/80",truth)
    for k in range(3):
        m=[Q(1,5),-Q(1,7),Q(1,4)]
        terms=[[2,[2,0,0]],[1,[0,2,0]],[2,[0,0,2]],[2,[1,0,1]],[k,[0,1,0]]]
        # Q has least eigenvalue 1, twice, and largest eigenvalue 3.
        truth=1+(m[0]+m[2])**2+k*m[1]
        if k==2:
            terms[1][0]=-1
            truth=2*m[0]**2-m[1]**2+2*m[2]**2+2*m[0]*m[2]+k*m[1]-(1-sum(t*t for t in m))
        add(f"bloch-quadratic-{k}",dict(kind="bloch",mean=list(map(str,m)),terms=terms),"1/24",truth)
    z,x=s.symbols("z x")
    slack=8*(1-Q(3,5)*z-Q(4,5)*x)*(1+z)*(1+x)
    affine=Q(1,3)+Q(2,7)*z-Q(3,5)*x
    mean=[Q(3,5)*Q(2,5)-Q(1,3),Q(4,5)*Q(2,5)-Q(4,15)]
    polys=[[str(c),list(p)] for p,c in s.Poly(slack+affine,z,x).terms()]
    add("rebit-toeplitz-three-contacts",dict(kind="bloch",mean=list(map(str,mean)),terms=polys),
        "1/50",affine.subs(dict(zip((z,x),mean))))
    rng=random.Random(20261210)
    for k in range(6):
        dim=2+k%2
        v=s.Matrix([rng.randrange(1,6) for _ in range(dim)])
        rot=s.eye(dim)-2*v*v.T/v.dot(v)
        diag=s.diag(*([-1,1] if dim==2 else [-1,1,2]))
        mat=rot*diag*rot.T
        mean=s.Matrix([Q(rng.randrange(-4,5),16) for _ in range(dim)])
        syms=s.Matrix(s.symbols(f"x:{dim}"))
        terms=[[str(c),list(p)] for p,c in s.Poly((syms.T*mat*syms)[0],*syms).terms()]
        add(f"seeded-quadratic-{k}",dict(kind="bloch",mean=list(map(str,mean)),terms=terms),
            "1/12",(mean.T*mat*mean)[0]-(1-mean.dot(mean)))
    # Positive trace matrices 3I +/- sigma_j have fixed Bell overlap and identical Schmidt spectra.
    z1,z2=[4,0,0,2],[2,0,0,4]
    x1,x2=[3,1,1,3],[3,-1,-1,3]
    y1,y2=[3,[0,-1],[0,1],3],[3,[0,1],[0,-1],3]
    for r,vs in [(2,[z1,z2]),(3,[z1,z2,x1,x2]),(4,[z1,z2,x1,x2,y1,y2])]:
        add(f"wootters-rank-{r}",model([2,2],[Q(1,len(vs))]*len(vs),vs),"1/1000",h(Q(1,5)))
    for r,A,B in [(2,3,1),(3,3,2),(4,4,1)]:
        # Distinct exact Wootters values and unequal mixture weights.
        l,higher = A-B,A+B
        vs=[[2*A,0,0,2*B],[2*B,0,0,2*A],[higher,l,l,higher],
            [higher,[0,-l],[0,l],higher]][:r]
        weights=[Q(2*(i+1),r*(r+1)) for i in range(r)]
        add(f"wootters-unequal-rank-{r}",model([2,2],weights,vs),"1/1000",h(Q(B*B,A*A+B*B)))
    add("rebit-entropy-real-chord",model([2,2],[Q(2,7),Q(5,7)],[[2,0,0,1],[1,0,0,2]]),
        "1/2000",h(Q(1,5)))
    add("entropy-exchange-from-spectral-rays",model([2,2],[Q(9,10),Q(1,10)],[[1,0,0,1],[1,0,0,-1]]),
        "1/100",h(Q(1,5)))
    # An expensive input ensemble of a separable mixture exercises entropy exchange.
    add("exchange-bell-pair",model([2,2],[Q(1,2)]*2,[[1,0,0,1],[1,0,0,-1]],shortcuts=[]),
        "1/8",s.Integer(0))
    vs=[[1,24,0,-24,0,0,0,0,0],[0,0,24,0,1,0,-24,0,0],[0,0,0,0,0,24,1,-24,0]]
    add("qutrit-perturbed-antisymmetric-r3",model([3,3],[Q(1,4),Q(1,3),Q(5,12)],vs),"1/12")
    vs=[[24,0,1,0,0,24,0,0],[0,0,24,0,1,0,0,24]]
    add("2x4-perturbed-flags-r2",model([2,4],[Q(3,7),Q(4,7)],vs),"1/12")
    for a,b in [(2,4),(3,3)]:
        rng=random.Random(137+a)
        v=[int(i==j) for i in range(a) for j in range(b)]
        # Unit lower triangular rows make this noise full rank. Different weights break symmetry.
        vs=[v]+[[0 if j>k else (1 if j==k else rng.randrange(-2,3)) for j in range(a*b)] for k in range(a*b)]
        weights=[Q(999,1000)]+[Q(2*(k+1),1000*a*b*(a*b+1)) for k in range(a*b)]
        add(f"{a}x{b}-full-rank-perturbation",model([a,b],weights,vs),"1/50")
    for dims,vs in [
            ([2,4],[[16,1,0,0,0,8,1,0],[1,0,11,0,0,1,0,3]]),
            ([3,3],[[15,1,0,0,9,1,0,0,0],[0,1,13,0,0,1,0,0,2]])]:
        add(f"{dims[0]}x{dims[1]}-leaky-local-flags",model(dims,[Q(3,7),Q(4,7)],vs),"1/12")
    return out


def large():
    out=[]
    def add(family,d,r,param,value):
        out.append(dict(family=family,d=d,rank=r,parameters=param,exact=str(value),
                        numerical_decimal=str(value.evalf(20)),status="formula target"))
    for d in (20,50,100):
        for f in (Q(1,2*d),Q(2,d),Q(4*(d-1),d*d),Q(2,3),Q(1)):
            gamma=(s.sqrt(f)+s.sqrt((d-1)*(1-f)))**2/d
            if f<=Q(1,d): value=s.Integer(0)
            elif f<Q(4*(d-1),d*d): value=h(gamma)+(1-gamma)*s.log(d-1,2)
            else: value=s.log(d,2)+Q(d,d-2)*s.log(d-1,2)*(f-1)
            add("isotropic",d,1 if f==1 else d*d,{"fidelity":str(f)},value)
        for t in (Q(-1),-Q(3,5),Q(0),Q(1,4)):
            value=h((1-s.sqrt(1-t*t))/2) if t<0 else s.Integer(0)
            add("Werner",d,d*(d-1)//2 if t==-1 else d*d,{"swap_mean":str(t)},value)
        add("embedded-2x2",d,2,{"ordered_basis":["00","11"],"support_matrix":[["1/2","3/10"],["3/10","1/2"]]},h(Q(1,10)))
        add("full-local-rank-logical-qubit",d,2,{"ancilla":"maximally entangled of dimension d/2",
            "logical_support":["00","11"],"logical_matrix":[["1/2","3/10"],["3/10","1/2"]]},
            s.log(d//2,2)+h(Q(1,10)))
        # Locally disjoint blocks of different sizes. Local Fourier unitaries may hide the flags.
        sizes=[1,2,3,4]*(d//10)
        weights=[Q(i+1,len(sizes)*(len(sizes)+1)//2) for i in range(len(sizes))]
        value=sum(w*s.log(k,2) for k,w in zip(sizes,weights))
        add("planted-local-flags",d,len(sizes),dict(block_sizes=sizes,weights=list(map(str,weights)),
            local_unitaries=["Fourier(d)","identity"]),value)
    return out


if __name__=="__main__":
    meta=dict(command=__doc__.split("root): ")[1].strip(),
              base_commit=subprocess.check_output(["git","-C",str(ROOT),"rev-parse","HEAD"],text=True).strip(),
              source="working tree of this node",units="bits for formation")
    for name,rows in [("large",large()),("reference",small())]:
        (HERE/(name+".json")).write_text(json.dumps(dict(metadata=meta,cases=rows),indent=2)+"\n")
