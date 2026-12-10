"""One replayable random two-site Hamiltonian, interval Gibbs weights and a cold law."""
import json,sys,time
import numpy as np
from noise_data import OUT,ROOT,save,cols,entropy_law,iv,low,high,norm,gamma,defect,mm
from directions import Tables
from bounds import spectral_norm_bounds,entropy_interval
from direct import spectral_models
from separable import rowpolar

def hamiltonian(d,seed=20281231):
    rng=np.random.default_rng(seed);D=d*d
    x=rng.normal(size=(D,D))+1j*rng.normal(size=(D,D))
    h,v=np.linalg.eigh((x+x.conj().T)/np.sqrt(2*D))
    return h,v

def probabilities(h,beta):
    # Shift by the lowest energy before evaluating. Underflows rounded up
    # to the smallest binary value are harmless in the sqrt interval.
    x=[iv.exp(-iv.mpf(beta)*(iv.mpf(float(t))-float(h[0]))) for t in h]
    z=sum(x);p=np.array([float((q/z).mid) for q in x])
    sq=np.sqrt(p)
    er=high(iv.sqrt(sum((max(abs(low(iv.sqrt(q/z))-b),abs(high(iv.sqrt(q/z))-b))+1e-300)**2 for q,b in zip(x,sq)))+1e-140)
    return p,sq,er,high(sum((q/z)**2 for q in x))

def beta_for(h,ground):
    lo,hi=0.,1.
    while 1/np.exp(-hi*(h-h[0])).sum()<ground:hi*=2
    for _ in range(65):
        mid=(lo+hi)/2
        if 1/np.exp(-mid*(h-h[0])).sum()<ground:lo=mid
        else:hi=mid
    return (lo+hi)/2

def costs(y,d):
    s=np.linalg.svd(y.T.reshape(-1,d,d),compute_uv=False);p=s*s
    return -(p*np.log2(np.maximum(p/np.maximum(p.sum(axis=1)[:,None],1e-300),1e-300))).sum(axis=1)
def mix(a,steps=34):
    # Several copies of the eigenensemble. Rotate pairs; keep the best frame.
    D,k=a.shape;d=int(np.sqrt(D));rng=np.random.default_rng(1284)
    reps=2;u=np.tile(np.eye(k,dtype=complex),(1,reps))/np.sqrt(reps)
    for it in range(steps):
        ids=rng.permutation(k*reps).reshape(2,-1);q,r=ids
        y=a@u;l=y[:,q];b=y[:,r];old=costs(l,d)+costs(b,d)
        win=np.zeros(len(q));phase=np.ones(len(q),complex)
        for t in [.18,.43,.76]:
            for ph in [1.,1j,-1.,-1j]:
                p=np.cos(t);s=np.sin(t)
                val=costs(p*l+ph*s*b,d)+costs(-np.conj(ph)*s*l+p*b,d)
                good=val<old;old=np.minimum(old,val);win[good]=t;phase[good]=ph
        x=u[:,q].copy();z=u[:,r].copy()
        u[:,q]=np.cos(win)*x+phase*np.sin(win)*z;u[:,r]=-phase.conj()*np.sin(win)*x+np.cos(win)*z
    return u

def costs_of_fields(v,rows):
    # Every literal rank-one test here is physically global.
    d=int(np.sqrt(len(v)));res=[]
    for shift in [.85,1.3,2.,3.]:
        table=Tables(shift,1.01,d,1536)
        for i in range(min(6,len(v))):
            a=v[:,i].reshape(d,d);u,s,w=np.linalg.svd(a)
            g=((u*(s*(shift-np.log2(np.maximum(s*s,1e-300)))))@w).ravel()
            _,b,_,e,_,_=spectral_models(g.reshape(1,d,d))
            alpha=table.homogeneous((b+e[:,None])**2)[0]
            m=np.abs(v.conj().T@g)**2
            de=(gamma(24*len(v)+64)+2*defect(v))*(1+norm(g)**2)
            res.append((m-de,shift,alpha,norm(g)**2))
    return res

def run(d=20):
    tic=time.perf_counter();h,v=hamiltonian(d);D=d*d
    np.savez_compressed(OUT/'thermal-model.npz',energies=h,frame=v)
    f=costs_of_fields(v,None);vd=defect(v);results=[]
    for target in [.99,.90,.50,.10,'hot','infinite']:
        t0=time.perf_counter()
        beta=beta_for(h,target) if isinstance(target,float) else .014 if target=='hot' else 0.
        p,sq,pe,purity=probabilities(h,beta);a=v*sq;ae=pe+vd+gamma(16)*norm(a)
        rho,re=mm(a,a.conj().T);re+=ae*(2+ae)
        gram=rho.reshape(d,d,d,d);A=np.einsum('abcb->ac',gram);B=np.einsum('abad->bd',gram)
        rerr=d*(re+gamma(4*d+32)*norm(rho))
        # Exact Gibbs entropy via log Z and mean energy avoids small-q logs.
        xs=[iv.exp(-iv.mpf(beta)*(iv.mpf(float(x))-float(h[0]))) for x in h];Z=sum(xs)
        H=high((iv.ln(Z)+iv.mpf(beta)*sum(q*(iv.mpf(float(x))-float(h[0])) for q,x in zip(xs,h))/Z)/iv.ln(2))
        cond=max(0.,max(entropy_interval(x,rerr)[0] for x in (A,B))-H-1e-12)
        fern=max(float(m@p)/alpha-c-(3*pe+gamma(8*D+32))*(1+G)/alpha for m,c,alpha,G in f)-1e-11
        caf,_=spectral_norm_bounds(rho,re,d)
        wh=max(caf.values());L=max(0.,cond,fern,wh)
        ball=purity<=low(1/iv.mpf(D-1))
        U=entropy_law(a,ae);k=min(np.searchsorted(np.cumsum(p),.99999)+1,24,D)
        if ball:U=L=0.
        else:
            u=mix(a[:,:k],steps=20 if k<10 else 14)
            y,err=cols(a[:,:k],ae,u)
            U=min(U,high(iv.mpf(entropy_law(y,err))+entropy_law(a[:,k:],ae)) if k<D else entropy_law(y,err))
        results.append(dict(target=target,beta=beta,ground=p[0],purity_upper=purity,
               conditional=cond,schmidt_field=fern,CAF=wh,L=L,U=U,mixed_modes=int(k),
               separable_ball=bool(ball),seconds=time.perf_counter()-t0))
        save('thermal.json',dict(seed=20281231,dimension=d,rows=results,seconds=time.perf_counter()-tic))
        print(target,beta,L,U,flush=True)
if __name__=='__main__':run()

