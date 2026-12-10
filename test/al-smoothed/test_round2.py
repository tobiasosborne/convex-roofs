from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"src/al-smoothed"))
from families import check
from pivot_sphere import count


def test_family_frame_and_transverse_hessian():
    for rank in [3,4]:
        data=check(rank,317)
        assert data["frame_dimension"]==rank*(rank+1)//2-1
        assert data["reconstructed_mean_error"]<1e-12
        assert data["max_contact_slack"]<1e-12
        assert 0<2*data["growth_lower"]<data["min_normal_hessian"]
        assert data["max_tangent_hessian"]<1e-5


def test_sphere_pivots_well_posed_path():
    p=np.random.default_rng(901).normal(size=(256,3));p/=np.linalg.norm(p,axis=1)[:,None]
    x,y,z=p.T
    assert count(p,x*x+.5*y*y)>count(p,z*z+.5*y*y)
