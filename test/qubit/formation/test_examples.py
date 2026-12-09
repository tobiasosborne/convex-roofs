"""Can the stored grid brackets be verified without a solver, and are the examples reproducible?
Command from the repository root: bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/qubit/formation
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from src.qubit.formation.certificate import entropy_bounds, verified
from src.qubit.formation.study import axial_grid, axial_levels, trine_run


def test_grid_and_moments():
    data = json.loads((ROOT/"runs/qubit/qb-formation/formation.json").read_text())
    for example in data["examples"]:
        case = example["case"]
        grid = example["grid"]
        size = grid["size"]
        if case == "trine":
            new_grid, levels, extra = trine_run(size)
            assert np.ptp(extra["pole_purities"]) < 1e-14
            assert np.ptp(extra["pole_entropies"]) > .2
        else:
            mean = Q(grid["mean_z"])
            new_grid, levels = axial_grid(case, mean, size), axial_levels(case, mean)
        assert new_grid["numerical"] == pytest.approx(grid["numerical"], abs=1e-10)
        pair = verified(case, grid)
        assert list(map(str, pair)) == example["certified_bits"]
        assert verified(case, new_grid) == pair
        lo, hi = map(float, pair)
        assert lo-1e-12 <= new_grid["numerical"] <= hi+1e-12 and hi-lo < .002
        values = [entry["objective"] for entry in levels]
        assert np.allclose(values, [x["objective"] for x in example["moment_levels"]], atol=2e-7, rtol=0)
        assert min(np.diff(values)) > -2e-7 and max(values) < hi+2e-7


def test_grid_rejects_an_ensemble_on_wrong_side():
    with pytest.raises(ValueError):
        verified("flag", dict(size=2, mean_z="1/2", slope="0", latitude_indices=[0, 1]))
    assert entropy_bounds(Q(0)) == (1, 1) and entropy_bounds(Q(1)) == (0, 0)
