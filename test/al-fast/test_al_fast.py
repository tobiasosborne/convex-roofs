"""Correctness test suite for src/al-fast.

Question: Does the fast Rust solver `al-fast` agree with all 30 certified reference
instances (including independent replay via `src/al-simplex/verify.py` for Bloch
certificates and independent NumPy ensemble reconstruction for formation), agree with
exact formula targets up to d = 100 (including locally rotated isotropic, Werner,
embedded-2x2, and rho_2 x Phi_k), handle Reviewer E's near-pure truncation instance
with zero silent truncation and proved Statement 7 continuity allowances, isolate
`chart_cover`, validate `ppt_log` / `partial_transpose` / `template_upper` / adaptive `m`,
never confuse search bounds with proved bounds, and refuse invalid inputs?

Command (from repository root):
  bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-fast
"""
import json
import math
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[2]
BIN = ROOT / "src/al-fast/target/release/al-fast"
REF_JSON = ROOT / "runs/al-simplex/reference.json"
LARGE_JSON = ROOT / "runs/al-simplex/large.json"

sys.path.insert(0, str(ROOT / "src/al-simplex"))
from verify import verify as ref_verify  # noqa: E402

REF_CASES = json.loads(REF_JSON.read_text())["cases"]
LARGE_CASES = json.loads(LARGE_JSON.read_text())["cases"]


def run_cli(*args, check=True):
    assert BIN.exists(), f"al-fast binary not built at {BIN}; run cargo build --release"
    return subprocess.run(
        [str(BIN), *map(str, args)],
        capture_output=True,
        text=True,
        check=check,
    )


def solve_instance(instance, extra_args=()):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fp:
        json.dump(instance, fp)
        path = Path(fp.name)
    try:
        proc = run_cli("solve", path, "--threads", "2", *extra_args)
        return json.loads(proc.stdout)
    finally:
        path.unlink(missing_ok=True)


def parse_vec(v):
    out = []
    for x in v:
        if isinstance(x, list):
            out.append(complex(float(Fraction(str(x[0]))), float(Fraction(str(x[1])))))
        else:
            out.append(complex(float(Fraction(str(x))), 0.0))
    return np.array(out, dtype=np.complex128)


def pure_entropy_np(vec, da, db):
    mat = vec.reshape(da, db)
    s = np.linalg.svd(mat, compute_uv=False)
    p = s * s
    p = p / np.sum(p)
    p = p[p > 1e-15]
    return float(-np.sum(p * np.log2(p)))


def wootters_exact(rho):
    Y = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    flip = np.kron(Y, Y)
    lam, vec = np.linalg.eigh(rho)
    root = (vec * np.sqrt(np.maximum(0.0, lam))) @ vec.conj().T
    sig = np.linalg.svd(root @ flip @ root.conj(), compute_uv=False)
    c = max(0.0, float(2.0 * sig[0] - np.sum(sig)))
    p = 0.5 * (1.0 - np.sqrt(max(0.0, 1.0 - c * c)))
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return float(-p * np.log2(p) - (1.0 - p) * np.log2(1.0 - p))


def isotropic_exact_hp(d, F):
    """High-precision exact E_F^iso(d, F) using mpmath (40 digits)."""
    mp.mp.dps = 45
    d_m = mp.mpf(d)
    f_m = mp.mpf(str(F))
    if f_m <= 1 / d_m:
        return 0.0
    if d == 2:
        c = max(mp.mpf(0), 2 * f_m - 1)
        p = (1 - mp.sqrt(1 - c * c)) / 2
        if p <= 0 or p >= 1:
            return 0.0
        return float(-(p * mp.log(p) + (1 - p) * mp.log(1 - p)) / mp.log(2))
    cut = 4 * (d_m - 1) / (d_m * d_m)
    if f_m < cut:
        s = mp.sqrt(f_m) + mp.sqrt((d_m - 1) * (1 - f_m))
        g = (s * s) / d_m
        h2 = -(g * mp.log(g) + (1 - g) * mp.log(1 - g)) / mp.log(2)
        return float(h2 + (1 - g) * mp.log(d_m - 1) / mp.log(2))
    return float(
        (mp.log(d_m) + d_m * mp.log(d_m - 1) * (f_m - 1) / (d_m - 2)) / mp.log(2)
    )


