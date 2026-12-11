"""Which product-ray curvatures agree with independent entropy differences?
From the repository root: bin/light -- .venv/bin/python -B src/mc-fluct/check.py
"""
from itertools import product
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import brentq
from scipy.special import logsumexp

from fluct import (LOG2, amplitude, entropy, formation_slope, haar_instance, house,
                   pair_basis, slack, variation, wedge_basis)

ROOT = Path(__file__).resolve().parents[2]
SEED = 640211


def pair_field(field):
    eye = np.eye(len(field))
    return np.kron(field, eye) + np.kron(eye, field)


def ray_error(basis, x, y, field, p, t):
    first, leak, second = variation(basis, x, y, field, p)
    costs = [slack(basis, x*np.cos(t) + sign*y*np.sin(t), field, p)
             for sign in (-1, 1)]
    center = slack(basis, x, field, p)
    fd = (np.mean(costs)-center)/t**2
    return dict(first=float(first), log=float(leak), finite=float(second),
                linear_error=float(abs((costs[1]-costs[0])/(2*t)-first)),
                quadratic_error=float(abs(fd - leak*np.log2(1/t**2) - second)))


def normal_matrix(copies, x, a, b, field):
    left = null_space(a.conj()[None, :]).T
    right = null_space(b.conj()[None, :]).T
    normal = np.array([np.kron(u,v) for u,v in product(left,right)])
    axes = np.vstack([normal,1j*normal])
    diagonal = [variation(copies,x,y,field)[2] for y in axes]
    matrix = np.diag(diagonal)
    for i, u in enumerate(axes):
        for j in range(i):
            q = variation(copies,x,(u+axes[j])/np.sqrt(2),field)[2]
            matrix[i,j] = matrix[j,i] = q-(diagonal[i]+diagonal[j])/2
    return matrix


def smooth_checks(rng):
    rows = []
    cases = [('house', house(0.6))]
    for rank in (2,3):
        for draw in range(3):
            cases.append((f'haar-{rank}-{draw}', haar_instance(rng, rank)))
    for label, (basis, contacts, field) in cases:
        copies, total = pair_basis(basis), pair_field(field)
        checks = []
        values = []
        normal_minima, radii = [], []
        for a,b in product(contacts, repeat=2):
            x = np.kron(a,b)
            values.append(abs(slack(copies, x, total)))
            mu = np.linalg.eigvalsh(normal_matrix(copies,x,a,b,total))[0]
            smallest = np.linalg.svd(amplitude(copies,x),compute_uv=False)[-1]
            m = smallest**2/4
            bound = (8*abs(np.log(m))+24/m+8/m**2)/LOG2+8*np.linalg.norm(total,ord=2)
            normal_minima.append(mu)
            radii.append(min(np.pi/8,smallest/10,mu/(5*bound)))
            for _ in range(4):
                y = rng.normal(size=len(x)) + 1j*rng.normal(size=len(x))
                y -= np.vdot(x,y)*x
                y /= np.linalg.norm(y)
                checks.append(ray_error(copies,x,y,total,1,1e-4))
        rows.append(dict(case=label, directions=len(checks), max_contact=max(values),
                         min_normal_coefficient=min(normal_minima), radius_radians=min(radii),
                         max_slope=max(abs(v['first']) for v in checks),
                         max_linear_error=max(v['linear_error'] for v in checks),
                         max_quadratic_error=max(v['quadratic_error'] for v in checks),
                         min_sampled_coefficient=min(v['finite'] for v in checks)))
    return rows


