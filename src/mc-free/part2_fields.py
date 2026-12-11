"""How large can a two-letter defect be for fixed fields in the free model?
From repository root: bin/light -- .venv/bin/python -B src/mc-free/part2_fields.py
Numerical evaluation of proved upper and lower bounds. No support samples.
Seeded Gaussian Hermitians only select test fields. All logarithms are in bits.
"""
import json
from pathlib import Path
from subprocess import check_output
import math
import numpy as np
from scipy import sparse
from scipy.linalg import eigvalsh
from scipy.special import logsumexp

from part2 import region
from words import letters, check, mul

ROOT = Path(__file__).resolve().parents[2]
RUN = ROOT/'runs/mc-free'
TOL = 1e-10
LOG2 = math.log(2)


def bell(k):
    return np.outer(np.eye(k).ravel(), np.eye(k).ravel())/k


def random_field(k, seed):
    gen = np.random.default_rng(seed)
    g = gen.normal(size=(k*k, k*k))+1j*gen.normal(size=(k*k, k*k))
    a = g+g.conj().T
    a -= np.trace(a)*np.eye(k*k)/(k*k)
    return a*k/np.linalg.norm(a)


def coefficients(a, k):
    base = np.concatenate(([np.eye(k)], letters(k)))
    if (a.shape != (k*k, k*k) or not np.isfinite(a).all() or
            np.max(abs(a-a.conj().T)) > TOL):
        raise ValueError('finite Hermitian field required')
    mat = np.einsum('ica,jdb,abcd->ij', base, base, a.reshape([k]*4), optimize=True)/k**2
    if np.max(abs(mat.imag)) > TOL:
        raise ArithmeticError('complex expansion coefficients')
    return mat.real


def matrices(k, t, depth):
    check(k, t)
    if k not in (2, 3) or type(depth) is not int or not 1 <= depth <= 3:
        raise ValueError('depth 1 to 3, k=2,3')
    h = k*k-1
    dims = [h**i for i in range(depth+1)]
    base = letters(k)
    mats = [sparse.eye(sum(dims), format='csr', dtype=complex)]
    for i, a in enumerate(base):
        levels = [[None]*(depth+1) for _ in range(depth+1)]
        for l in range(1, depth+1):
            suffix = sparse.eye(dims[l-1])
            levels[l][l] = t*sparse.kron(mul(a, base), suffix, format='csr')
            c = math.sqrt(t if l == 1 else t*(1-t))
            insert = c*sparse.kron(np.eye(h)[:, [i]], suffix, format='csr')
            levels[l][l-1] = insert
            levels[l-1][l] = insert.T
        mats.append(sparse.bmat(levels, format='csr'))
    return mats


def moments(k, t, a, depth=3):
    """Vacuum moments including order zero through twice the depth."""
    coeff = coefficients(a, k)
    mats = matrices(k, t, depth)
    pairs = [(sum(c*m for c, m in zip(col, mats) if c != 0), mat)
             for col, mat in zip(coeff.T, mats) if np.any(col)]
    x = np.ones((1, 1), complex)
    result = [1.]
    for _ in range(depth):
        d = len(x)
        n = 1+(k*k-1)*d
        y = np.zeros((n, n), complex)
        for left, right in pairs:
            y += left[:n, :d]@(right[:n, :d]@x.T).T
        odd = np.vdot(x, y[:d, :d])
        if abs(odd.imag) > TOL*(1+abs(odd)):
            raise ArithmeticError('non-real moment')
        result.extend([float(odd.real), float(np.vdot(y, y).real)])
        x = y
    return result


def majorant(a, b):
    """Polynomial in x^2 above |x|, tangent at positive a,b."""
    if not (0 < a <= b and np.isfinite(b)):
        raise ValueError('positive ordered contact points required')
    s, p = a+b, a*b
    factors = np.convolve([p, -s, 1.], [p, -s, 1.])
    poly = np.convolve(factors, [s*s+p, 2*s, 1.])/(2*s**3*p)
    return poly[::2]


def intervals(m):
    """Maximise neither over fields nor over random supports. Bound one marginal bill."""
    if len(m) != 7 or not np.isfinite(m).all() or m[2] < 0:
        raise ValueError('six finite moments needed')
    cap = np.sqrt(m[2])
    chosen = None
    if cap > 0:
        mu = np.array(m)[::2]/cap**np.arange(0, 7, 2)
        gram = np.array([[1., 1.], [1., mu[2]]])
        shifted = np.array([[1., mu[2]], [mu[2], mu[3]]])
        if mu[2]-1 > TOL:
            roots = eigvalsh(shifted, gram)
            if roots[0] > TOL:
                a, b = np.sqrt(roots)*cap
                value = np.dot(majorant(a, b), m[::2])
                if abs(m[1])-TOL <= value < cap:
                    cap = value
                    chosen = [float(a), float(b)]
    return dict(upper=float(max(0., (m[1]+cap)/2)), moments=m, contacts=chosen)


def z(a):
    return float(logsumexp(-LOG2*np.linalg.eigvalsh(a))/LOG2)


def centered(field, k):
    """Replace the two one-site prices by explicit one-site bills."""
    a = field.reshape([k]*4)
    h, g = np.trace(a, axis1=1, axis2=3)/k, np.trace(a, axis1=0, axis2=2)/k
    return -field+np.kron(h, np.eye(k))+np.kron(np.eye(k), g)+(
        z(h)+z(g)-z(field))*np.eye(k*k)


def g(k, a):
    return float(np.log1p(np.expm1(LOG2*a)/k)/LOG2)


