"""A nonsmooth black-box example, with exact a priori modulus and endpoints."""
import json
from time import perf_counter
import sympy as sp
from general import grid_roof

def main():
    q=sp.Rational
    rho=sp.Matrix([[q(1,2),q(3,10)],[q(3,10),q(1,2)]])
    def interval(v,bits):
        a,b=[(z*sp.conjugate(z)).expand() for z in v]
        val=-abs(a-b)/(a+b)
        return val,val
    t=perf_counter()
    res=grid_roof(rho,interval,lambda h:2*h,1,q(1,10),max_level=7)
    out=[]
    for row in res:
        lo,up=row['lower'],row['upper']
        assert lo<=-q(4,5)<=up
        out.append(dict(level=row['level'],rays=row['rays'],lower=str(lo),upper=str(up),gap=float(up-lo)))
    print(json.dumps(dict(bounds=out,seconds=perf_counter()-t),indent=2))
if __name__=='__main__':
    main()
