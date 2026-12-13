"""Tests of the table-row check (print/check/table_rows.py) on synthetic HTML and PDF text.

    bin/light -- .venv/bin/python -m pytest -q print/check/test_table_rows.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import table_rows as T  # noqa: E402

MATH = '<math><semantics><mi>x</mi><annotation encoding="application/x-tex">x_1</annotation></semantics></math>'
HTML = f"""<section class="node" id="aa-one"><div class="compact-table"><table>
<thead><tr><th>Instance</th><th>GEMM</th><th>L-BFGS</th></tr></thead>
<tbody><tr><td>random-d100</td><td>6.39s (20%)</td><td>0.47s (2%)</td></tr>
<tr><td>isotropic-d20</td><td>17.22s (26%)</td><td>26.83s {MATH} (23%)</td></tr></tbody>
</table></div>
<table><thead><tr><th>a</th><th>b</th></tr></thead><tbody><tr><td>plain</td><td>row</td></tr></tbody></table></section>"""


def tables():
    p = T._Tables()
    p.feed(HTML)
    return p.tables


def test_compact_rows_are_the_printed_pairs():
    compact, plain = tables()
    assert compact["compact"] and not plain["compact"]
    rows = [T.row_text(r) for r in T.printed_rows(compact)]
    assert rows == ["Instance | random-d100", "GEMM | 6.39s (20%)", "L-BFGS | 0.47s (2%)",
                    "Instance | isotropic-d20", "GEMM | 17.22s (26%)", "L-BFGS | 26.83s $x$ (23%)"]
    assert [T.row_text(r) for r in T.printed_rows(plain)] == ["a | b", "plain | row"]


def test_a_lost_row_is_found_and_maths_is_a_wildcard():
    rows = [T.pieces(r) for r in T.printed_rows(tables()[0])]
    # the PDF text: wrapped, a hyphen at a line end, the maths as glyphs, a page reference added
    pdf = T.norm("Instance random-d100 GEMM 6.39s (20%) L-BFGS 0.47s (2%)\nInstance isotropic-\nd20 "
                 "GEMM 17.22s (26%) L-BFGS 26.83s 𝑥1 (23%) see aa-one (p. 12)")
    assert all(T.count(r, pdf) == 1 for r in rows)
    lost = pdf.replace(T.norm("L-BFGS 26.83s"), "")
    assert [T.count(r, lost) for r in rows] == [1, 1, 1, 1, 1, 0]


def test_check_reports_the_missing_row(tmp_path, monkeypatch):
    html = tmp_path / "doc.html"
    html.write_text(HTML)
    text = "Instance random-d100 GEMM 6.39s (20%) L-BFGS 0.47s (2%) Instance isotropic-d20 GEMM 17.22s (26%) a b plain row"
    monkeypatch.setattr(T, "pdf_text", lambda pdf: T.norm(text))
    lost, s = T.check(tmp_path / "doc.pdf", html, all_tables=True)
    assert s["compact"] == 1 and s["rows"] == 7 and s["weak"] == 1   # "a | b" is too short to tell
    assert len(lost) == 1 and "L-BFGS | 26.83s $x$ (23%)" in lost[0] and "aa-one" in lost[0]
