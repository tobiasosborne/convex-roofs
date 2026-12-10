"""Small independent checks on the full-space fields, channels and preparations."""
import json,sys,itertools
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src/al-noise'))
from noise_data import OUT,cols,entropy_law,comp_means,mean
from directions import Tables,cp2
from atlas import cap_floor,bloch_grid,field_means
from coherent import transverse
from feature_metric import gram_symbol
from polynomial_price import occupations
from moment_caps import weights
def power(x,occ):return np.prod(x[None,:]**np.asarray(occ),axis=1)*weights(occ)
from preparations import one
from separable import extract,product_columns,rowpolar
from thermal import probabilities,beta_for
from polar_fit import polar_value
from truncate import odd_coeff
from bounds import ef2

def randomcomplex(rng,size):return rng.normal(size=size)+1j*rng.normal(size=size)
def h(p):
    p=np.asarray(p);p=p[p>0];return -float(p@np.log2(p))
def test_low_rank_resolvent_against_known_roof_and_product_rays():
    rng=np.random.default_rng(4);d=2
    B=randomcomplex(rng,(4,2));B/=np.linalg.norm(B,2)
    c=1.6;tab=Tables(c,1.05,2,256);cap,n=cp2(B,tab,10)
    bell=np.diag([np.sqrt(.8),np.sqrt(.2)]).ravel()
    F=B@B.conj().T/cap-c*np.eye(4)
    for t in (0.,.05,.2,.9):
        rho=(1-t)*np.outer(bell,bell)+t*np.eye(4)/4
        exact=ef2(max(0.,2*(1-t)*np.sqrt(.16)-t/2))
        assert np.vdot(F,rho).real<=exact+1e-12
    a=randomcomplex(rng,(40,4));a/=np.linalg.norm(a,axis=1)[:,None]
    for v in a:
        assert np.vdot(v,F@v).real<=h(np.linalg.svd(v.reshape(2,2),compute_uv=False)**2)
def test_channel_averages_and_twirled_preparation_both_ladders():
    rng=np.random.default_rng(6);a=randomcomplex(rng,(4,2));a/=np.linalg.norm(a)
    B=randomcomplex(rng,(4,3));W=B@B.conj().T;rho=a@a.conj().T;b=rho.reshape(2,2,2,2)
    RA=np.einsum('abcb->ac',b);RB=np.einsum('abad->bd',b)
    m=comp_means(B,a);fm=field_means(W,a,0.)
    for t in (.01,.2):
        loc=(1-t)**2*rho+t*(1-t)*(np.kron(RA,np.eye(2)/2)+np.kron(np.eye(2)/2,RB))+t*t*np.eye(4)/4
        w=(1-t)*rho+t*np.eye(4)/4
        for local,R in [(False,w),(True,loc)]:
            actual=np.trace(R@W).real
            for z in [m,fm]:assert actual-1e-8<mean(z,t,local)<=actual+2e-14
            s=np.sqrt([.8,.2]);upper,_=one(np.diag(s),0.,t,local)
            pop=t*(1-t)/2+t*t/4 if local else t/4
            coherence=(1-t)**(2 if local else 1)*s.prod()
            exact=ef2(max(0.,2*(coherence-pop)))
            assert exact<=upper+1e-12<=h(s*s)+1e-7
def test_feature_identity_trace_component_and_symbol():
    rng=np.random.default_rng(51);d,k=2,3
    v=np.linalg.qr(randomcomplex(rng,(d*d,k)))[0]
    for n in (1,2):
        maps,ers,L,ell=transverse(v,n)
        D=randomcomplex(rng,(4,len(L)));G,er,occ=gram_symbol(D,k,n)
        for _ in range(12):
            x=randomcomplex(rng,k);x/=np.linalg.norm(x)
            left=power(x,occupations(k,n+1));right=power(x,occupations(k,n))
            w=np.outer(left,right.conj()).ravel()
            assert np.allclose(L.conj().T@w,ell*x)
            assert np.allclose(np.linalg.norm(w-L@x)**2,1-ell)
            X=(v@x).reshape(d,d)
            for j,M in enumerate(maps,1):assert np.allclose(M@w,(np.linalg.matrix_power(X@X.conj().T,j)@X).ravel())
            z=power(x,occ);assert abs(np.vdot(z,G@z).real-np.linalg.norm(D@w)**2)<er+1e-12
