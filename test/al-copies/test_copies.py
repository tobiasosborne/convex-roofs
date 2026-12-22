"""Cross-check analytical bounds against small independent dense problems."""
import sys
from pathlib import Path
import numpy as np
import pytest
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"src/al-copies"))
from common import Support
from operators import moment,lift,spectral_floor
from polynomial_price import occupations
from moment_caps import weights
from moment_caps import symbol
from matrix_free import apply
from compress import lifted_band
from cuts import split
from ppt import upper_map,star_upper
from stream import Elevation,certify
from refit import optimize,remove_indices,field_matrix
from nodes import radau,loss,weak_loss,precise_nodes
from cubic import coefficients,ceiling
from general_costs import even_minorant,price_trace
from noise import conjugate
from noise_upper import completed
from probes import evaluate
from purity import retune

def normal(rng,shape):
    return rng.normal(size=shape)+1j*rng.normal(size=shape)

def test_contraction_and_collecting_occupations():
    rng=np.random.default_rng(952);d=r=3
    v=np.linalg.qr(normal(rng,(d*d,r)))[0];amp=v.reshape(d,d,r)
    z=normal(rng,(4,r));z/=np.linalg.norm(z,axis=1)[:,None]
    s=np.linalg.svd((z@v.T).reshape(-1,d,d),compute_uv=False)**2
    for k in (1,2,3,4):
        op,er,occ=moment(amp,k);old,oe,_=symbol(amp,k)
        assert np.linalg.norm(old-op)<=er+oe
        states=np.prod(z[:,None,:]**np.asarray(occ)[None,:,:],axis=2)*weights(occ)
        obs=np.sum(states.conj()*(states@op.T),axis=1).real
        assert np.allclose(obs,np.sum(s**k,axis=1),rtol=0,atol=2e-13)

def test_matrix_free_and_packed_certificates():
    rng=np.random.default_rng(44);r=3;k=2;occ=occupations(r,k)
    a=normal(rng,(len(occ),len(occ)));op=(a+a.conj().T)/2
    last=op;oc=occ
    for n in (3,4,5):
        h,_,new=lift(last,0.,oc)
        v=normal(rng,(len(new),))
        y,err=apply(op,r,k,n,v)
        assert np.linalg.norm(y-h@v)<err
        elev=Elevation(last,oc)
        assert np.allclose(elev.apply(v),h@v)
        assert np.allclose(elev.panel(2,7),h[2:,2:7])
        lam=np.linalg.eigvalsh(h)[0]
        lo,err=certify(elev,lam-.0001,0.,block=4)
        assert lam-.000101<lo<lam
        with pytest.raises(np.linalg.LinAlgError):certify(elev,lam+.01,0.,block=5)
        last=h;oc=new
    a=np.diag([2.,-7.,2.,2.,0.]).astype(complex);floor=spectral_floor(a)
    assert floor["lo"]<=-7<=floor["hi"]
    assert floor["lo"]>-7.00001

def test_clipping_and_partial_transpose():
    rng=np.random.default_rng(7);r=3;occ=occupations(r,2)
    z=normal(rng,(len(occ),2))*.2
    q=z@z.conj().T;ix,w=split(occ,1);cs=z.T[:,ix]*w
    vals=cs.reshape(2,-1).T
    pt=(vals@vals.conj().T).reshape(r,r,r,r).transpose(0,3,2,1).reshape(r*r,r*r)
    exact=np.linalg.eigvalsh(pt)[-1];bound=upper_map(cs,10)
    assert exact<=bound<=1.12*exact
    qn=np.linalg.eigvalsh(q)[-1];star=star_upper(cs)
    h=q
    for n in (3,4,5):
        h,_,occ=lift(h,0,occ);top=np.linalg.eigvalsh(h)[-1]
        assert top<=(qn+(n-2)*star)/(n-1)+1e-14
        assert top<=lifted_band(z,r,2,n)<top+2e-6

