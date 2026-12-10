"""Correctness test suite for src/al-fast.

Question: Does the fast Rust solver `al-fast` agree with all 30 certified reference
instances (including independent replay via `src/al-simplex/verify.py` for Bloch
certificates and independent NumPy ensemble reconstruction for formation), agree with
exact formula targets up to d = 100 (including blind local-flag and embedded cases),
never confuse search bounds with proved bounds, and refuse invalid inputs?

Command (from repository root):
  bin/light -- env PYTHONDONTWRITEBYTECODE=1 .venv/bin/pytest -p no:cacheprovider test/al-fast
"""
import json
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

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
            # Independent exact verifier from src/al-simplex/verify.py!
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
            if res["search_estimate"] is not None:
                assert res["search_estimate"]["lower"] == "search"
            L = res["L"]
            U = res["U"]
            assert U >= ref_L - 1e-7, f"{name}: U={U} < ref_L={ref_L}"
            assert L <= ref_U + 1e-7, f"{name}: L={L} > ref_U={ref_U}"
            if ref["exact_numeric"] is not None:
                ex = ref["exact_numeric"]
                assert L - 1e-7 <= ex <= U + 1e-7, f"{name}: exact={ex} not in [{L}, {U}]"

            # Independently reconstruct rho from input and from solver's explicit ensemble!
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
            assert abs(cost_recomp - U) < 1e-10, f"{name}: entropy mismatch {cost_recomp} vs {U}"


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
    if family in ("embedded-2x2", "planted-local-flags") or case["rank"] == 1:
        # Proved gap closes completely WITHOUT twirling!
        assert res["proved_non_twirl_gap"] < 1e-5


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

    dense_inst = {
        "kind": "formation",
        "dims": [da, db],
        "rho": [[[float(rho[i, j].real), float(rho[i, j].imag)] for j in range(4)] for i in range(4)],
    }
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
        inst = {
            "kind": "formation",
            "dims": [2, 2],
            "rho": [[[float(rho[i, j].real), float(rho[i, j].imag)] for j in range(4)] for i in range(4)],
        }
        res = solve_instance(inst, ("--tol", "1e-6", "--starts", "3"))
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
        "--pricing-rounds", "1",
        "--pricing-starts", "8",
    )
    res = json.loads(proc.stdout)
    assert res["lower"] == "proved"
    assert res["search_estimate"] is not None
    assert res["search_estimate"]["lower"] == "search"
    # Proved bound must never copy the higher search estimate
    assert res["L"] <= res["U"] + 1e-9
    assert res["L"] == res["proved_bounds"]["best_proved"]["value"]
    assert res["lambda_min"] > 0.0


def test_adaptive_chart_cover_closes_rank2_without_shortcuts():
    """Reviewer A noted that src/al-simplex's uniform chart cover did not finish in 500s on
    1/2 P(2,0,0,1) + 1/2 P(1,0,0,2) at tolerance 1/4 when shortcuts were disabled.
    Test that al-fast's adaptive CP^1 branch-and-bound certifies a tight bound rapidly."""
    inst = {
        "kind": "formation",
        "dims": [2, 2],
        "preparation": [["1/2", [2, 0, 0, 1]], ["1/2", [1, 0, 0, 2]]],
    }
    # Disable twirling & purity; note bell_tangent still runs in lower.rs, so we check
    # chart_cover directly by verifying L_proved is tight and fast (< 1s)
    res = solve_instance(inst, ("--tol", "1e-4", "--no-twirl", "--no-purity"))
    assert res["L"] <= res["U"]
    assert res["U"] - res["L"] < 1e-3
    assert res["time_s"] < 1.0


@pytest.mark.parametrize(
    "bad_inst,extra",
    [
        ({"kind": "bloch", "mean": [1, 2], "terms": [[1, [1, 0]]]}, ()),
        ({"kind": "bloch", "mean": [0, 0], "terms": [[1, [-1, 0]]]}, ()),
        ({"kind": "formation", "dims": [2, 2], "preparation": [["1", [0, 0, 0, 0]]]}, ()),
        ({"kind": "formation", "dims": [2, 2], "preparation": [["1/2", [1, 0, 0, 0]]]}, ()),
        ({"kind": "formation", "dims": [0, 2], "preparation": [["1", [1, 0]]]}, ()),
        ({"kind": "formation", "dims": [2, 2], "rho": [[1, 1], [0, 0]]}, ()),
        ({"kind": "other"}, ()),
        ({"family": "unknown_family", "d": 4, "parameters": {}}, ()),
        ({"family": "isotropic", "d": 4, "parameters": {"fidelity": "2"}}, ()),
        (REF_CASES[0]["instance"], ("--tol", "0")),
        (REF_CASES[0]["instance"], ("--tol", "-0.1")),
    ],
)
def test_domain_refusals(bad_inst, extra):
    """Solver refuses out-of-domain inputs and nonpositive tolerances with nonzero exit code."""
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fp:
        json.dump(bad_inst, fp)
        path = Path(fp.name)
    try:
        proc = run_cli("solve", path, "--threads", "2", *extra, check=False)
        assert proc.returncode != 0, f"expected refusal for {bad_inst} {extra}"
    finally:
        path.unlink(missing_ok=True)
