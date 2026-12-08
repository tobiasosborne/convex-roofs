"""Does the linear bound hold for the same last-particle law, through k=N?

bin/light -- .venv/bin/python test/bo-lastparticle/check_sharp_k.py

Balanced qubit Dicke states and an outcome-dependent decomposition of the
symmetric identity use rational arithmetic. Random powers of a quadratic
form admit exact integration of every rounded matrix entry even in three
modes. The finite sums and spectra for these states are evaluated in double
precision. Independent quadrature covers generic Haar vectors and three-mode
Dicke states. Every tested input includes every k=1,...,N.
"""

import csv
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import product
from math import comb, factorial, prod, sqrt
from pathlib import Path
import subprocess

import numpy as np
from scipy.special import roots_legendre


ROOT = Path(__file__).resolve().parents[2]
COMMAND = "bin/light -- .venv/bin/python test/bo-lastparticle/check_sharp_k.py"
SEED = 26031208
SPECTRAL_TOL = 3e-11
QUADRATURE_TOL = 2e-5
OUTPUT = ROOT / "runs/bo-lastparticle/sharp_k.csv"


@cache
def basis(n, r):
    if r == 1:
        return ((n,),)
    return tuple((i,) + tail for i in range(n, -1, -1) for tail in basis(n-i, r-1))


@cache
def indices(n, r):
    return {a: i for i, a in enumerate(basis(n, r))}


@cache
def multinomial(a):
    return factorial(sum(a)) // prod(factorial(i) for i in a)


def multiplicities(n, r):
    return np.array([multinomial(a) for a in basis(n, r)], dtype=float)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


@cache
def contractions(n, r):
    """One labelled slot in mode i contracts |alpha> with sqrt(alpha_i/n)."""
    masks = []
    for i, unit in enumerate(np.eye(r, dtype=int)):
        parents = [add(a, unit) for a in basis(n-1, r)]
        masks.append((np.array([indices(n, r)[a] for a in parents]),
                      np.sqrt([a[i]/n for a in parents])))
    return masks


def reduce_one(state, n, r):
    if state.ndim == 1:
        return sum(f*f*state[idx] for idx, f in contractions(n, r))
    return sum(f[:, None]*state[np.ix_(idx, idx)]*f[None, :]
               for idx, f in contractions(n, r))


def moments(highest, n, r):
    result = {n: highest}
    for k in range(n, 1, -1):
        result[k-1] = reduce_one(result[k], k, r)
    return result


def trace_norm(x):
    return np.abs(x if x.ndim == 1 else np.linalg.eigvalsh(x)).sum()


def dicke_exact(n, k):
    """For |a,a>, the reported population is Beta(a,a), a=n/2."""
    a = n//2
    exact, rounded = [], []
    for j in range(k+1):
        exact.append(Fraction(comb(a, j)*comb(a, k-j), comb(n, k)))
        rounded.append(Fraction(comb(a+j-1, j)*comb(a+k-j-1, k-j),
                                comb(n+k-1, k)))
    assert sum(exact) == sum(rounded) == 1
    return sum(abs(p-q) for p, q in zip(exact, rounded))


def random_unitary(rng, r):
    gaussian = rng.normal(size=(r, r)) + 1j*rng.normal(size=(r, r))
    q, upper = np.linalg.qr(gaussian)
    return q * (np.diag(upper) / np.abs(np.diag(upper)))


