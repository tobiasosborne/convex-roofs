"""The stored fields, the replay without a search, and Statement 4 with a nonzero K on two qubits."""
import json,sys
from pathlib import Path
import numpy as np
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src/al-noise'))
import replay as R
from bounds import ef2
SY=np.array([[0,-1j],[1j,0]])
def randomcomplex(rng,size):return rng.normal(size=size)+1j*rng.normal(size=size)
def entropy(X):
    s=np.linalg.svd(X,compute_uv=False)**2;s=s[s>1e-300]/s.sum();return -float(s@np.log2(s))
def formation(rho):
    """Wootters' formula, in floating point."""
    Y=np.kron(SY,SY);l=np.sqrt(np.maximum(0.,np.sort(np.linalg.eigvals(rho@Y@rho.conj()@Y).real)[::-1]))
    c=max(0.,l[0]-l[1:].sum());return ef2(c)

def test_scalar_miss_is_an_upper_bound_and_nearly_attained():
    rng=np.random.default_rng(3)
    for lo,hi in [(0.,.4),(.4,1.)]:
        P,lin=rng.normal(size=5),rng.normal(size=4);power=np.r_[0.,1.,.7];c,v=1.4,.3
        x=np.linspace(0,1,801);q=np.linspace(max(lo,1e-9),hi,4001);f=np.polynomial.polynomial.polyval
        exact=max((f(t,P)-f(t,lin)+f(t,power)/(c-np.log2(q))-v*q).max() for t in x)
        got=R.scalar_miss(P,lin,power,c,v,lo,hi);assert exact<=got<=exact+2e-3
    with pytest.raises(ValueError):R.scalar_miss([0.],[0.],[1.],1.,-.1,0.,1.)

def test_statement_four_with_a_logical_multiplier_on_two_qubits():
    """Random full-rank two-qubit states, a random split QT = C'x + (FD+E)w0 and a random nonzero K.
    The field (4.2) stays below the entropy on every ray tried, for any tau and sigma. Its expectation at the best
    tau and sigma is the bound (4.1), which stays below the exact formation."""
    from coherent import transverse,verify_region
    from resolvent import moments
    rng=np.random.default_rng(29);d,k,n,N,c=2,2,1,4,1.7;gains=[]
    for trial in range(4):
        vv=np.linalg.qr(randomcomplex(rng,(4,4)))[0];v,Qv=vv[:,:k],vv[:,k:];G=vv@np.diag(np.sqrt([.62,.33,.04,.01]))
        G=G@np.linalg.qr(np.eye(4)+.02*randomcomplex(rng,(4,4)))[0];X=vv@np.diag([.8,.6,.12,.05])@(np.eye(4)+.05*randomcomplex(rng,(4,4)))
        rho=X@X.conj().T;rho/=rho.trace().real      # P and rho do not commute here
        J=np.array([2.2,-1.6]);W=randomcomplex(rng,(k,k))*.1;W=(W+W.conj().T)/2;pre=moments(v,3,N);j=J.copy();j[0]+=c
        field=R.one_body(W,R.occupations(k,N))
        branches=[verify_region(pre,field,c,l,h,j,4,d) for l,h in ((0.,.6),(.6,1.))]
        e,_=R.tangent_price(pre,W,J,c,branches,d,k,N);assert e<=min(b['bound'] for b in branches)+5e-2
        maps,_,L,ell=transverse(v,n);M=J[1]*maps[0];Z=Qv.conj().T@M
        C=Z@L+.3*randomcomplex(rng,(2,k));RR=Z-C@(L.T/ell)
        u,s,h=np.linalg.svd(RR,full_matrices=False);F=u*s**.4;D=s[:,None]**.6*h;F=F[:,:1];D=D[:1];E=RR-F@D
        K=.2*randomcomplex(rng,(k,k));K=(K+K.conj().T)/2;lam=R.feature_price(D,K,k,n,5)
        rl=v.conj().T@rho@v;rt=Qv.conj().T@rho@Qv;cross=2*np.trace(C.conj().T@Qv.conj().T@rho@v).real;mu=rl.trace().real
        f=np.trace(F.conj().T@rt@F).real;g=np.trace(E.conj().T@rt@E).real;ms=mu*lam-np.trace(K@rl).real;assert ms>0
        bound=np.trace(W@rl).real+cross+mu*e-c*(1-mu)-2*np.sqrt(ms*f)-2*np.sqrt(mu*g)
        def whole(tau,sigma):
            return (v@(W+e*np.eye(k)+(K-lam*np.eye(k))/tau-np.eye(k)/sigma)@v.conj().T+Qv@C@v.conj().T+v@(Qv@C).conj().T
                    -Qv@(c*np.eye(2)+tau*F@F.conj().T+sigma*E@E.conj().T)@Qv.conj().T)
        best=whole(np.sqrt(ms/f),np.sqrt(mu/g));assert abs(np.trace(best@rho).real-bound)<1e-12
        for t,o in rng.uniform(.05,4,size=(5,2)):
            H=whole(t,o);assert np.trace(H@rho).real<=bound+1e-12
            for y in randomcomplex(rng,(300,4)):y=y/np.linalg.norm(y);assert np.vdot(y,H@y).real<=entropy(y.reshape(2,2))+1e-12
        assert bound<=formation(rho)+1e-12;gains.append(np.linalg.norm(K))
        # The mean of s^2 xx* is fixed by the input for every preparation.
        y=X/np.linalg.norm(X)@np.linalg.qr(randomcomplex(rng,(9,4)))[0].conj().T;z=v.conj().T@y;assert np.allclose(z@z.conj().T,rl)
    assert min(gains)>.05