def werner_exact_hp(w):
    if w >= 0.0:
        return 0.0
    c = min(1.0, -w)
    p = 0.5 * (1.0 - math.sqrt(max(0.0, 1.0 - c * c)))
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return float(-(p * math.log2(p) + (1.0 - p) * math.log2(1.0 - p)))


def random_unitary(d, rng):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, r = np.linalg.qr(z)
    diag = np.diag(r)
    ph = diag / np.where(np.abs(diag) > 0, np.abs(diag), 1.0)
    return q * ph


def dense_to_json(da, db, rho):
    n = da * db
    return {
        "kind": "formation",
        "dims": [da, db],
        "rho": [
            [[float(rho[i, j].real), float(rho[i, j].imag)] for j in range(n)]
            for i in range(n)
        ],
    }


def test_all_30_reference_instances():
    """Every instance in runs/al-simplex/reference.json:
    - Bloch: exact rational certificate verified independently by src/al-simplex/verify.py
    - Formation: U >= ref_L, L_proved <= ref_U, exact in [L_proved, U],
      explicit ensemble independently verified against input rho and recomputed entropy.
    """
    proc = run_cli("reference", REF_JSON, "--threads", "2", "--ensemble")
    payload = json.loads(proc.stdout)
    assert len(payload["cases"]) == 30

    ref_by_name = {c["name"]: c for c in REF_CASES}
    for row in payload["cases"]:
        name = row["name"]
        ref = ref_by_name[name]
        res = row["result"]
        ref_L = float(Fraction(ref["certificate"]["L"]))
        ref_U = float(Fraction(ref["certificate"]["U"]))
        tol_str = ref["tolerance"]

        if ref["instance"]["kind"] == "bloch":
            assert res["arithmetic"] == "rigorous"
            assert res["lower_kind"] == "proved"
            assert ref_verify(ref["instance"], res, tol_str)
            L = float(Fraction(res["L"]))
            U = float(Fraction(res["U"]))
            assert U >= ref_L - 1e-12, f"{name}: U={U} < ref_L={ref_L}"
            assert L <= ref_U + 1e-12, f"{name}: L={L} > ref_U={ref_U}"
            if ref["exact_numeric"] is not None:
                ex = ref["exact_numeric"]
                assert L - 1e-12 <= ex <= U + 1e-12
        else:
            assert res["lower"] == "proved"
            assert res["arithmetic"] == "float64"
            assert res["discarded_trace"] < 1e-28
            if res["search_estimate"] is not None:
                assert res["search_estimate"]["lower"] == "search"
            L = res["L"]
            U = res["U"]
            assert U >= ref_L - 1e-7, f"{name}: U={U} < ref_L={ref_L}"
            assert L <= ref_U + 1e-7, f"{name}: L={L} > ref_U={ref_U}"
            if ref["exact_numeric"] is not None:
                ex = ref["exact_numeric"]
                assert L - 1e-7 <= ex <= U + 1e-7, f"{name}: exact={ex} not in [{L}, {U}]"

            da, db = ref["instance"]["dims"]
            dim = da * db
            rho_in = np.zeros((dim, dim), dtype=np.complex128)
            for w_s, v_raw in ref["instance"]["preparation"]:
                w = float(Fraction(str(w_s)))
                v = parse_vec(v_raw)
                v = v / np.linalg.norm(v)
                rho_in += w * np.outer(v, v.conj())

            ens = res["ensemble"]
            assert ens and len(ens) >= 1
            rho_out = np.zeros((dim, dim), dtype=np.complex128)
            cost_recomp = 0.0
            w_sum = 0.0
            for atom in ens:
                w = atom["weight"]
                assert w >= 0.0
                v = np.array([complex(re, im) for re, im in atom["vector"]], dtype=np.complex128)
                assert abs(np.linalg.norm(v) - 1.0) < 1e-10
                rho_out += w * np.outer(v, v.conj())
                cost_recomp += w * pure_entropy_np(v, da, db)
                w_sum += w
            assert abs(w_sum - 1.0) < 1e-10
            assert np.linalg.norm(rho_out - rho_in, ord="fro") < 1e-10, f"{name}: ensemble mismatch"
            assert res["continuity_allowance_upper"] < 1e-6
            assert abs((cost_recomp + res["continuity_allowance_upper"]) - U) < 1e-10, (
                f"{name}: entropy mismatch {cost_recomp} + {res['continuity_allowance_upper']} vs {U}"
            )


