"""Which diagonals determine a real boson mixture, its marginal and its energy?
How do the quadratic formula and five specified costs compare with the finite levels?
From the repository root: bin/light -- .venv/bin/python -I test/rebit/rb-bosons/check_rb_bosons.py
"""
from csv import DictReader
from fractions import Fraction
from itertools import product
import json
from math import comb, log2, sqrt
from pathlib import Path
import subprocess

import clarabel
import numpy as np
from scipy import sparse
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq, linprog
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "runs/rebit/rb-bosons"
COMMAND = "bin/light -- .venv/bin/python -I test/rebit/rb-bosons/check_rb_bosons.py"
META = dict(command=COMMAND, script=str(Path(__file__).resolve().relative_to(ROOT)),
            commit=subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip(),
            seed=None)
TOL = 8e-7
FULL = {2, 3, 4, 5, 6, 7, 8, 12, 16}
LARGE = (9, 10, 11, 20, 24, 32, 48)
SAMPLE = {(0., 0), (.4, 0), (.6, 5), (.8, 12), (.95, 17), (.99, 7), (1., 5)}


def write(name, obj):
    path = OUT / name
    document = json.dumps({**META, **obj}, indent=1, allow_nan=False) + "\n"
    if path.exists():
        # Keep the generating commit when a rerun reproduces the same data.
        previous = json.loads(path.read_text())
        if previous.get("commit"):
            previous["commit"] = META["commit"]
            if previous == json.loads(document):
                return
    path.write_text(document)


def binomial(n, j):
    return comb(n, j) if 0 <= j <= n else 0


def matrix_tex(rows):
    return r"\begin{pmatrix}" + r"\\".join("&".join(row) for row in rows) + r"\end{pmatrix}"


def check_optimal_lift():
    # A quartic with two deliberately prescribed, distinct contact orbitals.
    # In observable G-coordinates lift qq* by shifting both indices by the
    # tail population. Verify the complete polynomial identity on each band.
    w = sp.Symbol("w")
    expr = (w-1)*(w-sp.I)*(1+(1+2*sp.I)*w**2)
    q = sp.Matrix([sp.expand(expr).coeff(w,d) for d in range(5)])
    bins = {}
    for n in range(4,9):
        gram = sp.zeros(n+1)
        for t in range(n-3):
            block = sp.zeros(n+1,1)
            block[t:t+5,0] = q
            gram += sp.Rational(comb(n-4,t),2**(n-4)) * (block*block.H)
        for d in range(n+1):
            band = sum(gram[j+d,j] for j in range(n-d+1))
            coefficient = sp.expand(expr*sp.conjugate(expr).subs(sp.conjugate(w),1/w)).coeff(w,d)
            assert sp.simplify(band-coefficient) == 0
        for atom in (1,sp.I):
            column = sp.Matrix([sp.conjugate(atom)**j for j in range(n+1)])
            assert (gram*column).applyfunc(sp.simplify) == sp.zeros(n+1,1)
        bins[n] = int(gram.rank())
    # Independently compress the physical Z Z + (1-s^2)Y Y, shifted by
    # its affine field, to the three computational symmetric occupations.
    root2 = sp.sqrt(2)
    sym = sp.Matrix([[1,0,0],[0,1/root2,0],[0,1/root2,0],[0,0,1]])
    pauli_z, pauli_y = sp.diag(1,-1), sp.Matrix([[0,-sp.I],[sp.I,0]])
    tensor = sp.kronecker_product
    s = sp.Symbol("s",real=True)
    physical = tensor(pauli_z,pauli_z) + (1-s*s)*tensor(pauli_y,pauli_y)
    field = s*(tensor(pauli_z,sp.eye(2))+tensor(sp.eye(2),pauli_z))-s*s*sp.eye(4)
    factor = sp.Matrix([1-s,0,-1-s])
    assert (sym.T*(physical-field)*sym-factor*factor.T).applyfunc(sp.simplify) == sp.zeros(3)
    return dict(quartic_factors=["w-1","w-i","1+(1+2i)w^2"], contacts=["1","i"],
                ranks_by_N=bins, square_shifted_factor=["1-s","0","-(1+s)"])