def antisymmetric(d, rng):
    wedge, kinds = wedge_basis(d)
    m = len(wedge)
    # Project logical wedge basis vectors onto the double kernel before forming a Gram matrix.
    # This independent matrix construction also checks off-diagonal entries and multiplicities.
    project = np.array([i>=2 or j>=2 for i in range(d) for j in range(d)])
    tangent = pair_basis(wedge)[1:]
    kernel = tangent[:,project][:,:,project].reshape(m*m-1,-1)
    gram = kernel @ kernel.T
    weights = np.array([1-2*(1-i/2)*(1-j/2) for i in kinds for j in kinds])[1:]
    discrepancy = np.linalg.norm(gram - np.diag(weights), ord=2)
    u = np.kron(wedge[0],wedge[0])
    y = rng.normal(size=len(tangent)) + 1j*rng.normal(size=len(tangent))
    y /= np.linalg.norm(y)
    v = amplitude(tangent, y)
    # Only two logical coordinates are needed to price a specified great circle.
    line = np.array([u,v])
    rows = {}
    leak = float(np.dot(abs(y)**2,weights))
    for p in (1, 2, 4, 8):
        result = ray_error(line,np.eye(2)[0],np.eye(2)[1],np.zeros((2,2)),p,2e-4)
        formula_error = (abs(result['log']-leak) if p == 1 else
                         abs(result['finite'] - p*leak/((p-1)*LOG2)))
        rows[str(p)] = dict(**result, formula_error=formula_error)
    # The crossing of THIS vector supplies an upper bound on the binding onset.
    pairing = sum(np.kron(a,a) for a in wedge)/np.sqrt(m)
    spectrum = np.linalg.svd(pairing,compute_uv=False)**2
    def excess(p):
        return logsumexp(p*np.log(spectrum))/((1-p)*LOG2)-2
    crossing = brentq(excess,1.01,30,xtol=1e-12)
    return dict(d=d, gram_error=discrepancy,
                multiplicities={str(w):int(np.count_nonzero(weights==w))
                                for w in (0,0.5,1)},
                local_threshold=None, pairing_crossing=crossing,
                max_pairing_spectrum_error=float(np.max(abs(np.sort(spectrum)-
                    np.sort([(d-1)/(2*d)]+[1/(2*d*(d-1))]*(d*d-1))))),
                checks=rows)


def soft_example():
    u = np.diag([1,0,0,0])
    v = np.diag([0,1,1,1])/np.sqrt(3)
    basis = pair_basis([u,v])
    total = pair_field(np.diag([0,np.log2(3.0)]))
    x, y = np.eye(4)[[0,3]]
    t = 0.05
    s = np.sin(t)**2
    rays = [np.cos(t)*x+sign*np.sin(t)*y for sign in (-1,1)]
    weights = [1/(8*(1-s))]*2
    rays.extend(np.eye(4)[[1,2,3]])
    weights.extend([0.25,0.25,(1-2*s)/(4*(1-s))])
    mean = sum(w*np.outer(z,z) for w,z in zip(weights,rays))
    gain = np.log2(3.0) - sum(w*entropy(amplitude(basis,z),2) for w,z in zip(weights,rays))
    return dict(angle=t, gain_bits_per_pair=float(gain),
                mean_residual=float(np.linalg.norm(mean-np.eye(4)/4)),
                coefficient=variation(basis,x,y,total,2)[2],
                expected=2*(1-np.log(3))/LOG2)


def main():
    rng = np.random.default_rng(SEED)
    rev = subprocess.check_output(['git','-C',str(ROOT),'rev-parse','--short','HEAD'],text=True).strip()
    data = dict(seed=SEED, commit=rev, source='src/mc-fluct/check.py',
                command='bin/light -- .venv/bin/python -B src/mc-fluct/check.py',
                notes='Numerical, double precision. Complex Gaussian tangent directions. '
                      'Null local_threshold denotes no finite threshold. Multiplicities are complex. '
                      'FD steps are 1e-4 (house/Haar), 2e-4 (wedge). Rank tolerance 1e-12. '
                      'Pairing crossing root tolerance 1e-12.',
                smooth=smooth_checks(rng), soft_example=soft_example(), wedge=[antisymmetric(d,rng) for d in range(3,7)])
    path = ROOT/'runs/mc-fluct/checks.json'
    path.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')


if __name__ == '__main__':
    main()
