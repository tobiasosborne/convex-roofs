"""Cold preparation of a thermal compression using the row polar derivative."""
import json,time
import numpy as np
from scipy.optimize import minimize
from noise_data import OUT,save,cols,entropy_law,iv,high,norm,gamma,defect
from thermal import probabilities

def polar_value(Y,a):
    k,m=Y.shape;D=len(a);d=int(np.sqrt(D))
    u,s,vh=np.linalg.svd(Y,full_matrices=False)
    if s[-1]<1e-10:raise ArithmeticError("singular trial polar parameter")
    f=u@vh
    x=(a@f).T.reshape(-1,d,d);U,sv,Vh=np.linalg.svd(x)
    p=sv*sv;mass=p.sum(axis=1)
    ell=-np.log2(np.maximum(p/np.maximum(mass[:,None],1e-300),1e-300))
    val=float(np.sum(p*ell));b=((U*(sv*ell)[:,None,:])@Vh).reshape(m,-1).T
    G=2*a.conj().T@b;G0=u.conj().T@G;E=G0@vh.conj().T
    grad=u@((G0-E@vh)/s[:,None]+((E-E.conj().T)/(s[:,None]+s[None,:]))@vh)
    return val,grad,f
def fit(a,steps,seed=481):
    k=a.shape[1];m=2*k+1;rng=np.random.default_rng(seed)
    q=np.linalg.qr(rng.normal(size=(m,k))+1j*rng.normal(size=(m,k)))[0].conj().T
    def fun(t):
        val,gr,_=polar_value(t.view(complex).reshape(k,m),a)
        return val,np.ascontiguousarray(gr).view(float).ravel()
    res=minimize(fun,np.ascontiguousarray(q).view(float).ravel(),jac=True,method='L-BFGS-B',
             options=dict(maxiter=steps,ftol=1e-13,gtol=1e-8,maxcor=7))
    return polar_value(res.x.view(complex).reshape(k,m),a)[2],res.nit
def run():
    model=np.load(OUT/'thermal-model.npz');V=model['frame'];h=model['energies'];D=len(h);d=int(np.sqrt(D))
    tt=json.loads((OUT/'thermal.json').read_text())['rows'];start=time.perf_counter();rows=[]
    for r in tt[:4]:
        p,sq,se,_=probabilities(h,r['beta']);a=V*sq;ae=se+defect(V)+gamma(32)*norm(a)
        orders={.99:[5],.9:[8,16],.5:[24,48],.1:[40,100]}[r['target']]
        for k in orders:
            tic=time.perf_counter();f,nit=fit(a[:,:k],130 if k<=48 else 70)
            y,err=cols(a[:,:k],ae,f)
            U=high(iv.mpf(entropy_law(y,err))+entropy_law(a[:,k:],ae))
            rows.append(dict(target=r['target'],modes=k,iterations=nit,U=U,seconds=time.perf_counter()-tic))
            print(r['target'],k,U,flush=True)
            np.savez_compressed(OUT/f"thermal-law-{r['target']}-{k}.npz",frame=f)
            save('thermal-preparations.json',dict(rows=rows,seconds=time.perf_counter()-start))
if __name__=='__main__':run()

