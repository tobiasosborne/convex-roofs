"""Run independent anneals, measure recovery against known ground truth, and save observations."""
import argparse,json,time
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment,minimize
from anneal import anneal,distances,local_minimize
from models import Variance,Sextic,hermitian_basis,features,coords,projectors,haar

TEMPS=[.16,.055,.018,.006,.002,.0007,.00024,.00008,.000025,.000008,.0000024]


def recover_hull(C,rho,seed,starts=90):
    """Infer dimension by the largest adjacent eigengap ratio; fit pure states to this hull."""
    vals,U=np.linalg.eigh(C)
    vals=vals[::-1]; U=U[:,::-1]
    rank=int(np.argmax(vals[:-1]/np.maximum(vals[1:],1e-14))+1)
    Q=U[:,rank:]
    basis=hermitian_basis(len(rho))
    target=coords(rho,basis)
    def residual(z):
        return np.linalg.norm((features(z,basis)-target)@Q,axis=1)
    def objective(z):
        v=(features(z[None,:],basis)[0]-target)@Q
        h=np.einsum('a,aij->ij',2*(Q@v),basis)
        return v@v,h@z
    proposals=[]
    if starts:
        for initial in haar(np.random.default_rng(seed),starts,len(rho)):
            z,val=local_minimize(initial,objective)
            if np.sqrt(max(val,0))<=.012 and all(1-min(1,abs(np.vdot(z,v))**2)>1e-5 for v in proposals):
                proposals.append(z)
    return rank,vals,U[:,:rank],residual,np.array(proposals)


def refit(modes,rho):
    B=hermitian_basis(len(rho)); F=features(modes,B); t=coords(rho,B)
    def fun(p):
        r=p@F-t
        return float(r@r),2*(F@r)
    n=len(modes)
    sol=minimize(fun,np.ones(n)/n,jac=True,bounds=[(0,1)]*n,
                 constraints=[dict(type='eq',fun=lambda p:sum(p)-1,jac=lambda p:np.ones(n))],
                 method='SLSQP',options={'ftol':1e-15,'maxiter':200})
    return sol.x,np.linalg.norm(sol.x@F-t)


def score(model,state,i,seed):
    modes=state['modes']; z=state['z']; w=state['w']
    rays=np.array([v.ray for v in modes]); n=len(rays); k=len(model.rays)
    D=distances(model.rays,rays); a,b=linear_sum_assignment(D)
    matched=(len(a)==k)
    positions=[None]*k; local_masses=[None]*k; lapweights=[None]*k
    projfit=[None]*k; curvature=[None]*k
    labels=distances(z,rays).argmin(axis=1)
    mass=np.bincount(labels,weights=w,minlength=n)
    loglap=np.array([-u.value/state['tau']-.5*np.log(np.maximum(np.linalg.eigvalsh(u.H),1e-15)).sum() for u in modes])
    q=np.exp(loglap-loglap.max()); q/=q.sum()
    fitted,fiterr=refit(rays,model.rho)
    for j,l in zip(a,b):
        positions[j]=float(D[j,l]);local_masses[j]=float(mass[l]);lapweights[j]=float(q[l]);projfit[j]=float(fitted[l])
        curvature[j]=np.linalg.eigvalsh(modes[l].H).tolist()
    basis=hermitian_basis(len(model.rho))
    rank,vals,U,resid,candidates=recover_hull(state['C'],model.rho,seed+100*i,starts=(100 if i==len(TEMPS)-1 else 0))
    trueF=features(model.rays,basis)-coords(model.rho,basis)
    _,_,Vh=np.linalg.svd(trueF,full_matrices=False)
    S=Vh[:k-1].T
    # Compare true and estimated eigenspaces both at the known rank k-1; rank selection is scored separately.
    _,Uall=np.linalg.eigh(state['C'])
    Ut=Uall[:,-(k-1):]
    angle=float(np.degrees(np.arccos(np.clip(np.linalg.svd(S.T@Ut,compute_uv=False).min(),0,1))))
    ans=dict(tau=state['tau'],modes=n,all_matched=matched,mode_errors=positions,
             basin_weights=local_masses,laplace_weights=lapweights,refit_weights=projfit,
             refit_residual=fiterr,curvatures=curvature,
             rho_validation=state['rho_error'],ess_fraction=state['ess']/state['ntest'],
             spectrum=vals.tolist(),inferred_hull_rank=rank,subspace_angle_deg=angle,
             true_hull_residuals=resid(model.rays).tolist(),hull_proposals=len(candidates),
             decoy_hull_residual=None if model.decoy is None else float(resid(model.decoy[None,:])[0]),
             true_cost=float(model.cost(z)@w),mode_hits_002=int((D.min(axis=1)<.02).sum()))
    ans['peak_values']=[float(u.value) for u in modes]
    if i==len(TEMPS)-1:
        ans['estimated_rays']=np.stack((rays.real,rays.imag),axis=-1).tolist()
        ans['fitted_mode_weights']=fitted.tolist()
        ans['estimated_witness']=np.stack((state['W'].real,state['W'].imag),axis=-1).tolist()
    if len(candidates):
        Dc=distances(candidates,model.rays)
        ans['cov_candidate_nearest']=Dc.min(axis=1).tolist()
        ans['cov_truth_nearest']=Dc.min(axis=0).tolist()
    # Independent validation of local width: centred within-basin tangent RMS at the first contact.
    if 0 in a:
        idx=b[list(a).index(0)]
        mask=labels==idx
        rad=distances(z[mask],rays[idx:idx+1])[:,0]
        ans['first_rms_radius']=float(np.sqrt(np.sum(w[mask]*rad**2)/np.sum(w[mask])))
    return ans


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--case',choices=['variance4','six3','flat6'],required=True)
    parser.add_argument('--prune',action='store_true',help='Omit wells above 16 tau in the current effective potential')
    parser.add_argument('--method',choices=['iid','sobol'],default='sobol')
    parser.add_argument('--shape',choices=['hessian','contour'],default='contour')
    parser.add_argument('--seed',type=int,default=173)
    parser.add_argument('--ntrain',type=int,default=24000)
    parser.add_argument('--ntest',type=int,default=75000)
    parser.add_argument('--starts',type=int,default=24)
    parser.add_argument('--out',type=Path,default=Path('runs'))
    args=parser.parse_args()
    model=Variance() if args.case=='variance4' else Sextic(args.case=='flat6')
    states=anneal(model.rho,model.cost,model.costgrad,TEMPS,args.seed,args.ntrain,args.ntest,args.starts,args.method,args.shape,args.prune)
    args.out.mkdir(exist_ok=True,parents=True)
    dest=args.out/(args.case+'_'+args.method+'_'+args.shape+'_'+str(args.seed)+'.json')
    scores=[]; t=time.perf_counter()
    for i,st in enumerate(states):
        s=score(model,st,i,args.seed)
        scores.append(s)
        print(model.name,args.seed,i,'modes',s['modes'],'maxD',round(max(v for v in s['mode_errors'] if v is not None),5),
              'val',round(s['rho_validation'],5),'rank',s['inferred_hull_rank'],'sec',round(time.perf_counter()-t,1),flush=True)
        dest.write_text(json.dumps(dict(case=model.name,seed=args.seed,ntrain=args.ntrain,ntest=args.ntest,prune=args.prune,method=args.method,shape=args.shape,
                     starts=args.starts,true_weights=model.weights.tolist(),roof=model.truth,
                     elapsed=time.perf_counter()-t,levels=scores),indent=2))
if __name__=='__main__': main()
