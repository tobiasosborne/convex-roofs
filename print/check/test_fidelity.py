"""Tests of the fidelity check on synthetic .tex/.html pairs.

    bin/light -- .venv/bin/python -m pytest -q print/check/test_fidelity.py
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import fidelity as F  # noqa: E402

MACROS = F.shared_tex_macros()


def m(tex: str, display: bool = False, inner: str = "<mi>x</mi>") -> str:
    """A <math> element as Temml writes it (annotate: true), with the TeX escaped."""
    esc = tex.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    d = ' display="block" class="tml-display"' if display else ""
    return f'<math{d}><semantics><mrow>{inner}</mrow><annotation encoding="application/x-tex">{esc}</annotation></semantics></math>'


def eq(tex: str, ident: str, no: str) -> str:
    return f'<div class="equation" id="{ident}">{m(tex, True)}<span class="eqno">({no})</span></div>'


SRC = r"""
\nodehead{xx-test}{A test}{draft}{none}
\hyp{H1}{$\rho$ is a density matrix with $\abs{x}<1$.} % a comment with $maths$
\begin{statement}
Under \usehyp{H1},
\begin{equation}\label{eq:one}
  \roof_f(\rho) = \max_W\{\Tr(W\rho) + e(W)\}
\end{equation}
and \verb|$not maths$| and
\[ a \le b \]
and $\text{if $x$ is } y$ hold. See \eqref{eq:one}.
\end{statement}
\begin{align}
 a &= b \label{eq:two}\\
 c &= d \nonumber\\
 e &= f
