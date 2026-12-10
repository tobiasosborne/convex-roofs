"""Pack several diagonal-phase preparations into entrywise white-noise budgets.
LP dual prices suggest new completions. A scaled primal mixture alone is replayed.
"""
import json,numpy as np
from scipy.optimize import linprog,minimize
from common import OUT,fixture,prepare
from bounds import iv,low,high,spec_error,norm,gamma
from direct import log2_enclosed
from noise_upper import completed

def run():
    data=json.loads((OUT/"white-noise.json").read_text());g,ge=prepare(fixture(1));d=len(g)
    u,s,v=np.linalg.svd(g[:,:,0]);ds=spec_error(g[:,:,0],u,s,v)+ge
    i,j=np.triu_indices(d,1);n=len(i)
    p=s*s;H=-p@np.log2(p);xprod=np.sqrt(s[i]*s[j]);rng=np.random.default_rng(952)
    X=[];gain=[]
    def objective(x):
        a=completed(s,x);u,v,w=np.linalg.svd(a,full_matrices=False)
        q=v*v;price=-np.log2(np.maximum(q/q.sum(),1e-300))
        grad=2*(u*(v*price))@w
        return float(q@price),grad[i,j]+grad[j,i]
    def add(x):
        X.append(x.copy());gain.append(H-objective(x)[0])
    for row in data["rows"]:
        if "completion" in row:add(np.array(row["completion"]))
    add(xprod)
    def master(noise):
        caps=np.r_[np.full(n,noise/d**2),1-noise]
        m=np.r_[np.array(X).T**2,np.ones((1,len(X)))]
        res=linprog(-np.array(gain),A_ub=m,b_ub=caps,bounds=(0,None),method="highs")
        if not res.success:raise ArithmeticError(res.message)
        return res
    for it in range(90):
        res=master(.2);dual=-res.ineqlin.marginals[:-1]
        def fun(x):
            f,g=objective(x);return f+dual@(x*x),g+2*dual*x
        starts=[xprod/(1+.08*dual),X[np.argmax(res.x)]]
        if it%3==0:starts.append(xprod*rng.uniform(.25,1.3,n))
        best=None
        for x in starts:
            sol=minimize(fun,x,jac=True,method="L-BFGS-B",bounds=[(0,.7)]*n,
                         options={"maxiter":90,"ftol":2e-12})
            if best is None or sol.fun<best.fun:best=sol
        if H-best.fun+res.ineqlin.marginals[-1]<2e-5:break
        add(best.x)
    # Exact upper bound for the homogeneous entropy of the matrix with the
    # actual Schmidt diagonal and the printed (binary) offdiagonal entries.
    def phi(x):
        a=completed(s,x);u,v,w=np.linalg.svd(a)
        er=spec_error(a,u,v,w)+ds
        q=[iv.mpf(float(t))**2 for t in v];mass=sum(q)
        val=sum(-p*iv.ln(p/mass)/iv.ln(2) for p in q if low(p)>0)+iv.mpf("1e-100")
        return high(val+4*iv.sqrt(d)/(iv.exp(1)*iv.ln(2))*(iv.sqrt(mass)+er)*er)
    out=[];frames=[];cache={}
    for row in data["rows"]:
        noise=row["noise"];res=master(noise);mask=res.x>1e-10
        weights=res.x[mask];xs=np.array(X)[mask];indices=np.flatnonzero(mask)
        eta=iv.mpf(str(noise));Hup=iv.mpf(row["pure_entropy_upper"])
        # Positive summands. Global resource scaling is directed down, as
        # are the individual masses after multiplication.
        used=np.sum(weights[:,None]*xs**2,axis=0)
        e=gamma(16*len(weights)+64)
        cap=min(1.,low((1-eta)/(iv.mpf(float(weights.sum()))*(1+e))),
                low((eta/d**2)/(iv.mpf(float(used.max()))*(1+e)+iv.mpf("1e-120"))))
        costs=[];exact=[]
        for index,x,w in zip(indices,xs,weights):
            if index not in cache:cache[index]=phi(x)
            val=cache[index];costs.append(val);exact.append(max(0.,low(iv.mpf(float(w))*cap)))
        total=sum(iv.mpf(w) for w in exact)
        upper=high((1-eta-total)*Hup+sum(iv.mpf(w)*c for w,c in zip(exact,costs)))
        key=f"noise-mixture-{round(100*noise)}.npz"
        np.savez_compressed(OUT/key,weights=exact,completions=xs,cost_uppers=costs)
        out.append(dict(noise=noise,U=upper,single_U=row["U"],record=key,columns=len(xs),
                        profiles=len(X),iterations=it+1))
        print(noise,upper,len(xs),flush=True)
    (OUT/"mixed-upper.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
if __name__=="__main__":run()

