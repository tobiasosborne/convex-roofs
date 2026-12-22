"""States of two parties and the operations every bound needs.

A state is a dense Hermitian matrix rho of side dA*dB, index (a, b) -> a*dB + b. The class
`State` checks the domain once (integer dimensions, finite entries, Hermitian, positive, trace one,
the last three to 1e-10) and refuses the rest.
"""
from dataclasses import dataclass, field
import numpy as np
from . import xp as X


class DomainError(ValueError):
    pass


def ptrans_B(rho, dA, dB):
    """Partial transpose on B, batched over leading axes."""
    s = rho.shape[:-2]
    r = rho.reshape(s + (dA, dB, dA, dB))
    return np.swapaxes(r, -1, -3).reshape(s + (dA * dB, dA * dB))


def realign(rho, dA, dB):
    """Realignment: entry (ab, a'b') goes to (aa', bb'); a dA^2 x dB^2 matrix."""
    s = rho.shape[:-2]
    r = rho.reshape(s + (dA, dB, dA, dB))
    r = np.moveaxis(r, -3, -2)  # (a, a', b, b')
    return r.reshape(s + (dA * dA, dB * dB))


def ptrace_B(rho, dA, dB):
    s = rho.shape[:-2]
    return np.einsum('...ibjb->...ij', rho.reshape(s + (dA, dB, dA, dB)))


def ptrace_A(rho, dA, dB):
    s = rho.shape[:-2]
    return np.einsum('...aiaj->...ij', rho.reshape(s + (dA, dB, dA, dB)))


def entropy_bits(p):
    """Shannon entropy in bits of the last axis (nonnegative entries, any sum)."""
    p = np.clip(np.real(p), 0.0, None)
    with np.errstate(divide='ignore', invalid='ignore'):
        t = np.where(p > 0, -p * np.log2(np.where(p > 0, p, 1.0)), 0.0)
    return t.sum(-1)


def vn_entropy(rho):
    return entropy_bits(X.eigvalsh(X.herm(rho)))


def schmidt_probs(psi, dA, dB):
    """Batched: psi (..., dA*dB) -> squared Schmidt coefficients, descending."""
    s = X.svdvals(psi.reshape(psi.shape[:-1] + (dA, dB)))
    return s ** 2


def entanglement(psi, dA, dB):
    return entropy_bits(schmidt_probs(psi, dA, dB))


def haar_unitary(d, rng):
    z = (rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / np.abs(np.diag(r)))


def local(rho, UA, UB):
    K = np.kron(UA, UB)
    return K @ rho @ K.conj().T


@dataclass
class State:
    rho: np.ndarray
    dims: tuple
    name: str = ""
    meta: dict = field(default_factory=dict)

    def __post_init__(self):
        dims = tuple(self.dims)
        if len(dims) != 2 or not all(isinstance(n, (int, np.integer)) and not isinstance(n, bool)
                                     and n >= 1 for n in dims):
            raise DomainError(f"dims must be two positive integers, got {self.dims!r}")
        self.dims = dA, dB = int(dims[0]), int(dims[1])
        rho = np.asarray(self.rho, dtype=complex)
        N = dA * dB
        if rho.shape != (N, N):
            raise DomainError(f"rho has shape {rho.shape}, dims {self.dims} need {(N, N)}")
        if not np.isfinite(rho).all():
            raise DomainError("rho has an entry that is not finite")
        if np.linalg.norm(rho - rho.conj().T) > 1e-10:
            raise DomainError("rho is not Hermitian to 1e-10")
        if abs(np.trace(rho).real - 1) > 1e-10:
            raise DomainError("trace of rho differs from one by more than 1e-10")
        ev = X.eigvalsh(X.herm(rho))
        if ev[0] < -1e-10:
            raise DomainError(f"rho has eigenvalue {ev[0]:.3e} < -1e-10")
        self.rho = X.herm(rho)
        self._ev = None

    @property
    def dA(self):
        return self.dims[0]

    @property
    def dB(self):
        return self.dims[1]

    def eig(self):
        if self._ev is None:
            self._ev = X.eigh(self.rho)
        return self._ev
