"""Question: do Statements 1-3 of nodes/bk-vertices.md hold numerically, and are the worked numbers right?
Command (repository root): bin/light -- .venv/bin/python src/bk-vertices/discs.py PART, PART = 0 (identities), 1, 2, 3 (statements)
The parts are independent and run at the same time, a few seconds each.
All numbers numerical (double precision), seed 20261222, except the sympy lines, which are exact."""
import sys
import numpy as np, sympy as sp
from scipy.optimize import linprog
PART=int(sys.argv[1]); rng=np.random.default_rng(20261222+PART)
if PART==0:
    T,t=sp.symbols('T t',real=True)
    sub={sp.cos(T):(1-t**2)/(1+t**2),sp.sin(T):2*t/(1+t**2)}
    f=sp.Function('f'); u=2*sp.atan(t)
    F=sp.Function('F'); L=sp.diff((1+t**2)*F(u),t,3)
    D=[sp.Derivative(F(T),(T,k)) for k in (3,2,1)]
    # direct proof by coefficients: apply L to 1,sin,cos and to T^3/6 at a point
    def L_of(g): return sp.simplify(sp.diff((1+t**2)*g.subs(T,u),t,3))
    print('kernel 1,cos,sin:',[L_of(g) for g in (sp.Integer(1),sp.cos(T),sp.sin(T))])
    for k in range(2,6):
        for g in (sp.cos(k*T),sp.sin(k*T)):
            r=sp.expand_trig(sp.diff(g,T,3)+sp.diff(g,T)).subs(sub)
            assert sp.simplify(sp.diff((1+t**2)*sp.expand_trig(g).subs(sub),t,3)-8*r/(1+t**2)**2)==0
    print('identity exact for harmonics 2..5')
    b=sp.log(sp.cot(T/2)); S1=sp.sin(T)*b
    p=sp.cos(T/2)**2; S=-p*sp.log(p)-(1-p)*sp.log(1-p)
    print('S prime - sin b:',max(abs(sp.N((sp.diff(S,T)-S1).subs(T,v),30)) for v in (0.3,1.1,2.5)),
          " S'''+S'+cot:",max(abs(sp.N((sp.diff(S,T,3)+sp.diff(S,T)+sp.cot(T)).subs(T,v),30)) for v in (0.3,1.1,2.5)))
    c4=sp.cos(T)**4; print("(cos^4)'''+' :",sp.simplify(sp.diff(c4,T,3)+sp.diff(c4,T)-12*sp.sin(T)*sp.cos(T)*(5*sp.cos(T)**2-2)))
# --- grid
N=3600; x=2*np.pi*np.arange(N)/N; P=np.c_[np.cos(x),np.sin(x)]
def primal(fv,m):
    r=linprog(fv,A_eq=np.c_[P,np.ones(N)].T,b_eq=[*m,1],method='highs'); return r.fun,r.x
def dual(fv,m,rpos=False):
    r=linprog(-np.r_[m,1],A_ub=np.c_[P,np.ones(N)],b_ub=fv,bounds=[(None,None)]*2+[(0 if rpos else None,None)],method='highs'); return -r.fun,r.x
def trig(k):
    l=np.arange(k+1); a,c=rng.normal(size=(2,k+1))
    C,Sn=np.cos(np.outer(x,l)),np.sin(np.outer(x,l)); q=l**3-l
    return C@a+Sn@c, C@(l*c)-Sn@(l*a), -(C@(l*l*a)+Sn@(l*l*c)), Sn@(q*a)-C@(q*c)
if PART==1:
    # Statement 1: distance from the centre c of the best disc to the drawn boundary of O equals r
    e1=e2=0; rmin=9
    for k in (2,3,4,5,6)*4:
        f0,f1,f2,_=trig(k); K=-(f0+f2).min(); G=f0+K
        bd=G[:,None]*P+f1[:,None]*np.c_[-np.sin(x),np.cos(x)]      # boundary of O
        for s in (0,.5,.9):
            a=rng.uniform(0,2*np.pi); m=s*np.array([np.cos(a),np.sin(a)])
            pv,_=primal(G,m); dv,(cx,cy,r)=dual(G,m); dp,_=dual(G,m,True)
            dist=np.hypot(bd[:,0]-cx,bd[:,1]-cy).min()
            e1=max(e1,abs(pv-dp),abs(pv-dv)); e2=max(e2,abs(dist-r)); rmin=min(rmin,r)
    print('St.1: |roof - best disc|',e1,' |r - dist(c, boundary O)|',e2,' least r',rmin)
    # worked example cos 2theta, K=3, m=(1/2,0)
    G=np.cos(2*x)+3; print('cos2: value, (cx,cy,r) at (1/2,0):',dual(G,(.5,0)),' centre:',dual(G,(0,0)))
    # any continuous cost at the centre: f=-|sin|, K=1
    G=1.5-abs(np.sin(x)); print('-|sin|+1.5 at centre: roof',primal(G,(0,0))[0],'inradius',dual(G,(0,0),True)[0],' at (.999,0): roof',primal(G,(.999,0))[0],'discs r>=0',dual(G,(.999,0),True)[0])
