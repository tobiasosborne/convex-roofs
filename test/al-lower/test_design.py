from pathlib import Path
import sys
import numpy as np
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"src/al-lower"))
from design import ensemble,ideal_upper
from marginals import entropy


@pytest.mark.parametrize("d,name,p",[(2,"isotropic",.1),(2,"isotropic",.74),(3,"isotropic",.96),
                                     (3,"Werner",-.6),(2,"Werner",.4)])
def test_streamed_exact_family_law(d,name,p):
    n=d*d;m=np.zeros((n,n),complex);avg=0.
    for w,z in ensemble(d,name,p):
        assert w>=0
        q=z.ravel();m+=w*np.outer(q,q.conj());avg+=w*entropy(np.linalg.svd(z,compute_uv=False)**2)
    if name=="isotropic":
        phi=np.eye(d).ravel()/np.sqrt(d);P=np.outer(phi,phi)
        given=p*P+(1-p)*(np.eye(n)-P)/(n-1)
    else:
        swap=np.eye(n).reshape(n,d,d).swapaxes(1,2).reshape(n,n)
        given=(1+p)*(np.eye(n)+swap)/(2*d*(d+1))+(1-p)*(np.eye(n)-swap)/(2*d*(d-1))
    assert np.linalg.norm(given-m)<2e-12
    assert abs(avg-ideal_upper(d,name,p))<2e-12


def test_blind_transport_on_perturbed_template():
    from benchmark import rotated
    from design import fit,certificate,transported
    from interface import roof
    g=rotated(3,"isotropic",.7,79);g[0,0,0]+=.001
    p,u=fit(g,"isotropic");c=certificate(g,"isotropic",p,u)
    M=np.zeros((9,9),complex);avg=0.
    for mass,z in transported(g,"isotropic",p,u):
        m=z.ravel();M+=mass*np.outer(m,m.conj());avg+=mass*entropy(np.linalg.svd(z,compute_uv=False)**2)
    a=g.reshape(9,9);rho=a@a.conj().T/np.linalg.norm(a)**2
    assert np.linalg.norm(M-rho)<1e-11
    assert c["L"]<=avg<=c["U"]<c["L"]+.05
    out=roof(g,(3,3))
    assert out["interval"][1]<=c["U"]+.01
