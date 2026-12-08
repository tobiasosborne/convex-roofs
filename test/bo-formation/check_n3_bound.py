"""N = 3 mixed-state example of bo-formation: 3s <= g(q) for every state, equality at the a,b,b,a vector."""
import numpy as np
rng = np.random.default_rng(1)
g = lambda q: 2*np.sqrt(3*q*(1-q)) + 2*q
worst = -np.inf
for _ in range(200000):
    A = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
    G = A @ A.conj().T; G /= np.trace(G).real
    q = (G[1, 1] + G[2, 2]).real
    s = (2/3)*(np.sqrt(3)*G[0, 1] + 2*G[1, 2] + np.sqrt(3)*G[2, 3]).real
    worst = max(worst, 3*s - g(q))
assert worst <= 1e-12
for s in np.linspace(0, 1, 41):
    b = 3/16*(1 + s - np.sqrt((1 - s)*(1 + 3*s))); a = 0.5 - b
    assert abs(g(2*b) - 3*s) < 1e-12 and a >= -1e-15
    L = (1 + s - np.sqrt((1 - s)*(1 + 3*s)))/12
    assert abs(L - 4*b/9) < 1e-15
print(f"max of 3s - g(q) over 200000 random states: {worst:.3e} (<= 0); vector attains at 41 values of s")
