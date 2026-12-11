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
    e = chk.part_e(ns=(16, 64), js=range(-4, 30))
    assert e["exact_inequalities_checked"] > 0          # part_e asserts each one exactly
    assert all(r["exponent_fractional"] >= r["exponent_deterministic"] - 1e-12 for r in e["rows"])
    assert all(r["exponent_fractional"] < e["D"] for r in e["rows"])


def test_message_free_conversion():
    assert chk.part_f(Kmax=8)["max_abs_error_vs_formula"] < 1e-12


def test_reader_rank():
    rows = chk.part_g(Ns=(2, 3), trials=2)
    assert len(rows) == 4


def test_circle_counts():
    h = chk.part_h(Nmax=100, ns=range(1, 4))
    assert h["min_log2D_minus_log2_Nplus1"] >= 0


def test_hashing_exact_on_W():
    i = chk.part_i(trials=40, grid=21)
    assert i["max_abs_error_relent_identity"] < 1e-10 and i["min_gap_off_diameter"] > 0


def test_random_phase_source():
    rows = chk.part_j(cases=((1, 2), (1, 3)))
    assert all(r["ED_upper_per_use"] <= r["statement6_upper"] + 1e-9 for r in rows)


def test_two_boson_sources():
    k = chk.part_k(ns=(1, 2), bell_cases=((1, 2), (1, 4)))
    assert k["rate_flat_N2"] < k["target_F"] < k["rate_bell_N2"]
    assert all(abs(r["rate_per_use_per_particle"] - k["target_F"]) < 1e-9 for r in k["tensor_rows"])


def test_bell_source_depends_on_eigenbasis():
    k = chk.part_k(ns=(1,), bell_cases=((1, 2),))
    e = k["eigenbasis_choice_n2_N2"]
    assert abs(e["bell_product"] - 0.5943609378) < 1e-9
    assert abs(e["rotated_degenerate"] - 0.5683704959) < 1e-9
