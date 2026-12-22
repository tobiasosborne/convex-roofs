"""Question: which parts of Statement 4 do the two thermal rows priced by a tangent use, and what would each form of its charge give?
Compares, on the stored matrices: the whole remainder (form a), the factored charge with |E| (form b), the factored charge
with E priced on the input (form c, the one in use), and form c with the ascent for K rescaled to the size of the symbol.
In thermal_metric.py that ascent starts with steps of size 1.5 on a symbol of size 1e-3 and never improves on K=0.
The mean-square bounds are validated; the other norms are plain floating point. No table uses the rescaled row.
Command: nice -n 10 bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python -B src/al-noise/thermal_forms.py"""
import numpy as np
import replay as R
from coherent import transverse
from refit import optimize
from noise_data import save
def forms(target,name,shift,steps):
    rec=R.read(name+'.json');k,n=rec['rank'],rec['feature_order'];level=min(rec['N'],2*n+3);vv,p,_,_=R.thermal_input(target,k)
    m=np.load(R.OUT/f'logical-metric-{name}.npz');K,C,F,D=((m[x]) for x in 'KCFD');K=(K+K.conj().T)/2
    maps,_,L,ell=transverse(vv[:,:k],n);Z=vv[:,k:].conj().T@sum(j*T for j,T in zip(rec['fit'][1:],maps));C0=Z@L
    E=Z-C@(L.T/ell)-F@D;whole=Z-C0@(L.T/ell);pk,pt=p[:k],p[k:];mu=pk.sum();rho=np.diag(pk/mu);cost=lambda A:float(pt@np.sum(abs(A)**2,axis=1))
    square=lambda A:R.feature_price(D,A,k,n,level)-np.vdot(A,rho).real
    v0,vK=square(0*K),square(K);b=2*np.sqrt(mu*v0*cost(F));e=2*np.sqrt(mu*cost(E));norm=float(np.linalg.norm(E,2))
    op,_,occ=R.gram_symbol(D,k,n)
    for _ in range(2*n+1,level):op,_,occ=R.lift(op,0.,occ)
    size=float(np.linalg.norm(op,2));S,_=optimize(-op/size,occ,rho,steps);S=(S+S.conj().T)/2*size;vS=square(S)
    coherent=next(r for r in rec['rows'] if r['shift']==shift)['endpoints'][0]['L'];metric=next(r for r in R.read('metric-'+name+'.json')['rows'] if r['shift']==shift)['L']
    final=R.read('refit-'+name+'.json')['rows'][0]['endpoints'][0]['L']
    return dict(target=target,source=name,mass=float(mu),norm_K=float(np.linalg.norm(K)),norm_C_minus_ML=float(np.linalg.norm(C-C0)),norm_E=norm,symbol_norm=size,
        charge_a=2*np.sqrt(mu*(1-ell)*cost(whole)),charge_b=b+2*norm*np.sqrt(mu*(1-mu)),charge_c=2*np.sqrt(mu*vK*cost(F))+e,charge_c_E_part=e,
        mean_square_K0=v0,mean_square_K=vK,rescaled=dict(steps=steps,norm_K=float(np.linalg.norm(S)),mean_square=vS,charge=2*np.sqrt(mu*vS*cost(F))+e),
        L=final,L_with_forms_a_b_only=final-max(metric,coherent)+coherent)
if __name__=='__main__':
    rows=[forms(.9,'thermal-0.9-coherent-k4-s2-j7-n10',4.,24),forms(.5,'thermal-0.5-coherent-k8-s1-j5-n6',2.,8)]
    rows=[{k:(float(v) if isinstance(v,np.floating) else v) for k,v in r.items()} for r in rows]
    for r in rows:print(r)
    save('thermal-forms.json',dict(rows=rows))
