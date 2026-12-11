"""Check Haar integral and spectral formulas, Bob readings, and the two-dimensional Bell trial.
Run from the repository root: bin/light -- .venv/bin/python -B src/mc-edge/checks.py
"""
from fractions import Fraction
from itertools import combinations
from math import ceil, floor, isqrt
from pathlib import Path
import json
import subprocess

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.special import xlogy

from edge import ROOT, RungMap, haar


def radial_ratio(levels, rank, zb, zf):
    levels = np.asarray(levels, dtype=float)
    if levels.ndim != 1 or not 1 <= rank <= len(levels) or np.any(levels <= zb):
        raise ValueError("use a nonempty rank and a real source below all levels")
    f = levels - zf
    b = levels - zb
    indices = np.array(list(combinations(range(len(f)), rank)))
    minors = np.prod(f[indices], axis=1)

    def integrand(s):
        tilted = 1/(1+s*b)
        return s**(rank-1) * np.prod(tilted) * (minors @ tilted[indices].sum(axis=1))

    return quad(integrand, 0, np.inf, epsabs=2e-12, epsrel=2e-12)[0]


def compression_edge(levels, t):
    levels = np.asarray(levels, dtype=float)
    if levels.ndim != 1 or not levels.size or not 0 < t < 1:
        raise ValueError("use a spectrum and an interior compression fraction")
    lo = min(levels)
    if np.mean(levels == lo) + t >= 1:
        return float(lo)

    def slope(w):
        a = 1/(levels-w)
        return 1 - (1-t) * np.mean(a*a)/np.mean(a)**2

    step = float(np.ptp(levels))
    while slope(lo-step) < 0:
        step *= 2
    w = brentq(slope, lo-step, lo-step*1e-14)
    return float(w+(1-t)/np.mean(1/(levels-w)))


def entropy2(x):
    return float(-(xlogy(x, x)+xlogy(1-x, 1-x))/np.log(2))


def qubit(t):
    if not 0 < t < 0.5:
        raise ValueError("the qubit separation estimate uses 0 < t < 1/2")
    a = 0.5+np.sqrt(t*(1-t))
    constant = 1/(np.pi*t*a*(1-a))
    delta = min((a-0.5)/2, (15/(32*constant))**2)
    gap = (1-entropy2(a))/(a-0.5)*delta/2

    def integrated_bound(z):
        def integrand(x):
            return (x-z)*np.sqrt(max(0,(a-x)*(x+a-1)))/(2*np.pi*t*x*(1-x))
        mass = quad(integrand, z, a, epsabs=1e-14)[0]
        return z + np.sqrt(2*mass)

    # Every grid reading gives a continuum inequality. Only its integral and
    # the maximum over this finite scan are evaluated in floating point.
    levels = np.append(np.linspace(0.5, a, 601), a-delta)
    p_bound = min(integrated_bound(z) for z in levels)
    return dict(t=t, edge=float(a), minimum=entropy2(a), analytic_gap=float(gap),
                angular_lower=float(entropy2(a)+(1-entropy2(a))/(a-0.5)*(a-p_bound)))


def qubit_band_example():
    """Evaluate the band estimate of Statement 11 at the qubit quarter fraction."""
    k,t = 2,0.25
    a = 0.5+np.sqrt(t*(1-t))
    r0 = k*t+(1-t)/k
    d0 = a*(a-t)+(1-a)*(1-a-t)-(1-t)/k
    h = 0.5
    while True:
        # Integrate in y=(a-x)/h to avoid subtracting the endpoints of a narrow band.
        def integrand(y):
            x = a-h*y
            return h*np.sqrt(h*y*(x-1+a))/(2*np.pi*x*(1-x))
        if (h < (a-0.5)/4 and 4*k*np.sqrt(2*h)+2*k*h < d0/8 and
                k*quad(integrand,0,1,epsabs=1e-20)[0] < d0**2/(400000*k*k*np.log(9))):
            break
        h /= 2
    s = h*d0*d0/(4096*k*k)
    # e = h_2(a-s)-h_2(a), evaluated by integrating its derivative on this interval.
    e = s*quad(lambda y: np.log2((a-s*y)/(1-a+s*y)),0,1)[0]
    return dict(k=k, t=t, band_half_width=h, cutoff=s, entropy_excess=e,
                ensemble_gap=e*d0/(2*r0+d0))


