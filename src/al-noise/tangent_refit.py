"""One multiplier for all scalar branches. Recheck every branch after a fit."""
import json,sys,time,numpy as np
from noise_data import OUT,save,save_field,signal,gamma,norm,defect,comp_means,mean,iv,low
from coherent import fitted_field
from atlas import field_means
from resolvent import moments,highest
from operators import spectral_floor
from polynomial_price import occupations
from refit import optimize,field_matrix,remove_indices
from thermal import probabilities,mix

def run(name,shifts):
    tic=time.perf_counter();rec=json.loads((OUT/name).read_text());k=rec['rank'];N=rec['N'];d=20
    thermal=name.startswith('thermal-')
    if thermal:
        target=float(name.split('-')[1]);row=next(q for q in json.loads((OUT/'thermal.json').read_text())['rows'] if q['target']==target)
        model=np.load(OUT/'thermal-model.npz');vv=model['frame'];v=vv[:,:k]
        p,sq,se,_=probabilities(model['energies'],row['beta']);a=vv*sq;ae=se+defect(vv)+gamma(32)*norm(a)
        b=v*(sq[:k]/np.linalg.norm(sq[:k]));y=b@mix(b,32)
    else:
        a,ae,f=signal(k);v=np.linalg.qr(a)[0];y=a@f
    w=fitted_field(v,y)[0]
    b=v.conj().T@a;rho=b@b.conj().T;rho/=rho.trace().real
    top,mats,ers=moments(v,rec['degree'],N);occ=occupations(k,N);ix,wt=remove_indices(occ);side=len(occ)
    mat=lambda w:field_matrix(w,ix,wt,side).toarray()
    J=np.asarray(rec['fit']);results=[];fields={}
    for r in rec['rows']:
        c=r['shift']
        if c not in shifts:continue
        ops=[];err=[]
        for branch in r['branches']:
            co=np.array(branch['coeff']);t,p=branch['miss']
            constant=low(d*iv.mpf(co[0])-branch['v']-branch['bonus']-(d-1)*iv.mpf(t)-p-c)
            op=np.einsum('i,ijk->jk',co[1:],mats)-mat(w)+constant*np.eye(side)
            e=abs(co[1:])@ers+gamma(64*(k+len(co))+256)*(1+np.sqrt(side)*(abs(constant)+norm(w))+sum(abs(j)*norm(M) for j,M in zip(co[1:],mats)))
            ops.append(op);err.append(e)
        change=np.zeros_like(w);best=-np.inf;history=[]
        for it in range(4):
            ww=mat(change);vals=[-highest(ww-op)[0] for op in ops]
            obj=min(vals)+np.vdot(change,rho).real
            history.append(obj)
            if obj>best:best=obj;win=change.copy()
            if it==3:break
            inc,_=optimize(ops[int(np.argmin(vals))]-ww,occ,rho,20)
            options=[]
            for frac in (.2,.5,1.):
                new=change+frac*inc;mm=mat(new)
                options.append((min(-highest(mm-op)[0] for op in ops)+np.vdot(new,rho).real,frac))
            val,frac=max(options)
            if val<=obj+1e-7:break
            change+=frac*inc
        dw=mat(win);fields[f'W{c}']=w+win
        shift=min(spectral_floor(op-dw,e+gamma(64*k+128)*np.sqrt(side)*(1+norm(win))+gamma(16)*(norm(op)+norm(dw)))['lo'] for op,e in zip(ops,err))
        ve=defect(vv) if thermal else defect(v)
        shift-=4*ve*(1+norm((J+np.r_[c,np.zeros(len(J)-1)])*top**np.arange(len(J))))
        delta=shift-r['logical_price'];mass=comp_means(v,a,ae)
        occerr=(ve+gamma(32*len(v)+64)+ae)*32*(1+norm(v))**2
        fm=field_means(v@win@v.conj().T,a,ae)-4*(ve+gamma(64*k+128))*(1+norm(win))
        end=[]
        metricfile=OUT/('metric-'+name)
        alt=None
        if thermal and metricfile.exists():
            alt=next(t['L'] for t in json.loads(metricfile.read_text())['rows'] if t['shift']==c)
        for q in r['endpoints']:
            t=q['noise'];loc=q['local'];p0=mean(mass,t,loc)
            inc=low(iv.mpf(mean(fm,t,loc))+min(max(0.,p0-occerr)*delta,min(1.,p0+occerr)*delta)-1e-11)
            base=q['L']
            if thermal and t==0 and alt is not None:base=max(base,alt)
            end.append(dict(noise=t,local=loc,L=low(iv.mpf(base)+inc)))
        results.append(dict(shift=c,logical_price=shift,endpoints=end,trial=history))
        print(name,c,[round(q['L'],4) for q in end[:4]],flush=True)
    save_field('logical-refit-'+name[:-5]+'.npz',**fields)
    save('refit-'+name,dict(source=name,rank=k,rows=results,seconds=time.perf_counter()-tic))
if __name__=='__main__':
    for s in sys.argv[1:]:
        file,shifts=s.split(':');run(file,list(map(float,shifts.split(','))))