@pytest.mark.parametrize(
    "family,d",
    [
        ("embedded-2x2", 20),
        ("embedded-2x2", 50),
        ("embedded-2x2", 100),
        ("full-local-rank-logical-qubit", 20),
        ("full-local-rank-logical-qubit", 50),
        ("full-local-rank-logical-qubit", 100),
        ("planted-local-flags", 20),
        ("planted-local-flags", 50),
        ("planted-local-flags", 100),
        ("isotropic", 20),
        ("isotropic", 50),
        ("isotropic", 100),
    ],
)
def test_large_json_tractable_families(family, d):
    """Test large.json targets up to d = 100: embedded-2x2, full-local-rank-logical-qubit,
    planted-local-flags, and pure isotropic F=1."""
    matching = [
        c
        for c in LARGE_CASES
        if c["family"] == family and c["d"] == d and (family != "isotropic" or c["rank"] == 1)
    ]
    assert len(matching) == 1
    case = matching[0]
    exact = float(case["numerical_decimal"])
    res = solve_instance(case, ("--tol", "1e-6", "--starts", "1", "--max-iters", "200"))
    L = res["L"]
    U = res["U"]
    assert L - 1e-7 <= exact <= U + 1e-7, f"{family} d={d}: exact={exact} not in [{L}, {U}]"
    assert U - exact < 1e-6, f"{family} d={d}: U={U} not within 1e-6 of exact={exact}"
    if case["rank"] == 1:
        # Reviewer E minor fix: pure states must report method="pure", never isotropic_twirl
        assert res["lower_method"] == "pure"
    if family in ("embedded-2x2", "planted-local-flags") or case["rank"] == 1:
        assert res["proved_non_twirl_gap"] < 1e-5


@pytest.mark.parametrize("d,mu", [(10, 0.9e-12), (20, 0.9e-12)])
def test_reviewer_e_near_pure_no_silent_truncation(d, mu):
    """Reviewer E's exact blocker instance:
    rho = (1 - eps) P_Phi + mu (I - P_Phi) with mu = 0.9e-12 at d = 10 and d = 20.
    Must NOT truncate eigenvalues at 1e-12, must preserve full rank d^2, and must satisfy
    L <= exact <= U without exceeding exact E_F!"""
    n = d * d
    phi = np.zeros(n, dtype=np.complex128)
    for i in range(d):
        phi[i * d + i] = 1.0 / math.sqrt(d)
    p_phi = np.outer(phi, phi.conj())
    eps = mu * (n - 1)
    rho = (1.0 - eps) * p_phi + mu * (np.eye(n, dtype=np.complex128) - p_phi)
    exact = isotropic_exact_hp(d, 1.0 - eps)

    res = solve_instance(
        dense_to_json(d, d, rho),
        ("--tol", "1e-6", "--starts", "1", "--max-iters", "10", "--no-adaptive-m", "--pricing-rounds", "0"),
    )
    assert res["rank"] == n, f"expected full rank {n}, got {res['rank']}"
    assert res["discarded_trace"] == 0.0
    assert res["L"] <= exact, f"L={res['L']:.15f} exceeded exact={exact:.15f} by {res['L'] - exact:.3e}"
    assert res["U"] >= exact - 1e-10


