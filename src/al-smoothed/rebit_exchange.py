"""Exact finite master plus rational root-isolation lower price on the moving rebit fixture."""
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import sympy as sp
from rebit_switch import switch


def xy(t):
    if t is None:
        return F(-1),F(0)
    return (1-t*t)/(1+t*t),2*t/(1+t*t)


def price(field):
    t=sp.symbols("t"); a,b,c=map(sp.Rational,field)
    x=(1-t*t)/(1+t*t); y=2*t/(1+t*t)
    deriv=sp.cancel(sp.diff(y*y-a-b*x-c*y,t)).as_numer_denom()[0]
    pole=F(-a+b); floor=pole; top=pole; cut=None
    for (lo,hi),_ in sp.polys.polytools.intervals(deriv,eps=sp.Rational(1,10**18)):
        mid=(F(lo)+F(hi))/2
        q=F(round(mid*2**40),2**40)
        xx,yy=xy(q); val=yy*yy-field[0]-field[1]*xx-field[2]*yy
        err=2*(2+abs(field[1])+abs(field[2]))*max(abs(q-F(lo)),abs(q-F(hi)))
        floor=min(floor,val-err)
        if val<top:
            top,cut=val,q
    return floor,top,cut


def master(ts):
    rows=[(F(1),*xy(t)) for t in ts]
    A=sp.Matrix(rows).T;ym=sp.Matrix([1,sp.Rational(1,5),sp.Rational(1,10)])
    costs=sp.Matrix([y*y for _,x,y in rows])
    lp=linprog(np.array(costs,float).ravel(),A_eq=np.array(A,float),b_eq=np.array(ym,float).ravel(),
               bounds=(0,None),method="highs",options={"dual_feasibility_tolerance":1e-10,"primal_feasibility_tolerance":1e-10})
    # The floating basis may be degenerate near the final contacts. Try columns
    # with the smallest approximate reduced cost first; check all inequalities exactly.
    dual=lp.eqlin.marginals
    slack=np.array(costs,float).ravel()-dual@np.array(A,float)
    ordered=np.argsort(np.maximum(slack,0)).tolist()
    for inds in itertools.combinations(ordered,3):
        B=A[:,inds]
        if B.det()==0:continue
        inv=B.inv();w=inv*ym
        if min(w)<0:continue
        field=inv.T*costs[list(inds),:]
        if min(costs-A.T*field)<0:continue
        return [F(v) for v in field],[(ts[j],F(p)) for j,p in zip(inds,w) if p]
    raise ArithmeticError("no checked basis")


def solve():
    ts=[None,F(0),F(1),F(-1)]
    switched=None;history=[]; targets=[1e-2,1e-4,1e-6,1e-8,1e-10]
    while len(ts)<100:
        field,law=master(ts)
        lo,hi,new=price(field)
        gap=float(-lo)
        xx=np.sqrt(.99);contacts=np.array([[xx,.1],[-xx,.1]])
        rays=np.array([xy(t) for t,_ in law],float)
        dist=np.linalg.norm(rays[:,None]-contacts,axis=2)/2
        history.append(dict(additions=len(ts)-4,own_gap=gap,positive=len(law),
                            furthest_active=float(dist.min(axis=1).max()),
                            missing_contact=float(dist.min(axis=0).max())))
        if switched is None and gap<1e-4:
            proposal=switch(field,law,xy)
            if proposal is not None:
                switched=dict(additions=len(ts)-4,own_gap=gap,**proposal)
        if gap<targets[-1]:
            break
        if new in ts:raise ArithmeticError("price rounding repeated an archived ray")
        ts.append(new)
    return dict(mean=[.2,.1],price="rational Sturm isolation and Lipschitz correction",
                history=history,validated_switch=switched,first_at={str(t):next((v["additions"] for v in history if v["own_gap"]<=t),None) for t in targets})


if __name__=="__main__":
    path=Path(__file__).resolve().parents[2]/"runs/al-smoothed/rebit-exchange.json"
    path.write_text(json.dumps(solve(),indent=2)+"\n")
