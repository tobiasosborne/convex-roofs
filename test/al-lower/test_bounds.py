"""Known-answer and replay checks. Run bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/al-lower"""
from pathlib import Path
import sys
import numpy as np
import pytest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"src/al-lower"))
from bounds import search,iso,ef2,polar,prepare,density,spectral_norm_bounds
from portfolio import (target_field,two_copy,subspace,ppt_log,comparison,continuity,
                       ppt_relative_entropy_ceiling,purity_polygon)
from prices import entropy_simplex_price,schmidt_resolvent
from benchmark import rotated
from api import evaluate,replay,pack


@pytest.mark.parametrize("d",[2,3])
@pytest.mark.parametrize("family,parameter",[("isotropic",.7),("Werner",-.6)])
def test_hidden_axes(d,family,parameter):
    g=rotated(d,family,parameter,987)
    exact=iso(d,parameter) if family=="isotropic" else ef2(-parameter)
    scores=search(g,tries=1)
    assert max(scores.values())<=exact+1e-12
    best=scores["partial_transpose" if family=="isotropic" else "aligned_werner"]
    assert abs(exact-best)<2e-8
    assert ppt_log(g,1)<=exact+1e-11
    assert schmidt_resolvent(g,3,16)<=exact+1e-11


@pytest.mark.parametrize("p",[.5,.8,1.])
def test_schmidt_entropy(p):
    z=np.diag(np.sqrt([p,1-p])).astype(complex)
    g=z[:,:,None]
    exact=0. if p==1. else -p*np.log2(p)-(1-p)*np.log2(1-p)
    for k in ["subspace","conditional","realignment","partial_transpose","two_copy"]:
        val,rec=evaluate(g,(2,2),k)
        assert val<=exact+2e-12
        assert replay(g,rec)==val
    assert target_field(g,z)<=exact+1e-12
    assert np.abs(subspace(g)-exact)<2e-8
    assert two_copy(g,polygon=True)+1e-12>=two_copy(g)
    assert two_copy(g,copy_cut=np.ones((1,1))*.2,polygon=True)<=exact+1e-12
    for k,opt in [("isotropic",{"axis":pack(np.eye(2))}),("target",{"target":pack(z)}),
                  ("blocks",{"u":pack(np.eye(2)),"v":pack(np.eye(2))}),
                  ("ppt_log",{"factor_y":pack(np.zeros((4,1))),"step":.1})]:
        val,rec=evaluate(g,(2,2),k,opt)
        assert replay(g,rec)==val<=exact+1e-12


def test_product_support_and_cost_plug_in():
    g=np.zeros((3,3,2));g[0,0,0]=1;g[1,2,1]=.7
    assert max(search(g).values())<=1e-11
    assert two_copy(g,polygon=True)<=1e-11
    assert ppt_log(g,2)<=1e-11
    assert comparison(.3,lambda x:2*x)==.6
    assert continuity(1,.125,lambda x:x)==pytest.approx(.875)
    with pytest.raises(ValueError):
        evaluate(g,(3,3),"conditional",f="custom")
    with pytest.raises(ValueError):
        two_copy(g,max_symmetric=1)


def test_rank_one_price_at_known_extremes():
    for target,alpha,exact in [([1,0],.75,-.75),(["1/2","1/2"],0.,0.)]:
        lower,upper=entropy_simplex_price(target,alpha,budget=24)
        assert lower<=exact+1e-14 and upper>=exact-1e-14
        assert upper-lower<.02
    lo1,hi1=entropy_simplex_price(["2/3","1/3"],1.5,4)
    lo2,hi2=entropy_simplex_price(["2/3","1/3"],1.5,64)
    assert lo2>=lo1-1e-12 and hi2<=hi1+1e-12


def test_ppt_family_ceiling_and_collision_envelope():
    g=rotated(3,"Werner",-.6,12)
    ceiling,p=ppt_relative_entropy_ceiling(g)
    assert 0<p<1 and ppt_log(g,2)<=ceiling+1e-10
    for p in ([.6,.4,0],[.4,.4,.2],[.97,.02,.01],[1/3]*3):
        q=sum(x*x for x in p)
        assert purity_polygon(q,3)<=-sum(x*np.log2(x) for x in p if x)+1e-12
