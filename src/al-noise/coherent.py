"""Polynomial physical tangents with exact full-space entropy pricing."""
from itertools import product
from math import comb,factorial,prod,sqrt
import sys,time,json
import numpy as np
from scipy.optimize import linprog
from noise_data import OUT,save,save_field,cols,signal,iv,low,high,norm,gamma,defect,comp_means,mean
from atlas import field_means
from resolvent import envelope,moments,highest
from operators import spectral_floor
from polynomial_price import occupations
from refit import field_matrix,remove_indices

def fitted_field(v,y):
    """The logical field W fitted to the entropy gradients at the atoms y. A proposal: any
    Hermitian W is allowed. Returns W, the atom weights, their logical rays and Schmidt weights."""
    from scipy.linalg import solve_sylvester
    d=int(np.sqrt(len(v)));m=np.sum(abs(y)**2,axis=0);x=(y/np.sqrt(m)).T;z=x@v.conj()
    U,s,V=np.linalg.svd(x.reshape(-1,d,d));p=s*s
    g=((U*(-s*np.log2(np.maximum(p,1e-300)))[:,None,:])@V).reshape(len(x),-1)@v.conj()
    S=(z.T*m)@z.conj();rhs=(g.T*m)@z.conj();w=solve_sylvester(S,S,rhs+rhs.conj().T)
    return (w+w.conj().T)/2,m,z,p

def transverse(v,n):
    """Map coherent (n+1,n) monomials to (XX*)^j X, j=1..n."""
    D,k=v.shape;d=int(np.sqrt(D));A=v.T.reshape(k,d,d)
    zero=(0,)*k
    def add(a,i):
        t=list(a);t[i]+=1;return tuple(t)
    h={(zero,zero):np.eye(d)};maps=[];errors=[]
    I=occupations(k,n+1);J=occupations(k,n);idx={(a,b):i*len(J)+j for i,a in enumerate(I) for j,b in enumerate(J)}
    wt=lambda a:factorial(sum(a))/prod(factorial(i) for i in a)
    mult=np.array([sqrt(wt(a)*wt(b)) for a in I for b in J]);ell=k/comb(k+n,n+1)
    L=np.zeros((len(mult),k))
    for j,b in enumerate(J):
        for i in range(k):
            a=add(b,i);l=idx[a,b];L[l,i]=ell*mult[l]/wt(a)
    for step in range(2*n+1):
        nextmap={}
        for (a,b),old in h.items():
            for i in range(k):
                key=(add(a,i),b) if step%2==0 else (a,add(b,i))
                t=old@(A[i] if step%2==0 else A[i].conj().T)
                if key in nextmap:nextmap[key]+=t
                else:nextmap[key]=t
        h=nextmap
        if step%2==0 and step>0:
            level=step//2;u=dict(h)
            for _ in range(level,n):
                s={}
                for (a,b),p in u.items():
                    for i in range(k):
                        key=add(a,i),add(b,i)
                        if key in s:s[key]+=p
                        else:s[key]=p.copy()
                u=s
            M=np.zeros((D,len(mult)),complex)
            for key,mat in u.items():M[:,idx[key]]=mat.ravel()/mult[idx[key]]
            maps.append(M)
            # Each physical word has Frobenius norm <= (1+defect(v))^(2j+1).
            # Sum all word error bounds (including elevation multiplicities).
            errors.append(gamma(64*d*(2*n+1)+32*k**min(n,2)+256)*k**(n+level+1)*(1+defect(v))**(2*n+1))
    return maps,errors,L,ell

