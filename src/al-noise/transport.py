"""Two wide products per cold iteration; full polar and entropies for the final law."""
import sys,time,numpy as np
from scipy.linalg import solve_triangular,cholesky
from separable import top_products,product_columns,rowpolar,extract,weighted
from noise_data import OUT,save,cols,entropy_law,prepare,fixture
def fast_products(Y,right):
    u=right
    for _ in range(3):
        l=np.einsum('mab,mb->ma',Y,u.conj(),optimize=True)
        l/=np.maximum(1e-100,np.linalg.norm(l,axis=1))[:,None]
        u=np.einsum('ma,mab->mb',l.conj(),Y,optimize=True)
        u/=np.maximum(1e-100,np.linalg.norm(u,axis=1))[:,None]
    left=np.einsum('mab,mb->ma',Y,u.conj(),optimize=True)
    return left,u

def generate(a,m,steps,polish=0):
    d=int(np.sqrt(len(a)));rng=np.random.default_rng(961)
    qr=lambda:np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    x=np.concatenate([np.kron(qr(),qr()) for _ in range(m//(d*d))],axis=1)/np.sqrt(m/(d*d))
    if x.shape[1]!=m:raise ValueError("use complete product bases")
    prev=x;field=x;best=np.inf;history=[]
    for j in range(steps+polish+1):
        try:
            K=cholesky(field@field.conj().T,lower=True,check_finite=False)
            F=rowpolar(a.conj().T@K)
            transform=solve_triangular(K.T,(a@F).T,lower=False,check_finite=False).T
            y=transform@field
        except np.linalg.LinAlgError:y=a@rowpolar(a.conj().T@field)
        if j>=steps and polish:
            Y=y.T.reshape(-1,d,d)
            l,s,h=np.linalg.svd(Y,full_matrices=False)
            p=s*s;ell=-np.log2(np.maximum(p/p.sum(axis=1)[:,None],1e-300))
            val=float(np.sum(p*ell));history.append((j,val))
            if val<best:best=val;winner=field.copy()
            # Project a physical entropy-gradient step back to the exact input
            # orbit at the next iteration. All extrapolations are proposals.
            lr=.105
            x=((l*(s*(1-lr*ell))[:,None,:])@h).reshape(m,-1).T
            it=(j-steps)%36;field=x+it/(it+4)*(x-prev);prev=x
            continue
        if j%12==0 or j==steps:
            l,r,s=top_products(y,d);p=s*s
            value=float(-np.sum(p*np.log2(np.maximum(p/p.sum(axis=1)[:,None],1e-300))))
            history.append((j,value))
            if value<best:best=value;winner=field.copy()
        else:l,r=fast_products(y.T.reshape(-1,d,d),r)
        x=product_columns(l,r);field=x+j/(j+3)*(x-prev);prev=x
    # The direct polar costs more once but makes a stable final law even if a
    # proposed square transport was poorly conditioned.
    return rowpolar(a.conj().T@winner),history
def run(m,steps,polish=0,archive=0):
    start=time.perf_counter();a,ae=prepare(fixture(400));a=a.reshape(400,400)
    u,h=generate(a,m,steps,polish);y,e=cols(a,ae,u);plain=entropy_law(y,e);cold_seconds=time.perf_counter()-start
    if archive:
        from packed_law import pack,run as replay_pack
        path=OUT/f'generic-{m}-law.npz';pack(u,path);replay_pack(path)
    # Normalized, literal product factors are available even if the extracted
    # mass is very small. Refit the 36 low modes only for a second candidate.
    l,r,_=top_products(y,20);best=extract(a,ae,u,l,r,.9)
    ev,Q=np.linalg.eigh(a@a.conj().T)
    l,r=weighted(y,Q[:,:36],np.minimum(2e4,ev[36]/np.maximum(ev[:36],1e-15)),cycles=3)
    most=extract(a,ae,u,l,r,.9)
    save(f'separable-transport-m{m}-i{steps}'+(f'-p{polish}' if polish else '')+'.json',dict(m=m,steps=steps,polish=polish,cold_U=plain,cold_seconds=cold_seconds,
         best=best,most_separable=most,history=h,seconds=time.perf_counter()-start))
    print(m,steps,plain,best['U'],most['separable_weight'],time.perf_counter()-start,flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))