def pair_first(k, m, d):
    n = k*m
    if n < 2 or not (1 <= d <= n):
        raise ValueError("need a valid rank in dimension at least two")
    a = d*(d*n-1)/(n*(n*n-1))
    b = d*(n-d)/(n*(n*n-1))
    return [(a*m*m + b*m*factor)/(d*d) for factor in (1, k)]


def pair_first_sample(w, k):
    d = w.shape[1]
    blocks = w.reshape(k, -1, d)
    rho = np.einsum("abd,cbd->ac", blocks, blocks.conj())/d
    return np.array([np.trace(rho@rho.T).real, np.trace(rho@rho).real])/k


def trace_iterations(prices, gamma, steps):
    """Quadratic-penalty dual, with a feasible repair at the final iterate."""
    if len(prices) == 0 or gamma <= 0 or steps < 1:
        raise ValueError("need prices, a positive penalty and at least one step")
    h = np.zeros_like(prices[0])
    count = len(prices)
    for step in range(steps+1):
        parts = []
        for c in prices:
            values, basis = eigh(h-c)
            parts.append((basis*np.maximum(values, 0))@basis.conj().T)
        correction = sum(parts)
        if step == steps:
            break
        h = h + (np.eye(h.shape[0])-gamma*correction)/(gamma*count)
    penalty = sum(float(np.vdot(x,x).real) for x in parts) / h.shape[0]
    return np.trace(h).real/h.shape[0]-gamma*penalty/2, h-correction


def bob_reading(k, t, m, seed):
    d = int(round(k*t*m))
    rng = np.random.default_rng(seed)
    w = haar(k, m, d, rng).reshape(k, m, d)
    _, singular, right = np.linalg.svd(w[0], full_matrices=False)
    rb = np.einsum("abd,acd->bc", w, w.conj())
    x = np.einsum("abd,d->ab", w, right[0].conj())
    observed = np.einsum("ab,bc,ac->", x.conj(), rb, x).real
    a = (np.sqrt(t*(1-1/k)) + np.sqrt((1-t)/k))**2
    return dict(k=k, t=t, m=m, rank=d, seed=seed, largest_probability=singular[0]**2,
                edge_reading=observed, flat_reading=np.vdot(rb,rb).real/d,
                predicted_edge=k*t+a*(a-t)+(1-a)*(1-a-t)/(k-1),
                predicted_flat=k*t+(1-t)/k)


def matrix_resolvent(b, k, t, z):
    """Fixed-companion matrix equation on the real branch below all field levels."""
    if b.shape[0] != b.shape[1] or b.shape[0] % k or not 0 < t < 1:
        raise ValueError("the coefficient matrix must consist of k square blocks on each axis")
    if np.linalg.eigvalsh(b)[0] <= z:
        raise ValueError("the source must lie below all field levels")
    size = b.shape[0]//k
    x = np.eye(size)
    for it in range(500):
        r = np.linalg.inv(b-z*np.eye(k*size)+np.kron(np.eye(k),x))
        partial = np.einsum("aiaj->ij", r.reshape(k,size,k,size))/k
        y = (1-t)*np.linalg.inv(partial)
        if np.linalg.norm(y-x,2) < 1e-12:
            return -(1-t)/t*np.linalg.inv(y), it+1
        x = y
    raise RuntimeError("fixed-companion equation did not reach tolerance")


