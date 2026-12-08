"""Exact Gaussian-rational linear algebra for the grid programme (node co-grid).

Question: the certified parts of `grid.py` (exact mean of the returned ensemble, exact positivity
of the matrices that bound lambda_min, the spread of a witness and the spread of a polynomial cost)
need exact arithmetic over the Gaussian rationals Q[i].  This module supplies it with Python's
`fractions.Fraction`: a number is a `QI(re, im)`, a matrix a list of lists of `QI`.

Every float is a binary rational, so `QI.of(x)` converts a float or complex float exactly.

Checks: test/co-grid/test_qexact.py (positive-definiteness against numpy eigenvalues on random
rational matrices; LDL reconstruction exact; column-space basis of rank-deficient matrices).
Command: bin/light -- .venv/bin/pytest test/co-grid/test_qexact.py
"""
from __future__ import annotations

from fractions import Fraction
from numbers import Rational


class QI:
    """A Gaussian rational re + i*im with Fraction parts."""

    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re = re if isinstance(re, Fraction) else Fraction(re)
        self.im = im if isinstance(im, Fraction) else Fraction(im)

    @staticmethod
    def of(x) -> "QI":
        """Exact conversion of int, Fraction, float, complex (binary rationals) or QI."""
        if isinstance(x, QI):
            return x
        if isinstance(x, (int, Rational)):
            return QI(Fraction(x), Fraction(0))
        if isinstance(x, float):
            return QI(Fraction(x), Fraction(0))
        if isinstance(x, complex):
            return QI(Fraction(x.real), Fraction(x.imag))
        # numpy scalars
        try:
            c = complex(x)
        except TypeError as exc:  # pragma: no cover
            raise TypeError(f"cannot convert {type(x)} to QI") from exc
        return QI(Fraction(c.real), Fraction(c.imag))

    def __add__(self, o):
        o = QI.of(o)
        return QI(self.re + o.re, self.im + o.im)

    __radd__ = __add__

    def __sub__(self, o):
        o = QI.of(o)
        return QI(self.re - o.re, self.im - o.im)

    def __rsub__(self, o):
        return QI.of(o) - self

    def __neg__(self):
        return QI(-self.re, -self.im)

    def __mul__(self, o):
        o = QI.of(o)
        return QI(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = QI.of(o)
        n = o.re * o.re + o.im * o.im
        if n == 0:
            raise ZeroDivisionError("QI division by zero")
        return QI((self.re * o.re + self.im * o.im) / n, (self.im * o.re - self.re * o.im) / n)

    def conj(self):
        return QI(self.re, -self.im)

    def abs2(self) -> Fraction:
        return self.re * self.re + self.im * self.im

    def is_zero(self) -> bool:
        return self.re == 0 and self.im == 0

    def __eq__(self, o):
        o = QI.of(o)
        return self.re == o.re and self.im == o.im

    def __hash__(self):
        return hash((self.re, self.im))

    def __complex__(self):
        return complex(float(self.re), float(self.im))

    def __repr__(self):
        return f"QI({self.re}, {self.im})"


ZERO = QI(0, 0)
ONE = QI(1, 0)

# ---------------------------------------------------------------- matrices (lists of lists of QI)


def qmat(a) -> list:
    """Exact copy of a numpy array / nested list as a list of lists of QI."""
    return [[QI.of(x) for x in row] for row in a]


def qvec(a) -> list:
    return [QI.of(x) for x in a]


def zeros(n, m) -> list:
    return [[ZERO for _ in range(m)] for _ in range(n)]


def eye(n) -> list:
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def adj(a) -> list:
    return [[a[j][i].conj() for j in range(len(a))] for i in range(len(a[0]))]


def matmul(a, b) -> list:
    n, m, p = len(a), len(b), len(b[0])
    out = []
    for i in range(n):
        row = []
        ai = a[i]
        for j in range(p):
            s = ZERO
            for k in range(m):
                if not ai[k].is_zero():
                    s = s + ai[k] * b[k][j]
            row.append(s)
        out.append(row)
    return out


def matadd(a, b, cb=1) -> list:
    cb = QI.of(cb)
    return [[a[i][j] + cb * b[i][j] for j in range(len(a[0]))] for i in range(len(a))]


def scal(c, a) -> list:
    c = QI.of(c)
    return [[c * x for x in row] for row in a]


def trace(a) -> QI:
    s = ZERO
    for i in range(len(a)):
        s = s + a[i][i]
    return s


def outer(u, v) -> list:
    """|u><v| as a matrix: entries u_i conj(v_j)."""
    return [[ui * vj.conj() for vj in v] for ui in u]


def inner(u, v) -> QI:
    """<u, v> = sum conj(u_i) v_i."""
    s = ZERO
    for a, b in zip(u, v):
        s = s + a.conj() * b
    return s


def matvec(a, v) -> list:
    return [sum((a[i][k] * v[k] for k in range(len(v))), ZERO) for i in range(len(a))]


def herm_part(a) -> list:
    """(A + A^dagger)/2, exactly."""
    half = QI(Fraction(1, 2))
    n = len(a)
    return [[half * (a[i][j] + a[j][i].conj()) for j in range(n)] for i in range(n)]


def is_hermitian(a) -> bool:
    n = len(a)
    return all(a[i][j] == a[j][i].conj() for i in range(n) for j in range(n))


def kron(a, b) -> list:
    n, m = len(a), len(a[0])
    p, q = len(b), len(b[0])
    out = zeros(n * p, m * q)
    for i in range(n):
        for j in range(m):
            if a[i][j].is_zero():
                continue
            for k in range(p):
                for l in range(q):
                    out[i * p + k][j * q + l] = a[i][j] * b[k][l]
    return out


def to_complex(a):
    import numpy as np

    return np.array([[complex(x) for x in row] for row in a], dtype=complex)


# ---------------------------------------------------------------- LDL and positivity


def ldl(a):
    """Exact LDL^dagger factorisation of a Hermitian matrix without pivoting.

    Returns (L, D, ok): L unit lower triangular (list of lists of QI), D a list of Fraction
    pivots.  ok is True when every pivot is > 0, i.e. A is positive definite (Sylvester's law of
    inertia).  Stops at the first nonpositive pivot (ok False, L, D partial).
    """
    n = len(a)
    if not is_hermitian(a):
        raise ValueError("ldl: matrix is not exactly Hermitian")
    L = eye(n)
    D: list[Fraction] = []
    # work on a copy of the Schur complements
    s = [row[:] for row in a]
    for k in range(n):
        piv = s[k][k].re
        if piv <= 0:
            return L, D, False
        D.append(piv)
        for i in range(k + 1, n):
            L[i][k] = s[i][k] / QI(piv)
        for i in range(k + 1, n):
            lik = L[i][k]
            if lik.is_zero():
                continue
            for j in range(k + 1, i + 1):
                # s_ij -= L_ik * piv * conj(L_jk)
                s[i][j] = s[i][j] - lik * QI(piv) * L[j][k].conj()
                if j != i:
                    s[j][i] = s[i][j].conj()
            s[i][i] = QI(s[i][i].re, Fraction(0))
    return L, D, True


def is_pos_def(a) -> bool:
    """Exact test that a Hermitian Gaussian-rational matrix is positive definite."""
    return ldl(a)[2]


# ---------------------------------------------------------------- column space


def column_basis(a):
    """Exact basis of the column space of A: the pivot columns found by Gaussian elimination.

    Returns (pivots, basis) with basis the list of pivot columns of A (as column vectors).
    """
    n, m = len(a), len(a[0])
    s = [row[:] for row in a]
    pivots = []
    row = 0
    for col in range(m):
        p = None
        for i in range(row, n):
            if not s[i][col].is_zero():
                p = i
                break
        if p is None:
            continue
        s[row], s[p] = s[p], s[row]
        for i in range(n):
            if i != row and not s[i][col].is_zero():
                f = s[i][col] / s[row][col]
                s[i] = [s[i][j] - f * s[row][j] for j in range(m)]
        pivots.append(col)
        row += 1
        if row == n:
            break
    basis = [[a[i][c] for i in range(n)] for c in pivots]
    return pivots, basis


def gram_schmidt(cols):
    """Exact Gram-Schmidt without normalisation: orthogonal Gaussian-rational vectors."""
    out = []
    for v in cols:
        w = v[:]
        for u in out:
            c = inner(u, w) / inner(u, u)
            w = [wi - c * ui for wi, ui in zip(w, u)]
        out.append(w)
    return out


# ---------------------------------------------------------------- rational bounds


def frac_floor_float(q: Fraction) -> float:
    """Largest float <= q."""
    import math

    f = float(q)
    if Fraction(f) > q:
        f = math.nextafter(f, -math.inf)
    return f


def frac_ceil_float(q: Fraction) -> float:
    """Smallest float >= q."""
    import math

    f = float(q)
    if Fraction(f) < q:
        f = math.nextafter(f, math.inf)
    return f


def sqrt_upper(q: Fraction) -> Fraction:
    """A rational s >= sqrt(q), within about 1e-15 relative."""
    import math

    if q < 0:
        raise ValueError("sqrt_upper of a negative number")
    if q == 0:
        return Fraction(0)
    s = Fraction(math.sqrt(float(q)))
    while s * s < q:
        s = s * (1 + Fraction(1, 2**50))
    return s


def sqrt_lower(q: Fraction) -> Fraction:
    """A rational s <= sqrt(q), s >= 0."""
    import math

    if q <= 0:
        return Fraction(0)
    s = Fraction(math.sqrt(float(q)))
    while s * s > q:
        s = s * (1 - Fraction(1, 2**50))
    return s