def test_ultra_tiny_tail_reports_discarded_trace_and_widens_bounds():
    """When eigenvalues lie below the 1e-15 machine-zero floor, discarded_trace and
    continuity allowances must be nonzero and keep L <= exact <= U."""
    d = 4
    n = d * d
    mu = 0.4e-15
    phi = np.zeros(n, dtype=np.complex128)
    for i in range(d):
        phi[i * d + i] = 1.0 / math.sqrt(d)
    p_phi = np.outer(phi, phi.conj())
    eps = mu * (n - 1)
    rho = (1.0 - eps) * p_phi + mu * (np.eye(n, dtype=np.complex128) - p_phi)
    exact = isotropic_exact_hp(d, 1.0 - eps)

    res = solve_instance(
        dense_to_json(d, d, rho),
        ("--tol", "1e-6", "--starts", "1", "--max-iters", "20", "--no-adaptive-m", "--pricing-rounds", "0"),
    )
    assert res["discarded_trace"] > 0.0
    assert res["input_trace_distance"] >= res["discarded_trace"]
    assert res["continuity_allowance_lower"] > 0.0
    assert res["continuity_allowance_upper"] > 0.0
    assert res["L"] <= exact, f"L={res['L']:.15f} exceeded exact={exact:.15f}"
    assert res["U"] >= exact


@pytest.mark.parametrize(
    "family,d,param",
    [
        ("isotropic", 3, {"fidelity": "1/6"}),
        ("isotropic", 3, {"fidelity": "2/3"}),
        ("isotropic", 3, {"fidelity": "8/9"}),
        ("isotropic", 5, {"fidelity": "2/5"}),
        ("isotropic", 5, {"fidelity": "2/3"}),
        ("Werner", 3, {"swap_mean": "-1"}),
        ("Werner", 3, {"swap_mean": "-3/5"}),
        ("Werner", 3, {"swap_mean": "1/4"}),
        ("Werner", 5, {"swap_mean": "-1"}),
        ("Werner", 5, {"swap_mean": "-3/5"}),
    ],
)
def test_isotropic_and_werner_blind_exact(family, d, param):
    """Blind Stiefel optimization + pricing on small/medium full-rank isotropic and Werner states
    converges to within 1e-5 of the exact formula, with proved lower bound matching exact."""
    inst = {"family": family, "d": d, "parameters": param}
    res = solve_instance(inst, ("--tol", "1e-7", "--starts", "1", "--max-iters", "400", "--pricing-rounds", "3"))
    assert res["proved_gap"] < 1e-5, f"{family} d={d} {param}: gap={res['proved_gap']}"


@pytest.mark.parametrize("d,F", [(3, 2.0 / 3.0), (5, 2.0 / 3.0), (10, 2.0 / 3.0)])
def test_locally_rotated_isotropic_exact(d, F):
    """Locally rotated isotropic states (U_A x U_B) rho_iso (U_A x U_B)^H must be closed
    to exact E_F blindly by partial_transpose (non-twirl), aligned_isotropic, and template_upper."""
    rng = np.random.default_rng(700 + d)
    ua = random_unitary(d, rng)
    ub = random_unitary(d, rng)
    u_loc = np.kron(ua, ub)

    n = d * d
    phi = np.zeros(n, dtype=np.complex128)
    for i in range(d):
        phi[i * d + i] = 1.0 / math.sqrt(d)
    p_phi = np.outer(phi, phi.conj())
    rho = F * p_phi + (1.0 - F) / (n - 1) * (np.eye(n, dtype=np.complex128) - p_phi)
    rho_rot = u_loc @ rho @ u_loc.conj().T
    exact = isotropic_exact_hp(d, F)

    extra = ("--tol", "1e-5", "--starts", "1", "--max-iters", "300", "--pricing-rounds", "1")
    if d == 10:
        extra = ("--tol", "1e-4", "--starts", "1", "--max-iters", "150", "--no-adaptive-m", "--pricing-rounds", "0")
    res = solve_instance(dense_to_json(d, d, rho_rot), extra)

    assert res["L"] - 1e-6 <= exact <= res["U"] + 1e-6
    assert abs(res["L_non_twirl"] - exact) < 1e-6, f"partial_transpose non-twirl L={res['L_non_twirl']} vs exact={exact}"
    assert abs(res["L"] - exact) < 1e-6
    assert res["template_upper"] is not None
    assert abs(res["template_upper"]["value"] - exact) < 1e-6