def bell_plane(w, k):
    """Measure the compression of the Alice Bell projector to the two trial vectors."""
    size = k*k
    d = w.shape[1]
    pair = RungMap(w, k, "conjugate")
    blocks = w.reshape(k, -1, d)
    omega = np.eye(d)/np.sqrt(d)
    rb = sum(a@a.conj().T for a in blocks)
    co = sum(a.conj().T@rb@a for a in blocks)/(k*np.sqrt(d))
    b = np.vdot(omega, co).real
    centered = co-b*omega
    v = np.vdot(centered, centered).real
    if v < 1e-24:
        raise ValueError("the Bell trial space has dimension one")
    centered /= np.sqrt(v)
    image = sum(a@centered@a.conj().T for a in blocks)
    ell = np.vdot(image, image).real/k
    values, vectors = eigh([[b, np.sqrt(v)], [np.sqrt(v), ell]])
    trial = vectors[0, -1]*omega + vectors[1, -1]*centered
    sector = pair.sector()
    overlap = np.linalg.norm(sector.conj().T@trial.ravel())**2

    def readings(x):
        amplitude = pair.amplitude(x.ravel())
        reduced = amplitude@amplitude.conj().T
        eigenvalues = np.maximum(eigh(reduced,eigvals_only=True),0)
        entropy = -np.sum(xlogy(eigenvalues, eigenvalues))/np.log(2)
        alice_bell = np.eye(k).ravel()/np.sqrt(k)
        probability = np.vdot(alice_bell,reduced@alice_bell).real
        return float(entropy), float(probability)

    trial_entropy, probability = readings(trial)
    bell_entropy, bell_probability = readings(omega)
    t = d/w.shape[0]
    b_limit = t+(1-t)/size
    v_limit = (size-1)*t*t*(1-t)/size**2
    ell_limit = (1+2*t+(size-4)*t*t)/size
    upper = (b_limit+ell_limit+np.hypot(b_limit-ell_limit,2*np.sqrt(v_limit)))/2
    entropy_limit = entropy2(upper)+(1-upper)*np.log2(size-1)
    return dict(b=b, variance=v, ell=ell, ritz=values[-1], sector_weight=overlap,
                predicted_b=b_limit, predicted_variance=v_limit, predicted_ell=ell_limit,
                predicted_ritz=upper, predicted_trial_entropy=entropy_limit,
                predicted_sector_weight=v_limit/(v_limit+(upper-b_limit)**2),
                trial_probability=probability, trial_entropy=trial_entropy,
                bell_probability=bell_probability, bell_entropy=bell_entropy)


def bell_plane_sample(k,t,m,seed):
    rank = int(round(t*k*m))
    w = haar(k,m,rank,np.random.default_rng(seed))
    return dict(k=k, t=t, m=m, rank=rank, seed=seed, **bell_plane(w,k))


