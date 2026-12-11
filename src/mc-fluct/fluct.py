"""Entropy slack and ray variations. Check with bin/light -- .venv/bin/python -B src/mc-fluct/check.py."""
import numpy as np
from scipy.special import logsumexp

LOG2 = np.log(2.0)


def valid_order(p):
    if not np.isfinite(p) or p < 1:
        raise ValueError("use finite orders p >= 1")


def entropy(z, p=1):
    """Entropy of a normalized coefficient matrix, in bits."""
    valid_order(p)
    if z.ndim != 2 or not np.isclose(np.linalg.norm(z), 1, rtol=0, atol=1e-10):
        raise ValueError("expected a unit coefficient matrix")
    weights = np.linalg.svd(z, compute_uv=False)**2
    weights = weights[weights > 0]
    if p == 1:
        return -np.dot(weights, np.log2(weights))
    if p < 1.25:
        # Tr(sigma)=1. Subtract the known leading constant before dividing by p-1.
        excess = np.dot(weights, np.expm1((p-1)*np.log(weights)))
        return -np.log1p(excess)/((p-1)*LOG2)
    return logsumexp(p * np.log(weights)) / ((1 - p) * LOG2)


def pair_basis(basis):
    return np.stack([np.kron(a, b) for a in basis for b in basis])


def amplitude(basis, x):
    return np.tensordot(x, basis, axes=1)


def slack(basis, x, field, p=1):
    """field includes its scalar intercept."""
    return entropy(amplitude(basis, x), p) - np.vdot(x, field @ x).real


def dilation(z):
    m, n = z.shape
    return np.block([[np.zeros((m, m)), z], [z.conj().T, np.zeros((n, n))]])


def variation(basis, x, y, field, p=1, rank_tol=1e-12):
    """Return linear, logarithmic and finite quadratic coefficients along x cos t + y sin t.

    A singular value below rank_tol is treated as zero. Scale-separated, normalized data only.
    All quantities use the physical coefficient matrix. The field acts in logical coordinates.
    """
    valid_order(p)
    if (rank_tol <= 0 or not np.isfinite(rank_tol) or
            not np.allclose([np.vdot(x, x), np.vdot(y, y), np.vdot(x, y)], [1, 1, 0],
                            atol=1e-10, rtol=0)):
        raise ValueError("expected orthonormal ray and tangent, and a positive rank tolerance")
    z, v = amplitude(basis, x), amplitude(basis, y)
    s, u = np.linalg.eigh(dilation(z))
    s[np.abs(s) < rank_tol] = 0
    b = u.conj().T @ dilation(v) @ u
    live = s != 0
    deriv, deriv2 = np.zeros_like(s), np.zeros_like(s)
    if p == 1:
        logs = np.log(s[live]**2)
        deriv[live] = -2 * s[live] * (1 + logs) / LOG2
        deriv2[live] = -(6 + 2 * logs) / LOG2
    elif p < 1.25:
        # Use (|u|^(2p)-u^2)/(p-1); the half trace of u^2 is constant on the ray.
        delta = p-1
        log_weights = np.log(s[live]**2)
        shift = np.expm1(delta*log_weights)
        deriv[live] = 2*s[live]*(shift/delta + 1 + shift)
        deriv2[:] = -2/delta
        deriv2[live] = 2*(shift/delta + (3+2*delta)*(1+shift))
    else:
        # A constant scaling of the power sum drops out of both log derivatives.
        peak = np.max(abs(s))
        scaled = abs(s)/peak
        deriv = (2*p/peak) * np.sign(s) * scaled**(2*p - 1)
        deriv2 = (2*p/peak**2) * (2*p - 1) * scaled**(2*p - 2)
    diff = s[:, None] - s[None, :]
    distinct = abs(diff) > rank_tol
    divided = np.broadcast_to(deriv2[:, None], diff.shape).copy()
    np.divide(deriv[:, None] - deriv[None, :], diff, out=divided, where=distinct)
    first = np.dot(deriv, b.diagonal().real) / 2
    second = (np.sum(divided * abs(b)**2) - np.dot(deriv, s)) / 4
    leak = 0.0
    if p == 1 and np.any(~live):
        kernel = b[np.ix_(~live, ~live)]
        nu = np.linalg.eigvalsh(kernel)**2
        nu = nu[nu > rank_tol**2]
        leak = np.sum(nu) / 2
        second -= np.dot(nu, np.log2(nu)) / 2
    if 1 < p < 1.25:
        power_sum = 1 + np.dot(s[live]**2, shift)/2
        second = -(second/power_sum - delta*(first/power_sum)**2/2)/LOG2
        first = -first/(power_sum*LOG2)
    elif p >= 1.25:
        power_sum = np.sum(scaled**(2*p)) / 2
        scale = (1-p) * LOG2
        second = (second / power_sum - 0.5 * (first / power_sum)**2) / scale
        first /= scale * power_sum
    first -= 2 * np.vdot(y, field @ x).real
    second += np.vdot(x, field @ x).real - np.vdot(y, field @ y).real
    return np.array([first, leak, second])