def remainder(k, t):
    check(k, t)
    return min(1., (k*k-1)*(1-t)/t)


def rank_bounds(k, t, b, lam=None):
    """Two analytic tests and a first-moment bound. No k by k arrays."""
    check(k, t)
    if b < 0 or not np.isfinite(b) or (lam is not None and not 1/k <= lam <= 1):
        raise ValueError('invalid strength or Schmidt probability')
    d = k*k
    epslam = 1/k if lam is None else lam
    margin = 2*g(k, t*b/2)-g(d, b)+b*((1-t)*epslam/k+2*np.sqrt(t*epslam/k))
    result = dict(letter_scalar=float(margin), trace_only=(b-g(d, b))*remainder(k, t)**2/d)
    if lam is None:
        rho = 1-(np.sqrt(1-t)-np.sqrt((k-1)*t))**2 if t < 1/k else 1.
        a = rho*(k+1)*b/(2*k)
        result.update(ray_scalar=2*(g(k, a)-a/k)-g(d, b)+b/d,
                      all_strengths=bool(rho**2 <= 2/(k+1)))
    return result


def small(k, t, choices):
    b = np.log2(1+k*k*t/(1-t))
    results = {}
    for name, (field, lam) in choices.items():
        field = field*b if name in ('bell', 'skew', 'classical') else field
        info = {}
        if name != 'classical':
            info['mixed'] = intervals(moments(k, t, centered(field, k)))
            info['output_bound'] = float(remainder(k, t)**2*np.mean(np.maximum(
                0., 2*np.log2(k)-z(field)-np.linalg.eigvalsh(field))))
            bound = min(info['mixed']['upper'], info['output_bound'])
            if name in ('bell', 'skew'):
                info['rank'] = rank_bounds(k, t, float(b), lam)
                vals = info['rank']
                bound = min(bound, vals['letter_scalar'], vals.get('ray_scalar', np.inf),
                            vals['trace_only'])
                if vals.get('all_strengths'):
                    bound = 0.
        else:
            bound = 0.
        if t <= float(region(k)):
            bound = 0.
        results[name] = dict(info, interval=[0., max(0., float(bound))])
    return dict(k=k, t=t, strength=float(b), fields=results)


def main():
    data = dict(command='bin/light -- .venv/bin/python -B src/mc-free/part2_fields.py',
                commit=check_output(['git', 'rev-parse', '--short', 'HEAD'],
                                    cwd=ROOT, text=True).strip(),
                tolerance=TOL, depth=3, support_samples=0,
                description='Numerical analytic bounds. Tolerance for diagnostics only. '
                            'Seeds specify fixed fields, traceless Hermitians with RMS 1 bit.',
                seeds={}, small=[], large=[])
    for k in (2, 3):
        skew = np.arange(1, k+1, dtype=float)
        skew /= np.linalg.norm(skew)
        v = np.diag(skew).ravel()
        choices = dict(bell=(-bell(k), None), skew=(-np.outer(v, v), float(max(skew)**2)),
                       classical=(-np.diag(np.eye(k).ravel()), None))
        for i in range(2):
            seed = 12000+10*k+i
            name = 'random'+str(i)
            data['seeds'][str(k)+name] = seed
            field = random_field(k, seed)
            if any(np.linalg.matrix_rank(u.reshape(k, k), tol=TOL) < k
                   for u in np.linalg.eigh(field)[1].T):
                raise ArithmeticError('non-generic eigenbasis')
            choices[name] = (field, None)
        for t in (.01, .04, .06, .08, .1, .2, .3, .5, .7, .9, .99):
            data['small'].append(small(k, t, choices))
    for k in (10, 64, 183, 512, 2048):
        for t in (.01, .1, .25, .5, .75, .9, .99):
            b = float(np.log2(1+k*k*t/(1-t)))
            factors = rank_bounds(k, t, b)
            cap = min(factors['trace_only'], factors['letter_scalar'], factors['ray_scalar'])
            data['large'].append(dict(k=k, t=t, strength=b, **factors,
                                      interval=[0., max(0., cap)]))
    (RUN/'part2_fields.json').write_text(json.dumps(data, indent=1)+'\n')
    out = ['# Upper endpoints for the limiting two-site defect, in bits', '',
           'Built by `'+data['command']+'` at `'+data['commit']+'` from the formulas in Part 2.',
           'Every lower endpoint is zero. Positive upper endpoints are rounded up to six places',
           'after floating-point evaluation. No random support is drawn. Zeros at small dimensions',
           'use the all-field, adaptive diagonal or all-strength tests in the node.', '',
           '| k | t | Bell | skew | classical | random 0 | random 1 |',
           '|---:|---:|---:|---:|---:|---:|---:|']
    for row in data['small']:
        values = [math.ceil(field['interval'][1]*1e6)/1e6 for field in row['fields'].values()]
        out.append(f"| {row['k']} | {row['t']} | "+' | '.join(f'{v:g}' for v in values)+' |')
    out += ['', '## Matched Bell field', '',
            'A negative first-letter scalar excludes a defect. The signed column is numerical.',
            'Statement 12 also proves the two designated cases by elementary inequalities.', '',
            '| k | t | b | first-letter scalar | upper endpoint |',
            '|---:|---:|---:|---:|---:|']
    for row in data['large']:
        out.append(f"| {row['k']} | {row['t']} | {row['strength']:.6g} | "
                   f"{row['letter_scalar']:.6g} | {math.ceil(row['interval'][1]*1e6)/1e6:g} |")
    (RUN/'part2_fields.md').write_text('\n'.join(out)+'\n')


if __name__ == '__main__':
    main()
