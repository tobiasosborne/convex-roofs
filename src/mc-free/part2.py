"""When does the measurement control mutual information for every reference?
Run from repository root: bin/light -- .venv/bin/python -B src/mc-free/part2.py
The polynomial calculation uses integers and pairs a + b sqrt(2). No samples.
"""
from pathlib import Path
import json
from math import comb, sqrt
from subprocess import check_output
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]


def region(k):
    if type(k) is not int or k < 2:
        raise ValueError('k must be an integer >= 2')
    s = (2*k-1)**2
    return sp.Rational(s, 8*k*k*(k*k-1)+s)


def tests(k, x):
    """Signed reconstructions and the Schur complement, before clearing denominators."""
    h = k*k-1
    t = x*x/(h+x*x)
    r = 2*x*(h+x)/(h+x*x)
    u = x/(2*(h+x))
    alpha = sp.S.Half-u
    z = sp.S.Half+sp.Rational(2, 5)/k
    g = 1-r*r/(k+1)
    b = 1-z*g-alpha*r*r/(k+1)
    p, q = (k*k-4)/sp.Integer(2), k*k/sp.Integer(2)
    a = 1-2*r/(k+2)
    y = t*(1-t)/(z*g)
    plus = b-t+t*p-r*r*(1+u*(p-k-2))/(k+2)-y*p*a*a
    minus = b-t+t*q-r*r*u*k/2-y*q
    cross = t-r*r*u/(k+2)-y*a
    sing = b+t*(h-1)-r*r*alpha
    other = b-t-r*r*(2*k*u/(k+2)+(sp.S.Half-k*u)*(k*k+5*k+2)/(k*(k+2)*(k+3)))
    return dict(parent=g, singlet=sing, other=other, minus=minus,
                determinant=plus*minus-p*q*cross**2)


def nonnegative(a, b):
    """Exact sign of an element of Z[sqrt(2)]."""
    if a >= 0:
        return b >= 0 or a*a >= 2*b*b
    return b > 0 and a*a <= 2*b*b


def transformed(poly):
    """Coefficients after k=2+j, x=(2k-1)sqrt(2)/(4k(1+w))."""
    deg = poly.degree(1)
    coeff = {}
    for (a, b), c in poly.terms():
        # Multiply by (4k(1+w))^deg and expand linearly in the monomials.
        c = int(c)*2**(b//2)*4**(deg-b)
        for i in range(a+deg-b+1):
            d = c*comb(a+deg-b, i)*2**(a+deg-b-i)
            for l in range(b+1):
                e = d*comb(b, l)*2**l*3**(b-l)
                for m in range(deg-b+1):
                    pair = coeff.setdefault((i+l, m), [0, 0])
                    pair[b % 2] += e*comb(deg-b, m)
    return {ij: tuple(v) for ij, v in coeff.items() if any(v)}


def verify():
    k, x = sp.symbols("k x")
    result = {}
    for name, expr in tests(k, x).items():
        result[name] = {}
        for label, item in zip(('num', 'den'), sp.cancel(sp.together(expr)).as_numer_denom()):
            poly = sp.Poly(item, k, x, domain=sp.ZZ)
            vals = transformed(poly)
            neg = [(ij, pair) for ij, pair in vals.items() if not nonnegative(*pair)]
            if neg or (0, 0) not in vals:
                raise ArithmeticError((name, label, len(neg), neg[:4]))
            result[name][label] = dict(degrees=[int(n) for n in poly.degree_list()],
                                       nonzero=len(vals), constant=vals[0, 0], negative=0)
    return result


def main():
    data = dict(command='bin/light -- .venv/bin/python -B src/mc-free/part2.py',
                commit=check_output(['git', 'rev-parse', '--short', 'HEAD'],
                                    cwd=ROOT, text=True).strip(),
                sign_tests=verify(), thresholds=[])
    for k in (2, 3, 4, 10, 183, 1000):
        old = .5/(k*k*(1+sqrt(1-1/k**2)))
        data['thresholds'].append(dict(k=k, old=old, new_exact=str(region(k)),
                                       new=float(region(k)), ratio=float(region(k))/old))
    (ROOT/'runs/mc-free/part2.json').write_text(json.dumps(data, indent=1)+'\n')


if __name__ == '__main__':
    main()
