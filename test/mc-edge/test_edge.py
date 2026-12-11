"""Check the Haar edge node. Run: bin/light -- .venv/bin/python -B -m pytest -q test/mc-edge"""
from pathlib import Path
import sys

import numpy as np
import pytest
from scipy.linalg import eigh

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"src/mc-edge"))
import checks
import edge


def test_product_support_and_house():
    w = np.eye(4, dtype=complex)[:, [0, 3]]
    single = edge.RungMap(w, 2)
    _, results = edge.local_search(single, [np.array([1., 0.], dtype=complex)])
    assert abs(results[0]["bits"]) < 1e-13
    bounds = edge.flat_bounds(single)
    assert max(map(abs,bounds.values())) < 1e-13
    pair = edge.RungMap(w, 2, "conjugate")
    assert pair.sector().shape == (4,2)
    bell = np.eye(2).ravel()/np.sqrt(2)
    assert edge.entropy_gradient(pair.amplitude(bell))[0] == pytest.approx(1)


@pytest.mark.parametrize("orientation", ["same", "conjugate"])
def test_pair_amplitude_adjoint_and_cost(orientation):
    rng = np.random.default_rng(9201)
    w = edge.haar(3, 2, 4, rng)
    pair = edge.RungMap(w, 3, orientation)
    x = rng.normal(size=16) + 1j*rng.normal(size=16)
    x /= np.linalg.norm(x)
    partner = w.conj() if orientation == "conjugate" else w
    direct = (np.kron(w, partner)@x).reshape(3,2,3,2).transpose(0,2,1,3).reshape(9,4)
    assert np.allclose(pair.amplitude(x), direct)
    assert np.allclose(pair.adjoint(direct), x)
    values = np.linalg.svd(direct,compute_uv=False)**2
    cost, g = edge.entropy_gradient(direct)
    assert cost == pytest.approx(-values@np.log2(values))
    v = rng.normal(size=x.size)+1j*rng.normal(size=x.size)
    v -= x*np.vdot(x,v)
    h = 1e-6
    def at(j):
        y = x+j*v
        return edge.entropy_gradient(pair.amplitude(y/np.linalg.norm(y)))[0]
    assert (at(h)-at(-h))/(2*h) == pytest.approx(np.vdot(pair.adjoint(g),v).real,abs=2e-7)


def test_matrix_field_and_sector_penalty():
    rng = np.random.default_rng(13)
    w = edge.haar(2, 4, 5, rng)
    blocks = w.reshape(2,4,5)
    z = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    kfield = (z+z.conj().T)/2
    tw = edge.RungMap(w, 2, "conjugate")
    units = np.eye(25, dtype=complex)
    direct = np.column_stack([tw.adjoint(kfield@tw.amplitude(x)) for x in units.T])
    x = rng.normal(size=(5,5))+1j*rng.normal(size=(5,5))
    ts = [[a.conj().T@c for c in blocks] for a in blocks]
    actual = sum(kfield[2*a+b,2*c+d]*ts[a][c]@x@ts[b][d].conj().T
                 for a,b,c,d in np.ndindex(2,2,2,2))
    assert np.allclose(actual.ravel(), direct@x.ravel())
    columns = np.column_stack([t.ravel()/np.sqrt(8) for row in ts for t in row])
    sector = columns@columns.conj().T
    u, _, _ = np.linalg.svd(columns, full_matrices=True)
    complement = u[:,4:]
    level = np.linalg.eigvalsh(complement.conj().T@direct@complement)[0]
    c = np.linalg.eigvalsh(columns.conj().T@columns)[0]
    norm = np.linalg.norm(kfield,2)
    b = 20*norm/c
    penalised = np.linalg.eigvalsh(direct+b*sector)[0]
    assert -1e-12 <= level-penalised <= norm**2/(b*c-2*norm)


def test_radial_integral():
    levels = np.array([0.,1.])
    zb,zf = -2.,-0.7
    # Rank one on a complex qubit gives a uniform Rayleigh quotient on [0,1].
    expected = 1+(zb-zf)*np.log((1-zb)/(-zb))
    assert checks.radial_ratio(levels,1,zb,zf) == pytest.approx(expected,abs=1e-12)
    levels = [-1.,-1.,0.4,1.3,1.3]
    for d in (1,3,5):
        assert checks.radial_ratio(levels,d,-1.7,-1.7) == pytest.approx(1,abs=1e-12)
    assert checks.radial_ratio(levels,5,-2.,-1.6) == pytest.approx(np.prod((np.array(levels)+1.6)/(np.array(levels)+2)))


