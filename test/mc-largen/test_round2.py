"""Direct matrix and exact arithmetic checks for the round-two statements."""
import json
import math
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"src/mc-largen"))
from checks import binary_entropy, partial_transpose
from round2 import entropy, weyl_counts
from wd_certificate import verify


def test_raw_wang_duan_dual_is_strictly_above_one():
    assert verify() > 1


def test_pauli_transpose_and_spectral_trace():
    rng = np.random.default_rng(42)
    a = rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
    paulis = [np.eye(2), np.array([[0,1],[1,0]]),
              np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
    us = [np.kron(u,np.eye(4)) for u in paulis]
    assert np.allclose(sum(s*u@a@u for s,u in zip([1,1,-1,1],us))/2,partial_transpose(a,4))


def test_weyl_histograms_vs_direct_outputs():
    q=5
    points=[(0,0),(1,0),(1,1),(3,2)]
    def weyl(a,b):
        return np.roll(np.diag(np.exp(2j*np.pi*b*np.arange(q)/q)),a,axis=0)
    ws = [weyl(*p) for p in points]
    bell = np.eye(q).ravel()/math.sqrt(q)
    rays = np.array([np.kron(u,v.conj())@bell for u in ws for v in ws]).T
    def spectral_entropy(rays):
        return entropy(np.linalg.eigvalsh(rays@rays.conj().T).clip(0))
    observed = weyl_counts(q,points)
    assert abs(spectral_entropy(rays)-observed['bell_entropy'])<1e-12
    costs = []
    for a,b in [(0,1)]+[(1,t) for t in range(q)]:
        vals,vecs=np.linalg.eig(weyl(a,b))
        costs.extend(spectral_entropy(np.array([u@v for u in ws]).T) for v in vecs.T)
    assert abs(min(costs)-observed['stabiliser_min'])<1e-12
    data=json.loads((ROOT/"runs/mc-largen/round2.json").read_text())
    for row in data['weyl']:
        n=row['n']
        assert row['lines_hit']==n*(n-1)//2
        assert abs(row['stabiliser_bell_surplus']-(math.log2(n)-4)/n)<1e-12


def test_temperley_lieb_nontrivial_embedding():
    # The (2,1,1) summand. Project the first pair off its trace tensor.
    for n in (3,5,8):
        bell=np.eye(n).ravel()/math.sqrt(n)
        t=np.kron(np.eye(n),bell[:,None])
        j=np.kron(np.eye(n*n)-np.outer(bell,bell),np.eye(n))@t/math.sqrt(1-1/n**2)
        assert np.allclose(j.T@j,np.eye(n))
        delta=np.linalg.norm(j-t,ord=2)
        assert abs(delta**2-2*(1-math.sqrt(1-1/n**2)))<1e-12
        keep=np.kron(np.eye(n),bell[None,:])@j
        assert np.allclose(keep.T@keep,(1-1/n**2)*np.eye(n))
        for i,col in enumerate(j.T):
            matrix=col.reshape(n*n,n)
            rho=matrix@matrix.T
            p=np.linalg.eigvalsh(rho).clip(0)
            leak=1-rho.diagonal().reshape(n,n)[i].sum()
            assert leak <= delta**2+1e-12
            assert entropy(p) <= math.log2(n)+binary_entropy(leak)+leak*2*math.log2(n)+1e-12


def test_projected_basis_ensemble_on_a_qutrit():
    k,m,d=3,5,8
    rng=np.random.default_rng(55)
    cols=np.linalg.qr(rng.normal(size=(k*m,d))+1j*rng.normal(size=(k*m,d)))[0]
    p=cols@cols.conj().T
    mean=np.zeros_like(p)
    for i in range(k):
        rows=slice(i*m,(i+1)*m)
        xs,vec=np.linalg.eigh(p[rows,rows])
        for x,v in zip(xs,vec.T):
            ray=p[:,rows]@v
            mean+=np.outer(ray,ray.conj())/d
            assert abs(np.linalg.norm(ray[rows])**2/x-x)<1e-12
            schmidt=np.linalg.svd(ray.reshape(k,m),compute_uv=False)**2/x
            assert entropy(schmidt)<=binary_entropy(x)+(1-x)*math.log2(k-1)+1e-12
    assert np.allclose(mean,p/d)