def witness_intervals(k, t, precision=52, terms=24):
    """Integer nanobit enclosures using rational arithmetic for sqrt and logarithms."""
    if k < 2 or not isinstance(t, Fraction) or not 0 < t < Fraction(k-1,k):
        raise ValueError("use an exact interior fraction below the product threshold")
    if precision < 8 or terms < 4:
        raise ValueError("use at least eight square-root bits and four logarithm terms")
    one = Fraction(1)

    def root(x):
        scale = 2**precision
        lower = isqrt(x.numerator*scale**2//x.denominator)
        return Fraction(lower,scale), Fraction(lower+1,scale)

    def series(y):
        z = (y-one)/(y+one)
        power = z
        lower = 0
        for j in range(terms):
            lower += 2*power/(2*j+1)
            power *= z*z
        return lower, lower + 2*power/((2*terms+1)*(1-z*z))

    ln2 = series(Fraction(2))

    def log_interval(x):
        e = x.numerator.bit_length()-x.denominator.bit_length()
        y = x/Fraction(2)**e
        if y < 1:
            y *= 2
            e -= 1
        lo, hi = series(y)
        return lo+min(e*ln2[0], e*ln2[1]), hi+max(e*ln2[0], e*ln2[1])

    def entropy_nats(d, x):
        lx, ly, ld = log_interval(x), log_interval(1-x), log_interval(Fraction(d-1))
        return (-x*lx[1]-(1-x)*ly[1]+(1-x)*ld[0],
                -x*lx[0]-(1-x)*ly[0]+(1-x)*ld[1])

    d = k*k
    a = tuple((1+t*(k-2)+2*r)/k for r in root((k-1)*t*(1-t)))
    b = t+(1-t)/d
    v = (d-1)*t*t*(1-t)/d**2
    ell = (1+2*t+(d-4)*t*t)/d
    beta = tuple((b+ell+r)/2 for r in root((b-ell)**2+4*v))
    if a[0] < one/k or a[1] >= 1 or beta[0] < one/d or beta[1] >= 1:
        raise ValueError("increase square-root precision to enclose admissible probabilities")
    single = entropy_nats(k, a[1])[0], entropy_nats(k, a[0])[1]

    def deficit(pair):
        lo = 2*single[0]-entropy_nats(d,pair[0])[1]
        hi = 2*single[1]-entropy_nats(d,pair[1])[0]
        quotients = [x/y for x in (lo,hi) for y in ln2]
        return [floor(10**9*min(quotients)), ceil(10**9*max(quotients))]

    return dict(k=k, t=str(t), sqrt_bits=precision, log_terms=terms, unit="integer nanobits",
                bell_interval=deficit((b,b)), trial_interval=deficit(beta))


def matrix_sample(k, t, m, seed):
    rng = np.random.default_rng(seed)
    d = int(round(k*t*m))
    w = haar(k,m,d,rng)
    blocks = w.reshape(k,m,d)
    eye = np.eye(k).ravel()/np.sqrt(k)
    field = -np.outer(eye,eye)  # Alice's negative Bell projector
    z = -1.5
    readings = []
    for orientation in ("same","conjugate"):
        partner = blocks if orientation == "same" else blocks.conj()
        # Insert the partner in the second slot, matching the order of Alice indices.
        b = np.block([[sum(field[a*k+c,b*k+e] * (partner[c].conj().T@partner[e])
                       for c,e in np.ndindex(k,k)) for b in range(k)] for a in range(k)])
        resolvent, iterations = matrix_resolvent(b,k,t,z)
        transfer = sum(np.kron(first,second) for first,second in zip(blocks,partner))
        direct = -transfer.conj().T@transfer/k
        eigs = eigh(direct,eigvals_only=True)
        result = dict(orientation=orientation, bottom=float(eigs[0]),
                      resolvent=float(np.mean(1/(z-eigs))),
                      saddle=float(np.trace(resolvent).real/d), iterations=iterations)
        if orientation == "conjugate":
            sector = RungMap(w,k,orientation).sector()
            basis = np.linalg.qr(sector, mode="complete")[0][:,sector.shape[1]:]
            result["complement_bottom"] = float(eigh(basis.conj().T@direct@basis,eigvals_only=True)[0])
            bell = np.eye(d).ravel()/np.sqrt(d)
            result["input_Bell_reading"] = float(np.vdot(bell,direct@bell).real)
        readings.append(result)
    return dict(k=k,t=t,m=m,rank=d,seed=seed,source=z,readings=readings)


if __name__ == "__main__":
    rng = np.random.default_rng(744103)
    count = 6000
    levels = np.array([-1., -1., 0.3, 0.3, 1., 1.])
    d, zb, zf = 3, -1.6, -1.1
    ratios, first = [], []
    for _ in range(count):
        w = haar(3, 2, d, rng)
        eigs = np.linalg.eigvalsh(w.conj().T@(levels[:, None]*w))
        ratios.append(np.prod((eigs-zf)/(eigs-zb)))
        first.append(pair_first_sample(w, 3))
    data = dict(question=__doc__.strip(), commit=subprocess.check_output(
        ["git","rev-parse","--short","HEAD"], cwd=ROOT, text=True).strip(),
        draws=count, seed=744103, k=3, m=2, rank=d, zb=zb, zf=zf, levels=levels.tolist(),
        radial=radial_ratio(levels,d,zb,zf), radial_Haar_mean=np.mean(ratios),
        radial_standard_error=np.std(ratios,ddof=1)/np.sqrt(count),
        first_pair_formula=pair_first(3,2,d), first_pair_means=np.mean(first,axis=0).tolist(),
        first_pair_standard_errors=(np.std(first,axis=0,ddof=1)/np.sqrt(count)).tolist(),
        qubit_band=qubit_band_example(),
        qubit=[qubit(t) for t in (0.1,0.2,0.25,0.3,0.4)],
        bob_observable=[bob_reading(k,t,m,411) for k,t,m in
            [(2,.25,160),(3,.5,120),(6,.5,100),(12,.5,60),(2,.5,180),(3,2/3,120)]],
        witness_intervals=witness_intervals(183,Fraction(1,10)),
        bell_planes=[bell_plane_sample(k,t,m,1208) for k,t,m in
            [(2,.25,32),(2,.25,128),(3,.3,32),(3,.3,120),(4,.5,80)]],
        paired_resolvents=[matrix_sample(2,.5,m,2339) for m in (8,12,16,24)])
    (ROOT/"runs/mc-edge/checks.json").write_text(json.dumps(data,indent=2)+"\n")