def test_saddle_and_qubit_gap():
    for t in (0.1,0.25,0.49,0.5,0.8):
        expected = 0.5-np.sqrt(t*(1-t)) if t < 0.5 else 0
        assert checks.compression_edge([0,1],t) == pytest.approx(expected,abs=1e-11)
        if t < 0.5:
            row = checks.qubit(t)
            assert row["angular_lower"]+1e-12 >= row["minimum"]+row["analytic_gap"]


def test_finite_trace_decision_formula():
    rng = np.random.default_rng(383)
    a = np.diag([0.3,0.8,1.0]).astype(complex)
    u = edge.haar(1,3,3,rng)
    b = u@np.diag([0.2,0.6,0.97])@u.conj().T
    # For two choices the optimal effect projects onto the negative part of A-B.
    exact = (np.trace(b).real+np.minimum(eigh(a-b,eigvals_only=True),0).sum())/3
    val, price = checks.trace_iterations([a,b], 12, 350)
    assert np.linalg.eigvalsh(a-price)[0] >= -1e-12
    assert np.linalg.eigvalsh(b-price)[0] >= -1e-12
    assert np.trace(price).real/3 <= exact+1e-12
    assert exact-12*8/(2*350) <= val <= exact+2/24


def test_first_pair_formula_independent_endpoints():
    for k,m in [(2,3),(3,2)]:
        assert checks.pair_first(k,m,k*m) == pytest.approx([1/k**2]*2)
        # Purity of a subsystem of a Haar pure state is (k+m)/(km+1).
        assert checks.pair_first(k,m,1)[1] == pytest.approx((k+m)/(k*(k*m+1)))


def test_refusals():
    rng = np.random.default_rng(84)
    with pytest.raises(ValueError): edge.haar(2,2,5,rng)
    with pytest.raises(ValueError): edge.RungMap(np.ones((4,2)),2)
    with pytest.raises(ValueError): edge.RungMap(np.eye(4),2,"invalid")
    with pytest.raises(ValueError): checks.radial_ratio([1,2],2,1.1,0)
    with pytest.raises(ValueError): checks.qubit(0.5)
    with pytest.raises(ValueError): checks.compression_edge([0,1],-0.1)
    with pytest.raises(ValueError): checks.trace_iterations([],0,1)


def test_matrix_saddle_on_diagonal_companion():
    # A companion label splits the equation into two scalar stationary equations.
    k,t,z = 2,0.4,-2.
    b = np.diag([0.,-0.7,1.,1.4])
    matrix, _ = checks.matrix_resolvent(b,k,t,z)
    for i, levels in enumerate(([0.,1.],[-0.7,1.4])):
        from scipy.optimize import brentq
        x = brentq(lambda x: x*np.mean(1/(np.array(levels)-z+x))-(1-t),0,100)
        assert matrix[i,i] == pytest.approx(-(1-t)/(t*x),abs=1e-11)
    assert abs(matrix[0,1]) < 1e-13
    with pytest.raises(ValueError):
        checks.matrix_resolvent(b,k,t,1.)


def test_bob_flat_trace_and_edge_bias():
    for k,t in [(2,.25),(3,.5),(6,5/6)]:
        row = checks.bob_reading(k,t,8,7)
        assert row["predicted_edge"]-row["predicted_flat"] >= t/k-1e-13
        rng = np.random.default_rng(7)
        w = edge.haar(k,8,row["rank"],rng)
        p = w@w.conj().T
        rb = p.reshape(k,8,k,8).trace(axis1=0,axis2=2)
        assert np.trace(w.conj().T@np.kron(np.eye(k),rb)@w).real/row["rank"] == pytest.approx(row["flat_reading"])


def test_conditional_entropy_differential_with_quantum_memory():
    rng = np.random.default_rng(1083)
    k, memory, pur = 2, 5, 7
    psi = rng.normal(size=(k,memory,pur))+1j*rng.normal(size=(k,memory,pur))
    psi /= np.linalg.norm(psi)
    delta = rng.normal(size=psi.shape)+1j*rng.normal(size=psi.shape)
    delta -= psi*np.vdot(psi,delta)
    delta /= np.linalg.norm(delta)

    def state(x):
        a = x.reshape(k*memory,pur)
        rho = a@a.conj().T
        rx = rho.reshape(k,memory,k,memory).trace(axis1=0,axis2=2)
        return rho, rx

    def entropy(a):
        e = np.maximum(np.linalg.eigvalsh(a),0)
        return -e@np.log2(np.maximum(e,1e-30))

    def conditional(s):
        rho, rx = state(np.cos(s)*psi+np.sin(s)*delta)
        return entropy(rho)-entropy(rx)

    def logbits(a):
        e, u = eigh(a)
        return (u*np.log2(np.maximum(e,1e-15)))@u.conj().T

    rho, rx = state(psi)
    dx = np.kron(np.eye(k),rx)
    l = logbits(rho)-logbits(dx)
    direction = l@psi.reshape(k*memory,pur)
    deriv = -2*np.vdot(delta.ravel(),direction.ravel()).real
    assert (conditional(1e-5)-conditional(-1e-5))/2e-5 == pytest.approx(deriv,abs=1e-7)
    assert np.trace(rho@np.linalg.solve(dx,rho)).real <= k+1e-12
    bound = (np.log(2*k)**2+2*np.log(2*k)+2)/np.log(2)**2
    assert np.vdot(direction,direction).real < bound