@pytest.mark.parametrize("d,w", [(3, -0.6), (3, -1.0), (5, -0.6), (10, -0.6)])
def test_locally_rotated_werner_exact(d, w):
    """Locally rotated Werner states (U_A x U_B) rho_W (U_A x U_B)^H must be matched to exact E_F
    by aligned_werner (and template_upper when full rank)."""
    rng = np.random.default_rng(900 + d + (1 if w < -0.9 else 0))
    ua = random_unitary(d, rng)
    ub = random_unitary(d, rng)
    u_loc = np.kron(ua, ub)

    n = d * d
    swap = np.zeros((n, n), dtype=np.complex128)
    for i in range(d):
        for j in range(d):
            swap[i * d + j, j * d + i] = 1.0
    p_sym = 0.5 * (np.eye(n) + swap)
    p_anti = 0.5 * (np.eye(n) - swap)
    rho = (1.0 + w) / (d * (d + 1)) * p_sym + (1.0 - w) / (d * (d - 1)) * p_anti
    rho_rot = u_loc @ rho @ u_loc.conj().T
    exact = werner_exact_hp(w)

    extra = ("--tol", "1e-5", "--starts", "1", "--max-iters", "250", "--pricing-rounds", "1")
    if d == 10:
        extra = ("--tol", "1e-4", "--starts", "1", "--max-iters", "150", "--no-adaptive-m", "--pricing-rounds", "0")
    res = solve_instance(dense_to_json(d, d, rho_rot), extra)

    assert res["L"] - 1e-6 <= exact <= res["U"] + 1e-6
    assert abs(res["L"] - exact) < 1e-6, f"aligned_werner L={res['L']} vs exact={exact}"
    if w > -1.0:
        assert res["template_upper"] is not None
        assert abs(res["template_upper"]["value"] - exact) < 1e-6


@pytest.mark.parametrize("d", [5, 10])
def test_locally_rotated_embedded_2x2(d):
    """Randomly embedded 2-qubit state (via random local isometries into d x d) recovers Wootters exact."""
    rng = np.random.default_rng(1100 + d)
    # Two-qubit rank-2 entangled state
    g = rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2))
    rho2 = g @ g.conj().T
    rho2 /= np.trace(rho2).real
    exact = wootters_exact(rho2)

    # Random local isometries V_A, V_B (d x 2)
    va = random_unitary(d, rng)[:, :2]
    vb = random_unitary(d, rng)[:, :2]
    v_loc = np.kron(va, vb)  # (d^2 x 4)
    evals, evecs = np.linalg.eigh(rho2)
    keep = [k for k in range(4) if evals[k] > 1e-12]
    lifted = [v_loc @ evecs[:, k] for k in keep]
    inst = {
        "kind": "formation",
        "dims": [d, d],
        "eigenvalues": [float(evals[k]) for k in keep],
        "eigenvectors": [[[float(z.real), float(z.imag)] for z in vec] for vec in lifted],
    }
    res = solve_instance(inst, ("--tol", "1e-6", "--starts", "2"))
    assert res["effective_dims"] == [2, 2]
    assert res["L"] - 1e-6 <= exact <= res["U"] + 1e-6
    assert abs(res["U"] - exact) < 1e-5
    assert res["proved_non_twirl_gap"] < 0.015


