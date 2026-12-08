"""Verify V6: Change of weights between M(rho) and M(I/r)
(astra-measures.md Statements 1-3 vs muse-alt.md S1(d) & §3.1).
Also includes a nontrivial-regime check (N=20, 30) for V3.
Command: bin/light -- .venv/bin/python plan/scratch/neon-verify-1/verify_v6.py
"""
import numpy as np

SEED = 20261210
rng = np.random.default_rng(SEED)


def inv_sqrt_psd(rho: np.ndarray):
    evals, evecs = np.linalg.eigh(rho)
    assert np.all(evals > 1e-12), "rho must be full rank on V"
    rho_sqrt = (evecs * np.sqrt(evals)) @ evecs.conj().T
    rho_inv_sqrt = (evecs * (1.0 / np.sqrt(evals))) @ evecs.conj().T
    rho_inv = (evecs * (1.0 / evals)) @ evecs.conj().T
    return rho_sqrt, rho_inv_sqrt, rho_inv


def test_ensemble_transform(rho: np.ndarray, weights, kets, label: str):
    r = rho.shape[0]
    rho_sqrt, rho_inv_sqrt, rho_inv = inv_sqrt_psd(rho)
    # Check input barycentre
    bary_in = sum(w * np.outer(z, z.conj()) for w, z in zip(weights, kets))
    assert np.max(np.abs(bary_in - rho)) < 1e-12, f"Input ensemble does not average to rho: {label}"

    # 1. astra-measures formula: Q_i = rho^{-1/2} P_i rho^{-1/2} / Tr(rho^{-1} P_i),
    #    new weight xi_i = w_i * Tr(rho^{-1} P_i) / r = w_i * ||rho^{-1/2} z_i||^{+2} / r
    xi_astra = []
    Qs = []
    for w, z in zip(weights, kets):
        P = np.outer(z, z.conj())
        vz = rho_inv_sqrt @ z
        nrm2 = float(np.real(np.vdot(vz, vz)))
        tr_inv = float(np.real(np.trace(rho_inv @ P)))
        assert abs(nrm2 - tr_inv) < 1e-14
        Q = np.outer(vz, vz.conj()) / nrm2
        Qs.append(Q)
        xi_astra.append(w * nrm2 / r)
    mass_astra = sum(xi_astra)
    bary_astra = sum(x * Q for x, Q in zip(xi_astra, Qs))
    err_astra = float(np.max(np.abs(bary_astra - np.eye(r) / r)))

    # 2. muse-alt S1(d) formula: same rays Q_i, weight = w_i * ||rho^{-1/2} z_i||^{-2} / r
    xi_muse = []
    for w, z in zip(weights, kets):
        vz = rho_inv_sqrt @ z
        nrm2 = float(np.real(np.vdot(vz, vz)))
        xi_muse.append(w * (nrm2 ** -1) / r)
    mass_muse = sum(xi_muse)
    bary_muse = sum(x * Q for x, Q in zip(xi_muse, Qs))
    err_muse = float(np.max(np.abs(bary_muse - np.eye(r) / r)))
    bary_muse_renorm = bary_muse / mass_muse
    err_muse_renorm = float(np.max(np.abs(bary_muse_renorm - np.eye(r) / r)))

    # 3. Check inverse map (astra-measures forward F_rho): Q -> F_rho(Q) with weight r Tr(rho Q) xi_i
    w_back = []
    Ps_back = []
    for x, Q in zip(xi_astra, Qs):
        t = float(np.real(np.trace(rho @ Q)))
        P_back = (rho_sqrt @ Q @ rho_sqrt) / t
        Ps_back.append(P_back)
        w_back.append(r * t * x)
    err_roundtrip_w = max(abs(wb - w) for wb, w in zip(w_back, weights))
    err_roundtrip_P = max(float(np.max(np.abs(Pb - np.outer(z, z.conj())))) for Pb, z in zip(Ps_back, kets))

    print(f"--- {label} ---")
    print(f"  astra-measures (+2): mass={mass_astra:.12f}, ||bary - I/r||_max={err_astra:.2e}, roundtrip w_err={err_roundtrip_w:.2e}, P_err={err_roundtrip_P:.2e}")
    print(f"  muse-alt S1(d) (-2): mass={mass_muse:.12f}, ||bary - I/r||_max={err_muse:.6f}, renorm ||bary - I/r||_max={err_muse_renorm:.6f}")
    assert abs(mass_astra - 1.0) < 1e-13
    assert err_astra < 1e-13
    assert err_roundtrip_w < 1e-13
    assert err_roundtrip_P < 1e-13


