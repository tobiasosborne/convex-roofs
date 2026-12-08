# Br5: is Gottlieb Prop. 4 exact at finite N, or only in the limit N -> infinity?
# Qubit, T = 0, V = Z (x) Z.  H_N = (1/(N-1)) sum_{i<j} Z_i Z_j on Sym^N C^2; Gibbs at beta/N.
# Condensate symbol: <z^N|H_N|z^N> = N * y_Z^2 / 2, so the claimed law is exp(-beta y_Z^2/2) dnu.
# Compare the two-body marginal's weight on the triplet-zero vector (|01>+|10>)/sqrt2.
import numpy as np
from math import comb
from scipy.integrate import quad

def gibbs_T0_weight(N, beta):
    # Dicke basis |N,m>, m = number of up bosons; M = 2m - N, sum_{i<j} Z_i Z_j = (M^2 - N)/2
    ms = np.arange(N + 1)
    M = 2 * ms - N
    E = (M**2 - N) / 2 / (N - 1)
    w = np.exp(-beta / N * E); w /= w.sum()
    # two-body marginal of Dicke |N,m> on T0: prob that two given bosons are one up one down
    p01 = np.array([2 * m * (N - m) / (N * (N - 1)) for m in ms])
    return float((w * p01).sum())

def mixture_T0_weight(beta):
    # x = cos(theta) uniform on [-1,1]; |<T0|z z>|^2 = (1 - x^2)/2
    num = quad(lambda x: (1 - x * x) / 2 * np.exp(-beta * x * x / 2), -1, 1)[0]
    den = quad(lambda x: np.exp(-beta * x * x / 2), -1, 1)[0]
    return num / den

for beta in [2.0, 10.0]:
    print(f"beta={beta}: mixture (Gottlieb limit law) T0 weight = {mixture_T0_weight(beta):.6f}")
    for N in [2, 3, 4, 8, 32, 256, 2048]:
        print(f"   N={N:5d}: Gibbs two-body marginal T0 weight = {gibbs_T0_weight(N, beta):.6f}")

# side checks: B1 constant c_l at r=3, l=2, and Z_1 at r=3 (Monte Carlo over nu)
rng = np.random.default_rng(1)
r = 3; S = 400000
z = rng.normal(size=(S, r)) + 1j * rng.normal(size=(S, r)); z /= np.linalg.norm(z, axis=1)[:, None]
k = np.array([0.7, -0.4, 1.3])
Z1_mc = np.mean(np.exp((np.abs(z)**2) @ k))
Z1_cf = 2 * sum(np.exp(k[i]) / np.prod([k[i] - k[j] for j in range(r) if j != i]) for i in range(r))
print(f"Z_1 r=3: Monte Carlo {Z1_mc:.5f}, closed form {Z1_cf:.5f}")
# l = 2: a harmonic K on Sym^2 C^3 = operator with zero one-particle partial trace.
# Build a random Hermitian operator on C^3 (x) C^3 supported on Sym^2, project out partial-trace part numerically.
d = r
idx = [(i, j) for i in range(d) for j in range(d)]
Psym = np.zeros((d*d, d*d))
for a, (i, j) in enumerate(idx):
    Psym[a, i*d+j] += .5; Psym[a, j*d+i] += .5
A = rng.normal(size=(d*d, d*d)) + 1j * rng.normal(size=(d*d, d*d)); A = A + A.conj().T
A = Psym @ A @ Psym
# linear map K -> partial trace over second particle; find kernel component by least squares projection
def ptr(K): return np.einsum('ijkj->ik', K.reshape(d, d, d, d))
# basis of symmetric-supported Hermitian ops; solve for K in kernel closest to A
basis = []
for a in range(d*d):
    for b in range(d*d):
        E = np.zeros((d*d, d*d), complex); E[a, b] = 1
        basis.append(Psym @ E @ Psym)
Bm = np.array([b.ravel() for b in basis]).T
Cm = np.array([ptr(b).ravel() for b in basis]).T
# kernel of Cm restricted to span: use SVD
u, s, vh = np.linalg.svd(Cm)
null = vh[np.sum(s > 1e-9):].conj().T
coef = null @ (np.linalg.pinv(Bm @ null) @ A.ravel())
K = (Bm @ coef).reshape(d*d, d*d); K = (K + K.conj().T) / 2
assert np.abs(ptr(K)).max() < 1e-8
zz = np.einsum('si,sj->sij', z, z).reshape(S, d*d)
sym = np.real(np.einsum('si,ij,sj->s', zz.conj(), K, zz))
c2 = 1 / (comb(2*2 + r - 1, r - 1) * comb(4, 2))
print(f"B1 r=3 l=2: int s(K)^2 dnu = {np.mean(sym**2):.6f}, c_2 Tr K^2 = {c2*np.trace(K@K).real:.6f}")
