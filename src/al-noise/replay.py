"""Question: do the stored fields give the stored lower ends, with no search and no fit?
Each case loads the matrices kept by store_fields.py (or ladder.py, field_fit.py, noisy_field.py) and
proves again, in double precision under the node's rounding model, the global inequalities behind one
stored lower end. It then takes the expectation and compares. For a tangent the matrix priced is the
whole-space field of Statement 4, equation (4.2), so any other program can attack the same matrix.
Written for this purpose: the scalar comparison (`scalar_miss`), the assembly of the fields and the
expectations. Shared with the search code: the copy matrices of the Schmidt moments, their lift, and
the shifted Cholesky floor (operators.py), the feature map (coherent.transverse), the cap test of the atlas.
Command: nice -n 10 bin/light -- env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 .venv/bin/python -B src/al-noise/replay.py <case> ...
Cases: the keys of CASES. Each writes runs/al-noise/replay-<case>.json. The rank-eight ones take about a minute."""
import json,sys,time
import numpy as np
from noise_data import OUT,save,signal,iv,low,high,norm,gamma,defect
from resolvent import moments
from operators import spectral_floor,lift
from polynomial_price import occupations
from refit import field_matrix,remove_indices
from coherent import transverse
from feature_metric import gram_symbol,factor_options

NOISES=(0.,.01,.05,.2)
def read(name):return json.loads((OUT/name).read_text())
def polyval(x,c):return np.polynomial.polynomial.polyval(x,c)
def curvature(c):return sum(i*(i-1)*abs(x) for i,x in enumerate(c))

