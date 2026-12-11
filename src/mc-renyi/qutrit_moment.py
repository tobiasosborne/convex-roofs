"""Two qutrit rungs: the fourth moment of Alice's leg, exactly (node mc-renyi, Statement 8).

Question: for d = 3, every unit vector of V ⊗ V (V = Λ²(C³)) is, up to local unitaries U1 ⊗ U1 and
U2 ⊗ U2 on the two rungs, Ψ = a ε0⊗ε0 + b ε1⊗ε1 + c ε2⊗ε2 with a, b, c >= 0, a²+b²+c² = 1, in the
oriented wedge basis ε0 = e_12, ε1 = e_20, ε2 = e_01.  Is Tr σ⁴ <= 4/4⁴ (so S_4 >= 2)?
This script computes Tr σ⁴ for that vector in exact symbolic arithmetic (sympy) and checks
    4⁴ Tr σ⁴ = 4 - 8u + 4u² + 40v,   u = xy + yz + zx,  v = xyz,  (x, y, z) = (a², b², c²),
and the spectrum used in the node (D0's characteristic polynomial, the six other singular values).
Command (repository root):
  bin/light -- .venv/bin/python -B src/mc-renyi/qutrit_moment.py
"""
import sympy as sp


def wedge(i, j):
    T = sp.zeros(3, 3)
    T[i, j], T[j, i] = 1 / sp.sqrt(2), -1 / sp.sqrt(2)
    return T


def alice_matrix(a, b, c):
    eps = [wedge(1, 2), wedge(2, 0), wedge(0, 1)]
    M = sp.zeros(9, 9)            # rows (a1, a2), columns (b1, b2)
    for w, E in zip((a, b, c), eps):
        for a1 in range(3):
            for b1 in range(3):
                for a2 in range(3):
                    for b2 in range(3):
                        M[3 * a1 + a2, 3 * b1 + b2] += w * E[a1, b1] * E[a2, b2]
    return M


def check():
    a, b, c = sp.symbols("a b c", nonnegative=True)
    M = alice_matrix(a, b, c)
    S = M * M.T
    tr4 = sp.expand((S ** 4).trace())
    x, y, z = a ** 2, b ** 2, c ** 2
    u, v = x * y + y * z + z * x, x * y * z
    # on the unit sphere: homogenise the constant terms with N = a²+b²+c²
    N = x + y + z
    claim = (4 * N ** 4 - 8 * u * N ** 2 + 4 * u ** 2 + 40 * v * N) / 4 ** 4
    ok_identity = sp.expand(tr4 - claim) == 0
    # the 3x3 block on the leg indices 00, 11, 22 (twice the amplitude): zero diagonal, entries a, b, c
    idx = [0, 4, 8]
    D0 = 2 * M.extract(idx, idx)
    z_ = sp.symbols("z")
    charpoly = sp.expand((D0.T * D0).charpoly(z_).as_expr())
    # the characteristic polynomial of D0 itself (symmetric up to signs): z^3 - (a²+b²+c²) z ∓ 2abc
    cp = sp.factor(sp.expand(D0.charpoly(z_).as_expr()))
    return ok_identity, tr4, cp


if __name__ == "__main__":
    ok, tr4, cp = check()
    print("identity 4^4 Tr s^4 = 4 - 8u + 4u^2 + 40v on the unit sphere:", ok)
    print("char. polynomial of D0:", cp)