def formation_slope(c):
    if not 0 < c < 1:
        raise ValueError("this chart requires 0 < concurrence < 1")
    z = np.sqrt(1-c*c)
    return c * np.arctanh(z) / (z * LOG2)


def house(c):
    d = np.sqrt(1-c*c)
    a = np.sqrt(np.array([(1+d)/2, (1-d)/2]))
    basis = np.array([np.diag(v) for v in np.eye(2)])
    slope = formation_slope(c)
    field = (entropy(np.diag(a)) - slope*c)*np.eye(2) + slope*np.fliplr(np.eye(2))
    return basis, [a, a[::-1]], field


def haar_instance(rng, rank):
    """Haar two-qubit subspace. Select a target with analytically known spanning contacts."""
    if rank not in (2, 3):
        raise ValueError("expected rank 2 or 3")
    raw = rng.standard_normal((4, 4)) + 1j*rng.standard_normal((4, 4))
    q, _ = np.linalg.qr(raw)
    iso = q[:, :rank]
    basis = iso.T.reshape(rank, 2, 2)
    if rank == 2:
        a, b = basis
        det = np.linalg.det
        roots = np.roots([det(b), det(a+b)-det(a)-det(b), det(a)])
        root_rays = [np.array([1,z]) / np.sqrt(1+abs(z)**2) for z in roots]
        diff = np.subtract(*[np.outer(v, v.conj()) for v in root_rays])
        _, ends = np.linalg.eigh(diff)
        contacts = list(ends.T)
        actions = []
        for u in contacts:
            z = amplitude(basis, u)
            left, singular, right = np.linalg.svd(z, full_matrices=False)
            action = (left * (-singular * np.log2(singular**2))) @ right
            actions.append(iso.conj().T @ action.ravel())
        field = np.column_stack(actions) @ ends.conj().T
    else:
        left, (s,t), right = np.linalg.svd(q[:,3].reshape(2,2))
        left = left @ np.diag([1,-1])
        contacts = []
        for theta in 2*np.pi*np.arange(3)/3:
            w = np.exp(1j*theta)*np.sqrt(s*t)/2
            z = np.array([[t, w], [w.conjugate(), s]])
            z = left @ (z/np.linalg.norm(z)) @ right
            contacts.append(iso.conj().T @ z.ravel())
        bell = iso.conj().T @ (left @ right).ravel()/np.sqrt(2)
        witness = 2*np.outer(bell,bell.conj()) - np.eye(3)
        c = 2*abs(np.linalg.det(z))
        slope = formation_slope(c)
        field = slope*witness + (entropy(z)-slope*c)*np.eye(3)
    if np.linalg.norm(field - field.conj().T) > 1e-9:
        raise ArithmeticError("contact action failed the Hermiticity check")
    return basis, contacts, (field + field.conj().T)/2


def wedge_basis(d):
    if not isinstance(d, int) or d < 3:
        raise ValueError("expected an integer d >= 3")
    matrices, outside = [], []
    for i in range(d):
        for j in range(i+1, d):
            a = np.zeros((d,d))
            a[i,j], a[j,i] = 1/np.sqrt(2), -1/np.sqrt(2)
            matrices.append(a)
            outside.append(int(i >= 2) + int(j >= 2))
    return np.array(matrices), np.array(outside)
