"""Check the reference engine against independent exact roofs and attack its certificates.
Command: bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-simplex
"""
import copy
import json
import sys
from pathlib import Path
import numpy as np
import pytest
import sympy as s

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"src/al-simplex"))
from reference import roof
from verify import verify
from exchange import master
from formation import Formation, entropy

Q=s.Rational
records=json.loads((ROOT/"runs/al-simplex/reference.json").read_text())["cases"]
large=json.loads((ROOT/"runs/al-simplex/large.json").read_text())["cases"]


@pytest.mark.parametrize("row",records,ids=lambda x:x["name"])
def test_reference(row):
    # Re-run the normal entry and independently replay the saved record.
    ans=roof(row["instance"],row["tolerance"])
    assert verify(row["instance"],row["certificate"],row["tolerance"])
    if row["exact"] is not None:
        exact=s.sympify(row["exact"])
        assert (exact-Q(ans["L"])).evalf(45)>=0 and (Q(ans["U"])-exact).evalf(45)>=0


def test_wootters_independent():
    Y=np.array([[0,-1j],[1j,0]])
    flip=np.kron(Y,Y)
    for row in records:
        if not row["name"].startswith("wootters"):
            continue
        rho=np.zeros((4,4),complex)
        for w,v in row["instance"]["preparation"]:
            x=np.array([complex(*z) if isinstance(z,list) else complex(z) for z in v])
            rho+=float(Q(w))*np.outer(x,x.conj())/np.vdot(x,x)
        lam,vec=np.linalg.eigh(rho)
        root=(vec*np.sqrt(np.maximum(0,lam)))@vec.conj().T
        # The square roots of the spin-flip eigenvalues are also these singular values.
        sig=np.linalg.svd(root@flip@root.conj(),compute_uv=False)
        c=max(0,2*sig[0]-sum(sig))
        p=(1-np.sqrt(max(0,1-c*c)))/2
        e=-p*np.log2(p)-(1-p)*np.log2(1-p)
        assert np.linalg.matrix_rank(rho)==int(row["name"].split("-")[-1])
        assert abs(e-row["exact_numeric"])<3e-8


def test_master_degenerate_and_infeasible():
    assert master([[1,0],[1,0]],[1,2],[1,1]) is None
    fit,y=master([[1,0],[1,0],[1,1]],[3,2,0],[1,0])
    assert fit==[(1,1)] and y[0]==2


def test_noncoordinate_complex_formation_and_price_direction():
    model=Formation({"dims":[2,2],"preparation":[["1/2",[1,0,0,[0,1]]],
                                                   ["1/2",[0,1,[0,1],0]]]})
    ray,_,_=model.price([3*t for t in model.norms]+[0,0],Q(1,8))
    assert ray is not None
    assert model.bounds(ray,Q(1,128))[1] < 3-Q(1,16)
    assert entropy(s.Matrix([1,0,0,1]),2,2,Q(1,1000))==(1,1)


def test_pure_and_zero_cost():
    result=roof({"kind":"formation","dims":[2,3],"preparation":[["1",[1,0,0,0,2,0]]]},"1/10000")
    assert result["method"]=="pure"
    row=next(row for row in records if row["name"]=="exchange-bell-pair")
    assert Q(row["certificate"]["U"])==0


def test_chart_replay_and_refusals():
    # A genuine covering certificate independent of any optimum multiplier.
    instance={"kind":"formation","dims":[2,2],"preparation":[["1/2",[1,0,0,0]],["1/2",[0,1,0,0]]]}
    basis=[v for _,v in instance["preparation"]]
    result=dict(method="exchange",witness=["0","0","0","0"],L="-7",U="0",
                ensemble=instance["preparation"],proof=dict(kind="chart_cover",basis=basis,subdivisions=2))
    assert verify(instance,result,7)
    for bad,tol in [({"kind":"bloch","mean":[1,2],"terms":[[1,[1,0]]]},1),
                    ({"kind":"formation","dims":[2,2],"preparation":[["1",[0]*4]]},1),
                    ({"kind":"formation","dims":[2,2],"preparation":[["1/2",[1,0,0,0]]]},1),
                    ({"kind":"bloch","mean":[0,0],"terms":[[1,[-1,0]]]},1),
                    (records[0]["instance"],0),({"kind":"other"},1)]:
        with pytest.raises(ValueError):
            roof(bad,tol)


@pytest.mark.parametrize("name,mutation",[("rebit-quadratic",v) for v in ("ray","witness","lower","weight")]+
    [("wootters-rank-2","slope"),("qutrit-perturbed-antisymmetric-r3","cap"),
     ("3x3-full-rank-perturbation","fidelity"),("2x4-leaky-local-flags","conditional")])