def test_bell_trial_plane_direct_compression():
    k,m,d = 3,5,6
    w = edge.haar(k,m,d,np.random.default_rng(4118))
    row = checks.bell_plane(w,k)
    amplitudes = edge.RungMap(w,k,"conjugate")
    bell_a = np.eye(k).ravel()/np.sqrt(k)
    field = np.outer(bell_a,bell_a)
    c = np.column_stack([amplitudes.adjoint(field@amplitudes.amplitude(x))
                         for x in np.eye(d*d,dtype=complex)])
    bell_d = np.eye(d).ravel()/np.sqrt(d)
    residual = c@bell_d - row["b"]*bell_d
    basis = np.column_stack([bell_d, residual/np.linalg.norm(residual)])
    projected = basis.conj().T@c@basis
    assert np.vdot(residual,residual).real == pytest.approx(row["variance"])
    assert projected[1,1].real == pytest.approx(row["ell"])
    assert np.linalg.eigvalsh(projected)[-1] == pytest.approx(row["ritz"])
    assert row["trial_probability"] == pytest.approx(row["ritz"])
    assert row["bell_probability"] == pytest.approx(row["b"])
    assert row["ritz"] >= row["b"]+row["variance"]/row["b"]-1e-13
    assert row["predicted_ritz"] > row["predicted_b"]
    with pytest.raises(ValueError):
        checks.bell_plane(np.eye(4,dtype=complex)[:,[0,3]],2)


def test_rational_enclosures_for_entropy_saving():
    from fractions import Fraction
    from math import log2, sqrt
    k, t = 183, Fraction(1,10)
    fine = checks.witness_intervals(k,t)
    coarse = checks.witness_intervals(k,t,precision=32,terms=12)
    d = k*k
    a = (sqrt(float(t*(1-1/k)))+sqrt(float((1-t)/k)))**2
    b = float(t+(1-t)/d)
    ell = float((1+2*t+(d-4)*t*t)/d)
    v = float((d-1)*t*t*(1-t)/d**2)
    beta = np.linalg.eigvalsh([[b,sqrt(v)],[sqrt(v),ell]])[-1]

    def entropy(n,p):
        return -p*log2(p)-(1-p)*log2((1-p)/(n-1))

    for name,p in [("bell_interval",b),("trial_interval",beta)]:
        lo,hi = fine[name]
        assert coarse[name][0] <= lo <= hi <= coarse[name][1]
        assert lo < 1e9*(2*entropy(k,a)-entropy(d,p)) < hi
    assert fine["bell_interval"][1] < 0 < fine["trial_interval"][0]
    with pytest.raises(ValueError):
        checks.witness_intervals(2, Fraction(1,2))


def test_witness_signs_by_rational_quadrature():
    """Independent sign check by bisection and convex quadrature for 1/x."""
    from fractions import Fraction

    k, t = 183, Fraction(1,10)
    d = k*k

    def bisect_root(above):
        a,b = Fraction(0),Fraction(1)
        for _ in range(50):
            mid = (a+b)/2
            if above(mid):
                b = mid
            else:
                a = mid
        return a,b

    u = bisect_root(lambda x: x*x > t*(1-Fraction(1,k)))
    w = bisect_root(lambda x: x*x > (1-t)/k)
    a = tuple((x+y)**2 for x,y in zip(u,w))
    b = t+(1-t)/d
    v = (d-1)*t*t*(1-t)/d**2
    ell = (1+2*t+(d-4)*t*t)/d
    beta = bisect_root(lambda x: x>=max(b,ell) and (x-b)*(x-ell)>v)

    def integral(y):
        # Midpoint sums underestimate the integral; trapezoids overestimate it.
        n, scale = 4096, 10**15
        delta = y.numerator-y.denominator
        left = n*y.denominator
        lo,hi = 0,0
        for _ in range(n):
            lo += 2*delta*scale//(2*left+delta)
            hi -= (-delta*scale)//(2*left)
            left += delta
            hi -= (-delta*scale)//(2*left)
        return Fraction(lo,scale),Fraction(hi,scale)

    ln2 = integral(Fraction(2))
    def logarithm(x):
        e = 0
        while x < 1:
            x *= 2
            e -= 1
        lo,hi = integral(x)  # all arguments are probabilities
        return lo+e*ln2[1], hi+e*ln2[0]

    def entropy(n,x):
        lx,ly = logarithm(x),logarithm((1-x)/(n-1))
        return -x*lx[1]-(1-x)*ly[1],-x*lx[0]-(1-x)*ly[0]

    assert 2*entropy(k,a[0])[1] < entropy(d,b)[0]
    assert 2*entropy(k,a[1])[0] > entropy(d,beta[0])[1]


