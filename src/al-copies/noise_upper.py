"""Upper preparations: phase-twirl one completed Schmidt diagonal and fill
the unused white-noise entries with product atoms. Any trial completion works.
"""
import json,numpy as np
from scipy.optimize import minimize
from common import OUT,fixture,prepare
from bounds import iv,low,high,spec_error,gamma

def completed(s,x):
    d=len(s);a=np.diag(s.copy());i,j=np.triu_indices(d,1)
    a[i,j]=x;a[j,i]=x
    return a

def proposals(s,ds):
    d=len(s);i,j=np.triu_indices(d,1)
    largest=np.sqrt(s[0]*s[1])
    out=[]
    for limit in np.linspace(.25,1,16)*largest:
        x0=np.minimum(np.sqrt(s[i]*s[j]),limit)
        def fun(x):
            a=completed(s,x);u,v,w=np.linalg.svd(a,full_matrices=False)
            m=v@v;p=v*v/m
            log=-np.log2(np.maximum(p,1e-300))
            grad=2*(u*(v*log))@w
            return float(v**2@log),grad[i,j]+grad[j,i]
        sol=minimize(fun,x0,method="L-BFGS-B",jac=True,bounds=[(0,limit)]*len(i),
                     options={"maxiter":100,"ftol":1e-13})
        a=completed(s,sol.x);u,v,w=np.linalg.svd(a)
        er=spec_error(a,u,v,w)+ds
        sq=[iv.mpf(float(t))**2 for t in v];mass=sum(sq)
        value=sum(-p*iv.ln(p/mass)/iv.ln(2) for p in sq if low(p)>0)
        if any(low(p)<=0 for p in sq):value+=iv.mpf("1e-100")
        top=high(value+4*iv.sqrt(d)/(iv.exp(1)*iv.ln(2))*(iv.sqrt(mass)+er)*er)
        out.append((sol.x,top))
    return out

if __name__=="__main__":
    a,e=prepare(fixture(1));u,s,w=np.linalg.svd(a[:,:,0]);ds=spec_error(a[:,:,0],u,s,w)+e
    file=OUT/"white-noise.json";raw=json.loads(file.read_text())
    props=proposals(s,ds)
    for row in raw["rows"]:
        row["product_U"]=row.get("product_U",row["U"])
        noise=iv.mpf(str(row["noise"]));sp=row["pure_entropy_upper"]
        for x,phi in props:
            a=min(low(1-noise),low(noise/(len(s)**2*iv.mpf(float(max(x)))**2)))
            upper=high((1-noise-a)*sp+a*iv.mpf(phi))
            if upper<row["U"]:
                row.update(U=upper,width=upper-row["L"],completion=x.tolist(),completion_mass=a,
                           completion_entropy_upper=phi)
        print(row["noise"],row["product_U"],row["U"],flush=True)
    file.write_text(json.dumps(raw,indent=2,allow_nan=False)+"\n")