def pair_powers(n, r, rng):
    """f(x)=(x^T U x)^(N/2), U symmetric unitary, tensor coefficients f_a/sqrt(mult_a).
    The contraction is proportional to (x^T U x)^(N/2-1) U x, x=conj(z).
    Thus w=U conj(z) and its density is proportional to |w^T conj(U) w|^(N-2).
    Multiplying its holomorphic square root by each degree-N monomial allows
    exact Haar integration: unlike monomials are orthogonal, and the squared
    norm of w^t is 1/(D_|t| mult_t). Trace normalization cancels D_|t|.
    """
    q = random_unitary(rng, r)
    unitary = q @ q.T
    units = np.eye(r, dtype=int)
    terms = [(add(units[i], units[j]), (1 if i == j else 2)*unitary[i, j])
             for i in range(r) for j in range(i, r)]
    polynomial = {(0,)*r: 1.0}
    for power in range(1, n//2+1):
        previous = polynomial
        polynomial = dict.fromkeys(basis(2*power, r), 0j)
        for beta, coefficient in previous.items():
            for exponent, weight in terms:
                polynomial[add(beta, exponent)] += coefficient*weight
    size = basis(n, r)
    mult = multiplicities(n, r)
    psi = np.array([polynomial[b] for b in size])/np.sqrt(mult)
    psi /= np.linalg.norm(psi)
    output_index = indices(2*n-2, r)
    target_mult = multiplicities(2*n-2, r)
    gram = np.zeros((len(output_index), len(size)), dtype=complex)
    for j, b in enumerate(size):
        rows = [output_index[add(b, a)] for a in previous]
        gram[rows, j] = np.conj(list(previous.values())) * np.sqrt(mult[j]/target_mult[rows])
    rounded = gram.T @ gram.conj()
    return np.outer(psi, psi.conj()), rounded/rounded.trace().real


def gauss(q):
    points, weights = roots_legendre(q)
    return (1+points)/2, weights/2


def dicke_quadrature(n, r, occ, q):
    """Independent phase integration is exact; only the simplex integral remains."""
    x, weights = gauss(q)
    if r == 2:
        x = np.column_stack((x, 1-x))
    else:
        u, v = np.meshgrid(x, x, indexing="ij")
        weights = (2*(1-u)*np.outer(weights, weights)).ravel()
        x = np.column_stack((u.ravel(), ((1-u)*v).ravel(), ((1-u)*(1-v)).ravel()))
    occ = np.asarray(occ)
    rest = occ**2/x
    denom = rest.sum(axis=1)
    w = rest / denom[:, None]
    mass = (weights * len(basis(n-1, r)) * multinomial(tuple(occ.tolist()))
            * np.exp(np.log(x) @ occ) * denom/n**2)
    b = np.array(basis(n, r))
    # All tested occupations here populate every mode.
    rounded = mass @ np.exp(np.log(w) @ b.T + np.log(multiplicities(n, r)))
    true = np.zeros(len(b))
    true[indices(n, r)[tuple(occ)]] = 1
    return true, rounded


def haar_quadrature(psi, n, r, q):
    """Gauss in populations, periodic trapezoidal rule in relative phases."""
    x, weight = gauss(q)
    angles = np.exp(2j*np.pi*np.arange(2*q)/(2*q))
    phase_grid = np.array([(1, *a) for a in product(angles, repeat=r-1)])
    if r == 2:
        pops = np.column_stack((x, 1-x))
    else:
        u, v = np.meshgrid(x, x, indexing="ij")
        pops = np.column_stack((u.ravel(), ((1-u)*v).ravel(), ((1-u)*(1-v)).ravel()))
        weight = (2*(1-u)*np.outer(weight, weight)).ravel()
    lower = np.array(basis(n-1, r))
    upper = np.array(basis(n, r))
    scale = np.sqrt(multiplicities(n, r))
    partial = np.column_stack([psi[i]*a for i, a in contractions(n, r)])
    coefficients = np.sqrt(multiplicities(n-1, r))[:, None]*partial
    result = np.zeros((len(upper), len(upper)), complex)
    phase_lower = np.prod(phase_grid[:, None, :].conj()**lower, axis=2)
    for pop, probability in zip(pops, weight):
        v = (phase_lower * np.prod(np.sqrt(pop)**lower, axis=1)) @ coefficients
        norms = np.linalg.norm(v, axis=1)
        w = np.divide(v, norms[:, None], out=np.zeros_like(v), where=norms[:, None] > 0)
        power = scale * np.prod(w[:, None, :]**upper, axis=2)
        mass = len(lower)*probability*norms**2/len(phase_grid)
        result += power.T @ (mass[:, None]*power.conj())
    return result


def main():
    rng = np.random.default_rng(SEED)
    rows = []

    def record(r, n, k, case, method, error, refinement=0.0):
        exact = isinstance(error, Fraction)
        if exact:
            u = Fraction(k*(r-1), n)
            # Exact comparison to both 2 and (2+sqrt(2))u.
            assert error <= 2 and (error <= 2*u or (error-2*u)**2 <= 2*u**2)
        bound = 0 if k == 1 else min(2, (2+sqrt(2))*(r-1)*k/n)
        value = float(error)
        tol = QUADRATURE_TOL if method == "quadrature" else SPECTRAL_TOL
        assert value <= bound+tol and refinement <= tol, (r, n, k, case, value, refinement)
        if k == 1:
            assert value <= SPECTRAL_TOL
        rows.append((r, n, k, case, method, value, bound, n*value/((r-1)*k),
                     refinement, str(error) if exact else ""))

    def compare(r, n, case, method, true, rounded, coarse=None):
        trace = np.sum if rounded.ndim == 1 else np.trace
        assert abs(trace(rounded)-1) < SPECTRAL_TOL
        gaps = moments(rounded-true, n, r)
        changes = moments(rounded-coarse, n, r) if coarse is not None else None
        for k in range(1, n+1):
            record(r, n, k, case, method, trace_norm(gaps[k]),
                   trace_norm(changes[k]) if changes else 0)

    for r in (2, 3):
        for n in range(2, 31):
            for k in range(1, n+1):
                # For I/D_N the last state is ((N-1)Q+I)/(N+r-1).
                # Draw z from its first term and a basis ray from the second.
                # The lifted difference is diagonal, with only r pole entries.
                dim = len(basis(k, r))
                e = Fraction(2*r*(dim-r), (n+r-1)*dim)
                record(r, n, k, "symmetric identity, conditional basis draw", "rational", e)
                if r == 2 and n % 2 == 0:
                    e = dicke_exact(n, k)
                    if k == 2:
                        assert e == Fraction(2*n, n*n-1)
                    record(r, n, k, "balanced Dicke", "rational", e)

        for n in (2, 4, 8, 16, 30):
            pure, lift = pair_powers(n, r, rng)
            pure2, lift2 = pair_powers(n, r, rng)
            if n == 2:
                assert trace_norm(lift - np.eye(len(lift))/len(lift)) < SPECTRAL_TOL
            if n == 4:
                j = np.argmax(pure.diagonal().real)
                vector = pure[:, j] / sqrt(pure[j, j].real)
                direct = haar_quadrature(vector, n, r, 12)
                assert trace_norm(lift-direct) < SPECTRAL_TOL
            if r == 2:
                # A rotated balanced Dicke vector has the same distances.
                for k, gap in moments(lift-pure, n, r).items():
                    assert abs(trace_norm(gap)-float(dicke_exact(n, k))) < SPECTRAL_TOL
            compare(r, n, "random pair power", "finite Haar sum", pure, lift)
            p = rng.random()
            compare(r, n, "random mixture of pair powers", "finite Haar sum",
                    p*pure+(1-p)*pure2, p*lift+(1-p)*lift2)

        for n in ((3, 7, 15, 29) if r == 2 else (3, 5, 9, 15, 30)):
            occ = tuple((n+j)//r for j in range(r))
            true, coarse = dicke_quadrature(n, r, occ, 40)
            _, fine = dicke_quadrature(n, r, occ, 80)
            compare(r, n, f"Dicke {occ}", "quadrature", true, fine, coarse)

        for n, q in ([(3, 32), (9, 48), (30, 192)] if r == 2 else [(2, 12), (4, 16)]):
            psi = rng.normal(size=len(basis(n, r))) + 1j*rng.normal(size=len(basis(n, r)))
            psi /= np.linalg.norm(psi)
            true = np.outer(psi, psi.conj())
            coarse = haar_quadrature(psi, n, r, q)
            fine = haar_quadrature(psi, n, r, 2*q)
            compare(r, n, "Haar random vector", "quadrature", true, fine, coarse)

    revision = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    rational_count = sum(bool(row[-1]) for row in rows)
    summary = [f"{len(rows)} comparisons, {rational_count} rational"]
    for r in (2, 3):
        worst = max((row for row in rows if row[0] == r), key=lambda row: row[7])
        summary.append(f"r={r}: max N e_k/((r-1)k)={worst[7]:.9f}, N={worst[1]}, k={worst[2]}, "
                       f"input={worst[3]}, e_k={worst[5]:.9f}")
    summary.append(f"max e_1={max(row[5] for row in rows if row[2] == 1):.2e}, "
                   f"max refinement={max(row[8] for row in rows):.2e}")
    with OUTPUT.open("w") as out:
        print(f"# command={COMMAND}\n# checkout={revision}; seed={SEED}", file=out)
        print(f"# script sha256={sha256(Path(__file__).read_bytes()).hexdigest()}", file=out)
        print(f"# spectral tolerance={SPECTRAL_TOL}; quadrature refinement tolerance={QUADRATURE_TOL}", file=out)
        print("# qubit Haar coarse q=32,48,192 at N=3,9,30; qutrit q=12,16 at N=2,4; fine 2q.", file=out)
        print("# Haar: q Gauss points per population, 2q phases per angle. Dicke: 40/80 Gauss points.", file=out)
        print("# pair powers: two independent complex symmetric unitaries U=QQ^T from Haar Q per (r,N); random mixture weight.", file=out)
        for line in summary:
            print("# " + line, file=out)
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("r", "N", "k", "input", "method", "e_k", "bound", "N e_k / ((r-1)k)",
                         "trace norm of refinement", "exact e_k"))
        writer.writerows(rows)

    print("\n".join(summary))


if __name__ == "__main__":
    main()