def exact_checks():
    matrices = {}
    counts = {}
    for n in range(1, 9):
        counts[n] = 0
        # Trace over actual bit strings; a matrix unit between words with
        # p and q plus signs contributes G[p+t,q+t]/2**n before symmetrising.
        for k in range(1, n + 1):
            tails = list(product((0, 1), repeat=n - k))
            for p in range(k + 1):
                for q in range(k + 1):
                    observed = {}
                    for tail in tails:
                        a, b = p + sum(tail), q + sum(tail)
                        observed[a, b] = observed.get((a, b), 0) + 1
                    expected = {(p + t, q + t): comb(n - k, t) for t in range(n - k + 1)}
                    assert observed == expected and all(b - a == q - p for a, b in observed)
                    counts[n] += 1
        # Exact diagonal normalisation and Y expectation from retaining one
        # circular bit. The off-diagonal uses the same tail on both sides.
        for j in range(n+1):
            probability = Fraction(comb(n,j),2**n)
            low = Fraction(binomial(n-1,j),2**n)
            high = Fraction(binomial(n-1,j-1),2**n)
            assert high+low == probability
            assert high-low == Fraction(2*j-n,n)*probability
        # Direct word action of A=Z+iX on each ordered subset of slots.
        # In circular modes it changes only all-minus to all-plus.
        for d in range(1,n+1):
            counts_by_j = [0]*(n-d+1)
            for word in range(1 << n):
                for subset in range(1 << n):
                    if subset.bit_count() == d and not (word & subset):
                        assert (word | subset).bit_count() - word.bit_count() == d
                        counts_by_j[word.bit_count()] += 1
            assert counts_by_j == [comb(n,d)*comb(n-d,j) for j in range(n-d+1)]
        if n == 1:
            continue
        balanced = sorted({n // 2, (n + 1) // 2})
        g = [[Fraction(0) for _ in range(n + 1)] for _ in range(n + 1)]
        for b in balanced:
            # Overlap with a circular-basis word of occupation j: count
            # minus signs from its intersection with the b ones in a Z word.
            vector = []
            for j in range(n + 1):
                word_sum = sum((-1) ** (s & ((1 << j) - 1)).bit_count()
                               for s in range(1 << n) if s.bit_count() == b)
                vector.append(Fraction(word_sum, comb(n, b)))
            for j in range(n + 1):
                expected = sum((-1)**i * binomial(b, i) * binomial(n-b, j-i) for i in range(j+1))
                assert vector[j] == Fraction(expected, comb(n, j))
                for l in range(n + 1):
                    g[j][l] += Fraction(comb(n, b), len(balanced)) * vector[j] * vector[l]
        for j in range(n + 1):
            for l in range(n + 1):
                zero = (j % 2 or l % 2) if n % 2 == 0 else (j-l) % 2
                assert (g[j][l] == 0) == bool(zero)
        assert sum(comb(n, j)*g[j][j] for j in range(n+1)) == 2**n
        # Compress to two particles and contract Z (mode swap) on both.
        energy = sum(Fraction(comb(n-2,t),2**n) * (g[t][t+2] + g[t+2][t] + 2*g[t+1][t+1])
                     for t in range(n-1))
        assert energy == Fraction(-1, n if n % 2 else n-1)
        # At m=0 the tuned operator is I-X X. The flipped pair stays in
        # this occupation exactly when its two bits differ.
        flipped = []
        for b in balanced:
            words = [word for word in range(1 << n) if word.bit_count() == b]
            flipped.append(Fraction(sum((word ^ 3).bit_count() == b for word in words),len(words)))
        tuned = 1-sum(flipped)/len(balanced)
        assert tuned == (Fraction(n-1,2*n) if n % 2 else Fraction(n-2,2*(n-1)))
        if n <= 4:
            gamma = []
            for j in range(n+1):
                row = []
                for l in range(n+1):
                    factor = sp.sqrt(comb(n,j)*comb(n,l))
                    moment = "" if j == l else "c_{" + str(l-j) + "}"
                    row.append(("" if factor == 1 and moment else sp.latex(factor)) + moment)
                gamma.append(row)
            gtex = [[sp.latex(sp.Rational(v.numerator, v.denominator)) for v in row] for row in g]
            matrices[n] = dict(gamma_factor=f"1/{2**n}", gamma_numerator=gamma,
                               gamma_latex=matrix_tex(gamma), checkerboard=[[str(v) for v in row] for row in g],
                               checkerboard_latex=matrix_tex(gtex), energy=str(energy), tuned_energy_of_balanced_state=str(tuned),
                               roof_moments=[(1,0,-1,0)[j % 4] for j in range(n+1)])
    return dict(status="exact arithmetic", matrices=matrices, reduced_matrix_units_by_N=counts,
                optimal_lift=check_optimal_lift())


def collective(n):
    j = np.arange(n+1, dtype=float)
    z = np.diag(1 - 2*j/n)
    a = np.sqrt((j[:-1]+1)*(n-j[:-1])) / n
    x = np.diag(a, 1) + np.diag(a, -1)
    return z, x


def energy(n, cost, z, x):
    if cost == "sq":
        return np.diag((n*z.diagonal()**2 - 1)/(n-1))
    if cost == "ent":
        counts = [binomial(n,j)-binomial(n,j-1) for j in range(n//2+1)]
        cumulative = np.cumsum([v*log2(v) for v in counts])
        return np.diag([cumulative[min(j,n-j)]/(n*comb(n,j)) for j in range(n+1)])
    coeffs = {"c3": {3:1}, "c4": {4:1}, "q4": {1:.1, 2:.4-.3j, 3:.5+.2j, 4:.6-.25j}}[cost]
    if n < max(coeffs):
        raise ValueError("the polynomial degree exceeds the particle number")
    # (Z+iX)^2=0 on one slot. Powers of the collective sum retain exactly
    # the ordered distinct-slot terms of the harmonic extension.
    b = n*(z+1j*x)
    term = np.eye(n+1)
    out = np.zeros_like(z)
    for k in range(1,max(coeffs)+1):
        term = (term @ b)/(n-k+1)
        out += (coeffs.get(k, 0)*term).real
    return (out+out.T)/2


class Level:
    """Three real dual variables; independent primal and dual residual brackets."""
    def __init__(self, h, z, x):
        self.h, self.z, self.x = h, z, x
        size = len(h)
        # Clarabel packs the upper triangle column by column; multiply its
        # off-diagonal entries by sqrt(2) to preserve the trace product.
        self.col, self.row = np.tril_indices(size)
        self.scale = np.where(self.col == self.row, 1., sqrt(2))
        def pack(a):
            return a[self.row,self.col]*self.scale
        a = sparse.csc_matrix(np.column_stack([pack(y) for y in (np.eye(size), z, x)]))
        settings = clarabel.DefaultSettings()
        settings.verbose = False
        settings.max_threads = 1
        settings.chordal_decomposition_enable = False
        settings.presolve_enable = False
        settings.tol_gap_abs = settings.tol_gap_rel = settings.tol_feas = 1e-10
        self.solver = clarabel.DefaultSolver(sparse.csc_matrix((3,3)), np.array([-1.,0.,0.]), a,
                    pack(h), [clarabel.PSDTriangleConeT(size)], settings)
        self.highest = np.linalg.eigvalsh(h)[-1]

    def at(self, z0, x0, rim=False):
        radius = np.hypot(z0,x0)
        if radius > 1+1e-12:
            raise ValueError("mean outside the rebit disc")
        if rim:
            theta = np.arctan2(x0,z0)
            n = len(self.h)-1
            psi = np.array([sqrt(comb(n,j))*np.cos(theta/2)**(n-j)*np.sin(theta/2)**j for j in range(n+1)])
            ans = float(psi @ self.h @ psi)
            return ans, ans
        target = np.array([z0,x0])
        def solve(point):
            self.solver.update(q=-np.r_[1.,point])
            sol = self.solver.solve()
            _, u, v = sol.x
            lower = np.linalg.eigvalsh(self.h-u*self.z-v*self.x)[0] + u*z0+v*x0
            state = np.empty_like(self.h)
            state[self.row,self.col] = state[self.col,self.row] = np.asarray(sol.z)/self.scale
            p, vec = np.linalg.eigh(state)
            p = np.maximum(0,p)
            state = (vec * (p/p.sum())) @ vec.T
            mean = np.array([(state*self.z).sum(),(state*self.x).sum()])
            return lower, mean, (state*self.h).sum()

        def restored(mean,value):
            # An admixture of weight alpha suffices to restore the mean.
            # Its energy is bounded by the largest eigenvalue.
            err = np.linalg.norm(mean-target)
            alpha = err/(1-radius+err)
            return (1-alpha)*value+alpha*self.highest

        lo, mean, value = solve(target)
        hi = restored(mean,value)
        if hi-lo > 1e-7:
            # At a nearly pure target, pulling the mean back from the rim
            # can overestimate the energy. Neighbouring SDP states surround
            # the target and furnish a sharper feasible convex combination.
            means, values = [mean], [value]
            delta = min((1-radius)/4, 1e-4)
            for direction in ((1,0),(-1,0),(0,1),(0,-1)):
                lower, mean_i, value_i = solve(target+delta*np.array(direction))
                lo = max(lo,lower)
                means.append(mean_i)
                values.append(value_i)
            centered = (np.array(means)-target)/delta
            lp = linprog(values,A_eq=np.vstack((np.ones(len(means)),centered.T)),b_eq=[1.,0.,0.],
                         bounds=(0,None),method="highs")
            if lp.success:
                weights = np.maximum(lp.x,0)
                weights /= weights.sum()
                hi = min(hi,restored(weights @ np.array(means),weights @ values))
        if not (hi+1e-11 >= lo and hi-lo < TOL):
            raise ArithmeticError((len(self.h)-1,z0,x0,lo,hi))
        return float(lo), float(max(lo,hi))


def square_formula(n,z,x):
    """Piecewise spectral formula, independently of the SDP."""
    x = abs(x)
    if abs(z*z+x*x-1) < 1e-13:
        return z*z, "rim"
    occ = n*(1-z)/2
    j = min(n-1,int(np.floor(occ)))
    d = occ-j
    axis, transverse = collective(n)
    s = axis.diagonal()
    off = transverse.diagonal(1)
    h = (n*s**2-1)/(n-1)
    if x <= 2*off[j]*sqrt(max(0,d*(1-d)))+1e-13:
        return (1-d)*h[j]+d*h[j+1], "adjacent"
    if n == 2:
        u = (z*z+x*x)/(1+sqrt(max(0,1-z*z-x*x)))
        return u+z*z/u-1, "two"
    def compute(field):
        a,b = field
        e, vectors = eigh_tridiagonal(h-a*s,-b*off,select="i",select_range=(0,0))
        v = vectors[:,0]
        return e[0], np.array([s @ (v*v), 2*off @ (v[:-1]*v[1:])])
    def longitudinal(t):
        span = 2.
        while compute((-span,t))[1][0] > z or compute((span,t))[1][0] < z:
            span *= 2
        return brentq(lambda a: compute((a,t))[1][0]-z,-span,span,xtol=1e-14)
    def transverse_mean(t):
        return compute((longitudinal(t),t))[1][1]
    end = 1.
    while transverse_mean(end) < x:
        end *= 2
    b = brentq(lambda t: transverse_mean(t)-x,1e-9,end,xtol=1e-14)
    a = longitudinal(b)
    e, means = compute((a,b))
    assert np.max(np.abs(means-(z,x))) < 1e-8
    if n <= 8:
        # Differentiate the printed determinant recurrence in (e,a,b).
        prev, cur = 1., h[0]-a*s[0]-e
        dprev, dcur = np.zeros(3), np.array([-1.,-s[0],0.])
        for i in range(1,n+1):
            t = h[i]-a*s[i]-e
            weight = b*b*off[i-1]**2
            dnext = (t*dcur + cur*np.array([-1.,-s[i],0.])
                     - weight*dprev - prev*np.array([0.,0.,2*b*off[i-1]**2]))
            prev, cur = cur, t*cur-weight*prev
            dprev, dcur = dcur, dnext
        assert abs(cur/dcur[0]) < 1e-8
        assert np.max(np.abs(dcur[1:]/dcur[0]-(z,x))) < 1e-7
    return e+a*z+b*x, "simple root"


def binary_entropy(p):
    if p <= 0 or p >= 1:
        return 0.
    return -p*log2(p)-(1-p)*log2(1-p)


def entropy_gap_bound(n):
    kappa = sqrt(1+2/n)
    eta = (1-1/kappa)/2
    return (log2((n+1)*(n//2+1))/n + binary_entropy(eta)
            + 2*eta/np.log(2))


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    write("exact.json", exact_checks())
    with (ROOT/"runs/rebit/core/roof.csv").open() as stream:
        table = list(DictReader(stream))
    costs = {"sq":2, "c3":3, "c4":4, "q4":4, "ent":2}
    rows, quadratic = [], []
    for n in sorted(FULL | set(LARGE)):
        z, x = collective(n)
        for cost, k in costs.items():
            if k > n:
                continue
            h = energy(n,cost,z,x)
            solver = Level(h,z,x)
            if cost == "ent":
                bell, _ = solver.at(0.,1.,True)
                assert 1-bell >= log2(n//2+1)/(2*n)-1e-12
            if cost == "sq":
                try:
                    solver.at(1.1,0.)
                except ValueError:
                    pass
                else:
                    raise AssertionError("mean outside the disc accepted")
            for row in table:
                r, j = float(row["r"]), int(row["j"])
                if row["cost"] != cost or (n not in FULL and (r,j) not in SAMPLE):
                    continue
                a,b,roof = map(float,(row["re_m"],row["im_m"],row["roof"]))
                lo,hi = solver.at(a,b,r == 1)
                assert lo <= roof + 2e-7, (cost,n,r,j,lo,roof)
                if cost == "ent":
                    assert hi >= roof-entropy_gap_bound(n)-2e-7
                    if n == 3 and abs(a) < 1e-13:
                        u = abs(b)
                        known = (1+u-sqrt(max(0,(1-u)*(1+3*u))))/12
                        assert lo-2e-8 <= known <= hi+2e-8
                if cost == "sq":
                    assert hi >= roof-(1-a*a)/(n-1)-2e-7
                    if n == 2 or (r,j) in SAMPLE:
                        val, branch = square_formula(n,a,b)
                        assert lo-2e-9 <= val <= hi+2e-9, (n,r,j,val,lo,hi)
                        quadratic.append(dict(N=n,r=r,j=j,branch=branch,formula=val,low=lo,high=hi))
                rows.append(dict(cost=cost,N=n,r=r,j=j,level=(lo+hi)/2,low=lo,high=hi,
                                 roof=roof,roof_err=float(row["err_est"]),gap=roof-(lo+hi)/2))
    # Compare consecutive sampled levels at shared points. For entropy the
    # accepted joining inequality gives monotonicity on integer multiples.
    seen = {}
    for row in rows:
        key = (row["cost"],row["r"],row["j"])
        for earlier in seen.setdefault(key,[]):
            if key[0] != "ent" or row["N"] % earlier["N"] == 0:
                assert row["high"]+2e-8 >= earlier["low"], (earlier,row)
        seen[key].append(row)
    for cost in costs:
        assert any(row["cost"] == cost and row["N"] == max(LARGE) for row in rows)
    # A rotated, rescaled square with an affine term, including both sine
    # coefficients and arbitrary first moments, exercises the full quadratic.
    for n in (2,3,4,8):
        z,x = collective(n)
        phi = .38
        spin = np.cos(phi)*z+np.sin(phi)*x
        h = (n*spin@spin-np.eye(n+1))/(n-1)
        solver = Level(.27*np.eye(n+1)+.19*z-.31*x+1.6*h,z,x)
        for a,b in ((0,0),(.35,-.2),(0,.75),(.8,.4)):
            expected, branch = square_formula(n,a*np.cos(phi)+b*np.sin(phi),b*np.cos(phi)-a*np.sin(phi))
            expected = .27+.19*a-.31*b+1.6*expected
            lo,hi = solver.at(a,b)
            assert lo-2e-9 <= expected <= hi+2e-9
            quadratic.append(dict(N=n,z=a,x=b,rotation=phi,formula=expected,branch=branch,low=lo,high=hi))
    width = max(r["high"]-r["low"] for r in rows)
    for bad in (("c3",2),("c4",3),("q4",3)):
        try:
            energy(bad[1],bad[0],*collective(bad[1]))
        except ValueError:
            pass
        else:
            raise AssertionError("under-degree lift accepted")
    example = [dict(cost=r["cost"],N=r["N"],gap=r["gap"]) for r in rows
               if r["r"] == .6 and r["j"] == 5 and r["N"] in (4,8,16,32,48)]
    write("levels.json",dict(status="numerical",roof_table="runs/rebit/core/roof.csv",
          lifts={"sq":"Z squared on two distinct sites", "c3":"harmonic","c4":"harmonic",
                 "q4":"harmonic", "ent":"logical Schur yield in bits"},
          full_grid_levels=sorted(FULL), other_levels=list(LARGE), sample=sorted(SAMPLE),
          tolerance=TOL, maximum_bracket_width=width, example_gaps=example, levels=rows))
    write("quadratic.json",dict(status="numerical", comparison="square formula against the full matrix SDP",
          samples=quadratic, maximum_midpoint_error=max(abs(r["formula"]-(r["low"]+r["high"])/2) for r in quadratic)))
    print(f"{len(rows)} level/roof comparisons; maximum numerical bracket width {width:.3g}; "
          f"{len(quadratic)} independent quadratic checks.")


if __name__ == "__main__":
    main()
