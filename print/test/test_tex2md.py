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


# ── phase 2 (waves/wave-04-tasks/pipe-2.md) ────────────────────────────────────────────────

NODE = r"""\nodehead{zz-test}{A test}{draft}
  {Eq.~(\ref{eq:zz-a}) of this node}

\begin{equation}\label{eq:zz-a}
a=b
\end{equation}
\begin{proof}
\step{1}{1} \eqref{eq:zz-a}.
\pf Clear.

\qedstep{1} Done.
\end{proof}
"""


def pandoc_native(md: str) -> list[str]:
    """The block types of md as pandoc reads it (an OrderedList shows its style)."""
    out = subprocess.run(["pandoc", "-f", "markdown", "-t", "native"], input=md, capture_output=True,
                         text=True, check=True).stdout
    return [l for l in out.splitlines() if "OrderedList" in l or "Example" in l]


def _convert(tmp_path, tex):
    f = tmp_path / "zz-test.tex"
    f.write_text(tex)
    return tex2md.Converter(f.resolve(), set(), "node", {}).run()


def test_reference_at_a_line_start_is_not_an_example_list(tmp_path):
    """`@eq-x.` opening a line is pandoc's example-list marker: every @eq-x of the file would
    print "1". The converter brackets it (`[@eq-x].`), which pandoc reads as a citation."""
    md = _convert(tmp_path, NODE)
    assert "\n[@eq-zz-a].\n" in md
    assert "\n@eq-zz-a." not in md
    assert not [c for c in pandoc_native(md) if "Example" in c]


def test_references_in_front_matter_are_resolved(tmp_path):
    """A \\ref in a node's depends argument becomes a reference, not the internal placeholder."""
    md = _convert(tmp_path, NODE)
    assert "depends: \"Eq.\u00a0([-@eq-zz-a]) of this node\"" in md
    assert "\x03" not in md and "\\u0003" not in md


def test_line_start_escapes():
    e = tex2md.escape_line_start
    assert e("@eq-a. Then") == "[@eq-a]. Then"
    assert e("(@eq-a) and") == "([@eq-a]) and"
    assert tex2md.LIST_START.match("@bo-schur:eq-x. b") is None   # not an example label


def test_failed_conversion_leaves_no_stale_copy(tmp_path, monkeypatch):
    """A file that fails to convert loses its old output, and outputs nobody wrote go."""
    build = tmp_path / "md"
    (build / "nodes").mkdir(parents=True)
    (build / "nodes" / "gone.md").write_text("old")
    (build / "reports").mkdir()
    (build / "reports" / "old-report.md").write_text("old")
    monkeypatch.setattr(tex2md, "BUILD", build)
    monkeypatch.setattr(tex2md, "REPORTS", {})
    monkeypatch.setattr(tex2md, "node_files", lambda: ({}, {}))
    monkeypatch.setattr(tex2md, "read_dag", lambda *a, **k: [])
    monkeypatch.setattr(tex2md, "node_labels", lambda **k: {})
    (build / "summary.md").write_text("stale summary")
    monkeypatch.setattr(tex2md, "REPO", tmp_path)
    # the summary's source exists and fails to convert
    monkeypatch.setattr(tex2md, "convert_file", lambda src, *a, **k: (_ for _ in ()).throw(tex2md.TexError(src.name, 1, "boom")))
    (tmp_path / "summary").mkdir()
    (tmp_path / "summary" / "summary.tex").write_text("x")
    assert tex2md.run_all() == 1
    assert not (build / "summary.md").exists()
    assert not (build / "nodes" / "gone.md").exists()
    assert not (build / "reports" / "old-report.md").exists()


def test_house_markdown_node_keeps_its_front_matter(tmp_path, monkeypatch):
    """A native node in the house format is taken as written: title, status_note, depends and
    macros are not rebuilt from dag.md; only `source:` is set (it was lost before 2026-12-09)."""
    monkeypatch.setattr(tex2md, "REPO", tmp_path)
    (tmp_path / "nodes").mkdir()
    f = tmp_path / "nodes" / "xx-node.md"
    f.write_text('---\nid: "xx-node"\ntitle: "A title"\nstatus: "draft"\nstatus_note: "Not yet."\n'
                 'depends: "[yy]{.node}, Statement 1."\nmacros:\n  "\\\\a": "b"\n---\n\nBody.\n')
    out = tex2md.normalise_md_node(f, "xx-node", {"xx-node": {"status": "open", "depends": "yy"}})
    assert 'title: "A title"' in out and 'status_note: "Not yet."' in out
    assert 'depends: "[yy]{.node}, Statement 1."' in out and '"\\\\a": "b"' in out
    assert 'source: "nodes/xx-node.md"' in out and out.endswith("Body.\n")


