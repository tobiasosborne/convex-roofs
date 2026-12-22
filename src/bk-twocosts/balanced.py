"""Node bk-twocosts, Statements 3 and 2: r pure states with d equal mean values, and d+1 observables that fail.

Question: does the greedy proof of Statement 3 run as an algorithm over R, C and H (d = 1, 2, 4), and do the
d+1 observables of Statement 2 have the two properties the proof uses?
Command: bin/light -- .venv/bin/pytest test/bk-twocosts

Domain: floating point. The rank of rho is read off with a threshold, so balanced_mixture refuses a state with an
eigenvalue between 1e-12 and LEAST = 1e-6, and an observable of norm zero; it checks its own output and raises if a
member is not pure, a mean value is off, or the sum is not rho.

Numbers a + b i + c j + e k are stored as 2 x 2 complex blocks for H, as 1 x 1 blocks for R and C. So a vector of
K^n is an array of shape (b n, b) and a Hermitian matrix over K a Hermitian array of shape (b n, b n), b = 1 or 2.
"""
import numpy as np

I2 = np.eye(2, dtype=complex)
UNITS = {
    1: [np.ones((1, 1), complex)],
    2: [np.ones((1, 1), complex), 1j * np.ones((1, 1), complex)],
    4: [I2, np.array([[1j, 0], [0, -1j]]), np.array([[0, 1], [-1, 0]], complex), np.array([[0, 1j], [1j, 0]])],
}


LEAST = 1e-6


def block(d):
    return 2 if d == 4 else 1


def gauss(rng, n, m, d):
    """An n x m matrix over K with independent Gaussian real components."""
    b = block(d)
    out = np.zeros((b * n, b * m), complex)
    for u in UNITS[d]:
        out += np.kron(rng.normal(size=(n, m)), u)
    return out


def hermitian_basis(s, d):
    """Real basis of the Hermitian s x s matrices over K; it has s + d s(s-1)/2 members."""
    b, out = block(d), []
    for i in range(s):
        for j in range(i, s):
            for u in UNITS[d] if i < j else UNITS[d][:1]:
                a = np.zeros((s, s), complex)
                a[i, j] = 1
                m = np.kron(a, u)
                out.append(m if i == j else m + m.conj().T)
    assert len(out) == s + d * s * (s - 1) // 2 and out[0].shape == (b * s, b * s)
    return out


def factor(rho, d, tol=1e-9):
    """V over K with rho = V V^* and as many columns as the rank of rho (pivoted Gram-Schmidt on the columns)."""
    b, n = block(d), rho.shape[0] // block(d)
    rest, cols = rho.copy(), []
    while True:
        diag = [rest[b * i, b * i].real for i in range(n)]
        i = int(np.argmax(diag))
        if diag[i] < tol:
            return np.hstack(cols)
        v = rest[:, b * i:b * i + b] / np.sqrt(diag[i])
        cols.append(v)
        rest = rest - v @ v.conj().T


def mean(a, rho, d):
    """Re tr(a rho) over K."""
    return np.trace(a @ rho).real / block(d)


def extreme(rho, obs, d):
    """An extreme point of the states on the support of rho with the mean values of rho."""
    sigma = rho.copy()
    while True:
        v = factor(sigma, d)
        s = v.shape[1] // block(d)
        basis = [v @ h @ v.conj().T for h in hermitian_basis(s, d)]
        rows = [[mean(a, h, d) for h in basis] for a in [np.eye(len(rho))] + list(obs)]
        _, sing, vh = np.linalg.svd(np.array(rows))
        null = vh[int(np.sum(sing > 1e-10)):]
        if len(null) == 0:
            return sigma, s
        x = sum(c * h for c, h in zip(null[0], hermitian_basis(s, d)))
        w = np.linalg.eigvalsh(x)
        t = -1 / w[0] if -w[0] >= w[-1] else -1 / w[-1]
        sigma = v @ (np.eye(len(x)) + t * x) @ v.conj().T


def balanced_mixture(rho, obs, d):
    """Statement 3: weights and pure states with the mean values of rho, taken greedily."""
    eig = np.linalg.eigvalsh(rho)
    if not np.allclose(rho, rho.conj().T) or eig[0] < -1e-12 or abs(mean(np.eye(len(rho)), rho, d) - 1) > 1e-9:
        raise ValueError("rho is not a state")
    if np.any((eig > 1e-12) & (eig < LEAST)):
        raise ValueError("an eigenvalue of rho is too small for its rank to be decided")
    if len(obs) > d:
        raise ValueError("at most d observables")
    rank, target = int(np.sum(eig >= LEAST)) // block(d), rho
    norms = [np.linalg.norm(a, 2) for a in obs]
    if obs and min(norms) == 0:
        raise ValueError("an observable is zero")
    obs = [a / s for a, s in zip(obs, norms)]
    rest, out = rho.copy(), []
    while mean(np.eye(len(rho)), rest, d) > 1e-9:
        weight = mean(np.eye(len(rho)), rest, d)
        sigma, s = extreme(rest / weight, obs, d)
        assert s == 1
        v = factor(rest, d)
        psi = factor(sigma, d)
        y = np.linalg.lstsq(v, psi, rcond=None)[0]
        p = 1 / (y.conj().T @ y)[0, 0].real
        out.append((p, sigma))
        rest = rest - p * sigma
        rest = (rest + rest.conj().T) / 2
    if len(out) != rank or np.linalg.norm(sum(p * s for p, s in out) - target) > 1e-8:
        raise ArithmeticError("the members do not add up to rho")
    for _, s in out:
        if np.linalg.norm(s @ s - s) > 1e-7 or any(abs(mean(a, s, d) - mean(a, target, d)) > 1e-7 for a in obs):
            raise ArithmeticError("a member is not pure or not balanced")
    return out


def failing_observables(rho, d):
    """Statement 2: rho^(-1/2) s_a rho^(-1/2) with s_a the d+1 Pauli matrices of the first two levels (rho > 0)."""
    b, n = block(d), rho.shape[0] // block(d)
    w, u = np.linalg.eigh(rho)
    inv = u @ np.diag(w ** -0.5) @ u.conj().T
    paulis = [np.diag([1.0] * b + [-1.0] * b + [0.0] * (b * (n - 2))).astype(complex)]
    for q in UNITS[d]:
        a = np.zeros((n, n), complex)
        a[0, 1] = 1
        m = np.kron(a, q)
        paulis.append(m + m.conj().T)
    return [inv @ s @ inv for s in paulis], inv
