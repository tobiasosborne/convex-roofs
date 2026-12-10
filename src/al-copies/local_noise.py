"""A rank-one field with two diagonal local penalties, on the full bipartite space.
The reduction to unordered Schmidt probabilities is exact. Enumerate the single
possibly convex coordinate; all other coordinates admit global tangent bounds.
"""
import json,numpy as np
from common import OUT,fixture,prepare
from direct import log2_enclosed
from bounds import iv,low,high,norm,gamma,spec_error

def ceiling(b,c,nu=49,nt=36):
    b=np.asarray(b,float);c=np.asarray(c,float);d=len(b)
    if b.shape!=c.shape or not 2<=d<=100 or not 2<=nu<=2000 or not 2<=nt<=2000 or not np.isfinite(b).all() or not np.isfinite(c).all() or min(b)<=0 or max(b)>20 or max(abs(c))>20:
        raise ValueError("outside supported scalar range")
    upper=np.linalg.norm(b)*(1+gamma(8*d+16));us=np.linspace(0,upper,nu)
    best=float(-min(c))
    for j in range(d):
        # q_j*2^(-c_j) is largest if j is on the convex branch. When all
        # branches are concave choose any maximizer of that same quantity.
        # 2^(-40)/d is a universal lower endpoint for the allowed penalties.
        prv=2.**-40/d;edges=np.linspace(prv,1,nt+1)
        ix=np.arange(d)!=j;br=b[ix];cr=c[ix]
        for u in us[1:]:
            k=u*br*np.log(2.);qmax=np.minimum(1.,(k/2)**2)*(1+1e-13)
            mask=1-edges[1:]<=qmax.sum()*(1+gamma(8*d+32))+1e-12
            if not mask.any():continue
            hi=edges[1:][mask];lo=np.minimum(hi,np.maximum(edges[:-1][mask],1-qmax.sum()*(1+gamma(8*d+32))-1e-12));mid=(lo+hi)/2
            # Find trial multipliers and tangent points. No root solve is trusted.
            ml=np.full(len(mid),-50.);mh=np.full(len(mid),550.);logk=2*np.log(k)
            def trial(mu):
                rhs=(mu[:,None]+cr)*np.log(2.)-1-logk
                x=np.maximum(2.001,rhs+2*np.log(np.maximum(2.,rhs))+2)
                for _ in range(4):x=np.maximum(2.000001,x-(x-2*np.log(x)-rhs)/(1-2/x))
                return np.minimum(1.,(k/x)**2)
            for _ in range(12):
                mu=(ml+mh)/2;s=trial(mu);more=s.sum(axis=1)>1-mid
                ml=np.where(more,mu,ml);mh=np.where(more,mh,mu)
            mu=(ml+mh)/2;s=np.minimum(trial(mu),qmax*(1-2e-12))
            if np.min(s)<1e-20:raise ArithmeticError("tangent outside validated range")
            logs=log2_enclosed(s);ratio=u*br/np.sqrt(s);ml2=mu[:,None]+cr
            der=ratio+logs+1/np.log(2.)-ml2+5e-12*(1+ratio+abs(logs)+abs(ml2))
            rest=(u*br*np.sqrt(s)-s/np.log(2.)+qmax*np.maximum(0,der)).sum(axis=1)
            def endpoint(x):return u*b[j]*(x+mid)/np.sqrt(mid)+x*log2_enclosed(x)-(mu+c[j])*x
            v=mu+rest+np.maximum(endpoint(lo),endpoint(hi))-u*u
            guard=(5e-10+gamma(16*d+64))*(1+d)*(1+upper**2+max(abs(mu))+max(abs(c)))
            term_scale=1+upper**2+max(abs(mu))+max(abs(c))+np.max(abs(der)*qmax)+np.max(abs(u*br*np.sqrt(s)))
            if gamma(32*d+128)*d*term_scale>guard/4:
                raise ArithmeticError("scalar summation scale exceeds guard")
            best=max(best,float(np.max(v)+guard))
    spacing=max(np.diff(us))*(1+gamma(8))
    return float(best+spacing**2/4+gamma(64)*(1+abs(best)+upper**2))

def run():
    g,ge=prepare(fixture(1));a=g[:,:,0];d=len(a)
    u,s,v=np.linalg.svd(a);ds=spec_error(a,u,s,v)+ge
    p=s*s;D=-np.log2(p);H=p@D
    def field(c):
        return s*(D+c)/np.sqrt(H+p@c)
    # c shape is fitted to the dominant and the small-probability scales. Every
    # value used in the report is repriced using the global grid enclosure.
    proposals=[]
    base=field(np.full(d,.9))**2
    for m in (.28,.48,.68,.78,.85,.90):
        for t in (0.,.75,1.5,2.25):
            c=m+t*(base-base.mean());b=field(c)
            if min(b)>0:proposals.append((b,c))
    def lower(b,c,cost,noise):
        noise=iv.mpf(str(noise))
        dot=low(sum(iv.mpf(float(x))*float(y) for x,y in zip(s,b))-ds*norm(b))
        pc=sum(iv.mpf(float(x))**2*float(y) for x,y in zip(s,c))
        ce=(2+ds)*ds*float(max(abs(c)))
        return low((1-noise)*(max(0,dot)**2-pc-ce)+noise*(sum(iv.mpf(float(x))**2 for x in b)/d**2-sum(iv.mpf(float(x)) for x in c)/d)-cost)
    tests=[]
    for b,c in proposals:
        # Looser proof for the screening stage.
        test=ceiling(b,c,15,12);tests.append((b,c,test))
    data=json.loads((OUT/"white-noise.json").read_text());cache={};out=[]
    for row in data["rows"]:
        eps=row["noise"];top=sorted(range(len(tests)),key=lambda i:lower(*tests[i],eps),reverse=True)[:3]
        for j in top:
            if j not in cache:cache[j]=ceiling(*tests[j][:2],121,96)
        i=max(top,key=lambda j:lower(*tests[j][:2],cache[j],eps))
        b,c,_=tests[i];val=lower(b,c,cache[i],eps)
        out.append(dict(noise=eps,L=val,shift=cache[i],b=b.tolist(),local=c.tolist(),U=row["U"]))
        print(eps,val,row["U"],flush=True)
    (OUT/"local-noise.json").write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
if __name__=="__main__":run()

