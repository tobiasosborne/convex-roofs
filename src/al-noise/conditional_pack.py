"""One-party blocks of the inverse input suggest a large explicit separable part."""
import sys,time,numpy as np
from noise_data import OUT,save,cols,entropy_law,iv,high,norm,prepare,fixture
from separable import cold,extract,product_columns

def propose(a,bases=4):
    D=len(a);d=int(np.sqrt(D));rng=np.random.default_rng(20281423)
    axes=np.column_stack([np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0] for _ in range(bases)]).T
    Ginv=np.linalg.inv(a)
    w=Ginv.reshape(D,d,d)
    cols=np.einsum('iab,ma->mib',w,axes,optimize=True)
    _,s,Vh=np.linalg.svd(cols,full_matrices=False)
    A=np.repeat(axes,d,axis=0);B=Vh.conj().reshape(-1,d)
    X=product_columns(A,B);T=Ginv@X
    # Proposal only. Weight each right singular direction of the conditional
    # inverse block. Then suppress directions hitting the current overloaded mode.
    best=(0.,None,None,None);trials=[]
    for power in (1,1.5,2.,3.,5.,8.):
        amp=(s.min()/s.ravel())**power
        for it in range(9):
            b=T*amp;g=b@b.conj().T;e,u=np.linalg.eigh(g)
            mass=np.sum(amp*amp)/e[-1];trials.append(float(mass))
            if mass>best[0]:best=(float(mass),A*amp[:,None],B.copy(),dict(power=power,iter=it))
            band=u[:,-min(12,D):];prices=np.sum(abs(band.conj().T@T)**2,axis=0)/band.shape[1]
            # Bounded logarithmic weight update to avoid erasing a direction.
            score=prices*mass
            amp*=np.exp(-.32*np.clip(score-1,-1,2.4))
            amp/=max(amp)
    return best,trials
def run(m,steps):
    tic=time.perf_counter();a,ae=prepare(fixture(400));a=a.reshape(400,400)
    best,trials=propose(a);_,l,r,settings=best
    X=product_columns(l,r);T=np.linalg.solve(a,X);g=T@T.conj().T;e,v=np.linalg.eigh(g)
    base=a@((v*np.sqrt(np.maximum(0.,1-.9*e/e[-1])))@v.conj().T)
    search=time.perf_counter()-tic;u,h=cold(base,m,steps)
    rec=extract(a,ae,u,l,r,.9)
    save('conditional-separable.json',dict(m=m,steps=steps,condition_search_seconds=search,
         seconds=time.perf_counter()-tic,verified=rec,proposal=settings,history=trials,residual_nominal_cost=h[-1]))
    print(rec, time.perf_counter()-tic,flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))

