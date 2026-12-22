"""Storage of the replay files (runs/al-race/replay/): complex matrices kept in a few bits per real number.
Rounding here is harmless by construction: a stored frame is made orthonormal again before use (`ensemble`), and
every Hermitian field, unitary or positive Y is an admissible certificate, so what is priced is what was stored."""
import os
import numpy as np

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "runs", "al-race", "replay"))


def quantise(A, bits):
    """Rows of a complex matrix as integers of `bits` bits, with one scale per row."""
    X = np.concatenate([A.real, A.imag], 1)
    top = 2 ** (bits - 1) - 1
    scale = (np.abs(X).max(1) / top).astype(np.float32)
    scale[scale == 0] = 1
    q = (np.clip(np.rint(X / scale[:, None]), -top, top) + top).astype(">u2")
    b = np.unpackbits(q.reshape(-1).view(np.uint8)).reshape(-1, 16)[:, 16 - bits:]
    return np.packbits(b.reshape(-1)), scale


def restore(q, scale, bits, columns):
    n = len(scale) * 2 * columns
    b = np.unpackbits(q)[:n * bits].reshape(n, bits).astype(np.int64)
    X = (b @ (1 << np.arange(bits - 1, -1, -1))) - (2 ** (bits - 1) - 1)
    X = X.reshape(len(scale), 2 * columns) * scale[:, None].astype(float)
    return X[:, :columns] + 1j * X[:, columns:]


def ensemble(rho, rank, Y, S=None):
    """The ensemble of rho with frame Y (rows, in the basis S of the support or the full space). Y is projected on
    the support and made orthonormal by its own polar factor, so sum p_i psi_i psi_i^dag = rho up to rounding."""
    lam, E = np.linalg.eigh(rho)
    lam, E = lam[-rank:], E[:, -rank:]
    A = (Y if S is None else Y @ S.T) @ E.conj()                      # rows, coordinates in E
    g, U = np.linalg.eigh(A.T @ A.conj())
    if g[0] < 1e-3 * g[-1]:
        raise ValueError("the stored frame does not span the support")
    A = A @ ((U / np.sqrt(g)) @ U.conj().T).T
    X = (A * np.sqrt(lam)) @ E.T                                        # rows sqrt(p_i) psi_i
    p = np.einsum("ij,ij->i", X.conj(), X).real
    keep = p > 1e-15
    return p[keep], X[keep] / np.sqrt(p[keep])[:, None]
