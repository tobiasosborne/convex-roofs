"""Reuse globally priced fields on a pure target with arbitrary remainders."""
import json,time
import numpy as np
from noise_data import OUT,ROOT,save,entropy_law,iv,low,high,norm,gamma,defect,prepare,fixture
from atlas import field_means

def archives():
    root=ROOT/'runs/al-copies'
    rows=[]
    for r in json.loads((root/'white-noise.json').read_text())['rows']:
        rows.append((np.array(r['b']),np.zeros(len(r['b'])),r['penalty']))
    for r in json.loads((root/'local-noise.json').read_text()):
        rows.append((np.array(r['b']),np.array(r['local']),r['shift']))
    for r in json.loads((root/'noise-fit.json').read_text())+json.loads((root/'noise-refined.json').read_text()):
        rows.append((np.array(r['b']),np.array(r['local']),r['penalty']))
    return rows

def physical(u,w,b,c,price):
    d=len(b);xi=((u*b)@w).ravel()
    A=(u*c)@u.conj().T;B=(w.T*c)@w.conj()
    M=np.outer(xi,xi.conj())-(np.kron(A,np.eye(d))+np.kron(np.eye(d),B))/2-price*np.eye(d*d)
    error=(defect(u)+defect(w.conj().T)+gamma(32*d+96))*32*(1+norm(b)**2+norm(c)+abs(price))
    return (M+M.conj().T)/2,error

def dephased_means(W,a,err):
    d=int(np.sqrt(len(a)));x=a.reshape(d,d);w=W.reshape(d,d,d,d)
    ma=sum(np.vdot(x[i],w[i,:,i,:]@x[i]).real for i in range(d))
    mb=sum(np.vdot(x[:,i],w[:,i,:,i]@x[:,i]).real for i in range(d))
    both=np.vdot(np.diag(W),abs(a.ravel())**2).real
    return np.array([np.vdot(a,W@a).real,ma,mb,both])-(gamma(32*d*d+128)+3*err)*(1+norm(W))*(1+norm(a)**2)
def expected(W,a,ae):
    return float(np.vdot(a,W@a).real)-(gamma(32*(len(a)+a.shape[1])+128)+3*ae)*(1+norm(W))*(1+norm(a)**2)
def run():
    from noise_data import mean
    start=time.perf_counter();a,ae=prepare(fixture(1));d=len(a);u,s,w=np.linalg.svd(a[:,:,0]);a=a.reshape(d*d,1)
    rng=np.random.default_rng(20281285)
    l=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));r=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    prod=np.kron(l,r).reshape(d,d,-1);pa,pe=prepare(prod);pe+=1e-13
    ga,ge=prepare(fixture(400));P=pa.reshape(d*d,-1);G=ga.reshape(d*d,-1)
    T=entropy_law(a,ae)
    Ugen=min([entropy_law(G,ge)]+[json.loads(q.read_text())['cold_U'] for q in OUT.glob('separable-*.json')])
    up=json.loads((OUT/'upper-1.json').read_text())['rows']
    whiteold=json.loads((ROOT/'runs/al-copies/mixed-upper.json').read_text())
    fields=[]
    for i,(b,c,pen) in enumerate(archives()):
        W,er=physical(u,w,b,c,pen)
        m=field_means(W,a,ae)-er
        de=dephased_means(W,a,ae)-er
        fields.append((m,de,expected(W,P,pe)-er,expected(W,G,ge)-er))
    out=[]
    for tau in [.01,.05,.2]:
        t=iv.mpf(str(tau))
        for kind in ['white','local','dephasing','product','wishart']:
            def lower(f):
                m,de,prod,gen=f
                if kind in ('white','local'):return mean(m,tau,kind=='local')
                if kind=='dephasing':return mean(de,tau,True)
                return low((1-t)*float(m[0])+t*float(prod if kind=='product' else gen))
            lows=list(map(lower,fields));L=max(lows)
            if kind in ('white','local'):
                U=next(x['U'] for x in up if x['noise']==tau and x['local']==(kind=='local'))
                if kind=='white':U=min(U,next(x['U'] for x in whiteold if x['noise']==tau))
            elif kind=='dephasing':U=high((1-t)**2*T)
            else:U=high((1-t)*T+(0 if kind=='product' else Ugen)*t)
            out.append(dict(kind=kind,noise=tau,L=L,U=U,field=int(np.argmax(lows))))
    save('remainders.json',dict(draw=20281211,product_seed=20281285,generic_upper=Ugen,rows=out,seconds=time.perf_counter()-start))
    print([(x['kind'],x['noise'],round(x['L'],3),round(x['U'],3)) for x in out])
if __name__=='__main__':run()