def test_forgery(name,mutation):
    row=next(row for row in records if row["name"]==name)
    cert=copy.deepcopy(row["certificate"])
    if mutation=="ray": cert["ensemble"][0][1][0]="42"
    if mutation=="weight": cert["ensemble"][0][0]="-1"
    if mutation=="witness": cert["witness"][1]="100"
    if mutation=="lower": cert["L"]=cert["U"]
    if mutation=="slope": cert["witness"][1]="100"
    if mutation=="cap": cert["proof"]["cap"]="1/8"
    if mutation=="fidelity": cert["witness"][0]="100"
    if mutation=="conditional": cert["L"]=cert["U"]
    with pytest.raises(ValueError):
        verify(row["instance"],cert,row["tolerance"])


def test_large_formulas():
    assert len(large)==36
    for row in large:
        d=row["d"]
        exact=s.sympify(row["exact"])
        assert -1e-14<=float(exact)<=np.log2(d)+1e-14
        assert abs(float(exact)-float(row["numerical_decimal"]))<1e-13
        if row["family"]=="isotropic" and row["parameters"]["fidelity"]=="1":
            assert s.simplify(exact-s.log(d,2))==0
        if row["family"]=="Werner" and row["parameters"]["swap_mean"]=="-1":
            assert exact==1
        if row["family"]=="planted-local-flags":
            p=row["parameters"]
            assert sum(p["block_sizes"])==d and sum(map(Q,p["weights"]))==1


def test_random_quadratic_chords():
    rng=np.random.default_rng(20261210)
    for _ in range(5):
        a,b,c=map(int,rng.integers(-4,5,3))
        x,z=map(lambda n:Q(int(n),16),rng.integers(-5,6,2))
        instance=dict(kind="bloch",mean=[x,z],terms=[[a,[2,0]],[2*b,[1,1]],[c,[0,2]]])
        ans=roof(instance,"1/24")
        low=(a+c-s.sqrt((a-c)**2+4*b*b))/2
        exact=a*x*x+2*b*x*z+c*z*z+low*(1-x*x-z*z)
        assert bool(Q(ans["L"])<=exact) and bool(exact<=Q(ans["U"]))


def test_pure_bloch_and_near_boundary_seed():
    for m in ([Q(3,5),Q(4,5)],[Q(2,3),Q(2,3)]):
        cert=roof(dict(kind="bloch",mean=m,terms=[[1,[1,0]]]),"1/64")
        assert Q(cert["L"])<=m[0]<=Q(cert["U"])


def test_large_isotropic_against_discretised_convex_hull():
    # Build the lower hull of the unconvexified pure-state cost without the tangent formula.
    for d in (20,50,100):
        sample=np.unique(np.r_[np.linspace(0,1,10001),1/d])
        gamma=(np.sqrt(sample)+np.sqrt((d-1)*(1-sample)))**2/d
        g=np.clip(gamma,1e-15,1-1e-15)
        y=np.where(sample<=1/d,0,-g*np.log2(g)-(1-g)*np.log2((1-g)/(d-1)))
        hull=[]
        for x,v in zip(sample,y):
            while len(hull)>=2:
                p,q=hull[-2:]
                if (q[1]-p[1])*(x-q[0]) < (v-q[1])*(q[0]-p[0]):
                    break
                hull.pop()
            hull.append((x,v))
        xx,yy=zip(*hull)
        for row in large:
            if row["d"]==d and row["family"]=="isotropic":
                f=float(Q(row["parameters"]["fidelity"]))
                assert abs(float(row["numerical_decimal"])-np.interp(f,xx,yy))<2e-6


def test_zero_weight_cannot_certify_a_pure_field():
    instance={"kind":"formation","dims":[2,2],"preparation":[["1",[1,0,0,0]]]}
    forged=dict(method="pure",L="1",U="1",witness=["1","0"],
                ensemble=[["0",[1,0,0,1]],["1",[1,0,0,0]]])
    with pytest.raises(ValueError):
        verify(instance,forged,"1/100")


def test_precision_retry_preserves_tolerance(monkeypatch):
    import reference
    from verify import EnclosureOverlap
    original=reference.verify
    def overlap_once(instance,cert,eps):
        monkeypatch.setattr(reference,"verify",original)
        raise EnclosureOverlap("forced overlap")
    monkeypatch.setattr(reference,"verify",overlap_once)
    row=next(row for row in records if row["name"]=="wootters-rank-3")
    result=reference.roof(row["instance"],row["tolerance"])
    assert result["verification_bits"]>=72 and original(row["instance"],result,row["tolerance"])