\end{align}
By \eqref{eq:two}, done.
"""

ALIGN_ROWS = ('<mtable><mtr id="eq-two"><mtd><mi>a</mi></mtd><mtd><mtext class="tml-tag">(2)</mtext></mtd></mtr>'
              '<mtr><mtd><mi>c</mi></mtd><mtd><mtext></mtext></mtd></mtr>'
              '<mtr><mtd><mi>e</mi></mtd><mtd><mtext class="tml-tag">(3)</mtext></mtd></mtr></mtable>')

HTML_OK = f"""<!doctype html><html><body><article class="doc" data-doc="nodes">
<nav class="contents"><a href="#xx-test">{m("x")}</a></nav>
<section class="node" id="xx-test">
<header class="nodehead"><h2 class="node-title">A test</h2></header>
<div class="hyp" id="xx-test-H1"><span class="hyp-tag">H1</span><div class="hyp-body">{m(r"\rho")} is a density matrix with {m(r"\lvert x\rvert<1")}.</div></div>
<div class="statement"><p>Under <strong class="usehyp"><a href="#xx-test-H1">H1</a></strong>,</p>
{eq(r"\roof_f(\rho)=\max_W\{\Tr(W\rho)+e(W)\}", "xx-test-eq-one", "1")}
<p>and <code>$not maths$</code> and</p>{m(" a \\le b ", True)}
<p>and {m(r"\text{if $x$ is } y")} hold. See <a class="ref ref-eq" href="#xx-test-eq-one">(1)</a>.</p></div>
<div class="equation">{m(r"\begin{align} a &= b \label{eq-two}\tag{2}\\ c &= d \nonumber\\ e &= f\tag{3}\end{align}", True, ALIGN_ROWS)}</div>
<p>By <a class="ref ref-eq" href="#eq-two">(2)</a>, done.</p>
</section></article></body></html>"""


@pytest.fixture
def pair(tmp_path):
    def make(src: str = SRC, html: str = HTML_OK):
        s = tmp_path / "xx-test.tex"
        h = tmp_path / "nodes.html"
        s.write_text(src)
        h.write_text(html)
        return F.check_pair(s, h, node="xx-test", macros=MACROS)
    return make


def test_faithful_pair_passes(pair):
    r = pair()
    assert r.ok, (r.formula_mismatches, r.number_problems, r.ref_problems, r.errors)
    assert r.n_src == r.n_html == 6
    assert r.n_numbered == 3
    assert r.n_refs == 3


def test_altered_formula_fails(pair):
    r = pair(html=HTML_OK.replace(r"e(W)\}", r"e(W)^2\}"))
    assert not r.ok
    [mm] = r.formula_mismatches
    assert mm["op"] == "changed" and mm["src"].endswith(":6")
    assert "e(W)" in mm["src_tex"] and "e(W)^2" in mm["html_tex"]


def test_lost_formula_and_extra_formula_fail(pair):
    r = pair(html=HTML_OK.replace(m(" a \\le b ", True), ""))
    assert [x["op"] for x in r.formula_mismatches] == ["missing in HTML"]
    r = pair(html=HTML_OK.replace("and <code>", f"and {m('z')} <code>"))
    assert [x["op"] for x in r.formula_mismatches] == ["extra in HTML"]


def test_merged_tokens_fail(pair):
    src = SRC.replace(r"a \le b", r"\alpha b")
    r = pair(src=src, html=HTML_OK.replace(" a \\le b ", r"\alphab"))
    assert not r.ok and r.formula_mismatches


def test_text_space_is_significant(pair):
    r = pair(html=HTML_OK.replace(r"\text{if $x$ is } y", r"\text{if $x$ is} y"))
    assert not r.ok and r.formula_mismatches
    # but spaces in maths, and in the maths inside \text, are not
    r = pair(html=HTML_OK.replace(r"\text{if $x$ is } y", r"\text{if $ x $ is }   y"))
    assert r.ok, r.formula_mismatches


def test_macro_expansion_on_both_sides(pair):
    # \abs{x} in the HTML annotation (TeX as in the Markdown) equals \lvert x\rvert after expansion
    assert r"\lvert x\rvert&lt;1" in HTML_OK
    r = pair(html=HTML_OK.replace(r"\lvert x\rvert&lt;1", r"\abs x&lt;1"))
    assert r.ok
    r = pair(html=HTML_OK.replace(r"\lvert x\rvert&lt;1", r"\lvert x\rvert\le1"))
    assert not r.ok


def test_lost_equation_number_fails(pair):
    r = pair(html=HTML_OK.replace('<span class="eqno">(1)</span>', ""))
    assert not r.ok
    assert any("number lost" in p or "HTML has" in p for p in r.number_problems)
    r = pair(html=HTML_OK.replace('<mtext class="tml-tag">(3)</mtext>', "<mtext></mtext>"))
    assert not r.ok and r.number_problems


def test_wrong_equation_number_fails(pair):
    r = pair(html=HTML_OK.replace('<span class="eqno">(1)</span>', '<span class="eqno">(7)</span>'))
    assert not r.ok and any("(7)" in p for p in r.number_problems)


def test_unresolved_ref_fails(pair):
    r = pair(html=HTML_OK.replace('<a class="ref ref-eq" href="#xx-test-eq-one">(1)</a>',
                                  '<a class="ref ref-eq unresolved">eq-one</a>'))
    assert not r.ok and any("unresolved" in p or "no resolved link" in p for p in r.ref_problems)


def test_lost_ref_and_wrong_ref_text_fail(pair):
    r = pair(html=HTML_OK.replace('<a class="ref ref-eq" href="#eq-two">(2)</a>', "(2)"))
    assert not r.ok and any("eq:two" in p for p in r.ref_problems)
    r = pair(html=HTML_OK.replace('href="#eq-two">(2)</a>', 'href="#eq-two">(3)</a>'))
    assert not r.ok and any("should read (2)" in p for p in r.ref_problems)
    r = pair(html=HTML_OK.replace('<strong class="usehyp"><a href="#xx-test-H1">H1</a></strong>', "<strong>H1</strong>"))
    assert not r.ok and any("usehyp" in p for p in r.ref_problems)


def test_ref_to_missing_id_fails(pair):
    r = pair(html=HTML_OK.replace('<mtr id="eq-two">', "<mtr>"))
    assert not r.ok and any("no id" in p for p in r.ref_problems)


@pytest.mark.parametrize("bad", [
    '<math><merror><mtext>x</mtext></merror></math>',
    '<span class="math-error" data-tex="\\foo">\\foo</span>',
    '<math><semantics><mrow><mtext style="color:#b22222;">\\foo</mtext></mrow><annotation encoding="application/x-tex">x</annotation></semantics></math>',
])
def test_temml_error_fails(pair, bad):
    r = pair(html=HTML_OK.replace("<p>By", bad + "<p>By"))
    assert not r.ok and r.errors
    f = Path(r.source).parent / "site.html"
    f.write_text(bad)
    assert F.scan_errors([f])


def test_nodes_split_by_section(tmp_path):
    other = '<section class="node" id="yy-other">' + m("q") + "</section>"
    html = HTML_OK.replace("</article>", other + "</article>")
    (tmp_path / "xx-test.tex").write_text(SRC)
    (tmp_path / "nodes.html").write_text(html)
    r = F.check_pair(tmp_path / "xx-test.tex", tmp_path / "nodes.html", node="xx-test", macros=MACROS)
    assert r.ok and r.n_html == 6
    (tmp_path / "yy-other.tex").write_text("$q$")
    r = F.check_pair(tmp_path / "yy-other.tex", tmp_path / "nodes.html", node="yy-other", macros=MACROS)
    assert r.ok and r.n_src == r.n_html == 1


def test_normalise():
    n = lambda s: F.normalise(s, MACROS)  # noqa: E731
    assert n(r"\R^n") == n(r"\mathbb R^n") == n(r"\mathbb{R}^n".replace("{R}", " R"))
    assert n(r"\begin{equation} a \label{x} \end{equation}") == n("a")
    assert n(r"\begin{align*} a&=b\end{align*}") == n(r"\begin{align} a&=b \nonumber\end{align}")
    assert n(r"\ip\alpha{z;m}") == n(r"\langle\alpha\vert z;m\rangle")
    assert n(r"a % comment" + "\n" + "+b") == n("a+b")
    assert n(r"\frac12") != n(r"\frac{1}{2}")  # not a macro: braces are TeX the source wrote
    assert n(r"\alpha b") != n(r"\alphab")
    assert n(r"\text{a  b}") == n(r"\text{a b}") != n(r"\text{ab}")


def test_tex_extraction_numbering(tmp_path):
    p = tmp_path / "a.tex"
    p.write_text(r"""