def test_after_the_switch_markdown_sources_are_taken(tmp_path, monkeypatch):
    """After print/SWITCH.md: dictionary.md (no .tex) is the source, and nodes/<id>-note.md with
    `companion:` in its front matter is the companion note of <id>."""
    monkeypatch.setattr(tex2md, "REPO", tmp_path)
    build = tmp_path / "build"
    monkeypatch.setattr(tex2md, "BUILD", build)
    monkeypatch.setattr(tex2md, "REPORTS", {})
    monkeypatch.setattr(tex2md, "read_dag", lambda *a, **k: [{"id": "xx-a", "status": "open", "depends": ""}])
    monkeypatch.setattr(tex2md, "node_labels", lambda **k: {})
    (tmp_path / "nodes").mkdir()
    (tmp_path / "dictionary.md").write_text('---\ntitle: "Dictionary"\ndoc: "dictionary"\nsource: "dictionary.tex"\n---\n\nText.\n')
    (tmp_path / "nodes" / "xx-a.md").write_text('---\nid: "xx-a"\ntitle: "A"\nstatus: "open"\n---\n\nA.\n')
    (tmp_path / "nodes" / "xx-a-note.md").write_text('---\nid: "xx-a-note"\ntitle: "Note"\nstatus: "open"\ncompanion: "xx-a"\n---\n\nN.\n')
    assert tex2md.run_all() == 0
    assert 'source: "dictionary.md"' in (build / "dictionary.md").read_text()
    order = json.loads((build / "nodes" / "_order.json").read_text())
    assert [e["id"] for e in order] == ["xx-a", "xx-a-note"] and order[1]["companion"] == "xx-a"


# ── citations as LaTeX's cite package prints them ─────────────────────────────────────────────

def test_cite_list_sorts_and_joins_ranges():
    """Sorted, each number once; three or more consecutive numbers become a range with an en dash
    whose ends are links; two consecutive numbers stay a list (the cite package's rule)."""
    c = tex2md.cite_list
    assert c([(11, "b11"), (9, "b9"), (10, "b10")]) == "[9](#ref-b9)\u2013[11](#ref-b11)"
    assert c([(5, "b5"), (4, "b4")]) == "[4](#ref-b4), [5](#ref-b5)"
    assert c([(1, "b1"), (3, "b3"), (4, "b4"), (5, "b5"), (7, "b7"), (8, "b8"), (3, "b3")]) == \
        "[1](#ref-b1), [3](#ref-b3)\u2013[5](#ref-b5), [7](#ref-b7), [8](#ref-b8)"
    assert c([(2, "b2")]) == "[2](#ref-b2)"


def test_cite_in_a_document_reads_as_pdflatex_prints_it(tmp_path):
    """\\cite{b9,b10,b11} (and the same keys out of order) give [9–11], linked at both ends."""
    items = "".join(f"\\bibitem{{b{k}}} Item {k}.\n" for k in range(1, 12))
    tex = tmp_path / "t.tex"
    tex.write_text("As shown \\cite{b9,b10,b11} and \\cite{b11,b9,b10} and \\cite{b4,b5}.\n\n"
                   "\\begin{thebibliography}{99}\n" + items + "\\end{thebibliography}\n")
    md = tmp_path / "t.md"
    subprocess.run([str(REPO / "print" / "tex2md"), str(tex), "-o", str(md)], check=True,
                   capture_output=True, text=True)
    text = md.read_text()
    assert text.count("\\[[9](#ref-b9)\u2013[11](#ref-b11)\\]") == 2, text
    assert "\\[[4](#ref-b4), [5](#ref-b5)\\]" in text, text


def test_restated_node_in_the_file_it_restates(tmp_path, monkeypatch):
    """nodes/aa-one.tex with head aa-one-2 is node aa-one-2 restating aa-one (FORMAT.md, deviation 9);
    a head that only begins with the stem, or a different id, is not."""
    nodes = tmp_path / "nodes"
    nodes.mkdir()
    (nodes / "aa-one.tex").write_text("\\nodehead{aa-one-2}{T}{accepted}{none}\n")
    (nodes / "aa-one.md").write_text("A companion note.\n")
    (nodes / "bb-one.tex").write_text("\\nodehead{bb-one}{T}{draft}{none}\n")
    (nodes / "cc.tex").write_text("\\nodehead{cc-x}{T}{draft}{none}\n")
    (nodes / "dd-one.md").write_text('---\nid: "dd-one-3"\ntitle: "T"\n---\n\nText.\n')
    monkeypatch.setattr(tex2md, "REPO", tmp_path)
    found, notes = tex2md.node_files()
    assert set(found) == {"aa-one-2", "bb-one", "cc", "dd-one-3"}
    assert notes == {"aa-one-2-note": (nodes / "aa-one.md", "aa-one-2")}
    assert tex2md.restates(nodes / "aa-one.tex") == "aa-one"
    assert tex2md.restates(nodes / "dd-one.md") == "dd-one"
    assert tex2md.restates(nodes / "bb-one.tex") is None and tex2md.restates(nodes / "cc.tex") is None
    md = tex2md.with_restates('---\nid: "aa-one-2"\ntitle: "T"\n---\n\nBody with id: x\n', "aa-one")
    assert md == '---\nid: "aa-one-2"\nrestates: "aa-one"\ntitle: "T"\n---\n\nBody with id: x\n'
