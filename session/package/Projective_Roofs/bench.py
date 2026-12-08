"""Reproduce the fixed-seed benchmarks and exact certificate bundles."""
import argparse
import json
from pathlib import Path
import numpy as np
import sympy as sp
from roof import Problem, solve, gram_product, powers, multinomial

def mat_json(A):
    return [[[str(sp.re(x)),str(sp.im(x))] for x in A.row(i)] for i in range(A.rows)]

def one(seed, d=3):
    rng=np.random.default_rng(seed)
    def draw(n):
        re=rng.integers(-4,5,(n,n)).tolist()
        im=rng.integers(-4,5,(n,n)).tolist()
        return sp.Matrix(re)+sp.I*sp.Matrix(im)
    v=draw(d)
    R=v*v.H+4*sp.eye(d)
    rho=R.applyfunc(sp.expand)/sp.trace(R).expand()
    h=draw(d*(d+1)//2)
    H=(h+h.H).applyfunc(sp.expand)
    scale=max(sum(abs(sp.re(v))+abs(sp.im(v)) for v in H.row(i)) for i in range(H.rows))
    return Problem(rho,H/scale)

def fixtures():
    A=sp.Matrix([[0,1,0],[1,0,1],[0,1,0]])
    rho=sp.diag(sp.Rational(1,2),sp.Rational(1,3),sp.Rational(1,6))
    variance=gram_product(A**2,1,sp.eye(3),1,3)-gram_product(A,1,A,1,3)
    known=sum((rho[i,i]-rho[j,j])**2/(rho[i,i]+rho[j,j])*abs(A[i,j])**2
              for i in range(3) for j in range(i+1,3))
    ix={a:i for i,a in enumerate(powers(3,2))}
    e=[sp.eye(6)[:,ix[tuple(2*int(j==i) for j in range(3))]] for i in range(3)]
    tetra=(e[0]-e[1])*(e[0]-e[1]).T+(e[1]-e[2])*(e[1]-e[2]).T
    return [('qfi',Problem(rho,variance),known),('four_ray',Problem(sp.eye(3)/3,tetra),sp.S.Zero)]

def benchmark(out,count,orders,steps,starts):
    out.mkdir(exist_ok=True,parents=True)
    records=[]
    tests=fixtures()+[(f'random_{s}',one(s),None) for s in range(count)]
    for i,(name,p,known) in enumerate(tests):
        s=solve(p,orders=orders,steps=steps,starts=starts,seed=300+i,anneal=True)
        ensemble=s['ensemble']
        rec=sum((w*((v*v.H)/(v.H*v)[0]).applyfunc(sp.cancel) for w,v in ensemble),sp.zeros(p.rho.rows))
        assert (rec-p.rho).applyfunc(sp.simplify)==sp.zeros(p.rho.rows)
        summary=[]
        for a in s['records']:
            L,U=a['lower'],a['upper']
            if known is not None:
                assert L<=known<=U
            summary.append({'m':a['level'],'L':float(L),'U':float(U),'gap':float(U-L),'seconds':a['seconds']})
        row=dict(name=name,known=None if known is None else str(known),columns=s['columns'],
                 positive_weights=len(ensemble),search_seconds=s['search_seconds'],bounds=summary)
        records.append(row)
        detailed=dict(name=name,degree=p.k,mode='spectral',rho=mat_json(p.rho),K=mat_json(p.K),
                      W=mat_json(s['witness']),proof=s['proof'],ensemble=[[str(w),mat_json(v)] for w,v in ensemble],
                      levels=list(orders),lower=str(s['records'][-1]['lower']),
                      upper=str(s['records'][-1]['upper']),tail='0')
        (out/(name+'.json')).write_text(json.dumps(detailed))
        (out/'summary.json').write_text(json.dumps(records,indent=2))
        print(name, 'bounds',[(b['m'],round(b['gap'],5)) for b in summary],
              'seconds', round(s['search_seconds']+sum(x['seconds'] for x in summary),2),flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=Path,default=Path('results'))
    ap.add_argument('--count',type=int,default=8)
    ap.add_argument('--orders',type=int,nargs='+',default=[2,4,8,12])
    ap.add_argument('--steps',type=int,default=18)
    ap.add_argument('--starts',type=int,default=3)
    a=ap.parse_args()
    benchmark(a.out,a.count,a.orders,a.steps,a.starts)
