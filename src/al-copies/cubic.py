"""An odd-degree alternative. Bound the largest Schmidt probability on a support,
then interpolate at both endpoints and one double interior node.
"""
import json,time,sys
import numpy as np
from scipy.linalg import solve_sylvester
from common import OUT,Support
from frontier import law
from operators import moment,lift,spectral_floor
from bounds import iv,low,high,norm,mm,gamma

def ceiling(v,d):
    p,err=mm(v,v.conj().T)
    pt=p.reshape(d,d,d,d).transpose(0,3,2,1).reshape(d*d,d*d)
    pt=(pt+pt.conj().T)/2
    return -spectral_floor(-pt,err+gamma(8)*norm(pt))["lo"]

def coefficients(node,B):
    if not 0<node<B:raise ValueError("expected an interior double node")
    t,b=map(lambda x:iv.mpf(float(x)),(node,B))
    mat=iv.matrix([[t,t**2,t**3],[1,2*t,3*t**2],[b,b**2,b**3]])
    y=iv.matrix([-t*iv.ln(t)/iv.ln(2),-(1+iv.ln(t))/iv.ln(2),-b*iv.ln(b)/iv.ln(2)])
    c=iv.lu_solve(mat,y)
    return np.array([low(c[i]) for i in range(3)])

def run(r):
    start=time.perf_counter();g,w,z,m,s=law(r);sp=Support(g,w);d=20
    B=ceiling(sp.v,d)
    # Radau-Lobatto node for degree three, followed by a gradient field fit.
    weight=m[:,None]*s*(B-s);t=np.sum(s*weight)/weight.sum();c=coefficients(t,B)
    vals=np.polynomial.polynomial.polyval(s,np.r_[0,c])
    der=np.polynomial.polynomial.polyval(s,c*np.arange(1,4))
    correct=vals.sum(axis=1)-(s*der).sum(axis=1)
    a=(z@sp.v.T).reshape(-1,d,d);u,v,vh=np.linalg.svd(a)
    b=((u*(v*(der+correct[:,None]))[:,None,:])@vh).reshape(len(z),-1)@sp.v.conj()
    rho=(z.T*m)@z.conj();rhs=(b.T*m)@z.conj()
    w=solve_sylvester(rho,rho,rhs+rhs.conj().T);w=(w+w.conj().T)/2
    sp=Support(g,w);op=-w.copy();er=0.
    for j in range(1,4):
        v,ve,occ=moment(sp.v.reshape(d,d,r),j)
        er+=abs(c[j-1])*ve+gamma(16)*(norm(op)+abs(c[j-1])*norm(v))
        op+=c[j-1]*v
        del v
        if j<3:op,er,occ=lift(op,er,occ)
    sense=spectral_floor(op,er)
    L=sp.mean-sp.mean_error+sense["lo"]-sp.qerr*3*np.sqrt(d)-2*sp.pad
    name=f"cubic-field-r{r}.npz";np.savez_compressed(OUT/name,field=w)
    loss=float(np.sum(m[:,None]*(-s*np.log2(s)-vals)))
    return dict(rank=r,degree=3,N=3,side=len(op),B=B,node=t,coeff=c.tolist(),record=name,
                atom_loss=loss,L=L,seconds=time.perf_counter()-start,**sense)
if __name__=="__main__":
    file=OUT/"cubic.json";rows=json.loads(file.read_text()) if file.exists() else []
    for arg in sys.argv[1:]:
        r=int(arg);x=run(r);rows=[a for a in rows if a["rank"]!=r]+[x]
        file.write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
        print(r,x["B"],x["atom_loss"],x["L"],x["seconds"],flush=True)