def test_quadrature_optimum_and_small_spectrum():
    s=np.array([[.8,.18,.02],[.47,.31,.22],[.55,.38,.07]]);m=[.15,.7,.15]
    m=np.array(m);x=s.ravel();mass=(m[:,None]*s).ravel()
    for j in (1,2,3):
        t=radau(s,m,j);w=np.linalg.solve(np.vander(t,j,increasing=True).T,[np.sum(mass*x**k) for k in range(j)])
        for k in range(2*j):assert abs(np.dot(w,t**k)-sum(mass*x**k))<1e-13
        assert loss(s,m,t)<=loss(s,m,.96*t)+1e-12
    s=np.array([[.5,.25,.25,0.]])
    assert np.array_equal(radau(s,[1],3),[.25,.5])
    assert abs(loss(s,np.ones(1),[.25,.5]))<1e-14
    s=np.array([[1.-1e-6,9e-7,1e-7]])
    assert 0<=weak_loss(s,precise_nodes(s,2))<2e-6

def test_cubic_minorant_and_ceiling():
    c=coefficients(.13,.5);x=np.linspace(1e-9,.5,601)
    assert np.max(np.polynomial.polynomial.polyval(x,np.r_[0,c])+x*np.log2(x))<3e-15
    rng=np.random.default_rng(421);v=np.linalg.qr(normal(rng,(9,3)))[0]
    B=ceiling(v,3)
    for _ in range(12):
        z=normal(rng,3);z/=np.linalg.norm(z)
        assert np.linalg.svd((v@z).reshape(3,3),compute_uv=False)[0]**2<=B

def test_field_supergradient_and_refit():
    occ=occupations(2,2);ix,w=remove_indices(occ);d=len(occ)
    a=np.diag([0.,1.,3.]).astype(complex);rho=np.diag([.25,.75])
    dw=np.array([[.15,.1j],[-.1j,-.15]])
    def f(fld):
        val,u=np.linalg.eigh(a-field_matrix(fld,ix,w,d).toarray())
        g=u[ix,0]*w
        return float(val[0]+np.vdot(fld,rho).real),rho-g.T@g.conj()
    f0,g0=f(np.zeros((2,2)))
    f1,_=f(dw)
    assert f1<=f0+np.vdot(g0,dw).real+1e-13
    grad=(f(dw*1e-5)[0]-f(-dw*1e-5)[0])/2e-5
    assert abs(grad-np.vdot(g0,dw).real)<1e-8
    change,_=optimize(a,occ,rho,8)
    assert f(change)[0]>f0+.45

