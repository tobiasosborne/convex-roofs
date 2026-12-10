"""An optional global degree-four floor for the support-cap tree.

Hermite-interpolate the entropy from below. Recover the exact polynomial's
unique symmetric-power operator up to a validated Frobenius radius from a
redundant sampling frame. Then elevate the number of copies. Small ranks only.
"""
import math
from itertools import combinations_with_replacement
import numpy as np
from bounds import defect, gamma, high, iv, low, mm, norm, spec_error
from direct import spectral_models
from support_caps import Support

def occupations(r,n):
    return [tuple(np.bincount(k,minlength=r)) for k in combinations_with_replacement(range(r),n)]

def interpolate_nodes(nodes):
    # p(0)=0. Its remaining four coefficients match f and f' at two nodes.
    rows=[];values=[]
    for a in nodes:
        x=iv.mpf(float(a));ln=iv.ln(x)
        rows.extend([[x**i for i in range(1,5)],[i*x**(i-1) for i in range(1,5)]])
        values.extend([-x*ln/iv.ln(2),-(1+ln)/iv.ln(2)])
    c=iv.lu_solve(iv.matrix(rows),iv.matrix(values))
    coeff=np.array([low(c[i]) for i in range(4)])
    return coeff

def evaluation(rays,occ):
    d=sum(occ[0]);r=len(occ[0])
    ex=np.asarray(occ)
    weights=np.sqrt([math.factorial(d)/math.prod(math.factorial(k) for k in a) for a in occ])
    z=np.prod(rays[:,None,:]**ex[None,:,:],axis=-1)*weights
    i,j=np.triu_indices(len(occ),1)
    pair=z[:,i].conj()*z[:,j]*np.sqrt(2)
    return np.column_stack([abs(z)**2,pair.real,-pair.imag])

def lift(op,err,occ):
    r=len(occ[0]);n=sum(occ[0])+1
    new=occupations(r,n);where={a:k for k,a in enumerate(new)}
    out=np.zeros((len(new),len(new)),complex)
    for i in range(r):
        ind=[];weights=[]
        for a in occ:
            b=list(a);b[i]+=1;ind.append(where[tuple(b)])
            weights.append(math.sqrt(b[i]/n))
        wt=np.array(weights)
        out[np.ix_(ind,ind)]+=wt[:,None]*op*wt
    # Exact unital positive lifting contracts Hermitian operator norm.
    return out,err+gamma(16*r+32)*(1+norm(op))*r,new

def polynomial_floors(factor,field,*,nodes=None,orders=(4,8,12),seed=8017):
    sp=Support(factor,field);r,d=sp.r,sp.d
    if r>4 or min(orders)<4 or math.comb(max(orders)+r-1,r-1)>1500:
        raise ValueError("dense degree-four reference budget exceeded")
    c=interpolate_nodes((.40/d,2.50/d) if nodes is None else nodes)
    occ=occupations(r,4);side=len(occ);rows=2*side**2+32
    rng=np.random.default_rng(seed)
    rays=rng.normal(size=(rows,r))+1j*rng.normal(size=(rows,r))
    rays/=np.linalg.norm(rays,axis=1)[:,None]
    design=evaluation(rays,occ)
    # Row error for exact normalized ray. Integer powers here are at most four.
    dre=gamma(64*(r+4))*side*math.sqrt(rows)
    y=[];errors=[]
    for zz in np.array_split(rays,max(1,rows//48)):
        a=(zz@sp.v.T).reshape(-1,d,d)
        _,s,_,er,_,_=spectral_models(a)
        er+=sp.qerr+sp.pad
        p=s*s
        value=p*(c[0]+p*(c[1]+p*(c[2]+p*c[3])))
        y.extend(value.sum(axis=1)-np.sum(zz.conj()*(zz@field.T),axis=1).real)
        hi=(s[:,0]+er)**2*(1+gamma(32))
        deriv=sum((i+1)*abs(k)*hi**i for i,k in enumerate(c))
        errors.extend(deriv*(3*er+gamma(16*d+32))+sp.pad*(1+sp.wn)
                      +gamma(32*d+64)*(1+deriv))
    y=np.asarray(y)
    u,s,vh=np.linalg.svd(design,full_matrices=False)
    sigma=s[-1]-spec_error(design,u,s,vh)-dre
    if sigma<=0:raise ArithmeticError("sampling frame has no validated lower singular value")
    coeff=vh.T@((u.T@y)/s)
    # The exact Hermitian coefficient vector produces the exact polynomial at
    # all sample rays. Invert this overdetermined linear equation by its least
    # singular value, regardless of how coeff was proposed.
    residual=norm(design@coeff-y)+gamma(8*len(coeff)+32)*norm(design)*norm(coeff)
    err=(residual+dre*norm(coeff)+norm(errors)+gamma(8)*(1+norm(y)))/sigma
    op=np.diag(coeff[:side].astype(complex))
    i,j=np.triu_indices(side,1);pairs=len(i)
    op[i,j]=(coeff[side:side+pairs]+1j*coeff[side+pairs:])/np.sqrt(2)
    op[j,i]=op[i,j].conj()
    err+=gamma(16)*norm(coeff)
    result=[]
    for n in range(4,max(orders)+1):
        if n in orders:
            lam,v=np.linalg.eigh(op)
            floor=lam[0]-spec_error(op,v,lam,v.conj().T)-err-sp.pad
            result.append(dict(order=n,dimension=len(op),L=max(0.,float(sp.mean-sp.mean_error+floor-sp.pad)),
                               price_lower=float(floor),symbol_error=float(err),frame_smin=float(sigma)))
        if n<max(orders):op,err,occ=lift(op,err,occ)
    return result