def scalar_miss(P,linear,power,c,v,lo,hi,knots=2048,cells=6000):
    """An upper bound, over all 0<=x<=1 and lo<=q<=hi, of P(x)-linear(x)+power(x)*g(q)-v*q, for
    g(q)=1/(c-log2 q), power>=0, v>=0. The arguments are coefficient lists in x. On a cell of q the
    first term is taken at its right end and the second at its left end; between two knots of x the
    second derivative costs h^2/8 times its bound at fixed q (g<=1/c)."""
    if not (0<=lo<=hi<=1 and c>0 and v>=0):raise ValueError('invalid scalar comparison')
    x=np.linspace(0,1,knots+1);A=np.maximum(0.,polyval(x,power));base=polyval(x,P)-polyval(x,linear)
    q=np.unique(np.clip(np.r_[lo,hi,np.linspace(lo,hi,cells),np.geomspace(1e-16,1,cells//4)],lo,hi))
    left,right=(q[:-1],q[1:]) if len(q)>1 else (q,q)
    logs=np.log2(np.maximum(right,1e-300));g=np.where(right>0,1/(c-logs-1e-12*(1+abs(logs))),0.)
    worst=np.full(len(x),-np.inf)
    for i in range(0,len(right),400):
        worst=np.maximum(worst,(A[:,None]*g[None,i:i+400]-v*left[None,i:i+400]).max(axis=1))
    size=1+sum(map(abs,P))+sum(map(abs,linear))+sum(map(abs,power))+v
    return float(max(base+worst)+(curvature(P)+curvature(linear)+curvature(power)/c)/(8*knots**2)+gamma(512)*size/min(1.,c))

def one_body(W,occ):return field_matrix(W,*remove_indices(occ),len(occ)).toarray()

def tangent_price(pre,W,J,c,branches,d,k,N):
    """e with b(x)>=x*Wx+e for every unit x: Statement 4 with J+c in place of J."""
    top,m,err=pre;occ=occupations(k,N);F=one_body(W,occ)
    j=np.array(J,float);j[0]+=c;j=j*top**np.arange(len(j))
    linear=np.r_[0.,2*top*j];power=np.r_[0.,top*np.convolve(j,j)]
    ends=[b['interval'] for b in branches]
    if ends[0][0]!=0 or ends[-1][1]!=1 or any(a[1]!=b[0] for a,b in zip(ends,ends[1:])):raise ValueError('largest probability not covered')
    out=[]
    for b in branches:
        lo,hi=b['interval'];P=np.array(b['coeff']);v,bonus=b['v'],b['bonus']
        tail=max(0.,scalar_miss(P,linear,power,c,v,0.,min(hi,1-lo)));peak=max(0.,scalar_miss(P,linear,power,c,v,lo,hi)-bonus)
        op=np.einsum('i,ijk->jk',P[1:],m)-F
        e=float(abs(P[1:])@err)+gamma(64*(len(P)+k)+256)*(1+np.sqrt(len(op))*norm(W)+sum(abs(a)*norm(M) for a,M in zip(P[1:],m)))
        out.append(low(d*iv.mpf(float(P[0]))+spectral_floor(op,e)['lo']-v-bonus-(d-1)*iv.mpf(tail)-peak-c))
    return min(out),norm(j)+c

def feature_price(D,K,k,n,level):
    """lambda with |D w0(x)|^2 <= lambda - x*Kx for every unit x."""
    op,er,occ=gram_symbol(D,k,n)
    for _ in range(2*n+1,level):op,er,occ=lift(op,er,occ)
    F=one_body(K,occ);er+=gamma(64*k+128)*np.sqrt(len(op))*(1+norm(K))+gamma(16)*(norm(op)+norm(F))
    return -spectral_floor(-op-F,er)['lo']

def expectation(field,a,noise,local):
    """tr(field rho) for the signal aa* sent through white (or independent local) replacement at rate noise."""
    d=int(np.sqrt(len(a)));t=field.reshape(d,d,d,d);s=a.reshape(d,d,-1)
    sig=np.vdot(a,field@a).real;white=np.trace(field).real/d**2
    if not local:return (1-noise)*sig+noise*white
    A=np.einsum('abk,cbk->ac',s,s.conj());B=np.einsum('abk,ack->bc',s,s.conj())
    one=(np.einsum('abcb,ca->',t,A)+np.einsum('abad,db->',t,B)).real/d
    return (1-noise)**2*sig+noise*(1-noise)*one+noise**2*white

def signal_tangent(source,shift,fieldfile,key,targets):
    """A tangent on the span of a Wishart signal, priced on the noisy inputs. Returns rows and fields."""
    rec=read(source);k,n=rec['rank'],rec['feature_order'];d=20;a,ae,_=signal(k);v=np.linalg.qr(a)[0]
    W=np.load(OUT/fieldfile)[key];W=(W+W.conj().T)/2
    e,size=tangent_price(moments(v,rec['degree'],rec['N']),W,rec['fit'],shift,next(r for r in rec['rows'] if r['shift']==shift)['branches'],d,k,rec['N'])
    e-=4*defect(v)*(1+size)
    maps,ers,L,ell=transverse(v,n);M=sum(j*T for j,T in zip(rec['fit'][1:],maps));M=M-v@(v.conj().T@M)
    C=M@L;R=M-C@(L.T/ell)
    Rerr=rec['feature_error']    # norm error of R as a map on the feature; recorded by coherent.py
    # The two choices of Statement 4: R whole with |w|^2<=1-ell, or R=FD+E with a priced D.
    choices=[(R,1-ell+1e-13,Rerr)]
    from noise_data import comp_means
    if R.shape[1]<=1500:
        u,s,h=np.linalg.svd(R,full_matrices=False);keep=s>1e-8;u,s,h=u[:,keep],s[keep],h[keep]
        for p in (0.,.5):
            F=u*s**p;D=s[:,None]**(1-p)*h
            choices.append((F,max(0.,feature_price(D,np.zeros((k,k)),k,n,min(rec['N'],2*n+3))),norm(R-F@D)+Rerr))
    P=v@v.conj().T;Q=np.eye(d*d)-P;rows=[];fields=[]
    for noise,local in targets:
        mu=expectation(P,a,noise,local);best=None
        for F,lam,df in choices:
            QF=Q@F;FF=QF@QF.conj().T;f=max(1e-30,expectation(FF,a,noise,local))
            tau=np.sqrt(mu*lam/f)
            field=v@(W+(e-lam/tau)*np.eye(k))@v.conj().T+C@v.conj().T+v@C.conj().T-shift*Q-tau*FF
            pad=(gamma(64*(d*d+k)+128)+4*defect(v)+3*ae)*(1+norm(field))*(1+norm(a)**2)
            L=expectation(field,a,noise,local)-2*df*np.sqrt(mu*(1-mu)+1e-12)-pad-1e-10
            if best is None or L>best[0]:best=(L,field,tau)
        rows.append(dict(noise=noise,local=local,L=low(iv.mpf(best[0])),tau=best[2],logical_price=e));fields.append(best[1])
    return rows,fields

def thermal_input(target,k):
    from thermal import probabilities
    model=np.load(OUT/'thermal-model.npz');row=next(r for r in read('thermal.json')['rows'] if r['target']==target)
    p,sq,se,_=probabilities(model['energies'],row['beta']);return model['frame'],p,sq,se

def thermal_tangent(target,name,shift):
    """The form of Statement 4 with a fitted K, on a Gibbs input. In the eigenbasis the input is
    diagonal and the frame exact, so the expectation is a sum over eigenvectors."""
    rec=read(name+'.json');k,n=rec['rank'],rec['feature_order'];d=20;vv,p,sq,se=thermal_input(target,k);v=vv[:,:k]
    W=np.load(OUT/f'logical-refit-{name}.npz')[f'W{shift}'];W=(W+W.conj().T)/2
    met=np.load(OUT/f'logical-metric-{name}.npz');K=(met['K']+met['K'].conj().T)/2;C,F,D=met['C'],met['F'],met['D']
    branches=next(r for r in rec['rows'] if r['shift']==shift)['branches']
    e,size=tangent_price(moments(v,rec['degree'],rec['N']),W,rec['fit'],shift,branches,d,k,rec['N']);e-=4*defect(vv)*(1+size)
    maps,ers,Lm,ell=transverse(v,n);M=sum(j*T for j,T in zip(rec['fit'][1:],maps));Z=vv[:,k:].conj().T@M
    R=Z-C@(Lm.T/ell);E=R-F@D
    Rerr=sum(abs(j)*x for j,x in zip(rec['fit'][1:],ers))+defect(vv)*norm(M)+gamma(64*(400+k+len(Lm))+128)*(1+norm(M)+norm(Z)+norm(C)*norm(Lm)/ell+norm(F)*norm(D))
    lam=feature_price(D,K,k,n,min(rec['N'],2*n+3))
    # (4.2): any positive tau, sigma are allowed; these are the best ones.
    pk,pt=p[:k],p[k:];mu=pk.sum();f=pt@np.sum(abs(F)**2,axis=1);g=max(1e-30,pt@np.sum(abs(E)**2,axis=1))
    tau=np.sqrt((mu*lam-pk@K.diagonal().real)/f);sigma=np.sqrt(mu/g)
    logical=W+e*np.eye(k)+(K-lam*np.eye(k))/tau-np.eye(k)/sigma
    L=pk@logical.diagonal().real-shift*pt.sum()-tau*f-sigma*g
    scale=1+norm(logical)+shift+tau*norm(F)**2+sigma*norm(E)**2
    L-=2*np.sqrt(mu*pt.sum())*Rerr+4*se*(1+norm(logical)+shift)+4*se*np.sqrt(pt.sum()+se)*(tau*norm(F)**2+sigma*norm(E)**2)+gamma(4096)*(1+norm(logical)+shift+tau*f+sigma*g)+1e-10
    Qv=vv[:,k:];QF=Qv@F;QE=Qv@E
    field=v@logical@v.conj().T+(Qv@C)@v.conj().T+v@(Qv@C).conj().T-shift*Qv@Qv.conj().T-tau*QF@QF.conj().T-sigma*QE@QE.conj().T
    row=dict(target=target,L=low(iv.mpf(float(L))),logical_price=e,feature_price=lam,mean_square=lam-pk@K.diagonal().real/mu,
             charge_F=2*np.sqrt((mu*lam-pk@K.diagonal().real)*f),charge_E=2*np.sqrt(mu*g),tau=tau,sigma=sigma,mass=mu)
    return [row],[field]

def positive_field(name,shift,regions):
    """cap with BB*/cap - shift a field: Statement 1, the copy bound."""
    B=np.load(OUT/(name+'.npz'))['B'];rec=read(name+'.json');top,m,err=moments(B,rec['degree'],rec['N']);d=20;caps=[]
    if regions[0]['interval'][0]!=0 or regions[-1]['interval'][1]!=1 or any(a['interval'][1]!=b['interval'][0] for a,b in zip(regions,regions[1:])):raise ValueError('largest probability not covered')
    for r in regions:
        lo,hi=r['interval'];P=np.array(r['coeff']);v,delta=r['v'],r['delta']
        # top*x*g(q)-v*q <= P(x) (+delta): linear part zero, sign of P reversed.
        t=max(0.,scalar_miss(-P,[0.],[0.,top],shift,v,0.,min(hi,1-lo)));q=max(0.,scalar_miss(-P,[0.],[0.,top],shift,v,lo,hi)-delta)
        op=np.einsum('i,ijk->jk',P[1:],m);e=float(abs(P[1:])@err)+gamma(64*len(P)+64)*sum(abs(c)*norm(x) for c,x in zip(P[1:],m))
        caps.append(high(d*iv.mpf(float(P[0]))-spectral_floor(-op,e)['lo']+v+delta+(d-1)*iv.mpf(t)+q))
    return B,max(caps)
def positive_rows(name,shift,regions,targets):
    k=int(name.split('-')[1].lstrip('k'));a,ae,_=signal(k);B,cap=positive_field(name,shift,regions)
    field=B@B.conj().T/cap-shift*np.eye(400);pad=(gamma(64*400+128)+3*ae)*(1+norm(field))*(1+norm(a)**2)
    return [dict(noise=t,local=l,cap=cap,L=low(iv.mpf(expectation(field,a,t,l))-pad)) for t,l in targets],[field]*len(targets)

def atlas_rows(targets):
    from atlas import bloch_grid,base_data,local_matrices,cap_floor
    from directions import Tables
    s=np.load(OUT/'logical-atlas-2-1.55-65.npz');v,W,C,P,sv=(s[x] for x in ('V','W','C','P','sv'));rec=read('atlas-2-1.55-65.json')
    a,ae,_=signal(2);c=rec['c'];z,rad=bloch_grid(rec['m']);tab=Tables(c,1.01,20,1536);ve=defect(np.column_stack([v,P]));rows=[];fields=[]
    data=[(z[i:i+128],rad[i:i+128],base_data(v,C,P,z[i:i+128],c,tab)) for i in range(0,len(z),128)];floors={}
    for t,l in targets:
        r=next(r for r in rec['rows'] if (r['noise'],r['local'])==(t,l));h0=r['h0'];hs=np.maximum(0.,r['scale']*np.sqrt(400/t)*sv-h0)
        pad=(ve+gamma(128*400+1024)+1e-12)*100*(1+norm(C)+norm(W)+c+16)**2*(1+1/h0+max(hs))
        if t not in floors:floors[t]=min(np.min(cap_floor(zz,rr,local_matrices(zz,b,c,W,h0,hs))) for zz,rr,b in data)-pad
        tail=c+h0;field=v@(W+(floors[t]+tail)*np.eye(2))@v.conj().T+C@v.conj().T+v@C.conj().T-tail*np.eye(400)-(P*hs)@P.conj().T
        rows.append(dict(noise=t,local=l,shift=floors[t],pad=pad,L=low(iv.mpf(expectation(field,a,t,l))-pad-(gamma(64*402+128)+3*ae)*(1+norm(field))*(1+norm(a)**2))));fields.append(field)
    return rows,fields

def cover_rows(targets):
    from directions import Tables,cp2
    B=np.load(OUT/'logical-cover-2-.9-1-.9-22.npz')['B'];rec=read('cover-2-.9-1-.9-22.json');a,ae,_=signal(2)
    cap,_=cp2(B,Tables(rec['shift']),rec['budget']);field=B@B.conj().T/cap-rec['shift']*np.eye(400)
    pad=(gamma(64*400+128)+3*ae)*(1+norm(field))*(1+norm(a)**2)
    return [dict(noise=t,local=l,cap=cap,L=low(iv.mpf(expectation(field,a,t,l))-pad)) for t,l in targets],[field]*len(targets)

def truncation_row(target,k,degree,N):
    """Statement 5: price the compression to the first k eigenvectors, then charge the tail. No full-space field."""
    from moment_caps import entropy_coeff
    from truncate import odd_coeff
    rec=next(r for r in read('thermal-truncation.json')['rows'] if (r['target'],r['rank'])==(target,k));vv,p,sq,se=thermal_input(target,k);v=vv[:,:k];d=20
    W=np.load(OUT/'logical-thermal-truncation.npz')[f'W-{target}-{k}-{degree}-{N}'];top,m,err=moments(v,degree,N)
    if degree%2:
        from cubic import ceiling
        if ceiling(v,d)>rec['B']*(1+1e-12):raise ArithmeticError('support ceiling')
        co=odd_coeff(rec['B'],np.array(rec['nodes']))
    else:co=entropy_coeff(np.array(rec['nodes']))
    co=co*top**np.arange(1,degree+1);op=np.einsum('i,ijk->jk',co,m)-one_body(W,occupations(k,N))
    e=float(abs(co)@err)+gamma(64*(k+degree)+256)*(1+np.sqrt(len(op))*norm(W)+sum(abs(c)*norm(M) for c,M in zip(co,m)))
    floor=spectral_floor(op,e)['lo'];mass=p[:k].sum();t=1-iv.mpf(1-float(p[k:].sum()));t=high(t)+4*se
    L=p[:k]@W.diagonal().real/mass+floor-(3.1*np.sqrt(d)+3*norm(W)+2)*(defect(vv)+1e-12+4*se/mass)
    Cd=2/iv.ln(2)*iv.sqrt(iv.ln(d)**2+4/iv.exp(2));charge=high(Cd*(iv.sqrt(t)+(iv.pi/2-1)*t))
    return [dict(target=target,compressed=L,tail=t,charge=charge,L=low((1-iv.mpf(t))*L-iv.mpf(charge)))],[None]

def trained_rows(kind):
    from local_noise import ceiling
    from remainders import physical,dephased_means
    rec=read(f'trained-{kind}.json');a,ae,_=signal1();u,s,w=np.linalg.svd(a.reshape(20,20));b,c=np.array(rec['b']),np.array(rec['local'])
    price=ceiling(b,c,*rec['grid']);field,er=physical(u,w,b,c,price);pad=er+(gamma(64*401+128)+3*ae)*(1+norm(field))*(1+norm(a)**2);rows=[]
    for t in rec['noises']:
        if kind=='local':L=expectation(field,a,t,True)-pad
        else:
            m=dephased_means(field,a,ae);L=(1-t)**2*m[0]+t*(1-t)*(m[1]+m[2])+t*t*m[3]-er-1e-13
        rows.append(dict(noise=t,local=kind=='local',kind=kind,price=price,L=low(iv.mpf(float(L)))))
    return rows,[field]*len(rows)
def signal1():
    from noise_data import prepare,fixture
    a,ae=prepare(fixture(1));return a.reshape(400,1),ae,None

NOISY=[(t,l) for l in (False,True) for t in NOISES[1:]]
def coherent_case(name,shift,refit=False):
    source=name+'.json';f=('logical-refit-' if refit else 'logical-')+name+'.npz'
    rows,fields=signal_tangent(source,shift,f,f'W{shift}' if refit else 'W',NOISY)
    old=next(r for r in read(('refit-' if refit else '')+source)['rows'] if r['shift']==shift)['endpoints']
    for r in rows:r['stored']=next(q['L'] for q in old if (q['noise'],q['local'])==(r['noise'],r['local']))
    return rows,fields
def field_case(name,shift):
    rec=read(name+'.json');row=next(r for r in rec['rows'] if r['shift']==shift) if 'rows' in rec else rec
    rows,fields=positive_rows(name,shift,row.get('regions',row.get('polynomial')),NOISY)
    for r in rows:r['stored']=next(q['L'] for q in row['endpoints'] if (q['noise'],q['local'])==(r['noise'],r['local']));r['stored_cap']=row['cap']
    return rows,fields
def caps_case(name):
    """The ceilings a behind the table of other remainders. Entered as minus the ceiling, so that a
    positive shortfall still means that the stored record promised more than the replay."""
    rows=[]
    for row in read(name+'.json')['rows']:
        cap=positive_field(name,row['shift'],row['regions'])[1];rows.append(dict(shift=row['shift'],L=-cap,stored=-row['cap']))
    return rows,None
def stored(rows,record):
    for r in rows:r['stored']=next(q['L'] for q in record if (q['noise'],q['local'])==(r['noise'],r['local']))
def atlas_case():
    rows,f=atlas_rows(NOISY);stored(rows,read('atlas-2-1.55-65.json')['rows']);return rows,f
def cover_case():
    rows,f=cover_rows(NOISY);stored(rows,read('cover-2-.9-1-.9-22.json')['endpoints']);return rows,f
def thermal_case(target,name,shift):
    rows,f=thermal_tangent(target,name,shift);rows[0]['stored']=read(f'refit-{name}.json')['rows'][0]['endpoints'][0]['L'];return rows,f
def truncation_case(target,k,j,n):
    rows,f=truncation_row(target,k,j,n);rows[0]['stored']=next(r['full_L'] for r in read('thermal-truncation.json')['rows'] if (r['target'],r['rank'])==(target,k));return rows,f
def trained_case(kind):
    rows,f=trained_rows(kind);old=read(f'trained-{kind}.json')
    for r,L in zip(rows,old['L']):r['stored']=L
    return rows,f
CASES={
 'atlas2':(atlas_case,),'cover2':(cover_case,),
 'coherent2':(coherent_case,'coherent-k2-s2-j6-n16',1.6),
 'coherent3':(coherent_case,'coherent-k3-s1-j6-n10',1.6),
 'coherent4':(coherent_case,'coherent-k4-s1-j6-n8',1.6),
 'coherent8':(coherent_case,'coherent-k8-s1-j5-n6-scale0.35',2.7),
 'refit3':(coherent_case,'coherent-k3-s2-j7-n12',2.1,True),
 'refit4':(coherent_case,'coherent-k4-s2-j7-n9',2.1,True),
 'refit8':(coherent_case,'coherent-k8-s1-j5-n6-scale0.35',5.,True),
 'thermal90':(thermal_case,.9,'thermal-0.9-coherent-k4-s2-j7-n10',4.),
 'thermal50':(thermal_case,.5,'thermal-0.5-coherent-k8-s1-j5-n6',2.),
 'thermal99':(truncation_case,.99,6,6,7),
 'field4':(field_case,'field-k4-c2.0-t1.0-j6-n8',1.3),'field8':(field_case,'field-k8-c2.0-t1.0-j4-n5',1.3),
 'fit8':(field_case,'fit-8-2.0-4-5',2.),
 'caps2':(caps_case,'field-k2-c2.0-t1.0-j6-n18'),'caps3':(caps_case,'field-k3-c2.0-t1.0-j6-n10'),
 'caps4':(caps_case,'field-k4-c2.0-t1.0-j6-n8'),'caps8':(caps_case,'field-k8-c2.0-t1.0-j4-n5'),
 'trained-local':(trained_case,'local'),'trained-dephasing':(trained_case,'dephasing'),
}
def replay(case):
    f,*args=CASES[case];return f(*args)
if __name__=='__main__':
    for case in sys.argv[1:]:
        tic=time.perf_counter();rows,_=replay(case)
        gap=max(r['stored']-r['L'] for r in rows);save(f'replay-{case}.json',dict(case=case,largest_shortfall=gap,rows=rows,seconds=time.perf_counter()-tic))
        print(case,f'largest stored minus replayed {gap:.2e}',f'smallest {min(r["stored"]-r["L"] for r in rows):.2e}',[round(r['L'],6) for r in rows],f'{time.perf_counter()-tic:.0f}s',flush=True)
