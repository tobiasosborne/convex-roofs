"""Small-rank polynomial floors. Exact coefficient identities, validated BLAS errors.

A polynomial in the ordered Schmidt probabilities is expensive to lift. A sum
of scalar polynomial functions of the individual probabilities needs only
matrix products of the r support amplitudes, collected in monomials.
"""

import math
import numpy as np
from bounds import gamma,high,iv,low,mm,norm,spec_error
from polynomial_price import lift,occupations
from support_caps import Support

def entropy_coeff(nodes):
    # Confluent interpolation at zero (value) and positive nodes (value, slope).
    if len(set(nodes))!=len(nodes) or min(nodes)<=0:raise ValueError("distinct positive nodes required")
    degree=2*len(nodes);rows=[];rhs=[]
    for a in nodes:
        x=iv.mpf(float(a));ln=iv.ln(x)
        rows.extend([[x**i for i in range(1,degree+1)],[i*x**(i-1) for i in range(1,degree+1)]])
        rhs.extend([-x*ln/iv.ln(2),-(1+ln)/iv.ln(2)])
    c=iv.lu_solve(iv.matrix(rows),iv.matrix(rhs))
    return np.array([low(c[i]) for i in range(degree)])

def weights(occ):
    n=sum(occ[0])
    return np.sqrt([math.factorial(n)/math.prod(math.factorial(k) for k in a) for a in occ])

def symbol(amps,n):
    """Symbol of tr((A A*)^n) using ||A A* ...||_F², n alternating factors."""
    d,_,r=amps.shape
    zero=(0,)*r
    polys={(zero,zero):(np.eye(d),0.)}
    for t in range(n):
        nxt={}
        for (a,b),(old,e) in polys.items():
            for i in range(r):
                aa=list(a);bb=list(b)
                (aa if t%2==0 else bb)[i]+=1
                key=tuple(aa),tuple(bb)
                v=amps[:,:,i] if t%2==0 else amps[:,:,i].conj().T
                prod,err=mm(old,v)
                # ||v||op <= ||v||F < 1.01 for each supplied near-isometry.
                err+=1.01*e
                if key in nxt:
                    prev,ep=nxt[key]
                    err+=ep+gamma(8)*(norm(prev)+norm(prod))
                    prod=prev+prod
                nxt[key]=prod,err*(1+gamma(16))
        polys=nxt
    occ=occupations(r,n)
    a,b=map(np.asarray,zip(*polys))
    c=np.stack([m.ravel() for m,e in polys.values()])
    er=np.array([e for m,e in polys.values()]);cn=2*np.linalg.norm(c,axis=1)+1e-140
    size=len(occ);wt=weights(occ);op=np.zeros((size,size),complex);err=np.zeros_like(op.real)
    def lookup(t):
        # Kronecker encoding of occupation vectors is injective through degree n.
        radix=(n+1)**np.arange(r);encoded=np.asarray(occ)@radix
        order=np.argsort(encoded)
        return order[np.searchsorted(encoded[order],t@radix)]
    for i in range(0,len(c),40):
        ix=slice(i,i+40)
        left=lookup(a[ix,None,:]+b[None,:,:])
        right=lookup(b[ix,None,:]+a[None,:,:])
        den=wt[left]*wt[right]
        gram=c[ix].conj()@c.T
        local=(er[ix,None]*cn+cn[ix,None]*er+er[ix,None]*er+
               gamma(8*d*d+32)*cn[ix,None]*cn+1e-135)/den
        # Each entry sums at most len(c)^2 terms throughout this construction.
        local+=gamma(4*len(c)**2+32)*abs(gram)/den
        np.add.at(op,(left,right),gram/den)
        np.add.at(err,(left,right),local)
    rad=norm(err)*(1+gamma(4*len(c)**2+32))+gamma(8)*norm(op)
    return (op+op.conj().T)/2,rad,occ

def moment_price(factor,w,nodes,orders):
    sp=Support(factor,w);r,d=sp.r,sp.d
    co=entropy_coeff(nodes);k=len(co)
    if r>4 or k>8 or min(orders)<k or math.comb(max(orders)+r-1,r-1)>1500:
        raise ValueError("dense reference budget exceeded")
    # Use the exact binary near-isometry V for the polynomial. Move the
    # entropy itself across its distance to the true frame, once.
    amp=sp.v.reshape(d,d,r)
    occ=occupations(r,1);op=-sp.w.copy();er=0.
    ans=[]
    for n in range(1,max(orders)+1):
        if n<=k:
            v,ve,_=symbol(amp,n)
            er+=abs(co[n-1])*ve+gamma(16)*(norm(op)+abs(co[n-1])*norm(v))
            op+=co[n-1]*v
        if n in orders:
            lam,u=np.linalg.eigh(op)
            floor=lam[0]-er-spec_error(op,u,lam,u.conj().T)-sp.qerr*(10*np.sqrt(d)+10)-sp.pad
            ans.append(dict(order=n,side=len(op),L=max(0.,float(sp.mean-sp.mean_error+floor-sp.pad)),
                            price_lower=float(floor),symbol_error=er))
        if n<max(orders):op,er,occ=lift(op,er,occ)
    return ans

