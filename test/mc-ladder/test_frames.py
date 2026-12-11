"""Do free-frame derivatives, constraints and saved search results agree with direct traces?
From the repository root: bin/light -- .venv/bin/python -B -m pytest -q -p no:cacheprovider test/mc-ladder/test_frames.py
"""
import json
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.special import entr

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src/mc-ladder"))
import frames


@pytest.mark.parametrize("name", ["bell", "qutrit"])
def test_frame_objective(name):
    atoms = frames.bell_atoms() if name == "bell" else frames.qutrit_atoms()
    one = atoms.reshape(len(atoms), -1).T
    target = one @ one.conj().T
    d = atoms.shape[1]
    if name == "qutrit":
        v = np.eye(3).ravel()/np.sqrt(3)
        exact = np.eye(9)/72 + (8/9-1/72)*np.outer(v, v)
        np.testing.assert_allclose(target, exact, atol=1e-14)
    pair = np.kron(target, target).reshape((d,)*8).transpose(0, 2, 1, 3, 4, 6, 5, 7).reshape(d**4, d**4)
    factors = frames.pair_factors(atoms)
    rng = np.random.default_rng(349)
    z = rng.normal(size=(len(pair)+3, len(pair))) + 1j*rng.normal(size=(len(pair)+3, len(pair)))
    frame = frames.orthonormalize(z)
    vectors = frame @ factors
    np.testing.assert_allclose(vectors.T @ vectors.conj(), pair, atol=1e-13)
    # Independent trace-out via Alice's Gram matrices and Hermitian diagonalisation.
    def direct(q):
        mats = (q @ factors).reshape(-1, d**2, d**2)
        eigs = np.linalg.eigvalsh(mats @ mats.conj().transpose(0, 2, 1)).clip(min=0)
        return (entr(eigs).sum() - entr(eigs.sum(axis=1)).sum()) / np.log(2)
    value, grad = frames.entropy_gradient(frame, factors, d*d)
    assert abs(value - direct(frame)) < 1e-12
    direction = z / np.linalg.norm(z)
    for direction in (direction, 1j*direction):
        h = 2e-6
        finite = (direct(frame+h*direction)-direct(frame-h*direction))/(2*h)
        assert abs(finite-np.vdot(grad, direction).real) < 2e-8
    rg = frames.tangent(frame, grad)
    gram = frame.conj().T @ rg
    assert np.max(abs(gram + gram.conj().T)) < 1e-12


def test_record_and_refusals():
    record = json.loads((ROOT / "runs/mc-ladder/frames.json").read_text())
    for name in ("qutrit", "bell"):
        data = record[name]
        assert abs(data["best_all"]-data["mean_field"]) < record["comparison_tolerance"]
        assert data["max_barycentre_error"] < 1e-12
        assert data["best_random_start"] >= data["best_nonproduct_start"] >= data["best_all"]
        assert all(row["final"] <= row["initial"]+1e-12 for row in data["runs"])
        best = min((row for row in data["runs"] if row["start"] != "product"), key=lambda row: row["final"])
        atoms = frames.qutrit_atoms() if name == "qutrit" else frames.bell_atoms()
        replay = frames.descend(frames.pair_factors(atoms), atoms.shape[1]**2,
                                best["atoms"], best["seed"], best["start"], best["max_steps"])
        assert abs(replay["final"] - best["final"]) < 1e-9
    qutrit = record["qutrit"]
    root = qutrit["fang_cubic_root"]
    assert abs(2*root**3 + 15*root**2 - 8) < 1e-12
    assert qutrit["conditional_entropy_lower"] < qutrit["fang_conditional_lower"] < qutrit["mean_field"]
    assert max(r["atoms"] for r in record["qutrit"]["runs"]) == 81**2
    with pytest.raises(ValueError):
        frames.split_product(9, 8)
    with pytest.raises(ValueError):
        frames.descend(np.eye(4), 2, 4, 0, "unknown", 1)