if PART==2:
    # Statement 2: between neighbouring contacts minus then plus; at least 2n changes
    def changes(g):
        s=np.sign(g[abs(g)>1e-9]); return int((s!=np.roll(s,1)).sum())
    bad=gaps=0; low=99; ex=99
    for k in (2,3,4,5,6)*40:
        f0,f1,f2,g=trig(k); a=rng.uniform(0,2*np.pi); m=rng.choice([0,.4,.8])*np.array([np.cos(a),np.sin(a)])
        _,w=primal(f0,m); i=np.where(w>1e-9)[0]
        j=[i[0]]
        for q in i[1:]:
            if q-j[-1]>8: j.append(q)
        if len(j)>1 and j[0]+N-j[-1]<=8: j.pop()
        if len(j)<2: continue
        n=len(j); low=min(low,changes(g)); ex=min(ex,changes(g)-2*n)
        for A,B in zip(j,j[1:]+[j[0]+N]):
            gg=g[np.arange(A,B+1)%N]; gaps+=1; neg=np.where(gg<0)[0]; pos=np.where(gg>0)[0]
            if not(len(neg) and len(pos) and neg[0]<pos[-1]): bad+=1
    print('St.2: gaps tested',gaps,'without minus-then-plus',bad,' least number of sign changes',low,' least (changes - 2n)',ex)
    bad=gaps=0                                            # H3 with f'' = +-infinity at two angles
    for k in (2,3,4,5)*25:
        f0,f1,f2,g=trig(k); e=rng.choice([-1,1])*rng.uniform(1,6)*k*k; ph=x-rng.uniform(0,2*np.pi); s,c=np.sin(ph),np.cos(ph); q=1.5; z=abs(s)
        f0=f0+e*z**q; g=g+e*(np.sign(s)*c*(q*(q-1)*(q-2)*z**(q-3)*c*c-(2*q*(q-1)+q*q)*z**(q-1))+q*z**(q-1)*np.sign(s)*c)
        a=rng.uniform(0,2*np.pi); _,w=primal(f0,rng.choice([0,.4,.8])*np.array([np.cos(a),np.sin(a)])); j=[]
        for i in np.where(w>1e-9)[0]:
            if not j or i-j[-1]>8: j.append(i)
        if len(j)>1 and j[0]+N-j[-1]<=8: j.pop()
        if len(j)<2: continue
        for A,B in zip(j,j[1:]+[j[0]+N]):
            gg=g[np.arange(A,B+1)%N]; gaps+=1; neg=np.where(gg<0)[0]; pos=np.where(gg>0)[0]
            if not(len(neg) and len(pos) and neg[0]<pos[-1]): bad+=1
    print('St.2 with infinite second derivatives: gaps',gaps,'without minus-then-plus',bad)
    G=np.maximum(np.cos(x),0)**4; g=np.where(np.cos(x)>1e-9,12*np.sin(x)*np.cos(x)*(5*np.cos(x)**2-2),0); print('cos_+^4: sign changes',changes(g))
if PART==3:
    h=lambda q:-q*np.log(q)-(1-q)*np.log(1-q)
    q=np.clip(np.cos(x/2)**2,1e-300,1); Sg=np.where((q<1e-15)|(q>1-1e-15),0,h(np.clip(q,1e-15,1-1e-15)))
    er=0
    for _ in range(40):
        m=rng.normal(size=2); m*=np.sqrt(rng.uniform())/np.linalg.norm(m); er=max(er,abs(primal(Sg,m)[0]-h((1+np.sqrt(1-m[1]**2))/2)))
    v,w=primal(Sg,(.3,.6)); i=np.where(w>1e-9)[0]
    print('St.3: max error',er,' at (0.3,0.6):',v,'nats formula',h(.9),'bits',h(.9)/np.log(2),' ends',P[i],'weights',w[i])
