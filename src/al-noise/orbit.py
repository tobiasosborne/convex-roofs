"""Optimize several completed diagonals at once. Exact constraints use small row polars."""
import time,sys,json
import numpy as np
from scipy.optimize import minimize
from noise_data import OUT,ROOT,save,cols,entropy_law,iv,high,norm,gamma,defect,signal,prepare,fixture,spec_error

def budgets(s,t,local):
    d=len(s);w=t*(1-t)/d if local else 0
    dust=w*(s[:,None]**2+s[None,:]**2)+(t*t if local else t)/d**2
    h=(1-t)**(2 if local else 1)
    return np.column_stack([np.sqrt(h)*s,np.diag(np.sqrt(np.diag(dust)))]),np.sqrt(dust)

def model(T,V,raw,cap,i,j):
    u,s,h=np.linalg.svd(T,full_matrices=False);f=u@h
    length=np.linalg.norm(V,axis=1);w=V/length[:,None]
    x=np.zeros((T.shape[1],len(raw),len(raw)))
    z=raw@f;d=len(raw);x[:,np.arange(d),np.arange(d)]=z.T
    x[:,i,j]=x[:,j,i]=(cap[i,j,None]*w[:,:-1]).T
    return x,f,w,(u,s,h,length)

def train(s,t,local,prior,steps=110,seed=351):
    d=len(s);raw,cap=budgets(s,t,local);h=np.dot(raw[:,0],raw[:,0]);i,j=np.triu_indices(d,1)
    m=2*d+3;n=d+1;N=n*m;rng=np.random.default_rng(seed)
    T=np.zeros((n,m));T[0,0]=1;T[1:,2:2+d]=np.eye(d);V=np.zeros((len(i),m+1));V[:,-1]=1.
    if prior:
        a=prior['a'];T[0,:2]=np.sqrt([max(0.,1-a/h),min(1.,a/h)])
        V[:,1]=np.minimum(1,np.sqrt(a)*np.array(prior['profile'])/cap[i,j])
        V[:,-1]=np.sqrt(np.maximum(0.,1-V[:,1]**2))
    T+=.06*rng.normal(size=T.shape)/np.sqrt(m)
    V+=.08*rng.normal(size=V.shape)/np.sqrt(m)
    def evaluate(vec):
        T=vec[:N].reshape(n,m);V=vec[N:].reshape(-1,m+1)
        x,f,w,(u,sv,vh,length)=model(T,V,raw,cap,i,j)
        l,sigma,r=np.linalg.svd(x);p=sigma*sigma
        ell=-np.log2(np.maximum(p/np.maximum(p.sum(axis=1)[:,None],1e-300),1e-300))
        grad=2*(l*(sigma*ell)[:,None,:])@r
        gt=raw.T@np.diagonal(grad,axis1=1,axis2=2).T
        gt=u.T@gt;E=gt@vh.T
        gt=u@((gt-E@vh)/sv[:,None]+((E-E.T)/(sv[:,None]+sv[None,:]))@vh)
        gg=np.zeros_like(V);gg[:,:-1]=((grad[:,i,j]+grad[:,j,i])*cap[i,j]).T
        gg=(gg-w*np.sum(w*gg,axis=1)[:,None])/length[:,None]
        return float(np.sum(ell*p)),np.r_[gt.ravel(),gg.ravel()]
    res=minimize(evaluate,np.r_[T.ravel(),V.ravel()],jac=True,method='L-BFGS-B',
        options=dict(maxiter=steps,ftol=1e-13,gtol=1e-8,maxcor=6))
    _,f,w,_=model(res.x[:N].reshape(n,m),res.x[N:].reshape(-1,m+1),raw,cap,i,j)
    return f,w,res.nit

def replay(s,ds,t,local,f,w):
    raw,cap=budgets(s,t,local);d=len(s);i,j=np.triu_indices(d,1)
    # Exact recipe uses the polar row frame and the exact normalization of each
    # row including a slack coordinate for the product remainder.
    z,ze=cols(raw,0.,f);y=np.zeros((f.shape[1],d,d),dtype=np.result_type(f,w,float))
    y[:,np.arange(d),np.arange(d)]=z.T
    y[:,i,j]=y[:,j,i]=(w[:,:-1]*cap[i,j,None]).T
    de=np.max(abs(np.linalg.norm(w,axis=1)-1))+gamma(8*w.shape[1]+32)
    # All sqrt dust entries are norms of [sqrt(t(1-t)/d)s_i,...,t/d].
    # Summing coordinatewise squared perturbations bounds the whole profile.
    err=ze+(1+2*np.sqrt(2))*ds+3*de+gamma(64*(d*d+f.shape[1])+256)*12
    return entropy_law(y.reshape(len(y),-1).T,err)
def run(k,steps):
    if k==1:
        a,e=prepare(fixture(1));y=a.reshape(400,1)
    else:
        a,e,f=signal(k);y,e=cols(a,e,f)
    old=json.loads((OUT/f'upper-{k}.json').read_text())['rows'];start=time.perf_counter();records=[]
    for row in old:
        t=row['noise'];loc=row['local'];total=iv.mpf(0);frames={}
        for i,col in enumerate(y.T):
            u,s,v=np.linalg.svd(col.reshape(20,20));se=spec_error(col.reshape(20,20),u,s,v)+e
            mass=np.linalg.norm(s);mh=high((iv.mpf(mass)*(1+gamma(256))+se)**2)
            if mass<4*se:
                total+=mh*iv.ln(20)/iv.ln(2);continue
            ds=2*se/(mass-se)+gamma(256);s/=mass
            f,w,nit=train(s,t,loc,row['preparations'][i],steps)
            frames[f'f{i}']=f;frames[f'w{i}']=w
            total+=iv.mpf(mh)*replay(s,ds,t,loc,f,w)
        U=high(total);file=f"orbit-k{k}-{'local' if loc else 'white'}-{t}.npz"
        np.savez_compressed(OUT/file,**frames)
        records.append(dict(noise=t,local=loc,U=U,frame=file,seconds=time.perf_counter()-start))
        print(k,loc,t,U,flush=True)
    save(f'orbit-{k}.json',dict(rank=k,steps=steps,rows=records,seconds=time.perf_counter()-start))
if __name__=='__main__':
    for s in sys.argv[1:]:run(*map(int,s.split(':')))