def test_atlas_cap_and_schmidt_resolvent_with_zero_weights():
    rng=np.random.default_rng(13);z,r=bloch_grid(11);A=randomcomplex(rng,(len(z),2,2));A=(A+A.conj().transpose(0,2,1))/2
    v=rng.uniform(size=len(z))*r;x=z*np.sqrt(1-v[:,None]**2)+v[:,None]*np.column_stack([-z[:,1].conj(),z[:,0].conj()])
    val=np.einsum('bi,bij,bj->b',x.conj(),A,x).real
    assert np.all(val>=cap_floor(z,r,A)-1e-12)
    tab=Tables(1.3,1.01,2,256)
    for p in ([1.,0.],[.86,.14],[.5,.5]):
        grid=np.linspace(.5,1,2001);q=np.stack([grid,1-grid],axis=1)
        vals=np.sum(p/(1.3-np.log2(np.maximum(q,1e-300))),axis=1)
        assert np.max(vals)<=tab.homogeneous(np.array([p]))[0]
def test_separable_extraction_and_polar_derivative():
    rng=np.random.default_rng(12);a=randomcomplex(rng,(4,4));a/=np.linalg.norm(a)
    l=randomcomplex(rng,(6,2));r=randomcomplex(rng,(6,2));x=product_columns(l,r)
    Y=randomcomplex(rng,(4,7));val,gr,u=polar_value(Y,a);D=randomcomplex(rng,Y.shape)
    delta=1e-6
    numerical=(polar_value(Y+delta*D,a)[0]-polar_value(Y-delta*D,a)[0])/(2*delta)
    assert abs(np.vdot(gr,D).real-numerical)<1e-7
    rec=extract(a,1e-14,u,l,r,.8);rho=a@a.conj().T;R=rho-rec['t']*x@x.conj().T
    assert np.linalg.eigvalsh(R)[0]>=0 and rec['separable_weight']<=1-np.trace(R).real+1e-13
    T=np.linalg.solve(a,x);e,v=np.linalg.eigh(np.eye(4)-rec['t']*T@T.conj().T)
    y=a@((v*np.sqrt(e))@v.conj().T)@u
    cost=sum(np.linalg.norm(yi)**2*h(np.linalg.svd(yi.reshape(2,2),compute_uv=False)**2/np.linalg.norm(yi)**2) for yi in y.T)
    assert cost<=rec['U']+1e-12
def test_gibbs_branches_odd_minorant_and_archives():
    h0=np.array([-.8,-.4,.2,.8]);beta=beta_for(h0,.9);p,sq,se,purity=probabilities(h0,beta)
    assert abs(p[0]-.9)<1e-14 and p@p<=purity+1e-16
    p=probabilities(h0,0)[0];assert np.allclose(p,.25)
    co=odd_coeff(.72,[.04,.26]);xs=np.linspace(0,.72,2003)
    assert np.all(np.polynomial.polynomial.polyval(xs,np.r_[0,co])<=-xs*np.log2(np.maximum(xs,1e-300))+1e-12)
    for rec in json.loads((OUT/'remainders.json').read_text())['rows']:assert 0<=rec['L']<=rec['U']
    for k in (2,3,4,8):
        rows=json.loads((OUT/f'upper-{k}.json').read_text())['rows']
        for f in OUT.glob(f'coherent-k{k}-*.json'):
            for r in json.loads(f.read_text())['rows']:
                for v in r['endpoints']:
                    if v['noise']:
                        upper=next(t['U'] for t in rows if (t['noise'],t['local'])==(v['noise'],v['local']))
                        assert v['L']<=upper


