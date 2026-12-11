"""Does the two-dimensional Bell trial lower the first violating Alice dimension?
Run from the repository root: bin/light -- .venv/bin/python -B src/mc-edge/threshold.py
A floating-point search proposes intervals. A separate integer calculation checks each one.
"""
from functools import lru_cache
import json
from math import hypot, isqrt, log, log2, log1p, sqrt
from pathlib import Path

from scipy.optimize import minimize_scalar


ROOT = Path(__file__).resolve().parents[2]
SCALE = 2**64


def entropy(d, p):
    if p == 1:
        return 0.0
    return ((1-p)*(log(d-1)-log1p(-p))-p*log(p))/log(2)


def single_probability(k, t):
    if t >= 1-1/k:
        return 1.0
    return min(1., (sqrt(t*(1-1/k))+sqrt((1-t)/k))**2)


def pair_probabilities(k, lo, hi):
    # Entrywise upper envelope of the nonnegative two-by-two matrix on [lo, hi].
    d = k*k
    b = hi+(1-hi)/d
    ell = (1+2*hi+(d-4)*hi**2)/d
    twice_offdiag = 2*hi*sqrt((d-1)*(1-lo))/d
    return b, min(1., (b+ell+hypot(b-ell,twice_offdiag))/2)


def gains(k,t):
    b,beta = pair_probabilities(k,t,t)
    base = 2*entropy(k,single_probability(k,t))
    return {name:base-entropy(k*k,p) for name,p in (("bell",b),("trial",beta))}


def peak_on_window(k):
    """Refine the best sampled interval on [0.01,0.6], separately for the two inputs."""
    grid = [0.01+0.59*j/1024 for j in range(1025)]
    values = [gains(k,t) for t in grid]
    peaks = {}
    for key in ("bell","trial"):
        j = max(range(1,1024), key=lambda i: values[i][key])
        result = minimize_scalar(lambda t:-gains(k,t)[key], bounds=(grid[j-1],grid[j+1]),
                                 method="bounded", options={"xatol":1e-13})
        peaks[key] = {"t":float(result.x), "gain_bits":float(-result.fun)}
    return peaks


def ceil_ratio(x,y):
    return -((-x)//y)


def integer_domain(k):
    # Overlap the two analytic end regions by at most one fixed-point unit.
    return SCALE//(16*k*k), ceil_ratio((k-1)*SCALE,k)


def propose_cover(k):
    """Preorder encoding: a 1 bisects the interval, a 0 accepts it as a leaf."""
    pending = [integer_domain(k)]
    tree = []
    while pending:
        lo,hi = pending.pop()
        x,y = lo/SCALE,hi/SCALE
        b,beta = pair_probabilities(k,x,y)
        upper = 2*entropy(k,single_probability(k,x))-entropy(k*k,beta)
        if upper < -1e-12:
            tree.append("0")
        else:
            mid = (lo+hi)//2
            if mid == lo:
                raise ArithmeticError(f"unresolved gain at k={k}, t={x}")
            tree.append("1")
            pending.extend([(mid,hi),(lo,mid)])
    return "".join(tree)


def scaled_log_unit(n,d):
    """Outward integer bounds on SCALE*ln(n/d) for 1 <= n/d <= 2."""
    zl = SCALE*(n-d)//(n+d)
    zu = ceil_ratio(SCALE*(n-d),n+d)
    zl2,zu2 = zl*zl//SCALE,ceil_ratio(zu*zu,SCALE)
    low_power,high_power = zl,zu
    lower,upper = 0,0
    terms = 20
    for j in range(terms):
        lower += 2*low_power//(2*j+1)
        upper += ceil_ratio(2*high_power,2*j+1)
        low_power = low_power*zl2//SCALE
        high_power = ceil_ratio(high_power*zu2,SCALE)
    # Integral remainder of 2*atanh(z), with z <= 1/3.
    return lower, upper+ceil_ratio(18*high_power,8*(2*terms+1))


LN2 = scaled_log_unit(2,1)


@lru_cache(maxsize=16384)
def scaled_log(n,d):
    e = n.bit_length()-d.bit_length()
    if e >= 0:
        d <<= e
    else:
        n <<= -e
    if n < d:
        n *= 2
        e -= 1
    lower,upper = scaled_log_unit(n,d)
    return lower+min(e*LN2[0],e*LN2[1]), upper+max(e*LN2[0],e*LN2[1])


@lru_cache(maxsize=16384)
def entropy_bounds(d,x):
    """Bounds in nats scaled by SCALE, at the exact probability x/SCALE."""
    if x == SCALE:
        return 0,0
    y = SCALE-x
    lx,ly = scaled_log(x,SCALE),scaled_log(y,(d-1)*SCALE)
    return (-x*lx[1]-y*ly[1])//SCALE, ceil_ratio(-x*lx[0]-y*ly[0],SCALE)


def verify_leaf(k,lo,hi):
    """Integer upper bound for the gain throughout this interval, in scaled nats."""
    d = k*k
    # a(t) increases until the product threshold. Round its left endpoint down.
    if lo*k >= (k-1)*SCALE:
        a = SCALE
    else:
        a = (SCALE+(k-2)*lo+2*isqrt((k-1)*lo*(SCALE-lo)))//k
    assert a*k >= SCALE
    # Round the two diagonal entries up in units of 1/SCALE. Bound the square
    # of the off-diagonal in units of 1/SCALE^2, using t^2 <= hi^2/SCALE^2.
    b = ceil_ratio(SCALE+(d-1)*hi,d)
    ell = ceil_ratio(SCALE**2+2*SCALE*hi+(d-4)*hi**2,d*SCALE)
    var = ceil_ratio((d-1)*hi**2*(SCALE-lo),d*d*SCALE)
    beta = min(SCALE,ceil_ratio(b+ell+isqrt((b-ell)**2+4*var)+1,2))
    return 2*entropy_bounds(k,a)[1]-entropy_bounds(d,beta)[0]


def verify_cover(k,tree):
    pending = [integer_domain(k)]
    worst = None
    for bit in tree:
        if not pending or bit not in "01":
            raise ValueError("invalid subdivision tree")
        lo,hi = pending.pop()
        if bit == "1":
            mid = (lo+hi)//2
            if mid == lo:
                raise ValueError("subdivision has an empty child")
            pending.extend([(mid,hi),(lo,mid)])
        else:
            upper = verify_leaf(k,lo,hi)
            if upper >= 0:
                raise ValueError(f"nonnegative interval bound for k={k}, [{lo},{hi}]")
            worst = upper if worst is None else max(worst,upper)
    if pending or worst is None:
        raise ValueError("incomplete subdivision tree")
    return worst


if __name__ == "__main__":
    records = []
    for k in range(2,183):
        tree = propose_cover(k)
        records.append(dict(k=k, tree=tree, max_upper_scaled_nats=verify_cover(k,tree)))
    k,t = 183,.1
    b,beta = pair_probabilities(k,t,t)
    data = dict(question=__doc__.strip(), scale=SCALE, dimension_covers=records,
                peak_window=[.01,.6], window_peaks={j:peak_on_window(j) for j in (182,183)},
                example=dict(k=k,t=t,probability_improvement=beta-b,
                             entropy_improvement_bits=entropy(k*k,b)-entropy(k*k,beta)))
    (ROOT/"runs/mc-edge/threshold.json").write_text(json.dumps(data,indent=2)+"\n")
