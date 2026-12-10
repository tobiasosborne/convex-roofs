"""Small exchange on physical rays for a positive field. Only post-pricing is a bound."""
import sys,time,numpy as np
from scipy.optimize import linprog
from noise_data import OUT,save,cols,signal,gradient_field,comp_means,mean,iv,low,high
from resolvent import moments,certificate
from directions import Tables,cp2

def competitors(B,starts):
    d=int(np.sqrt(len(B)));u=starts.copy();r0=None
    for _ in range(6):
        X=(u@B.T).reshape(-1,d,d);left,b,right=np.linalg.svd(X)
        q0=b/np.linalg.norm(b,axis=1)[:,None]
        # Two competing Schmidt basins, including nearly-product rays.
        g=np.full_like(b,.002);g[:,0]=1.
        t=np.stack([q0,g],axis=1);t/=np.linalg.norm(t,axis=2)[:,:,None]
        for j in range(45):
            p=t*t
            grad=np.sum(t*b[:,None,:],axis=2)[:,:,None]*b[:,None,:]+t*np.log2(np.maximum(p,1e-300))
            grad-=t*np.sum(t*grad,axis=2)[:,:,None];t=np.maximum(1e-9,t+.06*grad)
            t/=np.linalg.norm(t,axis=2)[:,:,None]
        H=-np.sum(t*t*np.log2(t*t),axis=2);v=np.sum(t*b[:,None,:],axis=2)**2-H
        win=np.argmax(v,axis=1);ix=np.arange(len(t));r=t[ix,win]
        y=((left*r[:,None,:])@right).reshape(len(u),-1)
        u=y@B.conj();u/=np.linalg.norm(u,axis=1)[:,None]
    return y,H[ix,win]

def train(a,f,c,seed=958):
    k=a.shape[1];rng=np.random.default_rng(seed)
    v=np.linalg.qr(a)[0];b0=gradient_field(a,f,c)
    F=np.linalg.qr(np.column_stack([v,b0]))[0]
    # Diagonal weights on a dictionary of positive rank-one directions.
    D=[b0[:,j]/np.linalg.norm(b0[:,j]) for j in range(k)]
    for q in (v,b0):
        for j in range(4*k):
            z=rng.normal(size=k)+1j*rng.normal(size=k);x=q@z;D.append(x/np.linalg.norm(x))
    for j in range(6*k):
        z=rng.normal(size=k)+1j*rng.normal(size=k);x=b0@z+.25*v@(rng.normal(size=k)+1j*rng.normal(size=k));D.append(x/np.linalg.norm(x))
    D=np.array(D).T;df=F.conj().T@D;target=np.sum(abs(D.conj().T@a)**2,axis=1)
    y=(a@f).T;y/=np.linalg.norm(y,axis=1)[:,None]
    p=np.linalg.svd(y.reshape(-1,20,20),compute_uv=False)**2;H=-(p*np.log2(np.maximum(p,1e-300))).sum(axis=1)
    data=[abs(y@D.conj())**2];rhs=[H+c];B=b0
    best=(-np.inf,None);history=[]
    for step in range(12):
        z=rng.normal(size=(28,k))+1j*rng.normal(size=(28,k));z/=np.linalg.norm(z,axis=1)[:,None]
        y,H=competitors(B,z);exc=np.max(np.sum(abs(y@B.conj())**2,axis=1)-H)-c
        value=np.linalg.norm(B.conj().T@a)**2-c-max(0.,exc);history.append(value)
        if value>best[0]:best=(value,B.copy())
        data.append(abs(y@D.conj())**2);rhs.append(H+c)
        sol=linprog(-target,A_ub=np.vstack(data),b_ub=np.concatenate(rhs),bounds=(0,12),method='highs')
        if not sol.success:break
        T=(df*sol.x)@df.conj().T;ell,u=np.linalg.eigh(T)
        B=F@(u[:,-k:]*np.sqrt(np.maximum(0.,ell[-k:])))
    return best[1],history

def run(k,c,degree,N):
    tic=time.perf_counter();a,e,f=signal(k);B,h=train(a,f,c)
    B/=np.linalg.norm(B,2)
    pre=moments(B,degree,N);m=comp_means(B,a,e)
    bound,rows=certificate(B,c,pre,[0.,.32,.56,.78,1.],9)
    if k==2:
        tab=Tables(c,1.01,20,1536);direct,_=cp2(B,tab,50);bound=min(bound,direct)
    end=[dict(local=l,noise=t,L=low(iv.mpf(mean(m,t,l))/bound-c)) for l in (False,True) for t in (0.,.01,.05,.2)]
    name=f'fit-{k}-{c}-{degree}-{N}';np.savez_compressed(OUT/(name+'.npz'),B=B)
    save(name+'.json',dict(rank=k,c=c,cap=bound,degree=degree,N=N,polynomial=rows,endpoints=end,trial=h,seconds=time.perf_counter()-tic))
    print(k,c,[round(q['L'],4) for q in end[:4]],flush=True)
if __name__=='__main__':
    for s in sys.argv[1:]:
        k,c,j,N=s.split(':');run(int(k),float(c),int(j),int(N))

