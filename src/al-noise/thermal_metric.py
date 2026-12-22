"""The thermal form (c) of Statement 4: price the remainder E on the actual Gibbs tail, and let a logical
multiplier K use the fixed mean of the dominant block. Command: src/al-noise/thermal_metric.py <thermal coherent record>.json"""
import json,sys,time,numpy as np
from noise_data import OUT,save,save_field,iv,low,high,norm,gamma,defect,mm
from coherent import transverse,fitted_field
from thermal import probabilities,mix
from feature_metric import gram_symbol
from operators import lift,spectral_floor
from polynomial_price import occupations
from moment_caps import weights
from refit import optimize,field_matrix,remove_indices

def powers(z,occ):return np.prod(z[:,None,:]**np.array(occ)[None,:,:],axis=2)*weights(occ)
def run(file):
    start=time.perf_counter();rec=json.loads((OUT/file).read_text());k,n=rec['rank'],rec['feature_order']
    model=np.load(OUT/'thermal-model.npz');vv=model['frame'];h=model['energies'];v=vv[:,:k]
    target=float(file.split('-')[1]);row=next(q for q in json.loads((OUT/'thermal.json').read_text())['rows'] if q['target']==target)
    p,sq,se,_=probabilities(h,row['beta']);mu=sum(p[:k]);tail=sum(p[k:]);rho=np.diag(p[:k]/mu)
    b=v*(sq[:k]/np.linalg.norm(sq[:k]));y=b@mix(b,32)
    W,mass,z,_=fitted_field(v,y);S=(z.T*mass)@z.conj()
    mats,ers,L,ell=transverse(v,n);J=np.array(rec['fit']);M=sum(c*A for c,A in zip(J[1:],mats))
    Z,ze=mm(vv[:,k:].conj().T,M);me=sum(abs(c)*e for c,e in zip(J[1:],ers))+ze+defect(vv)*norm(M)
    w=(powers(z,occupations(k,n+1))[:,:,None]*powers(z,occupations(k,n))[:,None,:].conj()).reshape(len(z),-1)
    reg=1e-4;C0=Z@L;u=w@Z.T
    C=((u.T*mass)@z.conj()+reg*C0)@np.linalg.inv(S+reg*np.eye(k));opts=[];pieces=[]
    for blend in (0.,.75,1.):
        CC=blend*C+(1-blend)*C0;R=Z-CC@(L.T/ell)
        Rerr=me+gamma(64*(k+len(L))+128)*(1+norm(Z)+norm(CC)*norm(L)/ell)
        weighted=sq[k:,None]*R
        _,sig,V=np.linalg.svd(weighted,full_matrices=False)
        for power in (.6,1.):
            keep=sig>max(sig[0]*1e-7,1e-11);s=sig[keep];right=V[keep]
            D=s[:,None]**power*right;F=(R@right.conj().T)/s**power
            approx,fe=mm(F,D);ds=norm((R-approx)*sq[k:,None])+np.sqrt(tail+1e-13)*(Rerr+fe)+se*(norm(R)+norm(approx))
            fbound=np.linalg.norm(sq[k:,None]*F)*(1+gamma(16*F.size+128))+se*norm(F)+1e-12
            op,er,occ=gram_symbol(D,k,n)
            for _ in range(2*n+1,min(2*n+3,rec['N'])):op,er,occ=lift(op,er,occ)
            # Supremum of the mean square with the true fixed one-body mean.
            base=-op;change,_=optimize(base,occ,rho,8)
            field=field_matrix(change,*remove_indices(occ),len(op)).tocoo()
            base[field.row,field.col]-=field.data
            er+=gamma(64*k+128)*np.sqrt(len(op))*(1+norm(change))+gamma(16)*(norm(op)+norm(field.data))
            bound=-spectral_floor(base,er)['lo']-np.vdot(change,rho).real+1e-11*(1+norm(change))+4*se/mu*norm(change)
            cost=high(2*iv.sqrt(mu+1e-12)*(fbound*iv.sqrt(max(0.,bound))+ds))
            opts.append(dict(blend=blend,power=power,charge=cost,feature_bound=bound,residual=ds))
            pieces.append(dict(C=CC,F=F,D=D,K=change))
    best=min(opts,key=lambda x:x['charge']);rows=[]
    # C, F in the coordinates of the eigenvectors beyond the first k; K is k by k.
    save_field('logical-metric-'+file[:-5]+'.npz',W=W,**pieces[opts.index(best)])
    for r in rec['rows']:
        # The nominal reference for T is the same literal V as in the priced
        # scalar inequality, while the actual eigenvectors use the full polar.
        e=r['logical_price']-2*defect(vv)*(1+norm(J*rec.get('top',1.)**np.arange(len(J)))+r['shift'])*2
        floor=low(iv.mpf(np.dot(p[:k],W.diagonal().real))+mu*e-r['shift']*tail-best['charge']
              -(gamma(64*len(p)+256)+4*se)*(1+norm(W)+abs(e)+r['shift'])-1e-10)
        rows.append(dict(shift=r['shift'],L=floor))
    save('metric-'+file,dict(target=target,rank=k,source=file,rows=rows,options=opts,seconds=time.perf_counter()-start))
    print(target,k,best['charge'],max(x['L'] for x in rows),flush=True)
if __name__=='__main__':
    for s in sys.argv[1:]:run(s)

