"""Do the proposed quartic roof bracket and five-boson lower bound hold exactly?
Command from the repository root: bin/light -- .venv/bin/python -B src/qubit/moments/certificate.py
"""
import hashlib
import json
from itertools import product
from math import comb
from pathlib import Path

import sympy as sp


RUN = Path(__file__).resolve().parents[3] / "runs/qubit/qb-moments"
C = sp.sqrt(105)/21
S, T = sp.symbols("S T")  # formal conjugate(t), t
U = S*T
P1 = U - sp.Rational(3, 7) + C*T**3
P2 = 1 - 3*U + U**2
NUMERATOR = P1 * P1.xreplace({S: T, T: S}) + P2**2


def word_symbol(poly, n):
    """Coefficients of the condensate numerator, acting on word entries H."""
    coefficients = sp.Poly(poly, S, T)
    assert max(coefficients.degree(S), coefficients.degree(T)) <= n
    return sp.Matrix(n + 1, n + 1, lambda i, j: coefficients.coeff_monomial(S**i*T**j))


def decimal_string(number, places, rounding):
    scale = 10**places
    numerator = int(rounding(number*scale))
    sign = "-" if numerator < 0 else ""
    whole, frac = divmod(abs(numerator), scale)
    return f"{sign}{whole}.{frac:0{places}d}"


def roof_bracket(witness):
    a, b, s1, s2 = [sp.Rational(v, witness["denominator"]) for v in
                    (witness["intercept"], witness["slope"], *witness["latitudes"])]
    s = sp.Symbol("s", real=True)
    u = 21*s**2/5
    z = (1-u)/(1+u)
    numerator = (u*(1+s) - sp.Rational(3, 7))**2 + (1-3*u+u**2)**2
    gap = sp.Poly(numerator - a*(1+u)**4 - b*(1-u)*(1+u)**3, s)
    assert gap.degree() == 8 and gap.LC() > 0 and gap.eval(0) > 0
    chain = gap.sturm()
    right = [int(sp.sign(p.LC())) for p in chain]
    left = [sign * (-1)**p.degree() for sign, p in zip(right, chain)]
    changes = [sum(x != y for x, y in zip(signs, signs[1:])) for signs in (left, right)]
    roots = changes[0] - changes[1]
    assert roots == 0
    z1, z2 = [z.subs(s, t) for t in (s1, s2)]
    assert z1 > 0 > z2
    weight = -z2/(z1-z2)
    f = numerator/(1+u)**4
    upper = weight*f.subs(s, s1) + (1-weight)*f.subs(s, s2)
    assert 0 < a < upper and upper-a < sp.Rational(1, 10**14)
    return dict(lower=str(a), upper=str(upper), north_weight=str(weight),
                supporting_slope=str(b), signed_parameters=[str(s1), str(s2)],
                sturm_variations=changes, positive_gap_real_root_count=int(roots),
                outward_decimal=[decimal_string(a, 15, sp.floor), decimal_string(upper, 15, sp.ceiling)])


