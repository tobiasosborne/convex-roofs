"""Check the phase-flipped Bell example and the two-copy test.

Run from /home/tobias/Projects/convex-roofs:
    bin/light -- .venv/bin/python scratch/measures-on-cpn/beyond_check.py
"""

import math

import numpy as np


def binary_entropy(x):
    return -sum(t * math.log2(t) for t in (x, 1 - x) if t > 0)


def partial_transpose(operator):
    return operator.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)


u = np.array([1.0, 0.0, 0.0, 1.0]) / math.sqrt(2)
v = np.array([1.0, 0.0, 0.0, -1.0]) / math.sqrt(2)
phi_plus, phi_minus = (np.outer(x, x) for x in (u, v))
swap = np.eye(16).reshape(4, 4, 4, 4).transpose(1, 0, 2, 3).reshape(16, 16)
for p in (0, 0.25, 0.5):
    state = (1 - p) * phi_plus + p * phi_minus
    log_negativity = math.log2(np.linalg.norm(partial_transpose(state), ord='nuc'))
    formation = binary_entropy(0.5 + math.sqrt(p * (1 - p)))
    distillation = 1 - binary_entropy(p)
    iid = np.kron(state, state)
    exchangeable = (1 - p) * np.kron(phi_plus, phi_plus) + p * np.kron(phi_minus, phi_minus)
    assert np.isclose(np.trace(swap @ exchangeable), 1.0, atol=1e-12, rtol=0)
    assert np.isclose(np.trace(swap @ iid), (1 - p)**2 + p**2, atol=1e-12, rtol=0)
    assert np.isclose(log_negativity, math.log2(2 * (1 - p)), atol=1e-12, rtol=0)
    assert distillation <= formation + 1e-12
    print(f'p={p:.2f}  E_D={distillation:.9f}  E_F={formation:.9f}'
          f'  log-negativity={log_negativity:.9f}  iid swap={np.trace(swap @ iid):.9f}')

# For d_A=2 the spin N/2-j block has one vector at each weight i=j,...,N-j
# times multiplicity C(N,j)-C(N,j-1). Check direct-sum entropy and the bound.
for copies in (1, 2, 5, 10):
    for first_weight in (0.25, 0.5, 1.0):
        sector_weights, sector_entropies, yields = [], [], []
        for j in range(copies // 2 + 1):
            previous = math.comb(copies, j - 1) if j else 0
            multiplicity = math.comb(copies, j) - previous
            values = np.array([first_weight**(copies-i) * (1-first_weight)**i
                               for i in range(j, copies-j+1)])
            if values.sum() == 0:
                continue
            nonzero = values[values > 0] / values.sum()
            sector_weights.append(values.sum() * multiplicity)
            yields.append(math.log2(multiplicity))
            sector_entropies.append(-nonzero @ np.log2(nonzero))
        q = np.array(sector_weights)
        gap = copies * binary_entropy(first_weight) - q @ yields
        correction = -q @ np.log2(q) + q @ sector_entropies
        assert np.isclose(q.sum(), 1, atol=1e-12, rtol=0)
        assert np.isclose(gap, correction, atol=1e-12, rtol=0)
        assert -1e-12 <= gap <= math.log2(math.comb(copies + 3, 3)) + 1e-12
print('Schur direct-sum entropy identity: 12 qubit cases, tolerance 1e-12.')
