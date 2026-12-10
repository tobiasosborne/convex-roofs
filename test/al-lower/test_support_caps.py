from pathlib import Path
import sys
import numpy as np
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"src/al-lower"))
from bounds import SPIN,ef2,prepare,search
from benchmark import rotated,wishart
from cap_curvature import anchor,inside_caps
from direct import direct_upper,log2_enclosed
from interface import roof
from moment_caps import entropy_coeff,symbol,moment_price
from polynomial_price import evaluation,occupations,polynomial_floors
from portfolio import ppt_log
from support_caps import Support,geometry,price

def entropy(z):
    p=np.linalg.svd(z,compute_uv=False)**2
    p=p/p.sum()
    return -p@np.log2(np.maximum(p,1e-300))

def test_embedded_wootters_and_separable():
    for seed in range(5):
        g=wishart(2,3,200+seed)
        x=g.reshape(4,3)/np.linalg.norm(g)
        sv=np.linalg.svd(x.T@SPIN@x,compute_uv=False)
        exact=ef2(max(0.,2*sv[0]-sv.sum()))
        embed=np.zeros((3,3,3),complex);embed[:2,:2]=g
        bounds=search(embed)
        assert max(bounds.values())<=exact+2e-10
    sep=np.zeros((3,3,3));sep[0,0,0]=1;sep[1,2,1]=.4;sep[2,1,2]=1e-8
    assert max(search(sep).values())<1e-11
    with pytest.raises(ValueError):prepare(np.ones((2,3,1)))

def test_weak_npt_and_density_convention():
    # A qubit isotropic state just outside the separable set.
    f=.502
    g=rotated(2,"isotropic",f,76)
    val=ppt_log(g,steps=0)
    assert 0<val<ef2(2*f-1)
    rho=g.reshape(4,4)@g.reshape(4,4).conj().T
    rho[0,2]+=1e-14j
    with pytest.raises(ValueError):roof(rho,(2,2))
    ans=roof(rho,(2,2),options={"hermitian_part":True,"templates":[]})
    assert ans["input_hermitian_part_distance"]>0

def test_support_cap_geometry_and_floors():
    rng=np.random.default_rng(116)
    g=wishart(4,3,325);h=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
    w=(h+h.conj().T)/2
    sp=Support(g,w)
    x=np.array([[.25,-.375,.5,-.125]]);h=np.full_like(x,.125)
    for pivot in range(3):
        c,delta,_=geometry(3,pivot,x,h)
        floor=float(sp.floors(c,delta)[0][0]);eigen=sp.eigen_floor(c[0],delta[0])
        for z0 in rng.uniform(x-h,x+h,size=(50,4)):
            z,_,_=geometry(3,pivot,z0[None],np.zeros_like(x))
            z=z[0];value=entropy((sp.v@z).reshape(4,4))-np.vdot(z,w@z).real
            assert np.sqrt(max(0,1-abs(np.vdot(c[0],z))**2))<=delta[0]
            assert max(floor,eigen)<=value
    ans=price(g,w,max_leaves=200)
    assert ans["price_lower"]<=ans["price_upper"]
    # A known optimum with singular reductions. The full span consists of
    # product rays, and W=0, so both global endpoints must enclose zero.
    simple=np.zeros((2,2,2));simple[0,0,0]=1;simple[0,1,1]=1
    result=price(simple,np.zeros((2,2)),max_leaves=80)
    assert result["price_lower"]<=0<=result["price_upper"]

def test_curvature_closure():
    g=np.zeros((2,2,2))
    g[:,:,0]=np.eye(2)/np.sqrt(2);g[:,:,1]=np.diag([1.,-1.])/np.sqrt(2)
    sp=Support(g,np.diag([10.,0.]))
    a=anchor(sp,[1.,0.])
    assert a and a["hessian_lower"]>10 and a["radius"]>0
    floor=inside_caps(a["c"][None],np.array([a["radius"]/4]),[a],sp.pad)[0]
    assert -9.001<floor<=-9

@pytest.mark.parametrize("family,p",[("isotropic",.7),("Werner",-.6)])
def test_streamed_design(family,p):
    from design import fit,ideal_upper
    g=rotated(3,family,p,7)
    param,u=fit(g,family)
    result=direct_upper(g,family,param,u,batch_size=32)
    assert abs(result["U"]-ideal_upper(3,family,p))<1e-6
    assert result["gram_defect"]<1e-7
    z=np.geomspace(1e-299,10.,127)
    assert np.all(abs(log2_enclosed(z)-np.log2(z))<=1e-12*(1+abs(np.log2(z))))

def test_moment_lift_and_scalar_minorant():
    rng=np.random.default_rng(11);g=wishart(3,3,178)
    sp=Support(g,np.zeros((3,3)));nodes=[.08,.32,.69]
    co=entropy_coeff(nodes);x=np.r_[0,np.geomspace(1e-16,1,2000)]
    assert np.max(np.polynomial.polynomial.polyval(x,np.r_[0,co])+x*np.log2(np.maximum(x,1e-300)))<1e-10
    rays=rng.normal(size=(7,3))+1j*rng.normal(size=(7,3));rays/=np.linalg.norm(rays,axis=1)[:,None]
    s=np.linalg.svd((rays@sp.v.T).reshape(-1,3,3),compute_uv=False)
    for n in (1,2,3,4,5,6,8):
        op,er,occ=symbol(sp.v.reshape(3,3,3),n)
        i,j=np.triu_indices(len(op),1)
        packed=np.r_[op.diagonal().real,np.sqrt(2)*op[i,j].real,np.sqrt(2)*op[i,j].imag]
        reconstructed=evaluation(rays,occ)@packed
        assert np.all(abs(reconstructed-np.sum(s**(2*n),axis=1))<=er+1e-13)
    simple=np.zeros((2,2,2));simple[0,0,0]=1;simple[1,1,1]=1
    w=np.array([[0,.3],[.3,0]])
    for method in (polynomial_floors,moment_price):
        ans=method(simple,w,nodes=[.2,.7],orders=[4,6])
        assert all(x["L"]<1e-10 for x in ans)
    result=price(simple,w,max_leaves=32,polynomial={"nodes":[.2,.7],"orders":[4,6]})
    assert result["L"]<1e-10



def test_roof_with_cap_proof_and_preparation():
    g=wishart(3,2,123)
    opts={"support_caps":{"field":np.zeros((2,2)),"max_leaves":128,
                          "polynomial":{"nodes":[.2,.65],"orders":[4,6]}}}
    got=roof(g,(3,3),options=opts)
    assert 0<got["interval"][0]<=got["interval"][1]
    direct=price(g,**opts["support_caps"])
    assert direct["L"]<=got["interval"][0]+1e-12
    from api import evaluate,replay,pack
    _,record=evaluate(g,(3,3),"support_caps",dict(field=pack(np.zeros((2,2))),max_leaves=24))
    assert replay(g,record)>=0

def test_positive_polynomial_bound_on_locally_flagged_bell_pairs():
    g=np.zeros((4,4,2),complex)
    g[:2,:2,0]=np.eye(2)/2
    g[2:,2:,1]=np.eye(2)/2
    # Reading either local two-dimensional flag gives a Bell pair with
    # certainty, and the two displayed atoms have average cost one bit.
    values=moment_price(g,np.eye(2),[.2,.5],[4,6])
    assert .9<values[-1]["L"]<=1.
