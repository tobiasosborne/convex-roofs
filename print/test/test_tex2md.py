"""Tests of the converter's table handling (ruling 4 of waves/wave-04.md: cells that contain `\\|`).

    bin/light -- .venv/bin/python -m pytest -q print/test/test_tex2md.py
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "print" / "convert"))

import tex2md  # noqa: E402


def test_dag_cells_with_escaped_pipes(tmp_path):
    """A status cell is the fourth cell even when an earlier cell holds `\\|` (a norm in code)."""
    dag = tmp_path / "dag.md"
    dag.write_text(
        "| id | content | depends | status | author | reviewer |\n"
        "|---|---|---|---|---|---|\n"
        "| fd-fock | bound `\\\\|R_f − R_g\\\\| ≤ ‖f − g‖` and `\\|x\\|` | — | **accepted** 2026-12-08 | A | B |\n"
        "| bo-schur | plain | fd-fock | draft (`\\|y\\|`) | A | — |\n"
    )
    rows = {r["id"]: r for r in tex2md.read_dag(dag)}
    assert rows["fd-fock"]["status"] == "accepted"
    assert rows["bo-schur"]["status"] == "draft"
    assert rows["bo-schur"]["depends"] == "fd-fock"


def test_escape_cell_pipes():
    e = tex2md.escape_cell_pipes
    assert e("a | b") == "a \\| b"
    assert e("$|x|$ and `p|q`") == "$|x|$ and `p|q`"        # maths and code are whole spans
    assert e("$\\|y\\|$") == "$\\|y\\|$"
    assert e("already \\| escaped") == "already \\| escaped"


def pandoc_cells(md: str):
    out = subprocess.run(["pandoc", "-f", "markdown", "-t", "json"], input=md, capture_output=True,
                         text=True, check=True).stdout
    table = json.loads(out)["blocks"][0]
    assert table["t"] == "Table"
    body = table["c"][4][0][3]
    return [len(row[1]) for row in body]


def test_tabular_with_pipes_stays_one_table(tmp_path):
    tex = tmp_path / "t.tex"
    tex.write_text(
        "\\begin{tabular}{ll}\n"
        "a & b\\\\\n\\midrule\n"
        "$|x|$ and \\texttt{p|q} & $\\|y\\|$ \\\\\n"
        "left | right & two \\\\\n"
        "\\end{tabular}\n"
    )
    md = tmp_path / "t.md"
    subprocess.run([str(REPO / "print" / "tex2md"), str(tex), "-o", str(md)], check=True,
                   capture_output=True, text=True)
    text = md.read_text()
    assert pandoc_cells(text) == [2, 2], text
