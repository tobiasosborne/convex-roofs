"""Test the ambient Schur-sector bound, transfer to a proper support, and occupation converse.
From the repository root: bin/light -- .venv/bin/python explore/measures-on-cpn-2/checks/schur_comparison.py
Two qubits, V=span{00,11}. Deterministic quadrature; inequalities tested with tolerance 2e-8.
"""
import math
import numpy as np
from scipy.special import digamma, entr
from scipy.stats import binom
from scipy.integrate import quad_vec


def entropy(probabilities):
    return np.sum(entr(probabilities)) / np.log(2)


def binary(prob):
    return entropy([prob, 1-prob])


def schur_weights(n, dimensions, p):
    # The U(2) character on block j has weights l=j,...,n-j, each once.
    l = np.arange(n+1)
    terms = p**l * (1-p)**(n-l)
    return dimensions * np.array([terms[j:n-j+1].sum() for j in range(len(dimensions))])


largest_error = 0.0
tested_sectors = 0
tested_occupations = 0
for n in (1, 2, 3, 5, 8, 12, 24, 48, 64):
    jvals = np.arange(n//2+1)
    dim = np.array([math.comb(n,j) - (math.comb(n,j-1) if j else 0)
                    for j in jvals], dtype=float)
    yield_per_copy = np.log2(dim)/n
    alpha = 4/(n+4)
    beta = 2/(n+4)
    nsectors = len(jvals)

    def integrand(p):
        # CDKW, Cor. 5.2, largest Schmidt eigenvalue for Haar in C²⊗C².
        weights = 24*(p-0.5)**2 * schur_weights(n,dim,p)
        return np.concatenate([weights, weights*binary(p)])

    integrals, _ = quad_vec(integrand, 0.5, 1.0, epsabs=1e-14, epsrel=1e-12)
    masses = integrals[:nsectors]
    local_dims = n-2*jvals+1
    expected_masses = local_dims**2 / math.comb(n+3,3)
    largest_error = max(largest_error, np.max(np.abs(masses-expected_masses)))
    ambient = integrals[nsectors:]/masses
    row_entropy = np.array([binary(j/n) for j in jvals])
    assert np.all(ambient <= row_entropy+binary(alpha)+alpha+2e-8)
    type_cost = (np.log2(n+2) + 2*np.log2(n+1))/n
    assert np.all(row_entropy <= yield_per_copy+type_cost+2e-8)
    tested_sectors += nsectors
    for occ in range(n+1):
        # Tracing Bob out of one logical Dicke vector gives the uniform Alice type.
        block_weights = np.where(jvals <= min(occ,n-occ), dim/math.comb(n,occ), 0)
        np.testing.assert_allclose(block_weights.sum(), 1, atol=1e-14)
        # Its restricted Husimi height has Beta(occ+1,n-occ+1) law.
        s, t = occ+1, n-occ+1
        restricted = (digamma(s+t+1) - (s*digamma(s+1)+t*digamma(t+1))/(s+t))/np.log(2)
        assert restricted <= block_weights@ambient + binary(beta)+beta+2e-8
        assert restricted <= block_weights@yield_per_copy + type_cost + binary(alpha)+alpha + binary(beta)+beta+2e-8
        tested_occupations += 1
    for p in (0.13, 0.37, 0.5, 0.81):
        probabilities = schur_weights(n,dim,p)
        missing_bits = n*(binary(p)-probabilities@yield_per_copy)
        count_entropy = entropy(binom.pmf(np.arange(n+1), n, p))
        assert missing_bits >= count_entropy-2e-8
assert largest_error < 2e-12
print("sectors, logical occupations, largest sector probability error",
      tested_sectors, tested_occupations, largest_error)
