"""An exact copy budget: isolated qubit contacts. Integer principal minors."""
import json,math
from fractions import Fraction
from common import OUT

def succeeds(n,a,tol):
    """PSD of H_n+tol I by two irreducible tridiagonal parity blocks."""
    p,q=a.numerator,a.denominator;u,v=tol.numerator,tol.denominator
    for parity in (0,1):
        prev2,prev=0,1
        for k in range(parity,n+1,2):
            diag=2*(q+p)*v*k*(n-k)+u*q*n*(n-1)
            off=(v*(q-p))**2*(k-1)*k*(n-k+2)*(n-k+1) if k>=2 else 0
            det=diag*prev-off*prev2
            if det<0 or (det==0 and k+2<=n):return False
            prev2,prev=prev,det
    return True

def budget(a,tol):
    last=1+math.ceil((1-a)/tol);bad=1;good=max(2,last)
    if not succeeds(good,a,tol):raise ArithmeticError("analytic certificate failed")
    while good-bad>1:
        mid=(good+bad)//2
        if succeeds(mid,a,tol):good=mid
        else:bad=mid
    return dict(a=str(a),tolerance=str(tol),planned=max(2,last),minimum=good,
                previous_fails=good==2 or not succeeds(good-1,a,tol))

if __name__=="__main__":
    rows=[budget(Fraction(1,100),tol) for tol in (Fraction(1,20),Fraction(1,100),Fraction(1,1000))]
    (OUT/"copy-budget.json").write_text(json.dumps(rows,indent=2)+"\n")
    for x in rows:print(x,flush=True)