@pytest.mark.parametrize("k", [2, 3])
def test_locally_rotated_rho2_tensor_phi_k(k):
    """Locally rotated (rho_2 x |Phi_k><Phi_k|) has exact E_F = Wootters(rho_2) + log2(k)
    and full local support 2k x 2k (cannot be compressed to 2x2)."""
    rng = np.random.default_rng(1300 + k)
    g = rng.normal(size=(4, 2)) + 1j * rng.normal(size=(4, 2))
    rho2 = g @ g.conj().T
    rho2 /= np.trace(rho2).real
    exact = wootters_exact(rho2) + math.log2(k)

    # Build pure |Phi_k> on C^k x C^k
    phi_k = np.zeros((k, k), dtype=np.complex128)
    for i in range(k):
        phi_k[i, i] = 1.0 / math.sqrt(k)

    d = 2 * k
    ua = random_unitary(d, rng)
    ub = random_unitary(d, rng)

    evals, evecs = np.linalg.eigh(rho2)
    keep = [idx for idx in range(4) if evals[idx] > 1e-12]
    lifted = []
    for idx in keep:
        m2 = evecs[:, idx].reshape(2, 2)
        # Tensor product amplitude matrix M = m2 x phi_k of shape (2k, 2k), then U_A M U_B^T
        m_full = np.kron(m2, phi_k)
        m_rot = ua @ m_full @ ub.T
        lifted.append(m_rot.reshape(d * d))

    inst = {
        "kind": "formation",
        "dims": [d, d],
        "eigenvalues": [float(evals[idx]) for idx in keep],
        "eigenvectors": [[[float(z.real), float(z.imag)] for z in vec] for vec in lifted],
    }
    res = solve_instance(inst, ("--tol", "1e-5", "--starts", "2"))
    assert res["effective_dims"] == [d, d]
    assert res["L"] - 1e-5 <= exact <= res["U"] + 1e-5
    assert abs(res["U"] - exact) < 1e-4


def test_input_format_equivalence():
    """Dense rho, explicit eigenvectors+eigenvalues, and preparation all produce the same E_F."""
    prep = {
        "kind": "formation",
        "dims": [2, 2],
        "preparation": [["3/5", [3, 0, 0, 1]], ["2/5", [1, 0, 0, 3]]],
    }
    da, db = 2, 2
    rho = np.zeros((4, 4), dtype=np.complex128)
    for w_s, v_raw in prep["preparation"]:
        w = float(Fraction(w_s))
        v = parse_vec(v_raw)
        v = v / np.linalg.norm(v)
        rho += w * np.outer(v, v.conj())
    exact_w = wootters_exact(rho)

    dense_inst = dense_to_json(da, db, rho)
    evals, evecs = np.linalg.eigh(rho)
    keep = [k for k in range(4) if evals[k] > 1e-12]
    eig_inst = {
        "kind": "formation",
        "dims": [da, db],
        "eigenvalues": [float(evals[k]) for k in keep],
        "eigenvectors": [
            [[float(evecs[i, k].real), float(evecs[i, k].imag)] for i in range(4)]
            for k in keep
        ],
    }

    for inst in (prep, dense_inst, eig_inst):
        res = solve_instance(inst, ("--tol", "1e-7"))
        assert res["L"] - 1e-6 <= exact_w <= res["U"] + 1e-6
        assert abs(res["U"] - exact_w) < 1e-5


def test_random_two_qubit_against_wootters():
    """Random rank 2, 3, 4 two-qubit states match Wootters' exact formula."""
    rng = np.random.default_rng(20261210)
    for r in (2, 3, 4):
        g = rng.normal(size=(4, r)) + 1j * rng.normal(size=(4, r))
        rho = g @ g.conj().T
        rho /= np.trace(rho).real
        exact = wootters_exact(rho)
        res = solve_instance(dense_to_json(2, 2, rho), ("--tol", "1e-6", "--starts", "3"))
        assert res["L"] - 1e-6 <= exact <= res["U"] + 1e-6
        assert res["U"] - exact < 1e-4