\begin{equation*} x \tag{$*$} \end{equation*}
\begin{align} a \\ b \notag \\ c \label{eq:c} \end{align}
\begin{equation} d \nonumber \end{equation}
\begin{gather*} g \end{gather*}
$\$5$ costs \$5 and \(y\).
""")
    s = F.extract_tex(p)
    assert [n.number for n in s.numbered] == ["*", "1", "2"]
    assert s.labels["eq:c"] == "2"
    assert [f.tex.strip() for f in s.formulas][-2:] == [r"\$5", "y"]
    assert len(s.formulas) == 6


def test_input_and_ifexists_followed(tmp_path):
    (tmp_path / "inc.tex").write_text(r"Inside $q_1$." + "\n")
    p = tmp_path / "a.tex"
    p.write_text(r"$a$ \IfFileExists{inc.tex}{\input{inc.tex}}{$never$} $b$ \IfFileExists{nope.tex}{$no$}{$yes$}")
    assert [f.tex for f in F.extract_tex(p).formulas] == ["a", "q_1", "b", "yes"]


def test_markdown_reader(tmp_path):
    p = tmp_path / "x.md"
    p.write_text('---\ntitle: "On $\\\\rho$"\ndepends: "none"\nmacros:\n  \'\\nd\': \'\\mathrm{n}\'\n---\n\n'
                 '::: {.statement title="5\\\\. With $h<\\\\lambda$"}\n\n'
                 'Text $a$ and `$code$` and @eq-one and @bo-x:eq-two and [H1]{.usehyp}.\n\n'
                 '$$\na=b\n$$ {#eq-one}\n\n$$\n\\begin{array}{c} 1 \\end{array}\n$$\n\n'
                 '$$\n\\begin{align}\nc&=d \\label{eq-c}\\\\\ne&=f \\nonumber\n\\end{align}\n$$\n')
    s = F.extract_md(p)
    assert [f.tex.strip() for f in s.formulas][:3] == [r"\rho", r"h<\lambda", "a"]
    assert [n.number for n in s.numbered] == ["1", "2"] and s.labels["eq-c"] == "2"
    assert [(r.kind, r.target) for r in s.refs] == [("eq", "eq-one"), ("eq", "eq-two"), ("hyp", "H1")]
    assert r"\nd" in s.macros


# ── phase 2 (waves/wave-04-tasks/pipe-2.md) ────────────────────────────────────────────────

def test_text_macro_with_maths_counts_where_it_is_used(tmp_path):
    """overview.tex: \\exresid is defined as $2\\times10^{-8}$ in an \\input file; LaTeX sets that
    formula where the macro is used, and the converter writes it there, so the check counts it."""
    (tmp_path / "nums.tex").write_text("\\newcommand{\\exresid}{$2\\times10^{-8}$}\n")
    f = tmp_path / "doc.tex"
    f.write_text("\\input{nums}\nThe residual is \\exresid{} and $x$.\n")
    src = F.extract_tex(f)
    assert [x.tex.replace(" ", "") for x in src.formulas] == ["2\\times10^{-8}", "x"]


def test_companion_note_is_a_document_of_its_own():
    """A node with both .tex and .md: the .md is <id>-note in the collection and is checked too."""
    srcs = F.node_sources()
    for nid, p in srcs.items():
        if nid.endswith("-note"):
            assert p.suffix == ".md" and srcs[nid[:-5]].suffix == ".tex"


def test_restated_node_is_checked_under_its_head_id(tmp_path, monkeypatch):
    """nodes/aa-one.tex whose head is aa-one-2 is the section aa-one-2 (FORMAT.md, deviation 9)."""
    nodes = tmp_path / "nodes"
    nodes.mkdir()
    (nodes / "aa-one.tex").write_text("\\nodehead{aa-one-2}{T}{accepted}{none}\n")
    (nodes / "aa-one.md").write_text("A companion note.\n")
    (nodes / "bb.tex").write_text("\\nodehead{bb-x}{T}{draft}{none}\n")
    monkeypatch.setattr(F, "ROOT", tmp_path)
    assert F.node_sources() == {"aa-one-2": nodes / "aa-one.tex", "aa-one-2-note": nodes / "aa-one.md",
                                "bb": nodes / "bb.tex"}


def test_md_dollar_before_a_superscript_digit_closes(tmp_path):
    """pandoc closes `$_1$` before `²` (only an ASCII digit keeps a `$` open), so does the check."""
    f = tmp_path / "x.md"
    f.write_text('---\nid: "x"\n---\n\nweights s$_1$², s$_2$² and $b$\n')
    assert [x.tex for x in F.extract_md(f).formulas] == ["_1", "_2", "b"]
