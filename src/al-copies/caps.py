"""Two complementary support caps. Compare their fitted spectra and retained root."""
import argparse,json,math,time
import numpy as np
from scipy.sparse.linalg import eigsh
from common import OUT,Support
from frontier import law
from nodes import radau,loss
from pricing import trial_rays
from operators import moment,lift,spectral_floor
from moment_caps import entropy_coeff
from refit import field_matrix,remove_indices
from bounds import gamma,norm

def run(r,degree,level):
    start=time.perf_counter();g,w,atoms,masses,spec=law(r);sp=Support(g,w)
    j=degree//2
    # Propose one cap axis and threshold from the empirical loss before pricing.
    best=None
    for c in atoms:
        overlap=abs(atoms@c.conj())**2
        for quant in (.3,.5,.7):
            t=np.quantile(overlap,quant);outside=overlap<t
            if min(outside.sum(),(~outside).sum())<2:continue
            val=0.
            for mask in (outside,~outside):
                nodes=radau(spec[mask],masses[mask],j)
                val+=masses[mask].sum()*loss(spec[mask],masses[mask],nodes)
            if best is None or val<best[0]:best=(val,c,t)
    _,c,t=best
    coords=trial_rays(r,1500,71)
    u=abs(coords@c.conj())**2
    xs=np.linalg.svd((coords@sp.v.T).reshape(-1,20,20),compute_uv=False)**2
    proj=np.outer(c,c.conj());occ=None;mats=[];errs=[]
    for n in range(1,level+1):
        for i in range(len(mats)):
            mats[i],errs[i],_=lift(mats[i],errs[i],occ)
        if n<=degree:
            m,e,new=moment(sp.v.reshape(20,20,r),n)
            mats.append(m);errs.append(e);occ=new
        else:
            from polynomial_price import occupations
            occ=occupations(r,n)
    dim=len(mats[0]);ix,wt=remove_indices(occ)
    base=-field_matrix(w,ix,wt,dim).toarray()
    selector=field_matrix(proj,ix,wt,dim).toarray()-t*np.eye(dim)
    # Node fitting uses both local atoms and rays in the actual cap; a global
    # node set is also eligible on each child.
    rec=next(x for x in json.loads((OUT/"levels.json").read_text()) if x["rank"]==r and x["degree"]==degree)
    def assemble(nodes):
        co=entropy_coeff(nodes);op=base.copy();er=0.
        for c0,m,e in zip(co,mats,errs):
            er+=abs(c0)*e+gamma(16)*(norm(op)+abs(c0)*norm(m))
            op+=c0*m
        er+=gamma(64*r+128)*math.sqrt(dim)*(1+norm(w)+norm(proj))
        return op,er
    rootop,rooter=assemble(rec["nodes"])
    root=spectral_floor(rootop,rooter)["lo"];leaves=[]
    for sign in (1,-1):
        group=sign*(abs(atoms@c.conj())**2-t)<=0
        guard=sign*(u-t)<=0
        s=np.vstack([spec[group],xs[guard]])
        mass=np.r_[.9*masses[group]/masses[group].sum(),np.full(guard.sum(),.1/guard.sum())]
        local=radau(s,mass,j);best=None
        for ns in [local,rec["nodes"]]:
            op,er=assemble(ns)
            for mu in (0.,.04,.15,.5,1.5):
                mat=op+mu*sign*selector
                val=eigsh(mat,k=1,which="SA",return_eigenvectors=False,tol=1e-6,
                          v0=np.ones(dim))[0]
                if best is None or val>best[0]:
                    best=(val,mat,er+gamma(64*r+128)*math.sqrt(dim)*(1+mu+norm(w)),mu,ns)
        _,mat,er,mu,ns=best;floor=max(root,spectral_floor(mat,er)["lo"])
        leaves.append(dict(price=floor,nodes=list(ns),multiplier=mu,sign=sign))
    off=sp.mean-sp.mean_error-sp.qerr*3*np.sqrt(20)-2*sp.pad
    return dict(rank=r,degree=degree,N=level,root_L=off+root,L=off+min(x["price"] for x in leaves),
                threshold=t,axis_re=c.real.tolist(),axis_im=c.imag.tolist(),atom_loss_split=best_loss(spec,masses,atoms,c,t,j),
                leaves=leaves,seconds=time.perf_counter()-start)
def best_loss(s,m,z,c,t,j):
    mask=abs(z@c.conj())**2<t
    return float(sum(m[q].sum()*loss(s[q],m[q],radau(s[q],m[q],j)) for q in (mask,~mask)))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("cases",nargs="+");args=p.parse_args()
    file=OUT/"caps.json";out=json.loads(file.read_text()) if file.exists() else []
    for case in args.cases:
        r,k,n=map(int,case.split(":"));a=run(r,k,n)
        out=[x for x in out if [x["rank"],x["degree"],x["N"]]!=[r,k,n]]+[a]
        file.write_text(json.dumps(out,indent=2)+"\n")
        print(case,a["root_L"],a["L"],flush=True)