def test_whole_orbit_law_matches_every_block():
    from orbit import budgets,train,replay
    rng=np.random.default_rng(42);d=2;s=np.sqrt([.8,.2]);t=.2
    for local in (True,False):
        raw,cap=budgets(s,t,local);f,w,nit=train(s,t,local,None,12)
        z=raw@f;M=z@z.T
        assert np.allclose(M,raw@raw.T,atol=2e-14)
        off=w[0,:-1]*cap[0,1];slack=cap[0,1]*w[0,-1]
        assert abs(off@off+slack**2-cap[0,1]**2)<1e-14
        rho=np.zeros((4,4),complex);U=0.
        for i in range(len(off)):
            x=np.diag(z[:,i]);x[0,1]=x[1,0]=off[i];mass=np.linalg.norm(x)**2
            if mass:U+=mass*h(np.linalg.svd(x,compute_uv=False)**2/mass)
            for phase in np.exp(2j*np.pi*np.arange(3)/3):
                q=np.array([1,phase]);yy=(x*q[:,None]*q[None,:].conj()).ravel()
                rho+=np.outer(yy,yy.conj())/3
        rho+=np.diag([0,slack**2,slack**2,0])
        assert abs(np.trace(rho)-1)<1e-13 and np.allclose(rho[np.ix_([0,3],[0,3])],M)
        exact=ef2(max(0.,2*(abs(rho[0,3])-rho[1,1].real)))
        assert exact<=U+1e-14 and U<=replay(s,1e-14,t,local,f,w)

def test_separable_ball_threshold_and_conditional_blocks():
    rng=np.random.default_rng(258);d=2
    G=randomcomplex(rng,(4,4));rho=G@G.conj().T;rho/=rho.trace()
    a=randomcomplex(rng,d);a/=np.linalg.norm(a);J=np.kron(a[:,None],np.eye(d))
    B=np.linalg.inv(J.conj().T@np.linalg.solve(rho,J));part=J@B@J.conj().T
    assert np.linalg.eigvalsh(rho-part)[0]>-1e-13
    assert np.linalg.eigvalsh(rho-(1+1e-4)*part)[0]<0
    bell=np.array([1,0,0,1])/np.sqrt(2)
    for t in (0.,.20,1/3,.4):
        R=t*np.outer(bell,bell)+(1-t)*np.eye(4)/4
        if np.trace(R@R)<=1/3+1e-15:assert 1.5*t-.5<1e-12

def test_packed_frame_replay_against_direct_svd(tmp_path):
    from packed_law import pack,replay
    rng=np.random.default_rng(92);a=randomcomplex(rng,(4,4));a/=np.linalg.norm(a)
    y=rowpolar(randomcomplex(rng,(4,14)));path=tmp_path/'law.npz';pack(y,path)
    with np.load(path) as f:z=f['real'].astype(float)+1j*f['imag'].astype(float)
    u,sv,h1=np.linalg.svd(z,full_matrices=False)
    cols=a@(u@h1);q=0.
    for col in cols.T:
        s=np.linalg.svd(col.reshape(2,2),compute_uv=False)**2;q+=s.sum()*h(s/s.sum())
    record=replay(a,1e-14,path)
    assert q<=record['U']<=q+1e-7

def test_polynomial_tangent_full_space_payment_on_known_two_qubit_roof():
    from coherent import verify_region
    from resolvent import moments
    from refit import field_matrix,remove_indices
    rng=np.random.default_rng(411)
    # Maximally correlated support, W=0, J constant: QT=0 exactly. The
    # resulting witness prices all two-qubit rays after a full-rank admixture.
    v=np.eye(4,dtype=complex)[:,[0,3]];pre=moments(v,2,3)
    J=np.array([2.4]);c=1.5
    e=min(verify_region(pre,np.zeros_like(pre[1][0]),c,l,u,J,3,2)['bound'] for l,u in [(0.,.6),(.6,1.)])
    for t in (0.,.025,.22):
        s=np.array([.85,np.sqrt(1-.85**2)]);p=1-t+t/2
        L=p*e-c*(1-p)
        val=ef2(max(0.,2*(1-t)*s.prod()-t/2))
        assert L<=val+1e-12

def test_table_receipts_and_packed_generic_record():
    from hashlib import sha256
    file=OUT/'generic-packed.json';r=json.loads(file.read_text())
    assert r['U']<.55665 and r['atoms']==9600
    assert r['sha256']==sha256((OUT/r['frame']).read_bytes()).hexdigest()
    for path in OUT.glob('cheap-k*.json'):
        q=json.loads(path.read_text());assert 0<=q['L']<=q['U']
