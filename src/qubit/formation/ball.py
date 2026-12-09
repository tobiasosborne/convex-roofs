"""Which chord prepares a rank-two two-qubit state at its formation cost?
Command from the repository root: bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/formation
"""
from dataclasses import dataclass

import numpy as np
from scipy.special import entr


SPIN_FLIP = np.array([[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]])


def entropy_of_concurrence(c):
    """Binary entropy in bits, using the smaller Schmidt probability near zero."""
    c = np.asarray(c, dtype=float)
    if np.any(~np.isfinite(c)) or np.any((c < 0) | (c > 1 + 4e-14)):
        raise ValueError("concurrence must be in [0, 1]")
    c = np.minimum(c, 1)
    small = c*c / (2 * (1 + np.sqrt((1-c)*(1+c))))
    return (entr(small) - (1-small)*np.log1p(-small))/np.log(2)


def _mean(r):
    r = np.asarray(r)
    if (r.shape != (3,) or not np.isrealobj(r) or not np.isfinite(r).all()
            or np.linalg.norm(r) > 1 + 8*np.finfo(float).eps):
        raise ValueError("expected a real Bloch vector in the unit ball")
    return r.astype(float)


def _bloch(u):
    u = u / np.linalg.norm(u)
    xy = 2*u[0].conjugate()*u[1]
    return np.array([xy.real, xy.imag, abs(u[0])**2 - abs(u[1])**2])


@dataclass(frozen=True)
class ProductRoots:
    """The two zeros in Bloch coordinates (repeated if double), or none if all rays are products."""
    scale: float
    points: tuple

    def concurrence(self, r):
        r = _mean(r)
        if not self.points:
            return 0.0
        a, b = self.points
        midpoint, half_chord = (a+b)/2, (a-b)/2
        offset = r - midpoint
        # The two transverse squared lengths have coefficients 1 and |half_chord|^2.
        distance = np.hypot(midpoint @ offset, np.linalg.norm(np.cross(half_chord, offset)))
        return float(self.scale * distance)

    def formation(self, r):
        return float(entropy_of_concurrence(self.concurrence(r)))

    def chord(self, r):
        """Return sphere endpoints and barycentric weights of a flat optimal law."""
        r = _mean(r)
        if self.points:
            a, b = self.points
            direction, midpoint = a-b, (a+b)/2
            # The root difference is perpendicular to the midpoint. Enforce
            # this identity before normalising a nearly double root.
            if midpoint @ midpoint > .25:
                direction -= (direction @ midpoint)/(midpoint @ midpoint)*midpoint
            if np.linalg.norm(direction) <= 8*np.finfo(float).eps:
                direction = np.cross(a, np.eye(3)[np.argmin(np.abs(a))])
        else:
            direction = np.array([0., 0., 1.])
        direction /= np.linalg.norm(direction)
        height = r @ direction
        width = np.sqrt(max(0., 1-r@r) + height*height)
        if width == 0:
            return r[None, :], np.ones(1)
        centre = r - height*direction
        ends = np.array([centre-width*direction, centre+width*direction])
        plus = np.clip((1 + height/width)/2, 0, 1)
        return ends, np.array([1-plus, plus])


def product_roots(basis):
    """Columns are an orthonormal support basis in computational order 00,01,10,11."""
    basis = np.asarray(basis, dtype=complex)
    if (basis.shape != (4, 2) or not np.isfinite(basis).all()
            or not np.allclose(basis.conj().T @ basis, np.eye(2), atol=3e-14, rtol=0)):
        raise ValueError("expected two orthonormal columns of length four")
    form = basis.T @ SPIN_FLIP @ basis
    form = (form + form.T)/2
    size = abs(form).max()
    if size == 0:
        return ProductRoots(0., ())
    form = form / size
    scale = size*np.linalg.svd(form, compute_uv=False).sum()/2
    a, b, c = form[0, 0], form[0, 1], form[1, 1]
    delta = np.sqrt(b*b - a*c)
    # Choose the sign without cancellation. Homogeneous pairs include a root at infinity.
    q = max((b+delta, b-delta), key=abs)
    if q == 0:
        root = np.array([0, 1]) if abs(a) > abs(c) else np.array([1, 0])
        first = second = _bloch(root)
    else:
        first = _bloch(np.array([q, -a]))
        second = first if delta == 0 else _bloch(np.array([c, -q]))
    return ProductRoots(float(scale), (first, second))


def entanglement_of_formation(rho, *, tolerance=1e-13):
    """Formation in bits of a physical two-qubit density matrix of numerical rank one or two."""
    rho = np.asarray(rho, dtype=complex)
    if not np.isfinite(tolerance) or not 0 < tolerance < 1:
        raise ValueError("tolerance must be positive and smaller than one")
    if (rho.shape != (4, 4) or not np.isfinite(rho).all()
            or abs(rho.trace()-1) > tolerance
            or not np.allclose(rho, rho.conj().T, atol=tolerance, rtol=0)):
        raise ValueError("expected a finite Hermitian two-qubit state of trace one")
    values, vectors = np.linalg.eigh((rho+rho.conj().T)/2)
    if values[0] < -tolerance or values[1] > tolerance or values[-1] <= tolerance:
        raise ValueError("expected a positive state of numerical rank one or two")
    if values[-2] <= tolerance:
        return float(entropy_of_concurrence(2*abs(np.linalg.det(vectors[:, -1].reshape(2, 2)))))
    weights = values[-2:]/sum(values[-2:])
    return product_roots(vectors[:, -2:]).formation([0, 0, weights[0]-weights[1]])