def test_trace_cost_and_price_probe():
    # Two equal Bell pairs with disjoint local flags. Every pure superposition
    # has two copies of each flag probability divided by two, hence T2 >= 1/2.
    a=np.zeros((4,4,2),complex)
    for i in range(4):a[i,i,i//2]=.5
    co=even_minorant([.35],lambda x:x-x*x,lambda x:1-2*x)
    w=np.zeros((2,2))
    ans=price_trace(a,w,co,4,8.)
    assert .49999<ans<=.5
    sp=Support(a,w);z=np.array([1.,2.j])
    prob=abs(z/np.linalg.norm(z))**2
    target=1.-.5*(prob@prob)
    up=evaluate(sp,co,z)
    assert target<=up<target+1e-7

def test_rank_one_noise_conjugate_including_product_competitors():
    for b in [[.72,.44],[1.24,1.12],[1.1,.07]]:
        x=np.linspace(.5,1,10001);y=1-x
        h=-(x*np.log2(x)+y*np.log2(np.maximum(y,1e-300)))
        ref=np.max((b[0]*np.sqrt(x)+b[1]*np.sqrt(y))**2-h)
        bound=conjugate(b,nu=49,nt=36)
        assert ref<=bound<ref+.017
    a=completed(np.array([.8,.6]),np.array([.2]))
    # Explicit third-root phase average equals the claimed completion law.
    omega=np.exp(2j*np.pi/3);mean=np.zeros((4,4),complex)
    for k in range(3):
        phase=np.array([1,omega**k]);v=(a*phase[:,None]*phase.conj()).ravel()
        mean+=np.outer(v,v.conj())/3
    v=np.array([.8,0,0,.6]);assert np.allclose(mean,np.outer(v,v)+np.diag([0,.04,.04,0]))



def test_purity_retuning_gets_the_best_tangent():
    t=.17;purity=.38
    prior=(1.-np.log(t)-purity/t)/np.log(2)
    cap,lower=retune(prior-1e-12,[t],1e-14)
    assert purity<=cap<purity+1e-9
    assert prior<lower<=-np.log2(purity)

def test_isolated_contacts_still_give_inverse_copy_error():
    x=np.array([[0,1],[1,0]],complex);y=np.array([[0,-1j],[1j,0]])
    emb=np.array([[1,0,0],[0,2**-.5,0],[0,2**-.5,0],[0,0,1]])
    for a in (.25,.7):
        h=emb.T@(np.kron(x,x)+a*np.kron(y,y))@emb
        occ=occupations(2,2)
        for N in range(2,13):
            if N>2:h,_,occ=lift(h,0,occ)
            gap=-np.linalg.eigvalsh(h)[0]
            assert gap>=2*(1-a)**2/((6+2*a)*N)
            # At the two poles the double-excitation Takagi norm is 1-a.
            assert abs(h[0,2])>0


def test_shifted_full_space_conjugate_on_qubit():
    from local_noise import ceiling as shifted
    b=np.array([.95,1.18]);c=np.array([.55,-.33])
    x=np.linspace(0,1,10001);y=1-x
    ent=-(x*np.log2(np.maximum(x,1e-300))+y*np.log2(np.maximum(y,1e-300)))
    best=np.max((b[0]*np.sqrt(x)+b[1]*np.sqrt(y))**2-c[0]*x-c[1]*y-ent)
    check=shifted(b,c,41,40)
    assert best<=check<best+.02


def test_formation_on_exact_inputs():
    from moment_caps import entropy_coeff
    # Bell ray has entropy one and the quadratic tangent is exact at 1/2.
    bell=np.zeros((2,2,1),complex);bell[0,0,0]=bell[1,1,0]=1.
    lo=price_trace(bell,np.zeros((1,1)),entropy_coeff([.5]),4)
    assert .99999<lo<=1.
    diagonal=np.zeros((2,2,2),complex);diagonal[0,0,0]=1.;diagonal[1,1,1]=.8
    field=np.array([[.2,.3j],[-.3j,-.1]])
    assert price_trace(diagonal,field,entropy_coeff([.17,.82]),5)<=0.
    # A two-qubit X state: its Wootters concurrence is
    # max(0, 2(1-t)*s0*s1 - t/2) for this white-noise family.
    from bounds import ef2
    from local_noise import ceiling as shifted
    s=np.sqrt([.8,.2]);b=np.array([.92,.74]);c=np.array([.26,.15])
    price=shifted(b,c,41,40)
    for t in (.01,.2,.9):
        L=(1-t)*((s@b)**2-(s*s)@c)+t*(b@b/4-c.mean())-price
        assert L<=float(ef2(max(0.,2*(1-t)*s.prod()-t/2)))+1e-12


def test_copy_pricing_against_the_wootters_field():
    # An independently evaluated full-rank formation formula supplies both the
    # desired field value and a reference for pricing on the new copy backend.
    from importlib.util import spec_from_file_location,module_from_spec
    import math
    spec=spec_from_file_location("wootters_family",ROOT/"src/al-smoothed/families.py")
    family=module_from_spec(spec);spec.loader.exec_module(family)
    rng=np.random.default_rng(882);J=family.J
    bell=np.array([1.,0.,0.,1.])/np.sqrt(2)
    raw=normal(rng,(4,4));rho=.7*np.outer(bell,bell)+.3*(raw@raw.conj().T)/np.linalg.norm(raw)**2
    ell,v=np.linalg.eigh(rho);b,sv=family.takagi(v*np.sqrt(ell))
    d=sv.copy();d[1:]*=-1;C=d.sum();root=np.sqrt(1-C*C)
    inv=np.linalg.inv(b);H=inv.conj().T@np.diag(d)@inv
    W=family.entropy_curve(C)*np.eye(4)+C*np.arctanh(root)/(root*np.log(2.))*(H-C*np.eye(4))
    spectrum=np.sort(np.sqrt(np.maximum(0,np.linalg.eigvals(rho@J@rho.conj()@J).real)))[::-1]
    direct=max(0.,2*spectrum[0]-spectrum.sum())
    assert abs(np.trace(W@rho).real-family.entropy_curve(direct))<1e-10
    z=normal(rng,(400,4));z/=np.linalg.norm(z,axis=1)[:,None]
    p=np.linalg.svd(z.reshape(-1,2,2),compute_uv=False)**2
    assert np.min(-np.sum(p*np.log2(p),axis=1)-np.sum(z.conj()*(z@W.T),axis=1).real)>=-1e-12
    g=b.reshape(2,2,4);sp=Support(g,np.zeros((4,4)))
    field=sp.v.conj().T@W@sp.v;field=(field+field.conj().T)/2
    from moment_caps import entropy_coeff
    floor=price_trace(g,field,entropy_coeff([.07,.8]),4)
    assert floor<=family.entropy_curve(direct)+1e-12


def test_exact_copy_budget_and_fitted_noise_replay():
    import json
    from fractions import Fraction
    from common import OUT
    from copy_budget import budget
    from local_noise import ceiling as shifted
    assert budget(Fraction(1,100),Fraction(1,100))["minimum"]==84
    row=json.loads((OUT/"fullrank.json").read_text())[-1]
    proposal=json.loads((OUT/row["lower_record"]).read_text())[row["lower_index"]]
    penalty=shifted(proposal["b"],proposal["local"],*proposal.get("grid",[181,160]))
    assert abs(penalty-proposal["penalty"])<1e-10
    assert 0<row["U"]-row["L"]<.05


def test_preflight_routes_ill_conditioned_and_off_law_candidates():
    from safeguard import check,select
    from cuts import native
    rng=np.random.default_rng(7);g=normal(rng,(20,20,2));w=np.zeros((2,2),complex)
    tiny=np.array([np.r_[.99,.01*np.arange(1,20)/190]]);one=np.ones(1)
    off=np.array([np.r_[.4,np.full(19,.6/19)]]);none=np.empty((0,20))
    nodes=radau(tiny,one,4);errors=[]
    def native_error(ns):
        errors.append(native(g,w,ns)[2]);return errors[-1]
    # Coefficients near 1e16: refused by its own spectrum, and by the native error alone.
    assert not check(nodes,tiny,one,tiny,.05,none)['ok']
    assert native(g,w,nodes.tolist())[2]>1e3
    # At tail .05 the loss tests pass, so only the error computed for the operator refuses it.
    tail=np.array([np.r_[.95,.05*np.arange(1,20)/190]]);raw=radau(tail,one,4)
    route=select(tail,one,tail,raw,.05,native_error,none);first=route['trials'][0]
    assert check(raw,tail,one,tail,.05,none)['ok']
    assert not first['ok'] and first['arithmetic']==errors[0]>1
    assert route['trials'][-1]['ok'] and route['trials'][-1]['guard']==.001 and errors[-1]<1e-5
    # A synthetic spectrum refuses nothing. The guarded design loses 13 bits there: it warns.
    with pytest.warns(UserWarning,match="polynomial alone loses 13 bits.*field is ignored"):
        route=select(tiny,one,tiny,nodes,.05,native_error,off)
    first,last=route['trials'][0],route['trials'][-1]
    assert not first['ok'] and last['ok'] and last['guard']==.001
    assert last['largest_offlaw_loss']>12 and last['warning']
    # The same spectrum as a trial ray does refuse.
    assert not check(route['nodes'],tiny,one,off,.05,none)['ok']
    uniform=np.full((1,3),1/3)
    assert check([1/3],uniform,one,uniform,.05,uniform)['ok']
    assert select(uniform,one,uniform,[1/3],.05,lambda ns:0.,uniform)['nodes']==[1/3]
    # An unresolved quadrature rank is recorded as a refused trial; the search goes on.
    import safeguard
    real=safeguard.radau
    def broken(*args):raise ArithmeticError("unresolved quadrature rank")
    safeguard.radau=broken
    try:route=select(uniform,one,uniform,[1/3],.05,lambda ns:1.,uniform)
    finally:safeguard.radau=real
    assert route['nodes'] is None
    assert [t.get('reason') for t in route['trials']][1:]==["unresolved quadrature rank"]
    for bad in (float('nan'),float('inf'),.0126):
        assert select(uniform,one,uniform,[1/3],.05,lambda ns:bad,uniform)['nodes'] is None
    with pytest.raises(ValueError):check([1/3],uniform,one,uniform,0.,uniform)

@pytest.mark.parametrize("r,k",[(5,8),(12,4)])
def test_native_error_accepts_winning_designs(r,k):
    """The whole gate accepts the archived nodes at once, and records the synthetic loss as a warning."""
    import json
    from common import OUT
    from frontier import law
    from cuts import native
    from pricing import gate_inputs
    from safeguard import select
    rec=next(x for x in json.loads((OUT/"levels.json").read_text()) if (x["rank"],x["degree"])==(r,k))
    g,w,z,mass,spec=law(r);trials,off,_=gate_inputs(r,Support(g,w),w)
    with pytest.warns(UserWarning,match="field is ignored"):
        route=select(spec,mass,trials,rec["nodes"],.2,lambda ns:native(g,w,ns)[2],off)
    assert route["nodes"]==rec["nodes"] and len(route["trials"])==1
    assert np.isclose(route["trials"][0]["arithmetic"],rec["levels"][0]["operator_error"],rtol=1e-6)
    assert route["trials"][0]["largest_offlaw_loss"]>1 and route["trials"][0]["warning"]

def test_gate_does_not_enter_the_validity_of_an_endpoint():
    from cuts import native
    from pricing import run
    # Same nodes with and without the gate: the same floors, bit by bit.
    with pytest.warns(UserWarning):gated=run(5,6,[6],.2)
    free=run(5,6,[6],None)
    assert gated["nodes"]==free["nodes"] and gated["levels"]==free["levels"]
    # A design that the gate refuses still gives a true, here useless, floor.
    rng=np.random.default_rng(7);g=normal(rng,(20,20,2));a=normal(rng,(2,2));w=(a+a.conj().T)/2
    tail=np.array([np.r_[.95,.05*np.arange(1,20)/190]]);raw=radau(tail,np.ones(1),4)
    sp,op,er,occ=native(g,w,raw.tolist());assert er>1
    lo=spectral_floor(op,er)["lo"]
    z=normal(rng,(400,2));z/=np.linalg.norm(z,axis=1)[:,None]
    s=np.linalg.svd((z@sp.v.T).reshape(-1,20,20),compute_uv=False)**2
    price=-np.sum(s*np.log2(np.maximum(s,1e-300)),axis=1)-np.sum(z.conj()*(z@w.T),axis=1).real
    assert np.isfinite(lo) and lo<=min(price)

def test_recorded_gate_covers_every_even_degree_winner():
    import json
    from common import OUT
    rows={x["rank"]:x for x in json.loads((OUT/"gate.json").read_text())["designs"]}
    assert set(rows)=={5,6,8,12,16,32,64}
    assert all(x["arithmetic_ok"] and x["native_error"]<=.2/4 for x in rows.values())
    assert all(rows[r]["accepted"]==(r<=16) and rows[r]["warning"] for r in rows)

def test_pricing_refuses_a_copy_order_below_the_degree():
    from pricing import run
    with pytest.raises(ValueError):run(5,8,[6])

def test_purity_chords_and_noisy_isotropic_branches():
    from purity import chord
    from bounds import iso
    from noise import conjugate
    from noise_upper import proposals
    d=3;s=np.full(d,1/np.sqrt(d));b=s*np.sqrt(np.log2(d)+1.4)
    pen=conjugate(b,61,40);profiles=proposals(s,1e-14)
    for t in (.04,.35):
        F=1-t+t/d**2;truth=iso(d,F)
        gamma=(np.sqrt(F)+np.sqrt((d-1)*(1-F)))**2/d
        curved=-gamma*np.log2(gamma)-(1-gamma)*np.log2((1-gamma)/(d-1))
        linear=np.log2(d)+d*np.log2(d-1)/(d-2)*(F-1)
        assert abs(truth-(linear if F>4*(d-1)/d**2 else curved))<1e-11
        L=(1-t)*(b@s)**2+t*(b@b)/d**2-pen
        U=(1-t)*np.log2(d)
        for x,cost in profiles:
            a=min(1-t,t/(d*d*max(x)**2))
            U=min(U,(1-t-a)*np.log2(d)+a*cost)
        assert L<=truth<=U+1e-12
    for p in (np.array([.88,.12,0]),np.array([.42,.4,.18]),np.full(3,1/3)):
        assert chord(p@p,3)<=-sum(x*np.log2(x) for x in p if x)+1e-12
    assert 1.37979<chord(.39178802680596203,20)<1.37980
