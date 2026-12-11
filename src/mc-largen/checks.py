"""How large are the flat-state cost bounds? From repository root run
bin/light -- .venv/bin/python -B src/mc-largen/checks.py
"""
from pathlib import Path
import json
import math
import subprocess

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh
from scipy.special import entr

ROOT = Path(__file__).resolve().parents[2]
LN2 = math.log(2)


def binary_entropy(x):
    p = np.clip(x, 0, 1)
    return (entr(p) + entr(1 - p)) / LN2


def partial_transpose(operator, m):
    if operator.shape != (2*m, 2*m):
        raise ValueError('expected a square operator on a qubit times m levels')
    return operator.reshape(2, m, 2, m).transpose(2, 1, 0, 3).reshape(2*m, 2*m)


def lower_bound(second, edge):
    if second < 0 or edge < 0:
        raise ValueError('negative part requires nonnegative inputs')
    b = 1.5 * edge
    if b < 1e-5:
        coefficient = 0.5 - b/3 + b*b/4
    else:
        coefficient = (b - math.log1p(b)) / (b*b)
    return second * coefficient / LN2


def half_rank_bound(mass, negativity, square_mass=None):
    if mass < 0:
        raise ValueError('spectral test must be positive')
    if negativity < 1e-14:
        return 0.0
    b = 1.5
    w = (mass if square_mass is None else square_mass) - (mass+negativity)**2
    if w <= 0:
        raise ValueError('incompatible negative spectral mass and moment')
    return (negativity/b - w/b**2*math.log1p(b*negativity/w)) / LN2


def limits():
    a, b = 2-math.sqrt(3), 2+math.sqrt(3)

    def density(y):
        return 2*math.sqrt((y-a)*(b-y))/(math.pi*y*(4-y))

    def neg_moment(j):
        return 2*quad(lambda y: ((1-y)/2)**j*density(y), a, 1,
                      epsabs=1e-13, epsrel=1e-13)[0]

    edge = (1-a)/2
    second = neg_moment(2)
    def ramp_mean(function):
        def integrand(y):
            x = (y-1)/2
            f = min(1., max(0., (1-5*x)/2))
            return 2*density(y)*function(x, f)
        return quad(integrand, a, b, points=[.6,1.4], epsabs=1e-13, epsrel=1e-13)[0]

    mass = ramp_mean(lambda x,f: f)
    saving = ramp_mean(lambda x,f: -x*f)
    mass2 = ramp_mean(lambda x,f: f*f)
    return dict(negative_edge=edge, negativity=neg_moment(1),
                negative_second=second, lower=lower_bound(second, edge),
                half_rank_lower=half_rank_bound(neg_moment(0), neg_moment(1)),
                negative_mass_per_rank=neg_moment(0), ramp_lower=half_rank_bound(mass, saving, mass2),
                ramp_mass=mass, ramp_signal=saving, ramp_second=mass2, upper=2-1/LN2)


def sample(m, seed):
    if not isinstance(m, int) or m < 1:
        raise ValueError('environment dimension must be a positive integer')
    rng = np.random.default_rng(seed)
    gauss = rng.standard_normal((2*m, m)) + 1j*rng.standard_normal((2*m, m))
    v = np.linalg.qr(gauss, mode='reduced')[0]
    proj = v @ v.conj().T
    pt = partial_transpose(proj, m)
    spectrum = eigvalsh(pt)
    neg = np.maximum(0, -spectrum)
    ramp = np.clip((1-5*spectrum)/2, 0, 1)
    lam = eigvalsh(v[:m].conj().T @ v[:m])
    second = float(neg @ neg / m)
    return dict(m=m, seed=seed, negative_edge=float(neg.max()),
                negativity=float(neg.sum()/m), negative_second=second,
                lower=lower_bound(second, float(neg.max())),
                ramp_lower=half_rank_bound(float(ramp.sum()/m), float(-spectrum @ ramp/m), float(ramp @ ramp/m)),
                half_rank_lower=half_rank_bound(np.count_nonzero(neg > 1e-13)/m, float(neg.sum()/m)),
                upper=float(binary_entropy(lam).mean()))


def gap(k, t):
    if not isinstance(k, int) or k < 2 or not 0 < t < 1:
        raise ValueError('use integer output dimension >=2 and a fraction in (0,1)')
    a = 1 if t+1/k >= 1 else (math.sqrt(t*(1-1/k))+math.sqrt((1-t)/k))**2
    bell = t + (1-t)/(k*k)
    single_entropy = binary_entropy(a) + (1-a)*math.log2(k-1)
    pair_entropy = binary_entropy(bell) + (1-bell)*math.log2(k*k-1)
    return float(2*single_entropy-pair_entropy)


def main():
    output = dict(commit=subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, text=True).strip(),
                  kind='numerical, float64; QR of independent complex standard Gaussians',
                  quadrature_tolerance=1e-13, zero_eigenvalue_tolerance=1e-13, limit=limits(),
                  finite=[sample(m, seed) for m in (1, 2, 3, 4, 8, 16, 32, 64, 128, 256)
                          for seed in (9103, 9157, 9199)],
                  bell=[dict(k=k, t=t, channel_gap=gap(k,t), witness_gap=gap(k,t)/2)
                        for k,t in [(182,.11),(183,.11),(256,.11),(1024,.5),(2**32,.5)]],
                  house=dict(s=.5, critical_lower=float(binary_entropy((1+math.sqrt(.75))/2)-1+binary_entropy(.25)),
                             critical_upper=float(binary_entropy(.25))))
    t = 499 / 1000
    small = (0.5-t)**2 / (0.5 + math.sqrt(t*(1-t)))
    output['nearby_rank'] = dict(t=t, min_entropy=float(binary_entropy(small)),
                                  cost_lower=output['limit']['lower']-(1-2*t)*math.log2(math.sqrt(3)))
    target = ROOT / 'runs/mc-largen/checks.json'
    target.write_text(json.dumps(output, indent=2, allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
