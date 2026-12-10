"""Checked scalar and Schmidt-coefficient price oracles.
Command: bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/al-lower
"""
import heapq
import itertools
import numpy as np
from bounds import iv
from bounds import (prepare,density,pt,norm,mm,spec_error,defect,low,high,gamma)
from portfolio import entropy_cap


def entropy_simplex_price(target,alpha,budget=50):
    """Enclose the exact scalar price for nonnegative alpha and target amplitudes.
    Use exact dyadic barycentric subdivision in the sorted simplex, Arb-style
    interval evaluations via mpmath.iv, and upper bounds on Schmidt amplitudes.
    Here target is specified exactly as rational squared Schmidt probabilities.
    """
    from fractions import Fraction as Q
    probabilities=list(map(Q,target))
    if (not probabilities or sum(probabilities)!=1 or min(probabilities)<0 or
            not np.isfinite(alpha) or alpha<0 or budget<1):
        raise ValueError("expected Schmidt probabilities, alpha >= 0 and positive budget")
    probabilities.sort(reverse=True)
    def interval(q):
        return iv.mpf(q.numerator)/q.denominator
    ts=[iv.sqrt(interval(q)) for q in probabilities]
    d=len(ts); sequence=itertools.count()
    vertices=[tuple(Q(1,j) if i<j else Q(0) for i in range(d)) for j in range(1,d+1)]
    def entropy(p):
        return -sum(interval(x)*iv.ln(interval(x))/iv.ln(2) for x in p if x)
    def overlap(p):
        return sum(t*iv.sqrt(interval(x)) for t,x in zip(ts,p))**2
    heap=[]; upper=float("inf")
    def add(cell):
        nonlocal upper
        hs=[entropy(v) for v in cell]
        upper=min(upper,*[high(h-alpha*overlap(v)) for h,v in zip(hs,cell)])
        lo=low(iv.mpf(min(low(h) for h in hs))-alpha*overlap(tuple(map(max,zip(*cell)))))
        heapq.heappush(heap,(max(-alpha,lo),next(sequence),cell))
    add(vertices)
    if d>1:
        for _ in range(budget-1):
            bound,_,cell=heapq.heappop(heap)
            if bound>=upper:
                return upper,upper
            i,j=max(itertools.combinations(range(d),2),
                    key=lambda pair:sum((a-b)**2 for a,b in zip(cell[pair[0]],cell[pair[1]])))
            mid=tuple((a+b)/2 for a,b in zip(cell[i],cell[j]))
            for k in (i,j):
                child=cell.copy();child[k]=mid;add(child)
    return min(upper,heap[0][0]),upper


def schmidt_resolvent(factor,levels=10,mesh=128):
    """Lower-field search for entropy using an NPT witness and resolvent bounds."""
    g,ge=prepare(factor)
    d,_,r=g.shape
    rho,re=density(g,ge)
    ev,u=np.linalg.eigh(pt(rho,d))
    if min(ev)>=0:
        return 0.
    z=u[:,ev<0]
    pp,pe=mm(z,z.conj().T)
    w=-pt(pp,d)
    val,b=np.linalg.eigh(w)
    er=pe+spec_error(w,b,val,b.conj().T)
    mean=(rho*w.T).sum().real
    mean-=norm(w)*re+pe*(1+re)+gamma(8*rho.size+8)*norm(rho)*norm(w)+1e-12
    poles=[]
    for gap in np.geomspace(.04,8,levels):
        lam=val[-1]+er+gap
        ss=1/(lam-val)
        raw,ke=mm(b*ss,b.conj().T)
        # Compare with the exact resolvent of W via the polar spectral frame.
        ke+=2*er/gap**2+(4*defect(b)+gamma(32))*norm(ss)
        a=pt(raw,d)
        v,q=np.linalg.eigh(a)
        h=float(v[-1]+spec_error(a,q,v,q.conj().T)+d*ke+1e-11)
        if h>0:
            poles.append((lam,h))
    p=np.linspace(1/d,1,mesh+1)
    entropy=np.array([entropy_cap(float(x)+1e-14,d) for x in p[1:]])
    field=np.full(mesh,val[-1]+er+1e-12)
    for lam,h in poles:
        field=np.minimum(field,lam-(p[:-1]-1e-14)/h+1e-12)
    return max(0.,max(float(np.min(entropy+alpha*(mean-field)))-1e-11
                      for alpha in np.geomspace(.03,30,80)))