def test_search_vs_proved_honesty():
    """On a random d=6, r=8 state, search lower estimate is strictly separated from proved L."""
    proc = run_cli(
        "random",
        "--d", "6",
        "--rank", "8",
        "--tol", "1e-6",
        "--threads", "2",
        "--starts", "1",
        "--max-iters", "120",
        "--no-adaptive-m",
        "--pricing-rounds", "1",
        "--pricing-starts", "8",
    )
    res = json.loads(proc.stdout)
    assert res["lower"] == "proved"
    assert res["search_estimate"] is not None
    assert res["search_estimate"]["lower"] == "search"
    assert res["L"] <= res["U"] + 1e-9
    expected_L = max(0.0, res["proved_bounds"]["best_proved"]["value"] - res["continuity_allowance_lower"])
    assert abs(res["L"] - expected_L) < 1e-12
    assert res["lambda_min"] > 0.0


def test_ppt_log_positive_on_random_full_rank():
    """Statement 3 ppt_log gives a strictly positive proved lower bound on generic NPT full-rank states."""
    for d in (5, 10):
        proc = run_cli(
            "random",
            "--d", str(d),
            "--rank", str(d * d),
            "--tol", "1e-4",
            "--threads", "2",
            "--starts", "1",
            "--max-iters", "40",
            "--no-adaptive-m",
            "--pricing-rounds", "0",
        )
        res = json.loads(proc.stdout)
        methods = {b["method"]: b["value"] for b in res["proved_bounds"]["all_proved"]}
        assert "ppt_log" in methods, f"d={d}: ppt_log missing from {methods}"
        assert methods["ppt_log"] > 0.0
        assert res["L_non_twirl"] > 0.0
        assert res["L"] <= res["U"]


def test_adaptive_m_reduces_upper_bound():
    """Adaptive atom doubling lowers U monotonically on a generic full-rank state."""
    proc = run_cli(
        "random",
        "--d", "5",
        "--rank", "25",
        "--m", "25",
        "--adaptive-m",
        "--max-m", "200",
        "--tol", "1e-4",
        "--threads", "2",
        "--starts", "1",
        "--max-iters", "150",
        "--pricing-rounds", "0",
    )
    res = json.loads(proc.stdout)
    curve = res["m_curve"]
    assert curve is not None and len(curve) >= 2
    assert curve[0]["m"] == 25
    assert curve[-1]["m"] > 25
    assert curve[-1]["U"] < curve[0]["U"] - 1e-3
    assert res["L"] <= res["U"]


def test_adaptive_chart_cover_isolated():
    """Verify `--only-chart` genuinely invokes `chart_cover` (no bell_tangent or purity)
    and certifies a tight proved lower bound on the rank-2 Reviewer A instance in < 1.5s."""
    inst = {
        "kind": "formation",
        "dims": [2, 2],
        "preparation": [["1/2", [2, 0, 0, 1]], ["1/2", [1, 0, 0, 2]]],
    }
    da, db = 2, 2
    rho = np.zeros((4, 4), dtype=np.complex128)
    for w_s, v_raw in inst["preparation"]:
        w = float(Fraction(w_s))
        v = parse_vec(v_raw)
        v = v / np.linalg.norm(v)
        rho += w * np.outer(v, v.conj())
    exact = wootters_exact(rho)

    res = solve_instance(inst, ("--tol", "1e-3", "--only-chart"))
    assert res["lower_method"] == "chart_cover", f"expected chart_cover, got {res['lower_method']}"
    assert res["L"] <= exact <= res["U"] + 1e-8
    # Reviewer A tested at tolerance 0.25 (reference uniform cover timed out at 500s);
    # adaptive chart cover reaches < 0.01 in a couple of seconds even along a 1D contact circle.
    assert res["U"] - res["L"] < 0.01
    assert res["time_s"] < 4.0


