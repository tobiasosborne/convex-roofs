from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"src/al-lower"))
from marginals import entropy,least_at_purity,fitted,tail_minorant,marginal_price
from api import evaluate,pack,replay
from primal import primal_upper,purity_obstruction


def test_full_state_minorants_and_singular_boundary():
    rng=np.random.default_rng(42)
    for rank in [1,2,4]:
        a=rng.normal(size=(6,4,rank))+1j*rng.normal(size=(6,4,rank))
        m=a@a.conj().transpose(0,2,1);m/=m.trace(axis1=1,axis2=2)[:,None,None]
        p=np.maximum(0,np.linalg.eigvalsh(m));s=p[:,-1];q=(p*p).sum(axis=1)
        true=entropy(p)
        assert np.all(least_at_purity(q,4)<=true+1e-10)
        assert np.all(tail_minorant(s,q)<=true+1e-10)
        for t in (np.eye(4)/4,.99*m[0]+.01*np.eye(4)/4):
            scores=fitted(m,t)
            assert all(np.all(scores[k]<=true+1e-10) for k in ("muse","gibbs_chi","regional"))
    t=np.diag([.7,.3]); d=np.array([[0,.01],[.01,0]])
    s=fitted(np.array([t,t+d,t+d/2]),t)
    loss=entropy(np.linalg.eigvalsh([t,t+d,t+d/2]))-s["regional"]
    assert abs(loss[0])<1e-13 and 7<loss[1]/loss[2]<9


def test_tree_and_polar_preparation():
    phi=np.eye(2).reshape(-1)/np.sqrt(2);w=np.outer(phi,phi)*2
    # max-ent fidelity affine lower 2F-1 does not hold for weak entanglement;
    # use a dense scalar price upper from explicit pure Schmidt states.
    q=np.linspace(0,1,1001); auth=np.min(entropy(np.stack([q,1-q],axis=-1))-(np.sqrt(q)+np.sqrt(1-q))**2)
    a,_=marginal_price(w,2,2,0); b,_=marginal_price(w,2,2,63)
    assert a<=b<=auth+1e-12
    g=phi.reshape(2,2,1)
    value,rec=evaluate(g,(2,2),"marginal_tree",{"w":pack(w),"splits":7})
    assert value<=1 and replay(g,rec)==value
    assert 1<=primal_upper(g,np.ones((1,1)))<1+1e-8
    assert purity_obstruction(g,np.ones((1,1)))==0


def test_fitted_two_copy_and_cuts():
    from fitted_price import fitted_price
    g=np.diag(np.sqrt([.8,.2])).reshape(2,2,1)
    t=np.array([.8,.2]);exact=float(entropy(t))
    assert exact-1e-8<fitted_price(g,t,np.eye(2))<=exact+1e-15
    w=np.diag([0.,1.,2.,3.]);floor,_=marginal_price(w,2,2,15,fit_cuts=True)
    assert floor<=-3+1e-12


def test_one_call_on_physical_density_and_factor():
    from interface import roof
    bell=np.eye(2).reshape(-1)/np.sqrt(2)
    for a in [bell.reshape(2,2,1),np.outer(bell,bell)]:
        result=roof(a,(2,2))
        lo,hi=result["interval"]
        assert .98<lo<=1<=hi<1.02 and "frame" in result["preparation"]


def test_custom_cost_and_signed_local_branches():
    from costs import BoundedCost,average_branches
    from interface import roof
    cost=BoundedCost("constant",-.75,-.75,lambda z,r:-.75)
    g=np.ones((2,2,1))
    v=roof(g,(2,2),cost)
    assert v["interval"][0]==-.75 and -.75<=v["interval"][1]<-.74
    assert -.31<average_branches([(.2,.3),(.6,.8)],[-2,.5])<=-.3
