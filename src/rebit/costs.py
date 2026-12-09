"""The five example costs of wave 4, as exact objects.

Question: what is f(θ), f'(θ), f''(θ) for each cost, and its Fourier coefficients when it is a
trigonometric polynomial?  Conventions (explore/rebit/rebit.md §1): f̂_ℓ = (1/2π)∫ f e^{-iℓθ} dθ,
so f = f̂_0 + 2 Re Σ_{ℓ≥1} f̂_ℓ e^{iℓθ}; a cos ℓθ + b sin ℓθ has f̂_ℓ = (a - ib)/2.

Command: imported by the rest of src/rebit (no script of its own).
"""
from __future__ import annotations

import numpy as np
from scipy.special import xlogy

LN2 = np.log(2.0)


class Cost:
    """A real cost on the circle.  Subclasses give f, df, d2f (vectorised in θ)."""

    key: str = "?"
    label: str = "?"
    fourier = None      # array (f̂_0, ..., f̂_k) for a trigonometric polynomial, else None
    degree = None

    def __call__(self, th):
        return self.f(th)

    def __repr__(self):
        return f"<cost {self.key}: {self.label}>"


class TrigPoly(Cost):
    """f(θ) = f̂_0 + 2 Re Σ_{ℓ=1}^k f̂_ℓ e^{iℓθ}, given (f̂_0, …, f̂_k) with f̂_0 real."""

    def __init__(self, fhat, key="poly", label=None):
        fhat = np.array(fhat, dtype=complex)
        if abs(fhat[0].imag) > 1e-15:
            raise ValueError("f̂_0 must be real for a real cost")
        fhat[0] = fhat[0].real
        k = len(fhat) - 1
        while k > 0 and fhat[k] == 0:
            k -= 1
        self.fourier = fhat[: k + 1]
        self.degree = k
        self.key = key
        self.label = label or f"trig poly of degree {k}"
        self._l = np.arange(k + 1)

    @classmethod
    def from_cos_sin(cls, a0=0.0, cos=(), sin=(), key="poly", label=None):
        """f = a0 + Σ_ℓ cos[ℓ] cos ℓθ + sin[ℓ] sin ℓθ; cos, sin are dicts ℓ -> coefficient."""
        cos, sin = dict(cos), dict(sin)
        k = max([0, *cos, *sin])
        fh = np.zeros(k + 1, complex)
        fh[0] = a0
        for l in range(1, k + 1):
            fh[l] = (cos.get(l, 0.0) - 1j * sin.get(l, 0.0)) / 2
        return cls(fh, key=key, label=label)

    def _sum(self, th, w):
        th = np.asarray(th, float)
        e = np.exp(1j * np.multiply.outer(th, self._l))
        return 2 * np.real(e @ (w * self.fourier))

    def f(self, th):
        return self._sum(th, np.r_[0.5, np.ones(self.degree)]) if self.degree else \
            np.full(np.shape(th), self.fourier[0].real)

    def df(self, th):
        return self._sum(th, 1j * self._l)

    def d2f(self, th):
        return self._sum(th, -(self._l ** 2).astype(complex))


class Entropy(Cost):
    """f(θ) = h₂((1+cos θ)/2) in bits: the entropy of a Z measurement on P(θ).

    With c = cos(θ/2), s = sin(θ/2): f = -c² log₂ c² - s² log₂ s²,
    f' = -sin θ · log₂|tan(θ/2)|, f'' = -cos θ · log₂|tan(θ/2)| - 1/ln 2 (infinite at 0, π).
    Not a trigonometric polynomial (fourier is None); π-periodic, even in θ.
    """

    key = "ent"
    label = "h₂((1+cos θ)/2)"

    def f(self, th):
        th = np.asarray(th, float)
        c2, s2 = np.cos(th / 2) ** 2, np.sin(th / 2) ** 2
        return -(xlogy(c2, c2) + xlogy(s2, s2)) / LN2

    def df(self, th):
        th = np.asarray(th, float)
        s = np.sin(th)
        with np.errstate(divide="ignore", invalid="ignore"):
            out = -s * np.log(np.abs(np.tan(th / 2))) / LN2
        return np.where(s == 0, 0.0, out)

    def d2f(self, th):
        th = np.asarray(th, float)
        with np.errstate(divide="ignore"):
            return -np.cos(th) * np.log(np.abs(np.tan(th / 2))) / LN2 - 1 / LN2


def _make():
    sq = TrigPoly([0.5, 0, 0.25], key="sq", label="cos²θ")
    c3 = TrigPoly.from_cos_sin(cos={3: 1.0}, key="c3", label="cos 3θ")
    c4 = TrigPoly.from_cos_sin(cos={4: 1.0}, key="c4", label="cos 4θ")
    q4 = TrigPoly.from_cos_sin(
        cos={1: 0.1, 2: 0.4, 3: 0.5, 4: 0.6}, sin={2: 0.3, 3: -0.2, 4: 0.25},
        key="q4", label="0.1cosθ+0.4cos2θ+0.3sin2θ+0.5cos3θ-0.2sin3θ+0.6cos4θ+0.25sin4θ")
    return {c.key: c for c in (sq, c3, c4, q4, Entropy())}


COSTS = _make()
KEYS = tuple(COSTS)


def get_cost(cost) -> Cost:
    """A Cost from a key ('sq', 'c3', 'c4', 'q4', 'ent') or a Cost; refuses anything else."""
    if isinstance(cost, Cost):
        return cost
    if isinstance(cost, str) and cost in COSTS:
        return COSTS[cost]
    raise ValueError(f"unknown cost {cost!r}; known: {', '.join(KEYS)} or a rebit.Cost")


def check_m(m) -> complex:
    """The Bloch number as a complex; refuses |m| > 1 (beyond rounding 1e-12)."""
    m = complex(m)
    if not np.isfinite(m):
        raise ValueError(f"Bloch number {m} is not finite")
    if abs(m) > 1 + 1e-12:
        raise ValueError(f"|m| = {abs(m)} > 1: not a state (the disc is |m| <= 1)")
    if abs(m) > 1:
        m /= abs(m)
    return m