def tura_list():
    n = 4
    # Raw word entries, Eq. (105) divided by the two occupation factors.
    h = sp.diag(7, 3, 2, 3, 7)/50
    h[1, 4] = h[4, 1] = -sp.sqrt(sp.Rational(15, 7))/50
    assert sum(comb(n, i)*h[i, i] for i in range(n+1)) == 1
    assert sp.trace(h * word_symbol(NUMERATOR, 4)) == 0
    ranks = []
    kernel_vectors = [None, {(1, 1): 1, (0, 0): -sp.Rational(3, 7), (0, 3): C},
                      {(0, 0): 1, (1, 1): -3, (2, 2): 1}]
    for k in range(3):
        pairs = list(product(range(k+1), range(n-k+1)))
        block = sp.Matrix([[h[s+j, i+t] for s, t in pairs] for i, j in pairs])
        # Every eigenvalue is real; det(lambda I + block) cannot vanish at positive lambda.
        coeffs = (-block).charpoly().all_coeffs()
        assert all(q.is_Rational and q >= 0 for q in coeffs)
        ranks.append(block.rank())
        if k:
            vector = sp.Matrix([kernel_vectors[k].get(pair, 0) for pair in pairs])
            assert block*vector == sp.zeros(len(pairs), 1)
    u = sp.Symbol("u")
    common = sp.gcd(3*(7*u-3)**2-35*u**3, u**2-3*u+1)
    assert common == 1
    # w=x-iy=2 conjugate(t)/(1+u). For k>0 both real and imaginary parts are recorded.
    moments = {}
    for k in range(5):
        row = []
        for j in range(5-k):
            poly = (2*S)**k * (1-U)**j * (1+U)**(4-k-j)
            row.append(str(sp.simplify(sp.trace(h*word_symbol(poly, 4)))))
        moments[str(k)] = row
    z1, z2, z3, z4 = map(sp.sympify, moments["0"][1:])
    w3, w3z = map(sp.sympify, moments["3"])
    assert z1 == z3 == 0 and z2 == sp.Rational(1, 5) and z4 == z2**2
    south = sp.expand(w3 - sp.sqrt(5)*w3z)
    excess = sp.simplify(south**2 - (1-z2)**3)
    assert positive_surd(excess, 5)
    return dict(word_matrix=[[str(v) for v in h.row(i)] for i in range(5)],
                moments_wk_zj=moments, cut_ranks=ranks, cost="0", gcd=str(common),
                south_squared_excess=str(excess))


def positive_surd(value, radicand):
    """Compare a+b*sqrt(d) with zero by rational arithmetic alone."""
    root = sp.sqrt(radicand)
    value = sp.expand(value)
    b = value.coeff(root)
    a = value - b*root
    assert a.is_Rational and b.is_Rational
    if b == 0:
        return a > 0
    if a == 0 or (a > 0) == (b > 0):
        return b > 0
    return a*a > radicand*b*b if a > 0 else radicand*b*b > a*a


def positive_definite(matrix):
    # Sylvester's criterion, exact in Q(sqrt(105)).
    return all(positive_surd(matrix[:i, :i].det(), 105) for i in range(1, matrix.rows + 1))


def five_particle_bound(witness):
    n = 5
    denominator = witness["denominator"]
    a, b = [sp.Rational(witness[key], denominator) for key in ("intercept", "slope")]
    # Numerator in the unnormalised occupation basis. Subtract the plane a+b z.
    residual = word_symbol((1+U)*NUMERATOR - a*(1+U)**5 - b*(1-U)*(1+U)**4, n)
    block_sizes = []
    for k, blocks in enumerate(witness["cut_blocks"], 1):
        pairs = list(product(range(k+1), range(n-k+1)))
        for residue, entries in enumerate(blocks):
            group = [(i, j) for i, j in pairs if (j-i) % 3 == residue]
            gram = sp.Matrix(entries)/denominator
            assert gram.shape == (len(group), len(group)) and gram == gram.T and positive_definite(gram)
            block_sizes.append(len(group))
            for p, (i, j) in enumerate(group):
                for q, (s, t) in enumerate(group):
                    residual[s+j, i+t] -= gram[p, q]
    # The remainder is the cost paid by the untransposed positive word matrix.
    assert residual == residual.T
    assert all(residual[i, j] == 0 for i, j in product(range(n+1), repeat=2) if (i-j) % 3)
    for residue in range(3):
        indices = list(range(residue, n+1, 3))
        assert positive_definite(residual.extract(indices, indices))
    return dict(lower=str(a), lower_decimal=decimal_string(a, 12, sp.floor),
                slope=str(b), positive_cut_block_sizes=block_sizes)


def main():
    data = json.loads((RUN / "levels.json").read_text())
    out = dict(question=__doc__.splitlines()[0], command=__doc__.splitlines()[1],
               source_revision=data["revision"], sympy=sp.__version__,
               levels_sha256=hashlib.sha256((RUN / "levels.json").read_bytes()).hexdigest(),
               checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               tura=tura_list(), roof=roof_bracket(data["roof_witness"]),
               level_five=five_particle_bound(data["five_particle_witness"]))
    (RUN / "exact.json").write_text(json.dumps(out, indent=2) + "\n")
    print(out["tura"]["moments_wk_zj"], out["roof"]["outward_decimal"], out["level_five"]["lower_decimal"])


if __name__ == "__main__":
    main()