def test_gibbs_purity_rises_and_the_ball_test_covers_the_whole_interval():
    h=np.load(R.OUT/'thermal-model.npz')['energies'];b=json.loads((R.OUT/'thermal-ball-bracket.json').read_text());h=h-h[0]
    def state(t):w=np.exp(-t*h);return w/w.sum()
    grid=np.linspace(0,b['beta_inside'],200);P=np.array([state(t)@state(t) for t in grid])
    assert np.all(np.diff(P)>0) and P[-1]<1/399
    t,eps=.02,1e-5;slope=(np.log(state(t+eps)@state(t+eps))-np.log(state(t-eps)@state(t-eps)))/(2*eps)
    assert abs(slope-2*(state(t)@h-state(2*t)@h))<1e-7

@pytest.mark.parametrize('case',['thermal90','thermal99','refit3','coherent4','cover2'])
def test_stored_fields_give_the_stored_lower_ends(case):
    rows,_=R.replay(case)
    for r in rows:assert r['L']>=r['stored']-1e-8

def test_a_changed_field_does_not_replay():
    """The replay prices what it is given: move the stored logical field and the end drops."""
    name='thermal-0.9-coherent-k4-s2-j7-n10';rec=R.read(name+'.json');v=R.thermal_input(.9,4)[0][:,:4]
    W=np.load(R.OUT/f'logical-refit-{name}.npz')['W4.0'];pre=R.moments(v,rec['degree'],rec['N']);row=next(r for r in rec['rows'] if r['shift']==4)
    e=lambda w,b:R.tangent_price(pre,w,rec['fit'],4.,b,20,4,rec['N'])[0]
    assert e(W+.5*np.eye(4),row['branches'])<e(W,row['branches'])-.49
    with pytest.raises(ValueError):e(W,row['branches'][1:])

def test_every_replay_record_reaches_its_stored_end():
    files=list(R.OUT.glob('replay-*.json'));assert {f.stem[7:] for f in files}==set(R.CASES)
    for f in files:assert json.loads(f.read_text())['largest_shortfall']<=1e-8
