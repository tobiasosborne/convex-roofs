"""Certified polynomial pricing on the Bloch circle or sphere.
Command: bin/light -- .venv/bin/pytest -p no:cacheprovider test/al-simplex
"""
from itertools import product
from math import comb

import sympy as s

Q = s.Rational


class Bloch:
    def __init__(self, data):
        self.target = (Q(1), *map(Q, data["mean"]))
        self.d = len(self.target) - 1
        if self.d not in (2, 3) or sum(t*t for t in self.target[1:]) > 1:
            raise ValueError("mean must be in the closed disc or ball")
        self.terms = [(Q(c), tuple(p)) for c, p in data["terms"]]
        if not self.terms or any(len(p) != self.d or any(type(i) is not int or i < 0 for i in p)
                                 for _, p in self.terms):
            raise ValueError("invalid polynomial powers")
        self.u = s.symbols(f"t:{self.d-1}")
        self.degree = max(1, *(sum(p) for _, p in self.terms))
        self.pure = sum(t*t for t in self.target[1:])==1
        self.initial = [] if self.pure else self._anchors()

    def _anchors(self):
        # The l1 ball is the convex hull of these coordinate directions.
        axes = [tuple(Q(sign if i == j else 0) for i in range(self.d))
                for j in range(self.d) for sign in (-1, 1)]
        if sum(map(abs, self.target[1:])) < 1:
            return axes
        # Stereographic projection has differential norm <= 2. A nearest chart
        # grid point therefore has chord distance <= sqrt(d-1)/m. Every support
        # direction of its convex hull reaches at least 1-(d-1)/(2m^2).
        m = 1
        radius_squared = sum(v*v for v in self.target[1:])
        while 1-Q(self.d-1,2*m*m) <= s.sqrt(radius_squared):
            m *= 2
        coords = [Q(i,m) for i in range(-m,m+1)]
        return list(dict.fromkeys(axes + [self.chart(sign,z) for sign in (-1,1)
                                         for z in product(coords,repeat=self.d-1)]))

    def seed(self):
        return self.initial

    def shortcut(self, eps):
        if not self.pure:
            return None
        ray = self.target[1:]
        value = str(self.cost(ray))
        return dict(method="pure_bloch",L=value,U=value,witness=[value],
                    ensemble=[("1",self.encode(ray))],additions=0,proof={"kind":"rank_one"})


    @staticmethod
    def column(n):
        return (Q(1), *n)

    @staticmethod
    def encode(n):
        return list(map(str, n))

    @staticmethod
    def chart(sign, z):
        t = sum(v*v for v in z)
        return tuple(2*v/(1+t) for v in z) + (sign*(1-t)/(1+t),)

    def cost(self, n):
        return sum(c*s.prod(v**i for v, i in zip(n, p)) for c, p in self.terms)

    def bounds(self, n, eta):
        v = self.cost(n)
        return v, v

    def price(self, y, eps):
        depth = 0
        for sign in (-1, 1):
            t = sum(v*v for v in self.u)
            den = 1+t
            num = [2*v for v in self.u] + [sign*(1-t)]
            power = self.degree
            poly = ((eps-y[0])*den - sum(a*b for a, b in zip(y[1:], num)))*den**(power-1)
            for c, p in self.terms:
                poly += c*s.prod(v**i for v, i in zip(num, p))*den**(power-sum(p))
            # Bernstein coefficients on the chart cube, then exact midpoint subdivision.
            poly = s.Poly(poly.subs({v:2*v-1 for v in self.u}, simultaneous=True), *self.u)
            degrees = tuple(max(0, int(n)) for n in poly.degree_list()) if poly else (0,)*len(self.u)
            indices = list(product(*(range(n+1) for n in degrees)))
            coefs = {i:sum(c*s.prod(Q(comb(a,b), comb(n,b)) for a,b,n in zip(i,j,degrees))
                           for j,c in poly.terms() if all(a>=b for a,b in zip(i,j))) for i in indices}
            stack = [(coefs, tuple((Q(-1),Q(1)) for _ in self.u), 0)]
            while stack:
                coeff, box, k = stack.pop()
                depth = max(depth, k)
                if min(coeff.values()) >= 0:
                    continue
                z = tuple((lo+hi)/2 for lo,hi in box)
                n = self.chart(sign,z)
                if self.cost(n)-sum(a*b for a,b in zip(y,self.column(n))) < -eps/2:
                    return n, None, None
                axis = k % len(box)
                left, right = {}, {}
                for idx in indices:
                    if idx[axis]:
                        continue
                    keys = [idx[:axis]+(j,)+idx[axis+1:] for j in range(degrees[axis]+1)]
                    row = [coeff[i] for i in keys]
                    for j in range(len(keys)):
                        left[keys[j]], right[keys[-1-j]] = row[0], row[-1]
                        row = [(a+b)/2 for a,b in zip(row,row[1:])]
                lo, hi = box[axis]
                for child, interval in ((right,(z[axis],hi)), (left,(lo,z[axis]))):
                    stack.append((child, box[:axis]+(interval,)+box[axis+1:], k+1))
        return None, -eps, {"kind":"bernstein", "max_depth":depth}