def verify_region(pre,field,shift,lo,hi,J,iters,localdim=20):
    top,m,err=pre;d=localdim;degree=len(m);Nside=len(m[0]);tail=min(hi,1-lo)
    init=np.ones(Nside)/np.sqrt(Nside);cuts=[];A=[];b=[];new=[]
    def cut(z):
        cuts.append([*np.einsum('i,kij,j->k',z.conj(),m,z,optimize=True).real,np.vdot(z,field@z).real])
    cut(init)
    X=np.unique(np.r_[np.linspace(0,1,86)**2,np.linspace(0,1,63)])
    feat=np.vander(X,degree+1,increasing=True)
    def target(x):
        p=top*x;j=np.polynomial.polynomial.polyval(p,J)
        return 2*p*j,p*j*j
    base,p2=target(X)
    def add(price):
        for peak,(l,h) in enumerate([(0.,tail),(lo,hi)]):
            _,q=envelope(p2,shift,price,l,h,False)
            g=np.where(q>0,1/(shift-np.log2(np.maximum(1e-300,q))),0.)
            A.append(np.column_stack([feat,-q,-np.full(len(q),float(peak)),np.zeros(len(q))]))
            b.append(base-p2*g)
    add(.5);add(1.5);add(3.)
    for _ in range(iters):
        a=np.array(cuts)
        mat=np.column_stack([-np.full(len(a),d),-a[:,:degree],np.zeros((len(a),2)),np.ones(len(a))])
        sol=linprog(np.r_[np.zeros(degree+1),1.,1.,-1.],A_ub=np.vstack(A+[mat]),b_ub=np.r_[np.concatenate(b),-a[:,-1]],
                    bounds=[(-5e3,5e3)]*(degree+1)+[(0,8),(-12,12),(-40,40)],method='highs')
        if not sol.success:raise ValueError(sol.message)
        pol=sol.x[:degree+1];v,bonus=sol.x[-3:-1];op=np.einsum('i,ijk->jk',pol[1:],m)-field
        val,z=highest(-op);cut(z);add(v)
        tailmax,_=envelope(p2,shift,v,0.,tail,False);peakmax,_=envelope(p2,shift,v,lo,hi,False)
        miss=max(0.,max(feat@pol-base+tailmax),max(feat@pol-base+peakmax-bonus))
        new.append((d*pol[0]-val-v-bonus-d*miss,pol.copy(),v,bonus))
    _,pol,v,bonus=max(new,key=lambda x:x[0])
    x=np.linspace(0,1,2049);base,p2=target(x);P=np.polynomial.polynomial.polyval(x,pol)
    tailmax,_=envelope(p2,shift,v,0.,tail,True);peakmax,_=envelope(p2,shift,v,lo,hi,True)
    der=lambda co:sum(i*(i-1)*abs(y) for i,y in enumerate(co))
    j=J*top**np.arange(len(J));baseco=np.r_[0,2*top*j];power=np.r_[0,top*np.convolve(j,j)]
    rad=(der(pol)+der(baseco)+der(power)/shift)/(8*2048**2)+gamma(512)*(1+sum(abs(pol))+sum(abs(baseco))+sum(abs(power)))/min(1.,shift)
    miss=max(0.,max(P-base+tailmax)+rad);ex=max(0.,max(P-base+peakmax-bonus)+rad)
    op=np.einsum('i,ijk->jk',pol[1:],m)-field
    e=float(abs(pol[1:])@err)+gamma(64*degree+128)*(norm(field)+sum(abs(c)*norm(a) for c,a in zip(pol[1:],m)))
    floor=spectral_floor(op,e)['lo']
    val=low(d*iv.mpf(pol[0])+floor-v-bonus-(d-1)*iv.mpf(miss)-ex-shift)
    return dict(bound=val,v=v,bonus=bonus,interval=[lo,hi],coeff=pol.tolist(),miss=[miss,ex])

