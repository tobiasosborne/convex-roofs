"""Can Wang–Duan's raw E_eta be negative on a qubit half-space?
Generate: bin/light -- .venv/bin/python -B src/mc-largen/wd_certificate.py --generate
Verify:   bin/light -- .venv/bin/python -B src/mc-largen/wd_certificate.py
The floating-point solver proposes integers. Verification uses exact Gaussian rationals.
"""
import json
from pathlib import Path
import sys
import sympy as sp

PATH = Path(__file__).resolve().parents[2] / "runs/mc-largen/wd-certificate.json"


def generate():
    import cvxpy as cp
    import numpy as np
    from scipy.stats import unitary_group
    dim, m = 10, 5
    basis = unitary_group.rvs(dim, random_state=np.random.default_rng(511))[:, :m]
    proj = basis @ basis.conj().T
    v, f, w, x = [cp.Variable((dim, dim), hermitian=True) for _ in range(4)]
    pt = lambda matrix: cp.partial_transpose(matrix, dims=(2, m), axis=0)
    objective = cp.real(cp.trace(proj @ pt(v-f)))
    cons = [a >> 0 for a in (v, f, w, x, pt(w-x)-v-f)]
    problem = cp.Problem(cp.Maximize(objective), [*cons, cp.real(cp.trace(w+x)) <= 1])
    problem.solve(solver="CLARABEL")
    scale = 10**8
    unit = np.eye(dim)*1e-6
    matrices = dict(basis=basis, V=v.value+unit, F=f.value+unit,
                    W=w.value+5*unit, X=x.value+unit)
    payload = {"denominator": scale}
    for name, a in matrices.items():
        payload[name] = np.rint(scale*np.stack([a.real, a.imag], axis=-1)).astype(int).tolist()
    PATH.write_text(json.dumps(payload, separators=(",", ":"))+"\n")


def verify():
    data = json.loads(PATH.read_text())
    scale = data["denominator"]
    def matrix(name):
        return sp.Matrix([[sp.Rational(a, scale) + sp.I*sp.Rational(b, scale)
                           for a,b in row] for row in data[name]])
    def pt(a):
        return sp.Matrix(10, 10, lambda i,j: a[(j//5)*5+i%5,(i//5)*5+j%5])
    def positive(a):
        assert a == a.H
        # Fraction-free determinants in ZZ[i] via the domain-matrix method.
        integer = a*scale
        return all(integer[:i,:i].det(method="domain-ge") > 0 for i in range(1,11))
    v,f,w,x = (matrix(name) for name in ("V","F","W","X"))
    assert all(positive(a) for a in (v,f,w,x,pt(w-x)-v-f))
    norm = (w+x).trace()
    basis = matrix("basis")*scale
    # Mod 101, i maps to 10. Invertibility and a square-free pencil modulo
    # this prime certify both properties over the Gaussian rationals.
    reduced = basis.applyfunc(lambda z: int(sp.re(z) + 10*sp.im(z)) % 101)
    first, second = reduced[:5,:], reduced[5:,:]
    pencil = second*first.inv_mod(101)
    poly = sp.Poly(pencil.charpoly().as_expr(), modulus=101)
    assert poly.gcd(poly.diff()).degree() == 0
    gram = basis.H*basis
    numerator = basis.H*pt(v-f)*basis
    # Trace on the exact orthogonal projector onto the columns of basis.
    score = sp.expand_complex((gram.inv(method="DM")*numerator).trace()).simplify()/norm
    assert score > sp.Rational(10002,10000)
    return score


if __name__ == "__main__":
    if "--generate" in sys.argv:
        generate()
    print("Exact rational dual objective exceeds 1.0002:", float(verify()))
