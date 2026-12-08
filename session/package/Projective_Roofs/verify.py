"""Recheck saved bounds using exact numbers. No numerical optimizer is invoked."""
import json
import sys
import sympy as sp
from roof import Problem, exact_matrix, verify_factor

def mat(data):
    return sp.Matrix([[sp.Rational(x)+sp.I*sp.Rational(y) for x,y in row] for row in data])

def require(condition, message):
    if not condition:
        raise ValueError(message)

def verify(path):
    d=json.loads(path.read_text())
    p=Problem(mat(d['rho']),mat(d['K']),d['degree'])
    W=exact_matrix(mat(d['W']))
    tail=sp.Rational(d['tail'])
    require(tail>=0, "negative uniform error")
    b=verify_factor(p.residual_gram(W),p.k,p.r,d['proof'])
    low=(p.D*W).trace().expand(complex=True)+p.D.trace()*min(b/p.gmin**(p.k-1),b/p.gmax**(p.k-1))-tail
    R=sp.zeros(p.rho.rows)
    U=tail
    for prob,ray in d['ensemble']:
        w=sp.Rational(prob)
        v=mat(ray)
        require(w>0, "nonpositive ensemble weight")
        norm=(v.H*v)[0].expand()
        require(norm>0, "zero ray")
        R+=(w*v*v.H/norm).applyfunc(sp.cancel)
        U+=w*p.physical_cost(v)
    require((R-p.rho).applyfunc(sp.cancel)==sp.zeros(p.rho.rows), "incorrect barycentre")
    require(low==sp.Rational(d['lower']) and U==sp.Rational(d['upper']) and low<=U, 'invalid endpoints')
    return float(low),float(U)

if __name__=='__main__':
    from pathlib import Path
    if not sys.argv[1:]:
        raise SystemExit('usage: python verify.py results/random_0.json ...')
    for s in sys.argv[1:]:
        print(s,verify(Path(s)))