def run(k,n,degree,N,shifts,thermal_target=None,shrink=1.):
    start=time.perf_counter();d=20
    if thermal_target is None:
        a,ae,f=signal(k);v=np.linalg.qr(a)[0];y=a@f
    else:
        from thermal import probabilities,mix
        rec=np.load(OUT/'thermal-model.npz');vv=rec['frame'];h=rec['energies']
        row=next(r for r in json.loads((OUT/'thermal.json').read_text())['rows'] if r['target']==thermal_target)
        p,sq,se,_=probabilities(h,row['beta']);a=vv*sq;ae=se+defect(vv)+gamma(32)*norm(a)
        v=vv[:,:k];b=v*(sq[:k]/np.linalg.norm(sq[:k]));y=b@mix(b,32)
    ve=defect(v)
    w,m,z,p=fitted_field(v,y)
    pre=moments(v,degree,N);top=pre[0]
    occ=occupations(k,N);field=field_matrix(w,*remove_indices(occ),len(occ)).toarray()
    maps,ers,Lin,ell=transverse(v,n)
    # Weighted polynomial regression to the physical entropy derivative.
    vals=p.ravel();wt=np.sqrt((m[:,None]*p).ravel())
    J=np.polynomial.polynomial.polyfit(vals,-np.log2(np.maximum(vals,1e-300)),n,w=wt)
    avg=float(np.sum(-m[:,None]*p*np.log2(np.maximum(p,1e-300)))/m.sum())
    J*=shrink;J[0]+=(1-shrink)*avg
    M=sum(b*T for b,T in zip(J[1:],maps));me=sum(abs(b)*e for b,e in zip(J[1:],ers))
    M-=v@(v.conj().T@M)
    C=M@Lin;R=M-C@(Lin.T/ell)
    # Conservative operator errors for polar V, feature construction and the
    # low-dimensional projection. These do not use fitted-field optimality.
    ce=(ve+gamma(32*(len(Lin)+len(v))+256))*(1+norm(M))*12+4*me
    re=4*ce+gamma(32*k+64)*norm(C)*norm(Lin)/ell
    left=v@w@v.conj().T+C@v.conj().T+v@C.conj().T
    fm=field_means(left,a,ae)-2*ce-4*ve*(1+norm(C)+norm(w))
    occm=comp_means(v,a,ae);pmerr=(ve+gamma(32*len(v)+64)+ae)*32*(1+norm(v))**2
    # An upper expectation by adding a two-sided contraction allowance.
    rm=comp_means(R,a,ae)
    rm+=2*(gamma(128*max(len(v),R.shape[1])+256)+4*ae)*(1+norm(R)**2)*(1+norm(a)**2)
    rm+=re*(2*norm(R)+re)
    from feature_metric import factor_options
    options=factor_options(R,re,v,a,ae,k,n,N)
    rows=[]
    for shift in shifts:
        j=J.copy();j[0]+=shift
        proof=[verify_region(pre,field,shift,l,h,j,8) for l,h in zip([0.,.32,.56,.78],[.32,.56,.78,1.])]
        e=min(q['bound'] for q in proof)-2*ve*(1+norm(j*top**np.arange(len(j))))-gamma(128*k+256)*(1+norm(field))*np.sqrt(len(field))
        ans=[]
        for loc in (False,True):
            for t in (0.,.01,.05,.2):
                occval=mean(occm,t,loc);masslo=max(0.,occval-pmerr);masshi=min(1.,occval+pmerr)
                # 'mean' rounds down; add ample directed scalar allowance for
                # every upper expectation (including large feature norms).
                rr=max(0.,mean(rm,t,loc)+gamma(64)*(1+max(abs(rm))))
                penalty=high(2*iv.sqrt(masshi*(1-ell+1e-13)*iv.mpf(rr)))
                for feature_bound,feature_means,feature_error in options:
                    fupper=max(0.,mean(feature_means,t,loc)+gamma(64)*(1+max(abs(feature_means))))
                    other=high(2*iv.sqrt(masshi*iv.mpf(feature_bound)*fupper)+2*feature_error*iv.sqrt(masshi*(1-masslo)))
                    penalty=min(penalty,other)
                val=low(iv.mpf(mean(fm,t,loc))+min(masslo*e,masshi*e)-shift*(1-masslo)-penalty-1e-10)
                ans.append(dict(local=loc,noise=t,L=val,transverse=penalty,mass=occval))
        rows.append(dict(shift=shift,logical_price=e,branches=proof,endpoints=ans))
        print(k,n,shift,[round(q['L'],4) for q in ans[:4]],flush=True)
    name=(f'thermal-{thermal_target}-' if thermal_target is not None else '')+f'coherent-k{k}-s{n}-j{degree}-n{N}'+(f'-scale{shrink}' if shrink!=1 else '')
    save_field('logical-'+name+'.npz',W=w)
    save(name+'.json',dict(rank=k,feature_order=n,N=N,degree=degree,shrink=shrink,fit=J.tolist(),feature_error=re,rows=rows,seconds=time.perf_counter()-start))
if __name__=='__main__':
    for case in sys.argv[1:]:
        parts=case.split(':');k,n,j,N,shifts=parts[:5];run(*map(int,(k,n,j,N)),list(map(float,shifts.split(','))),float(parts[5]) if len(parts)>5 and parts[5]!="signal" else None,float(parts[6]) if len(parts)>6 else 1.)

