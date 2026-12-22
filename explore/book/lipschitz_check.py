"""Independent check (no mpmath, no shared code) of the constant log2 m + 1, exact rational arithmetic.
Command: bin/light -- .venv/bin/python explore/book/lipschitz_check.py
Logs: integers scaled by 2^S; ln enclosed by the atanh series with an explicit tail, all roundings outward.
(A) m=2..74, c rational, all q in [0,1]: q(-ln q-c)^2+u(ln(m-1)-ln u-c)^2 <= (ln 2m)^2/4.
Method: x(K-ln x)^2 = x*y^2. On a cell, y runs between y(hi) and y(lo); bound x*y^2 <= hi*max(y^2),
and near 0 use x ln^2 x <= 4/e^2 * ... replaced by monotonicity: derivative y(y-2) >= 0 when y >= 2."""
import sys, math
from fractions import Fraction as Fr
from functools import lru_cache
S=60; ONE=1<<S
def atanh_ln(n,d):                       # 2 atanh((n-d)/(n+d)), 1<= n/d <2, enclosure in units 2^-S
    a,b=n-d,n+d; lo=hi=0; k=1; pl=(a<<S)//b; ph=pl+(1 if a else 0)
    while ph>1 or k<5:
        lo+=pl//k; hi+=ph//k+1
        pl=pl*a*a//(b*b); ph=ph*a*a//(b*b)+1
        k+=2
        if k>200: break
    hi+=2*ph                             # tail: ratio <= 1/9, first omitted term <= ph
    return 2*lo,2*hi
L2=atanh_ln(4,3); L2b=atanh_ln(3,2); L2=(L2[0]+L2b[0],L2[1]+L2b[1])   # ln2 = ln(4/3)+ln(3/2)
@lru_cache(None)
def ln(n,d):                             # enclosure of ln(n/d)
    e=0
    while n>=2*d: d*=2; e+=1
    while n<d: n*=2; e-=1
    a=atanh_ln(n,d)
    return (a[0]+(e*L2[0] if e>=0 else e*L2[1]), a[1]+(e*L2[1] if e>=0 else e*L2[0]))
D=1<<40
def term(lo,hi,Kl,Kh):                   # upper bound (units 2^-2S, times D) of x(K-ln x)^2, x in [lo,hi]/D
    if hi==0: return 0
    a=ln(hi,D); ymin=Kl-a[1]; ymaxh=Kh-a[0]
    if ymin>=2*ONE: return hi*ymaxh**2    # increasing on (0,hi]
    if lo==0: return None
    b=ln(lo,D); ymax=Kh-b[0]
    return hi*max(ymin*ymin,ymax*ymax)
def certify(m,c,target_num=None):
    C=(c.numerator<<S)//c.denominator; Cl,Ch=C,C+1
    L=ln(m-1,1); T=ln(2*m,1)[0] if target_num is None else target_num
    B=T*T*D; st=[(0,D)]; n=0
    while st:
        l,h=st.pop(); n+=1
        s=term(l,h,-Ch,-Cl); t=term(D-h,D-l,L[0]-Ch,L[1]-Cl)
        if s is not None and t is not None and 4*(s+t)<=B: continue
        if h-l<=1<<14: return False,n
        k=(l+h)//2; st+=[(l,k),(k,h)]
    return True,n
def c_of(m):                             # c = entropy-type choice; found by plain float ternary search
    qs=[i/3000 for i in range(1,3000)]
    V=lambda c:max(max(q*(math.log(q)+c)**2+(1-q)*(math.log((m-1)/(1-q))-c)**2 for q in qs),(math.log(m)-c)**2)
    a,b=-1.,math.log(m)
    for _ in range(30):
        x,y=a+(b-a)/3,b-(b-a)/3
        if V(x)<V(y): b=y
        else: a=x
    return Fr(round((a+b)/2*1000),1000)
def B150(l,h):                           # (B) : q a^2+u b^2 <= M0(q a-u b), a=ln(2/q), b=-ln u
    M=ln(150,1)[0]
    x=ln(2*D,h) ; y=ln(2*D,l); al,ah=x[0],y[1]
    ul,uh=D-h,D-l
    if ul==0:
        w=ln(D,uh)
        if w[0]<2*ONE: return False
        ub=uh*w[1]; ub2=uh*w[1]**2
    else:
        bh=ln(D,ul)[1]; ub=uh*bh; ub2=uh*bh*bh
    den=l*al-ub
    return den>0 and h*ah*ah+ub2<=M*den
def certB():
    st=[(D*59//1000,D)]; n=0
    while st:
        l,h=st.pop(); n+=1
        if B150(l,h): continue
        if h-l<=1<<14: return False,n
        k=(l+h)//2; st+=[(l,k),(k,h)]
    return True,n
# log self-test
for n,d in [(2,1),(3,1),(1,7),(149,1),(12345,D)]:
    a=ln(n,d); assert a[0]<=a[1] and abs(a[0]/ONE-math.log(n/d))<1e-13 and a[1]-a[0]<1<<12,(n,d,a)
if __name__=="__main__":
    bad=[];tot=0
    for m in range(2,75):
        ok,n=certify(m,c_of(m)); tot+=n
        if not ok: bad.append(m)
    print("(A)", "all certified" if not bad else bad, tot)
    print("(B)", certB())
    print("control m=3, constant 0.93 (must fail)", certify(3,c_of(3),ln(3,1)[1]+93*L2[1]//100))
    print("control m=3, constant 0.94 (must pass)", certify(3,c_of(3),ln(3,1)[0]+94*L2[0]//100))
