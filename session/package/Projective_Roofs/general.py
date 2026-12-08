"""Deterministic, convergent reference algorithm for continuous ray functions.

interval(ray, bits) returns rigorous rational endpoints for f(P_ray), of
width <= 2**-bits. modulus(h) bounds |f(P)-f(Q)| for trace distance <= h.
bound is a rational bound on |f|. All predictions by HiGHS are checked exactly.
"""
from itertools import product, combinations, chain, count
from math import isqrt
import numpy as np
import sympy as sp
from scipy.optimize import linprog
from roof import exact_matrix, psd_terms, seed_rays, floating, I


def qceil_sqrt(x, bits=32):
    x=sp.Rational(x)
    n=(int(x.p) << (2*bits))//int(x.q)
    return sp.Rational(isqrt(n)+1,1<<bits)


def coords(P):
    return sp.Matrix([sp.re(P[i,i]) for i in range(P.rows)]+
                     [x for i,j in combinations(range(P.rows),2)
                      for x in (sp.re(P[i,j]),sp.im(P[i,j]))])


def rays_at_level(d,level):
    if d==1:
        yield sp.ones(1,1)
        return
    n=2**level
    grid=[sp.Rational(2*j-n,n) for j in range(n+1)]
    for pivot in range(d):
        for v in product(grid,repeat=2*(d-1)):
            a=[v[2*i]+I*v[2*i+1] for i in range(d-1)]
            a.insert(pivot,sp.S.One)
            yield sp.Matrix(a)


def optimal_basis(A,b,c):
    """Fast numerical proposal, exact rational confirmation, exhaustive fallback."""
    m,n=A.shape
    trials=[]
    tight=[]
    try:
        a=np.asarray(A,float)
        result=linprog(np.asarray(c,float).ravel(),A_eq=a,b_eq=np.asarray(b,float).ravel(),
                       bounds=(0,None),method='highs')
        if result.success:
            supp=list(np.flatnonzero(result.x>1e-8))
            slack=np.asarray(c,float).ravel()-a.T@result.eqlin.marginals
            if len(supp)<=m:
                chosen=supp.copy()
                for j in np.argsort(abs(slack)):
                    if len(chosen)==m:
                        break
                    if j not in chosen and np.linalg.matrix_rank(a[:,chosen+[j]])>len(chosen):
                        chosen.append(j)
                if len(chosen)==m:
                    trials.append(tuple(chosen))
            tight=list(np.flatnonzero(abs(slack)<1e-7))
    except (ValueError, ArithmeticError, np.linalg.LinAlgError, RuntimeError):
        # Even when the input is outside floating-point range the exact basis
        # enumeration below remains finite.
        pass
    for base in chain(trials,combinations(tight,m),combinations(range(n),m)):
        B=A[:,list(base)]
        try:
            Binv=B.inv()
        except sp.matrices.exceptions.NonInvertibleMatrixError:
            continue
        w=Binv*b
        if any(x<0 for x in w):
            continue
        y=Binv.T*c[list(base),:]
        if all(x>=0 for x in c-A.T*y):
            return base,w,y
    raise ArithmeticError("no optimal basis")


def rational_endpoint(x):
    x=sp.sympify(x)
    if not x.is_Rational:
        raise ValueError("use exact rational bounds")
    return x


def oracle_interval(interval,v,bits):
    l,u=map(rational_endpoint,interval(v,bits))
    if l>u or u-l>sp.Rational(1,2**bits):
        raise ValueError("oracle width contract violated")
    return l,u


def grid_roof(rho,interval,modulus,bound,tol,*,max_level=None):
    bound,tol=map(rational_endpoint,(bound,tol))
    R=exact_matrix(rho)
    if R.trace()!=1 or bound<0 or tol<=0:
        raise ValueError("check trace, bound, and tolerance")
    terms=psd_terms(R)
    r=len(terms)
    if r==1:
        v=terms[0][1]
        l,u=oracle_interval(interval,v,max(10,int((1/tol).ceiling()).bit_length()+1))
        return [{'level':0,'lower':l,'upper':u,'ensemble':[(sp.S.One,v)],'rays':1}]
    V=sp.eye(r) if r==R.rows else sp.Matrix.hstack(*[v for _,v in terms])
    D=R if r==R.rows else sp.diag(*[p for p,_ in terms])
    tau=D.trace()
    G=(V.H*V).applyfunc(sp.expand_complex)
    identity=G==sp.eye(r)
    gmax=1 if identity else G.trace()
    kappa=1 if identity else qceil_sqrt(gmax*G.inv().trace())
    gosc=0 if identity else gmax
    m=2*(r-1)
    atoms={}
    def add(v):
        first=next(x for x in v if x!=0)
        v=(v/first).applyfunc(sp.cancel)
        key=tuple(v)
        if key not in atoms:
            Q=(v*v.H/(v.H*v)[0]).applyfunc(sp.cancel)
            a=(V*v).applyfunc(sp.expand_complex)
            ratio=sp.expand_complex((G*Q).trace())
            atoms[key]=(coords(Q),a,ratio)
    for v in seed_rays(D):
        add(v)
    bestlo=-sp.Rational(bound)
    bestup=sp.Rational(bound)
    bestens=None
    history=[]
    for level in (count() if max_level is None else range(max_level+1)):
        for v in rays_at_level(r,level):
            add(v)
        data=list(atoms.values())
        lo=[]; hi=[]
        bits=level+12
        for _,v,s in data:
            l,u=oracle_interval(interval,v,bits)
            lo.append(s*l); hi.append(s*u)
        A=sp.Matrix.hstack(*[q for q,_,_ in data])
        base,w,y=optimal_basis(A,coords(D),sp.Matrix(hi))
        W=sp.diag(*list(y[:r]))
        for j,(s,t) in enumerate(combinations(range(r),2)):
            W[s,t]=(y[r+2*j]+I*y[r+2*j+1])/2
            W[t,s]=sp.conjugate(W[s,t])
        radius=[sum(abs(sp.re(W[i,j]))+abs(sp.im(W[i,j])) for j in range(r) if j!=i) for i in range(r)]
        osc=max(W[i,i]+radius[i] for i in range(r))-min(W[i,i]-radius[i] for i in range(r))
        h=min(1,qceil_sqrt(m)/2**level)
        bound_gap=sp.Rational(bound)*gosc*h+gmax*rational_endpoint(modulus(min(1,kappa*h)))+osc*h
        value=(coords(D).T*y)[0]
        low=value+tau*(min(sp.Matrix(lo)-A.T*y)-bound_gap)
        ens=[(w[i]*data[j][2],data[j][1]) for i,j in enumerate(base) if w[i]>0]
        if bestens is None or value<bestup:
            bestup=value
            bestens=ens
        bestlo=max(bestlo,low)
        if bestlo>bestup:
            raise ArithmeticError("inconsistent certificate")
        history.append(dict(level=level,lower=bestlo,upper=bestup,rays=len(data),ensemble=bestens))
        if bestup-bestlo<=tol:
            break
    return history