def test_revised_qubit_constants():
    from decimal import Decimal as D, localcontext

    data = checks.qubit_band_example()
    assert data["band_half_width"] == pytest.approx(2**-19, rel=1e-14)
    # Check its dyadic stopping rule by direct integration in the original eigenvalue.
    from scipy.integrate import quad
    a = 0.5+np.sqrt(3)/4
    def allowed(h):
        mass = quad(lambda x: np.sqrt((a-x)*(x+a-1))/(np.pi*x*(1-x)),
                    a-h,a,epsabs=1e-17)[0]
        return (h < (a-0.5)/4 and 8*np.sqrt(2*h)+4*h < 1/32 and
                mass < 1/(16*400000*4*np.log(9)))
    assert allowed(data["band_half_width"])
    assert not allowed(2*data["band_half_width"])
    with localcontext() as ctx:
        ctx.prec = 48
        a = (2+D(3).sqrt())/4
        def h(p):
            return -(p*p.ln()+(1-p)*(1-p).ln())/D(2).ln()
        s = D(2)**-19 / (16*4096*4)
        band_gap = (h(a-s)-h(a))/8
        ct = 1/(D("3.141592653589793238462643383279502884")*a*(1-a)/4)
        delta = min((a-D(".5"))/2,(15/(32*ct))**2)
        qubit_gap = (1-h(a))*delta/(2*a-1)
        assert data["ensemble_gap"] == pytest.approx(float(band_gap),rel=2e-13,abs=0)
        assert checks.qubit(.25)["analytic_gap"] == pytest.approx(float(qubit_gap),rel=2e-13)


def test_full_threshold_certificates():
    import json
    import threshold

    data = json.loads((edge.ROOT/"runs/mc-edge/threshold.json").read_text())
    assert data["scale"] == threshold.SCALE
    rows = data["dimension_covers"]
    assert [row["k"] for row in rows] == list(range(2,183))
    for row in rows:
        bound = threshold.verify_cover(row["k"],row["tree"])
        assert bound == row["max_upper_scaled_nats"] < 0
    with pytest.raises(ValueError):
        threshold.verify_cover(182,"0")
    with pytest.raises(ValueError):
        threshold.verify_cover(2,rows[0]["tree"][:-1])
    with pytest.raises(ValueError):
        threshold.verify_cover(2,rows[0]["tree"]+"0")


def test_threshold_scales_and_local_peaks():
    import json
    from decimal import Decimal as D, localcontext
    import threshold

    data = json.loads((edge.ROOT/"runs/mc-edge/threshold.json").read_text())
    with localcontext() as ctx:
        ctx.prec = 55
        def readings(k,t):
            d = k*k
            a = ((t*(1-D(1)/k)).sqrt()+((1-t)/k).sqrt())**2
            b = t+(1-t)/d
            ell = (1+2*t+(d-4)*t*t)/d
            v = (d-1)*t*t*(1-t)/d**2
            # Stable increment from (beta-b)(beta-ell)=v.
            inc = 2*v/(b-ell+((b-ell)**2+4*v).sqrt())
            def cost(n,x):
                return -(x*x.ln()+(1-x)*((1-x)/(n-1)).ln())/D(2).ln()
            vals = {key:2*cost(k,a)-cost(d,p) for key,p in (("bell",b),("trial",b+inc))}
            return inc,vals
        inc,vals = readings(183,D("0.1"))
        example = data["example"]
        assert example["probability_improvement"] == pytest.approx(float(inc),rel=1e-10,abs=0)
        assert example["entropy_improvement_bits"] == pytest.approx(float(vals["trial"]-vals["bell"]),
                                                                    rel=1e-9,abs=0)
        assert data["peak_window"] == [.01,.6]
        for k in (182,183):
            for name,peak in data["window_peaks"][str(k)].items():
                t = D(str(peak["t"]))
                x = readings(k,t)[1][name]
                assert peak["gain_bits"] == pytest.approx(float(x),abs=6e-14)
                assert all(readings(k,t+step)[1][name]<x for step in (D("-.00001"),D(".00001")))
                assert max(threshold.gains(k,j/1000)[name] for j in range(10,601)) < float(x)
        for n,d in ((1,1),(1,3),(123,128),(129,7),(1,10**18)):
            lo,hi = threshold.scaled_log(n,d)
            assert D(lo) <= D(threshold.SCALE)*(D(n)/d).ln() <= D(hi)
