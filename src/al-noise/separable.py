"""Cold structured full-rank preparation and explicit separable extraction."""
import json,sys,time
import numpy as np
from scipy.linalg import solve_triangular,cholesky
from noise_data import OUT,save,cols,entropy_law,iv,high,low,gamma,norm,spec_error,mm,defect,prepare,fixture

def rowpolar(a):
    # Polar(A) = (A A*)^{-1/2} A. Exact polar is used only in final replay.
    t=a@a.conj().T;s,u=np.linalg.eigh((t+t.conj().T)/2)
    if s[0]<s[-1]*1e-15:
        u,s,w=np.linalg.svd(a,full_matrices=False);return u@w
    return (u/np.sqrt(s))@(u.conj().T@a)

def top_products(y,d):
    u,s,v=np.linalg.svd(y.T.reshape(-1,d,d),full_matrices=False)
    return u[:,:,0]*s[:,0,None],v[:,0,:],s

def product_columns(left,right):
    return (left[:,:,None]*right[:,None,:]).reshape(len(left),-1).T
def cold(a,m,steps=40,seed=961):
    d=int(np.sqrt(len(a)));rng=np.random.default_rng(seed)
    q=lambda:np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    x=np.concatenate([np.kron(q(),q()) for _ in range(m//(d*d))],axis=1)/np.sqrt(m/(d*d))
    if x.shape[1]!=m:raise ValueError("use complete product bases")
    prev=x;field=x;best=np.inf;history=[]
    for i in range(steps+1):
        u=rowpolar(a.conj().T@field)
        y=a@u;l,r,s=top_products(y,d)
        p=s*s;mass=p.sum(axis=1)
        cost=float(np.sum(-p*np.log2(np.maximum(p/mass[:,None],1e-300))))
        if cost<best:best=cost;win=u.copy()
        history.append(cost)
        x=product_columns(l,r)
        # Extrapolation is only a proposal; the best complete frame is kept.
        field=x+(i/(i+3))*(x-prev);prev=x
    return win,history

def weighted(y,small,bias,cycles=5):
    """Weighted best product approximation, emphasizing the low-eigenvalue space."""
    d=int(np.sqrt(len(y)));l,r,_=top_products(y,d);D=small.reshape(d,d,-1)
    for start in range(0,len(l),64):
        sl=slice(start,start+64);a=y[:,sl].T.reshape(-1,d,d)
        u=l[sl];v=r[sl];targets=y[:,sl].T@small.conj()
        def step(u,v,aa,D0):
            C=np.einsum("abk,mb->mka",D0.conj(),v,optimize=True)
            gram=C.conj().transpose(0,2,1)@(bias[None,:,None]*C)+np.eye(d)*np.sum(abs(v)**2,axis=1)[:,None,None]
            rhs=np.einsum("mab,mb->ma",aa,v.conj())+(C.conj().transpose(0,2,1)@(bias*targets)[:,:,None])[:,:,0]
            return np.linalg.solve(gram,rhs[:,:,None])[:,:,0]
        for _ in range(cycles):
            u=step(u,v,a,D);v=step(v,u,a.transpose(0,2,1),D.transpose(1,0,2))
            length=np.linalg.norm(v,axis=1);u*=length[:,None];v/=length[:,None]
        l[sl]=u;r[sl]=v
    return l,r

def extract(a,ae,u,l,r,qbase=.9):
    x=product_columns(l,r)
    # Exact columns are tensor products of printed binary factors.
    xe=gamma(16)*norm(x)
    # Verify a lower singular value of the literal matrix through its SVD.
    left,s,right=np.linalg.svd(a,full_matrices=False)
    smin=s[-1]-spec_error(a,left,s,right)-ae
    if smin<=0:raise ValueError("unresolved full rank")
    T=np.linalg.solve(a,x);prod,e=mm(a,T)
    te=(norm(prod-x)+e+xe+ae*norm(T)+gamma(16)*(norm(prod)+norm(x)))/smin
    gr,ge=mm(T,T.conj().T);gr=(gr+gr.conj().T)/2
    ell,v=np.linalg.eigh(gr)
    er=ge+spec_error(gr,v,ell,v.conj().T)+gamma(16)*norm(gr)
    maxT=np.sqrt(ell[-1]+er)+te
    t=low(iv.mpf(qbase)/(iv.mpf(maxT)**2*(1+gamma(32))))
    # S is the nominal square root of the exact whitened residual.
    S=(v*np.sqrt(np.maximum(0.,1-t*ell)))@v.conj().T;S=(S+S.conj().T)/2
    G,se=mm(S,S.conj().T);R=np.eye(len(a))-t*gr
    residual=norm(G-R)+se+t*(ge+te*(2*norm(T)+te))+gamma(64)*(1+norm(G)+t*norm(gr)+norm(R))
    # Interpret S via its polar for a possibly nonpositive nominal square root.
    # Here S is checked positive by a Hermitian eigensystem.
    eS,U=np.linalg.eigh(S)
    if eS[0]<=spec_error(S,U,eS,U.conj().T):raise ArithmeticError("residual square root not positive")
    dS=residual/np.sqrt(1-qbase)
    base,be=mm(a,S)
    y,ye=cols(base,be+ae*(1+dS)+dS,u)
    mass=low(iv.mpf(t)*(np.linalg.norm(x)**2)*(1-gamma(16*x.size+64)))
    return dict(t=t,separable_weight=mass,U=entropy_law(y,ye),factor_error=ye)

def main(m,steps):
    start=time.perf_counter();a,ae=prepare(fixture(400));a=a.reshape(400,400)
    u,h=cold(a,m,steps);y,e=cols(a,ae,u);plain=entropy_law(y,e)
    cold_seconds=time.perf_counter()-start
    eig,Q=np.linalg.eigh(a@a.conj().T);records=[]
    ls,rs,_=top_products(y,20)
    win=None;maxmass=None
    for hsize in ([0,36] if m>=1600 else [0,12,24,36]):
        ls0,rs0=(ls,rs) if not hsize else weighted(y,Q[:,:hsize],np.minimum(2e4,eig[hsize]/np.maximum(eig[:hsize],1e-15)))
        for base in ([.9] if m>=1600 else [.6,.95]):
            rec=extract(a,ae,u,ls0,rs0,base);rec.update(modes=hsize,loading=base)
            records.append(rec)
            if win is None or rec["U"]<win[0]["U"]:win=(rec,ls0.copy(),rs0.copy())
            if maxmass is None or rec["separable_weight"]>maxmass[0]["separable_weight"]:maxmass=(rec,ls0.copy(),rs0.copy())
    key=f"separable-m{m}-i{steps}"
    # A fixed seed and recipe reproduce the much larger row frame on demand.
    save(key+".json",dict(cold_U=plain,cold_seconds=cold_seconds,history=h,extract=records,best=win[0],most_separable=maxmass[0],m=m,steps=steps,seconds=time.perf_counter()-start))
    print(key,plain,win[0],maxmass[0],time.perf_counter()-start,flush=True)
if __name__=="__main__":
    for case in sys.argv[1:]:main(*map(int,case.split(":")))

