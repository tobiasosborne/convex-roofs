"""The thin array layer.

Every kernel of the package goes through this module, so that a graphics-processor array
library with the NumPy interface (CuPy, or JAX's numpy) can be put underneath later by changing
`xp` and `la` here. Kernels are written batched: a stack of matrices is an array of shape
(..., n, n), and no Python loop runs over atoms or blocks.

Floating point. Every number in this package that enters a proved bound comes from a LAPACK
eigenvalue or singular-value routine in IEEE binary64. We use the standard backward-error
statement: the computed eigenvalues of a Hermitian n x n matrix A are the exact eigenvalues of
A + E with ||E||_2 <= c n u ||A||_2, u = 2^-53 (Demmel, Applied Numerical Linear Algebra, Thm 5.1
with Weyl's inequality), and likewise for singular values. We take c = 8 and use ||A||_F >= ||A||_2,
so each eigenvalue is moved by at most `eig_err(A)` = 8 n u ||A||_F. This is an error allowance,
not interval arithmetic; it is the rounding rule stated wherever a proved number rests on it.
"""
import numpy as xp
import numpy.linalg as la

U = 2.0 ** -53


def eig_err(A):
    """Allowance for every eigenvalue (or singular value) of the matrices in the stack A."""
    n = A.shape[-1]
    return 8.0 * n * U * xp.linalg.norm(A, axis=(-2, -1)) + 1e-300


def eigh(A):
    return la.eigh(A)


def eigvalsh(A):
    return la.eigvalsh(A)


def svdvals(A):
    return la.svd(A, compute_uv=False)


def herm(A):
    return 0.5 * (A + xp.conj(xp.swapaxes(A, -1, -2)))


def dag(A):
    return xp.conj(xp.swapaxes(A, -1, -2))


def polar(A):
    u, _, vh = la.svd(A, full_matrices=False)
    return u @ vh