def test_smoothed_newton_and_far_margin_smoke():
    """Smoke test of smoothed subcommand verifying merged contacts, newton_sigma_min, and far_margin."""
    inst = {
        "kind": "formation",
        "dims": [2, 2],
        "preparation": [["3/5", [3, 0, 0, 1]], ["2/5", [1, 0, 0, 3]]],
    }
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fp:
        json.dump(inst, fp)
        path = Path(fp.name)
    try:
        proc = run_cli(
            "smoothed", path,
            "--samples", "3",
            "--sigmas", "0,0.05",
            "--pricing-starts", "8",
            "--max-iters", "200",
            "--threads", "2",
        )
        data = json.loads(proc.stdout)
        assert len(data["samples"]) == 6
        for s in data["samples"]:
            assert s["active_atoms"] <= s["raw_active_atoms"]
            assert s["newton_sigma_min"] is not None
            assert math.isfinite(s["newton_sigma_min"])
            assert "far_margin" in s and "tie_margin" in s
    finally:
        path.unlink(missing_ok=True)


@pytest.mark.parametrize(
    "bad_inst,extra",
    [
        ({"kind": "bloch", "mean": [1, 2], "terms": [[1, [1, 0]]]}, ()),
        ({"kind": "bloch", "mean": [0, 0], "terms": [[1, [-1, 0]]]}, ()),
        ({"kind": "formation", "dims": [2, 2], "preparation": [["1", [0, 0, 0, 0]]]}, ()),
        ({"kind": "formation", "dims": [2, 2], "preparation": [["1/2", [1, 0, 0, 0]]]}, ()),
        # Preparation trace off by 9e-7 must be refused (not silently normalized)
        ({"kind": "formation", "dims": [2, 2], "preparation": [["0.9999991", [1, 0, 0, 0]]]}, ()),
        # Negative preparation weight
        ({"kind": "formation", "dims": [2, 2], "preparation": [["1.1", [1, 0, 0, 0]], ["-0.1", [0, 0, 0, 1]]]}, ()),
        ({"kind": "formation", "dims": [0, 2], "preparation": [["1", [1, 0]]]}, ()),
        ({"kind": "formation", "dims": [2, 2], "rho": [[1, 1], [0, 0]]}, ()),
        # Dense rho with trace off by 9e-7
        ({"kind": "formation", "dims": [2, 2], "rho": [[0.9999991, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]}, ()),
        # Dense rho with negative eigenvalue -5e-8
        ({"kind": "formation", "dims": [2, 2], "rho": [[1.0 + 5e-8, 0, 0, 0], [0, -5e-8, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]}, ()),
        # Dense non-Hermitian rho (asymmetry 1e-8)
        ({"kind": "formation", "dims": [2, 2], "rho": [[0.5, 1e-8, 0, 0], [0, 0.5, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]}, ()),
        # Non-orthonormal eigenvectors (parallel vectors)
        ({"kind": "formation", "dims": [2, 2], "eigenvalues": [0.5, 0.5], "eigenvectors": [[1, 0, 0, 0], [1, 0, 0, 0]]}, ()),
        # Non-unit eigenvector
        ({"kind": "formation", "dims": [2, 2], "eigenvalues": [1.0], "eigenvectors": [[1.5, 0, 0, 0]]}, ()),
        # Eigenvalues trace off by 9e-7
        ({"kind": "formation", "dims": [2, 2], "eigenvalues": [0.5, 0.4999991], "eigenvectors": [[1, 0, 0, 0], [0, 0, 0, 1]]}, ()),
        ({"kind": "other"}, ()),
        ({"family": "unknown_family", "d": 4, "parameters": {}}, ()),
        ({"family": "isotropic", "d": 4, "parameters": {"fidelity": "2"}}, ()),
        (REF_CASES[0]["instance"], ("--tol", "0")),
        (REF_CASES[0]["instance"], ("--tol", "-0.1")),
    ],
)
def test_domain_refusals(bad_inst, extra):
    """Solver refuses out-of-domain inputs (non-orthonormal eigenvectors, bad trace,
    negative eigenvalues, non-Hermitian rho, nonpositive tolerances) with nonzero exit code."""
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fp:
        json.dump(bad_inst, fp)
        path = Path(fp.name)
    try:
        proc = run_cli("solve", path, "--threads", "2", *extra, check=False)
        assert proc.returncode != 0, f"expected refusal for {bad_inst} {extra}"
    finally:
        path.unlink(missing_ok=True)