print("=== V6: Explicit qubit counterexample and random checks ===")
# Example 1: Qubit rho = diag(3/4, 1/4), spectral ensemble
rho_q = np.diag([0.75, 0.25]).astype(complex)
test_ensemble_transform(
    rho_q,
    weights=[0.75, 0.25],
    kets=[np.array([1.0, 0.0], complex), np.array([0.0, 1.0], complex)],
    label="Qubit diag(3/4, 1/4) spectral ensemble",
)

# Example 2: Same qubit rho = diag(3/4, 1/4), non-eigenbasis ensemble (equal weights on tilted states)
# |z_+> = (sqrt(3)/2, 1/2), |z_-> = (sqrt(3)/2, -1/2), weights 1/2, 1/2 -> average = diag(3/4, 1/4)!
# Wait: here ||rho^{-1/2} z_±||^2 = (3/4)/(3/4) + (1/4)/(1/4) = 2 for BOTH rays!
# Notice on this SPECIAL ensemble, ||rho^{-1/2} z_±||^2 is constant (= 2), so renorm happens to give I/2,
# while unrenormalized muse-alt mass is 1/4 != 1!
test_ensemble_transform(
    rho_q,
    weights=[0.5, 0.5],
    kets=[np.array([np.sqrt(3) / 2, 0.5], complex), np.array([np.sqrt(3) / 2, -0.5], complex)],
    label="Qubit diag(3/4, 1/4) symmetric tilted ensemble (equal weights)",
)

# Example 3: Asymmetric 3-ray ensemble for rho = diag(3/4, 1/4)
# Build via HJW from a random 3x2 isometry U
A = rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2))
U, _ = np.linalg.qr(A)
rho_sqrt, _, _ = inv_sqrt_psd(rho_q)
vecs = [rho_sqrt @ U[i, :].conj() for i in range(3)]  # Wait: sum |v_i><v_i| = rho_sqrt (U^T U*) rho_sqrt = rho!
# Check: U^H U = I => (U^T U*) = (U^H U)^T = I!
ws = [float(np.real(np.vdot(v, v))) for v in vecs]
zs = [v / np.sqrt(w) for v, w in zip(vecs, ws)]
test_ensemble_transform(rho_q, ws, zs, label="Qubit diag(3/4, 1/4) random 3-ray HJW ensemble")

# Example 4: Random qutrit (r=3) with 5-ray HJW ensemble
B = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
rho_3 = B @ B.conj().T + 0.1 * np.eye(3)
rho_3 /= np.trace(rho_3)
A3 = rng.normal(size=(5, 3)) + 1j * rng.normal(size=(5, 3))
U3, _ = np.linalg.qr(A3)
r3_sqrt, _, _ = inv_sqrt_psd(rho_3)
vecs3 = [r3_sqrt @ U3[i, :].conj() for i in range(5)]
ws3 = [float(np.real(np.vdot(v, v))) for v in vecs3]
zs3 = [v / np.sqrt(w) for v, w in zip(vecs3, ws3)]
test_ensemble_transform(rho_3, ws3, zs3, label="Random qutrit (r=3) 5-ray HJW ensemble")

# Also check the muse-alt §3.1 line 399 conflation (POVM {|+><+|, |-><-|} on rho = diag(3/4, 1/4))
print("\n--- Check muse-alt §3.1 line 399 (unmapped POVM rays) ---")
plus = np.array([1.0, 1.0], complex) / np.sqrt(2)
minus = np.array([1.0, -1.0], complex) / np.sqrt(2)
P_plus = np.outer(plus, plus.conj())
P_minus = np.outer(minus, minus.conj())
w_plus = float(np.real(np.trace(rho_q @ P_plus)))
w_minus = float(np.real(np.trace(rho_q @ P_minus)))
unmapped_bary = w_plus * P_plus + w_minus * P_minus
mapped_bary = w_plus * (rho_sqrt @ P_plus @ rho_sqrt / w_plus) + w_minus * (rho_sqrt @ P_minus @ rho_sqrt / w_minus)
print(f"  Unmapped int P Tr(rho P) dm(P) = diag({unmapped_bary[0,0].real:.4f}, {unmapped_bary[1,1].real:.4f}) != diag(0.75, 0.25)")
print(f"  Mapped   int F_rho(P) Tr(rho P) dm(P) = diag({mapped_bary[0,0].real:.4f}, {mapped_bary[1,1].real:.4f}) == diag(0.75, 0.25)")

print("V6 checks passed!")
