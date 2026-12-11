"""Fast pytest wrapper around test/sh-rates/check_sh-rates.py (node sh-rates).

Question: do the checks of the node pass at reduced sizes (every part asserts
its own inequalities and identities)? Writes no files.

Command, from the repository root:
    bin/light -- .venv/bin/python -B -m pytest -q test/sh-rates
"""

import importlib.util
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("check_sh_rates", os.path.join(_HERE, "check_sh-rates.py"))
chk = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chk)


def test_repeated_blocks_window():
    rows = chk.part_a([1, 2, 3, 4, 8, 16])
    assert all(r["ok"] for r in rows)


def test_one_block_law_and_tails():
    rows = chk.part_b([10, 100])
    assert abs(rows[-1]["P_X_le_0p1"] - 0.5) < 1e-6 and abs(rows[-1]["P_X_ge_0p9"] - 0.5) < 1e-6
    assert all(r["ok"] for r in chk.part_b_tails([100, 400]))


def test_not_a_roof_identities():
    c = chk.part_c(0.5)
    assert c["gap"] > 0 and abs(c["gap"] - c["g_q"] - c["g_p"]) < 1e-12


def test_elementary_converse():
    e = chk.part_e(ns=(16, 64))
    assert e["min_margin_over_all_threshold_tests"] >= -chk.TOL
    assert all(r["best_exponent_at_level"] < e["D"] for r in e["rows"])


def test_message_free_conversion():
    assert chk.part_f(Kmax=8)["max_abs_error_vs_formula"] < 1e-12


def test_reader_rank():
    rows = chk.part_g(Ns=(2, 3), trials=2)
    assert len(rows) == 4


def test_circle_counts():
    h = chk.part_h(Nmax=100, ns=range(1, 4))
    assert h["min_log2D_minus_log2_Nplus1"] >= 0
