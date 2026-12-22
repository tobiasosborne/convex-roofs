"""Question: which members of nodes/al-race.md are instances of one inequality, E_F >= tr(W rho) + min_psi [S(psi) - <W>]?
Checks on random pure states that the claimed fields have min >= 0:
 (1) conditional entropy: W = log2 rho - log2 rho_A x 1, tr(W rho) = S(rho_A) - S(rho);
 (2) Chen-Albeverio-Fei: W = s Z^Gamma - c, Z = sign(rho^Gamma), (s, c) a tangent of the isotropic envelope;
 (4) a subspace bound is W = const; (6) a local measurement: W = sum_kl P_kl W_kl P_kl.
And the circle paragraph: bounds 1, 2 and 12 on the disc span{|00>, |11>} against the roof.
Command: bin/light -- .venv/bin/python -B runs/al-race/fields.py"""
import sys
import numpy as np
sys.path.insert(0, "src/al-race")
from alrace import bounds as B, core as C, scalar as S, suite
rng = np.random.default_rng(3)
def log2m(A):
    w, V = np.linalg.eigh(A); return (V * np.log2(w)) @ V.conj().T
def cond_field(r, a, b): return log2m(r) - np.kron(log2m(C.ptrace_B(r, a, b)), np.eye(b))
def caf_field(r, d):
    w, V = np.linalg.eigh(C.ptrans_B(r, d, d)); Z = (V * np.sign(w)) @ V.conj().T
    lam = np.abs(w).sum(); hx, hy = S.iso_envelope(d); i = np.clip(np.searchsorted(hx, lam), 1, len(hx) - 1)
    s = (hy[i] - hy[i-1]) / (hx[i] - hx[i-1]); return s * C.ptrans_B(Z, d, d) + (hy[i] - s * hx[i]) * np.eye(d * d), lam
worst = dict(cond=9, caf=9, local=9)
for t in range(40):
    d = int(rng.integers(2, 5)); r = suite.ginibre(d * d, d * d, rng) if t % 2 else 0.7 * np.outer(v := np.eye(d).ravel() / d**.5, v) + 0.3 * suite.ginibre(d * d, d * d, rng)
    W1 = cond_field(r, d, d); W2, lam = caf_field(r, d)
    assert abs(np.trace(W1 @ r).real - (C.vn_entropy(C.ptrace_B(r, d, d)) - C.vn_entropy(r))) < 1e-10
    assert abs(np.trace(W2 @ r).real - S.iso_lower(d, lam)) < 1e-6
    p = rng.standard_normal((4000, d * d)) + 1j * rng.standard_normal((4000, d * d)); p[::2] *= rng.random(d * d) ** 4
    p[1::4] = np.eye(d).ravel() + .1 * p[1::4]
    p /= np.linalg.norm(p, axis=1)[:, None]; E = C.entanglement(p, d, d)
    for k, W in (("cond", W1), ("caf", W2)):
        worst[k] = min(worst[k], (E - np.einsum("ni,ij,nj->n", p.conj(), W, p).real).min())
    if d == 4:                      # sectors {0,1},{2,3} on both sides, each block with its conditional-entropy field
        W = np.zeros((16, 16), complex)
        for I in ([0, 1], [2, 3]):
            for J in ([0, 1], [2, 3]):
                ix = [a * 4 + b for a in I for b in J]; b = r[np.ix_(ix, ix)]; W[np.ix_(ix, ix)] = cond_field(b / np.trace(b).real, 2, 2)
        worst["local"] = min(worst["local"], (E - np.einsum("ni,ij,nj->n", p.conj(), W, p).real).min())
print("least S - <W> over random pure states (must be >= 0 up to rounding):", worst)
h = S.h2; th = np.linspace(0, 2 * np.pi, 400001); f = h((1 + np.cos(th)) / 2); e2 = e12 = g1 = 0
for _ in range(60):
    R, a = np.sqrt(rng.random()) * .98, rng.random() * 2 * np.pi; z, x = R * np.cos(a), R * np.sin(a); y = np.sqrt(1 - x * x)
    E = float(h((1 + y) / 2)); rho = np.zeros((4, 4)); rho[0, 0], rho[3, 3], rho[0, 3], rho[3, 0] = (1 + z) / 2, (1 - z) / 2, x / 2, x / 2
    st = C.State(rho, (2, 2)); assert abs(np.abs(np.linalg.eigvalsh(C.ptrans_B(rho, 2, 2))).sum() - 1 - abs(x)) < 1e-12
    e2 = max(e2, abs(B.caf(st).value - E)); s = x / y / 2 * np.log2((1 + y) / (1 - y)); e12 = max(e12, abs(s * x + (f - s * np.sin(th)).min() - E))
    c = float(h((1 + z) / 2) - h((1 + R) / 2)); assert abs(c - B.cond(st).value) < 1e-9 or c < 1e-9; assert c <= E + 1e-12; g1 = max(g1, E - c)
print(f"disc: |bound 2 - roof| <= {e2:.1e}, |tangent field - roof| <= {e12:.1e}, roof - bound 1 up to {g1:.3f}")
zz = np.sqrt(np.linspace(0, 1, 401)); best = 0
for R in np.linspace(.01, .9999, 300):
    a = np.linspace(0, np.pi, 721); best = max(best, (h((1 + np.sqrt(1 - (R * np.sin(a))**2)) / 2) - h((1 + R * np.cos(a)) / 2) + h((1 + R) / 2)).max())
print("largest loss of bound 1 on a grid of the disc:", best)
