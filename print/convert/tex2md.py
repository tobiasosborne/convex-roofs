#!/usr/bin/env python3
"""tex2md — the strict converter from this repo's LaTeX sources to the house Markdown (print/FORMAT.md).

    print/tex2md <file.tex> [-o out.md]      one file (node, dictionary, summary, plan, overview, report)
    print/tex2md --all                       every source -> print/build/md/ (layout in print/PLAN.md)

A tokenizer and a recursive parser over the source text. Outside maths every control sequence and
environment is either handled here or an error "file:line: unknown macro \\foo" (exit status 1).
Maths is passed through as written (comments stripped; an equation's \\label becomes the {#eq-...}
attribute; label keys are normalised eq:x -> eq-x). Lamport steps are nested from \\step{level}{n},
and the source's numbering is checked against that nesting.
"""
from __future__ import annotations

import bisect
import json
import re
import subprocess
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
PRINT = REPO / "print"
BUILD = PRINT / "build" / "md"


class TexError(Exception):
    def __init__(self, file, line, msg):
        super().__init__(f"{file}:{line}: {msg}")
        self.file, self.line, self.msg = file, line, msg


# ── shared data ──────────────────────────────────────────────────────────────────────────────

_SHARED = None


def shared_macros() -> dict:
    """The table of print/macros.js, read through node (print/macros_dump.mjs)."""
    global _SHARED
    if _SHARED is None:
        out = subprocess.run(["node", str(PRINT / "macros_dump.mjs")], capture_output=True, text=True,
                             check=True)
        _SHARED = json.loads(out.stdout)
    return _SHARED


def read_dag(path: Path = REPO / "dag.md") -> list[dict]:
    """Rows of the node table of dag.md: id, status (first word of the status cell), depends."""
    rows = []
    for line in path.read_text().splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip()[1:-1] if line.strip().endswith("|")
                                              else line.strip()[1:])]
        if len(cells) < 4 or cells[0] in ("id", "") or set(cells[0]) <= set("-: "):
            continue
        idcell = cells[0].replace("★", "").strip()
        if not re.fullmatch(r"[a-z]+-[a-z0-9-]+", idcell):
            continue  # section rows (**Line A. …**)
        m = re.search(r"[A-Za-z][A-Za-z0-9-]*", cells[3])
        rows.append({"id": idcell, "status": m.group(0).lower() if m else "", "depends": cells[2]})
    return rows


def escape_cell_pipes(cell: str) -> str:
    """A `|` in the text of a pipe-table cell would end the cell: write it `\\|`. Pipes inside
    inline maths (`$…$`) and code spans are left alone (pandoc keeps those spans whole), and a
    pipe that is already escaped stays as it is."""
    out, i, n = [], 0, len(cell)
    while i < n:
        c = cell[i]
        if c == "\\" and i + 1 < n:
            out.append(cell[i:i + 2]); i += 2; continue
        if c in "$`":
            run = len(cell[i:]) - len(cell[i:].lstrip(c))
            j = cell.find(c * run, i + run)
            if j > 0:
                out.append(cell[i:j + run]); i = j + run; continue
        out.append("\\|" if c == "|" else c)
        i += 1
    return "".join(out)


# ── tokens ───────────────────────────────────────────────────────────────────────────────────

@dataclass
class Tok:
    kind: str      # cs | char | ws | nl | par | lbrace | rbrace | math | eof
    val: str
    start: int
    end: int


MATH_ENVS = {"equation", "equation*", "align", "align*", "gather", "gather*", "multline",
             "multline*", "eqnarray", "eqnarray*", "flalign", "flalign*"}
# commands dropped because they only change layout (spacing, size, alignment), never content
LAYOUT = {"noindent", "medskip", "smallskip", "bigskip", "clearpage", "newpage", "centering",
          "raggedright", "raggedleft", "small", "footnotesize", "scriptsize", "normalsize", "large",
          "Large", "huge", "obeylines", "ttfamily", "begingroup", "endgroup", "relax", "hfill",
          "vfill", "protect", "nobreak", "allowbreak", "sloppy", "indent", "maketitle", "break"}
LAYOUT_ARG = {"color": 1, "vspace": 1, "hspace": 1, "vspace*": 1, "hspace*": 1, "setlength": 2,
              "addtolength": 2, "setcounter": 2, "pagestyle": 1, "thispagestyle": 1}
TEXT_SYMBOLS = {"S": "§", "P": "¶", "dots": "…", "ldots": "…", "textbackslash": "\\\\",
                "o": "ø", "O": "Ø", "ss": "ß", "ae": "æ", "AE": "Æ", "oe": "œ", "l": "ł", "L": "Ł",
                "i": "ı", "aa": "å", "AA": "Å", "quad": "\u2003", "qquad": "\u2003\u2003",
                "enspace": "\u2002", "textendash": "–", "textemdash": "—", "textasciitilde": "\\~",
                "copyright": "©", "dag": "†", "ddag": "‡", "textbullet": "•", "LaTeX": "LaTeX",
                "TeX": "TeX", "textquoteright": "’", "textquoteleft": "‘", "slash": "/",
                "textdegree": "°", "times": "×", "textellipsis": "…"}
CONTROL_SYMBOLS = {",": "\u202f", " ": " ", "@": "", "/": "", "-": "", "%": "%", "&": "&",
                   "$": "\\$", "#": "\\#", "_": "\\_", "{": "{", "}": "}", ";": " ", ":": " ",
                   "!": "", "\n": " ", "\t": " "}
ACCENTS = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303",
           "=": "\u0304", ".": "\u0307", "u": "\u0306", "v": "\u030c", "H": "\u030b", "c": "\u0327",
           "k": "\u0328", "r": "\u030a"}
MD_ESCAPE = set("*_[]<>|@`\\$#^~")
DOCS = {  # non-node documents: front-matter defaults
    "dictionary": {"shorttitle": "Dictionary", "docnumber": "CR 1"},
    "summary": {"shorttitle": "Summary", "docnumber": "CR 2"},
    "plan": {"shorttitle": "Plan", "docnumber": "CR 5"},
    "overview": {"shorttitle": "Overview", "docnumber": "CR 6"},
    "report": {},
}
PROT_OPEN, PROT_CLOSE = "\x01", "\x02"   # protect generated maths/code from line-start escaping
REF_OPEN, REF_CLOSE = "\x03", "\x04"     # \ref placeholders, resolved when all labels are known


def yq(s: str) -> str:
    """A YAML double-quoted scalar (JSON is valid YAML)."""
    return json.dumps(s, ensure_ascii=False)


def norm_label(lab: str, kind: str) -> str:
    key = re.sub(r"[^A-Za-z0-9]+", "-", lab).strip("-").lower()
    if kind == "eq":
        key = re.sub(r"^(eq|eqn|equation)-", "", key)
        return "eq-" + key
    if kind == "fig":
        return "fig-" + re.sub(r"^(fig|figure)-", "", key)
    if kind == "sec":
        key = re.sub(r"^(sec|section|ssec|subsec)-", "", key)
        return "sec-" + key
    return key


def cite_list(cites: list[tuple[int, str]]) -> str:
    """The numbers of one \\cite as LaTeX's cite package prints them: sorted, each once, and three
    or more consecutive numbers joined as a range with an en dash ([9–11]); a range links its first
    and its last entry. `cites` holds (number, anchor key) pairs; the result has no brackets."""
    seen: dict[int, str] = {}
    for n, k in cites:
        seen.setdefault(n, k)
    nums = sorted(seen)
    link = lambda n: f"[{n}](#ref-{seen[n]})"  # noqa: E731
    parts, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        if j - i >= 2:
            parts.append(f"{link(nums[i])}–{link(nums[j])}")
        else:
            parts.extend(link(n) for n in nums[i:j + 1])
        i = j + 1
    return ", ".join(parts)


def roman(n: int) -> str:
    out = ""
    for v, s in ((1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"), (90, "xc"),
                 (50, "l"), (40, "xl"), (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")):
        while n >= v:
            out, n = out + s, n - v
    return out


# ── output ───────────────────────────────────────────────────────────────────────────────────

class Out:
    """Blocks of Markdown plus the paragraph being filled."""

    def __init__(self):
        self.blocks: list[str] = []
        self.para: list[str] = []

    def text(self, s: str):
        self.para.append(s)

    def par(self):
        if not self.para:
            return
        s = "".join(self.para)
        self.para = []
        s = finish_para(s)
        if s:
            self.blocks.append(s)

    def block(self, s: str):
        self.par()
        self.blocks.append(s)

    def result(self) -> str:
        self.par()
        return "\n\n".join(self.blocks)


LIST_START = re.compile(r"^(\s*)(([-+*])(\s|$)|(\(?)([0-9]+|[a-zA-Z]|[ivxlcdmIVXLCDM]+)([.)])(\s|$)|"
                        r"#|>|:|\||=+\s*$|-+\s*$|\(?@[\w-]*[.)](\s|$))")
# `@label.`, `(@label)` at a line start: pandoc's example-list marker (extension example_lists);
# every citation @label in the file would then print the example's number instead of (3)


def finish_para(s: str) -> str:
    """Tidy a paragraph: trim lines, drop empty ones, escape line starts that Markdown would read
    as block syntax. Protected regions (maths, code) are left as they are."""
    lines_out = []
    prot = False
    for raw in s.split("\n"):
        line = raw if prot else raw.lstrip(" ")
        if not prot:
            m = LIST_START.match(line)
            if m and not line.startswith(PROT_OPEN):
                line = escape_line_start(line)
        # track protection state across the line
        for ch in raw:
            if ch == PROT_OPEN:
                prot = True
            elif ch == PROT_CLOSE:
                prot = False
        line = line.rstrip(" ") if not prot else line
        if line.replace(PROT_OPEN, "").replace(PROT_CLOSE, "").strip() == "" and \
                PROT_OPEN not in line and PROT_CLOSE not in line:
            continue
        lines_out.append(line)
    out = "\n".join(lines_out).replace(PROT_OPEN, "").replace(PROT_CLOSE, "")
    out = "\n".join(l.rstrip() for l in out.split("\n") if l.strip() != "")
    return out.strip("\n")


def escape_line_start(line: str) -> str:
    """Escape the punctuation that would make a line start a list, heading, quote, table or rule."""
    m = re.match(r"^(\(?)@([\w-]*)([.)])", line)
    if m:
        # a reference that would open an example list: bracketed, it stays a reference
        return f"{m.group(1)}[@{m.group(2)}]{line[m.end(2):]}"
    m = re.match(r"^(\(?)([0-9]+|[a-zA-Z]|[ivxlcdmIVXLCDM]+)([.)])", line)
    if m:
        if m.group(1):
            return "\\" + line
        i = m.end(3) - 1
        return line[:i] + "\\" + line[i:]
    return "\\" + line if line[0] in "-+*#>:|=" else line


# ── the converter ────────────────────────────────────────────────────────────────────────────

@dataclass
class Step:
    level: int
    path: list
    pf_open: bool = False
    children: int = 0       # last child number seen
    qed_done: bool = False


@dataclass
class Proof:
    prefix: str
    depth: int = 1
    top_children: int = 0
    top_qed: bool = False
    stack: list = field(default_factory=list)


class Converter:
    def __init__(self, path: Path, node_ids: set[str] | None = None, kind: str | None = None,
                 ext_labels: dict | None = None, collect_only: bool = False):
        self.ext_labels = ext_labels or {}
        self.collect_only = collect_only
        self.path = Path(path)
        self.rel = str(self.path.resolve().relative_to(REPO)) if self.path.resolve().is_relative_to(REPO) \
            else str(self.path)
        # layout only: a row end that survives \raggedright, and loose line breaking
        self.src = (self.path.read_text().replace("\\tabularnewline", "\\\\")
                    .replace("\\begin{sloppypar}", "").replace("\\end{sloppypar}", ""))
        self.node_ids = node_ids if node_ids is not None else {r["id"] for r in read_dag()}
        self.kind = kind
        self.s = self.src
        self.i = 0
        self.nl = [k for k, c in enumerate(self.s) if c == "\n"]
        self.line_override = None
        self.outs = [Out()]
        self.meta: dict = {}
        self.local_macros: dict[str, tuple[int, str | None, str]] = {}
        self.fm_macros: dict[str, str] = {}
        self.labels: dict[str, str] = {}       # source key -> house id
        self.refs: list[tuple[str, int]] = []   # (source key, line) used by \ref / \eqref
        self.proof: Proof | None = None
        self.nproofs = 0
        self.check_open = None   # depth of self.outs where a check div is open
        self.auto_eq = 0
        self.ids: set[str] = set()
        self.pending_heading_label = None
        self.in_document = False
        self.warnings: list[str] = []
        self.bib: dict[str, str] = {}
        self.incl: list[Path] = []
        self.math_seen: list[str] = []
        self.cites: list = []
        self.uses_shared = kind == "node"
        self.preamble_end = None
        self.fig_block = None          # (block index) of the figure being converted
        self.fig_numbers: dict[str, int] = {}
        self.bib_order: list[str] = []
        self.outdir: Path | None = None

    # ── positions and errors ──
    def line(self, pos=None) -> int:
        if self.line_override is not None:
            return self.line_override
        pos = self.i if pos is None else pos
        return bisect.bisect_left(self.nl, pos) + 1

    def err(self, msg, pos=None):
        raise TexError(self.rel, self.line(pos), msg)

    @property
    def out(self) -> Out:
        return self.outs[-1]

    # ── tokenizer ──
    def peek(self) -> Tok:
        save = self.i
        t = self.next()
        self.i = save
        return t

    def next(self) -> Tok:
        s, i = self.s, self.i
        n = len(s)
        if i >= n:
            return Tok("eof", "", i, i)
        c = s[i]
        if c == "%":
            j = s.find("\n", i)
            j = n if j < 0 else j + 1
            while j < n and s[j] in " \t":
                j += 1
            self.i = j
            return self.next()
        if c in " \t\n\r":
            j = i
            nls = 0
            while j < n and s[j] in " \t\n\r":
                if s[j] == "\n":
                    nls += 1
                j += 1
            self.i = j
            if nls >= 2:
                return Tok("par", "", i, j)
            return Tok("nl" if nls else "ws", "\n" if nls else " ", i, j)
        if c == "\\":
            if i + 1 >= n:
                self.err("backslash at end of file", i)
            d = s[i + 1]
            if d.isalpha():
                j = i + 1
                while j < n and s[j].isalpha():
                    j += 1
                name = s[i + 1:j]
                if j < n and s[j] == "*" and name in ("section", "subsection", "subsubsection",
                                                        "paragraph", "vspace", "hspace", "chapter"):
                    name += "*"
                    j += 1
                self.i = j
                return Tok("cs", name, i, j)
            self.i = i + 2
            return Tok("cs", d, i, i + 2)
        self.i = i + 1
        if c == "{":
            return Tok("lbrace", c, i, i + 1)
        if c == "}":
            return Tok("rbrace", c, i, i + 1)
        return Tok("char", c, i, i + 1)

    def skip_space(self, pars=False):
        """Skip spaces and single newlines (and paragraph breaks if pars) between arguments."""
        while True:
            t = self.peek()
            if t.kind in ("ws", "nl") or (pars and t.kind == "par"):
                self.next()
            else:
                return

    def skip_cs_space(self):
        """After a control word, TeX skips spaces (not paragraph breaks)."""
        while self.i < len(self.s) and self.s[self.i] in " \t":
            self.i += 1
        if self.i < len(self.s) and self.s[self.i] == "\n":
            j = self.i + 1
            while j < len(self.s) and self.s[j] in " \t":
                j += 1
            if j < len(self.s) and self.s[j] == "\n":
                return  # a paragraph break: leave it
            self.i = j

    def group_end(self, start) -> int:
        """Given self.s[start] == '{', the index of its matching '}' (comments and \\verb honoured)."""
        save = self.i
        self.i = start + 1
        depth = 1
        while True:
            t = self.next()
            if t.kind == "eof":
                self.i = save
                self.err("unbalanced {", start)
            if t.kind == "lbrace":
                depth += 1
            elif t.kind == "rbrace":
                depth -= 1
                if depth == 0:
                    end = t.start
                    self.i = save
                    return end
            elif t.kind == "cs" and t.val == "verb":
                self.skip_verb()

    def skip_verb(self):
        d = self.s[self.i]
        j = self.s.find(d, self.i + 1)
        if j < 0:
            self.err("unterminated \\verb")
        self.i = j + 1

    def arg(self, optional=False) -> tuple[int, int] | None:
        """The next argument as a span (start, end) of self.s; an optional [..] if optional."""
        save = self.i
        self.skip_space()
        if optional:
            if self.i < len(self.s) and self.s[self.i] == "[":
                depth, j = 0, self.i
                while j < len(self.s):
                    ch = self.s[j]
                    if ch == "{":
                        depth += 1
                    elif ch == "}":
                        depth -= 1
                    elif ch == "\\":
                        j += 2
                        continue
                    elif ch == "]" and depth == 0:
                        span = (self.i + 1, j)
                        self.i = j + 1
                        return span
                    j += 1
                self.err("unterminated [ argument")
            self.i = save
            return None
        t = self.peek()
        if t.kind == "lbrace":
            end = self.group_end(t.start)
            self.i = end + 1
            return (t.start + 1, end)
        if t.kind in ("cs", "char"):
            self.next()
            return (t.start, t.end)
        self.err(f"missing argument (found {t.kind})")

    def raw_arg(self, optional=False) -> str | None:
        sp = self.arg(optional)
        return None if sp is None else self.s[sp[0]:sp[1]]

    # ── sub-conversion ──
    def convert_span(self, span, inline=True) -> str:
        """Convert self.s[span] in a fresh output; inline: one paragraph, newlines kept."""
        a, b = span
        save_i = self.i
        self.outs.append(Out())
        self.i = a
        self.body(stop=b)
        self.close_check()
        o = self.outs.pop()
        self.i = save_i
        if inline:
            if o.blocks:
                self.err("paragraph break inside an inline argument", a)
            return finish_para("".join(o.para))
        return o.result()

    def inline_one_line(self, span) -> str:
        return " ".join(self.convert_span(span).split("\n"))

    def convert_string(self, text: str, line: int, inline=True) -> str:
        """Convert a macro expansion (a string not in the file) as if it stood at line."""
        save = (self.s, self.i, self.nl, self.line_override)
        self.s, self.i, self.nl, self.line_override = text, 0, [], line
        try:
            return self.convert_span((0, len(text)), inline)
        finally:
            self.s, self.i, self.nl, self.line_override = save

    # ── the main loop ──
    def body(self, stop: int | None = None, end_env: str | None = None):
        """Convert until position stop, or until \\end{end_env} (consumed), or EOF."""
        while True:
            if stop is not None and self.i >= stop:
                if self.i > stop:
                    self.err("construct runs past the end of its argument", stop)
                return
            t = self.next()
            if t.kind == "eof":
                if end_env:
                    self.err(f"\\begin{{{end_env}}} not closed")
                return
            if t.kind == "par":
                self.out.par()
            elif t.kind == "ws":
                self.out.text(" ")
            elif t.kind == "nl":
                self.out.text("\n")
            elif t.kind == "lbrace":
                self.group(t)
            elif t.kind == "rbrace":
                self.err("unexpected }", t.start)
            elif t.kind == "char":
                self.char(t)
            elif t.kind == "cs":
                if t.val == "end":
                    name = self.raw_arg()
                    if name == end_env:
                        return
                    self.err(f"\\end{{{name}}} without matching \\begin", t.start)
                self.command(t)

    def char(self, t: Tok):
        c, s, i = t.val, self.s, t.end
        if c == "$":
            self.inline_math_dollar(t)
        elif c == "~":
            self.out.text("\u00a0")
        elif c == "`":
            if s[i:i + 1] == "`":
                self.i += 1
                self.out.text("“")
            else:
                self.out.text("‘")
        elif c == "'":
            if s[i:i + 1] == "'":
                self.i += 1
                self.out.text("”")
            else:
                self.out.text("’")
        elif c == "-":
            if s[i:i + 2] == "--":
                self.i += 2
                self.out.text("—")
            elif s[i:i + 1] == "-":
                self.i += 1
                self.out.text("–")
            else:
                self.out.text("-")
        elif c in "&#^_":
            self.err(f"character {c} outside maths or a table")
        elif c in MD_ESCAPE:
            self.out.text("\\" + c)
        else:
            self.out.text(c)

    def group(self, t: Tok):
        end = self.group_end(t.start)
        save = self.i
        self.skip_space()
        nxt = self.peek()
        self.i = save
        switch = {"em": "*", "it": "*", "itshape": "*", "bf": "**", "bfseries": "**"}
        if nxt.kind == "cs" and nxt.val in switch | {"tt": 0, "rm": 0, "sc": 0, "sf": 0,
                                                     "upshape": 0, "normalfont": 0}:
            self.skip_space()
            self.next()
            self.skip_cs_space()
            inner = self.convert_span((self.i, end))
            self.i = end + 1
            mark = switch.get(nxt.val)
            if mark:
                self.out.text(f"{mark}{inner.strip()}{mark}")
            elif nxt.val == "tt":
                self.out.text(f"[{inner}]{{.tt}}")
            elif nxt.val == "sc":
                self.out.text(f"[{inner}]{{.smallcaps}}")
            elif nxt.val == "sf":
                self.out.text(f"[{inner}]{{.sf}}")
            else:
                self.out.text(inner)
            return
        self.out.text(self.convert_span((t.start + 1, end)))
        self.i = end + 1

    # ── maths ──
    def strip_comments(self, tex: str) -> str:
        out = []
        for line in tex.split("\n"):
            j = 0
            while j < len(line):
                if line[j] == "\\":
                    j += 2
                    continue
                if line[j] == "%":
                    line = line[:j]
                    break
                j += 1
            out.append(line)
        return "\n".join(out)

    def scan_math(self, start: int, closer: str) -> int:
        """Index of closer (a string) ending maths that begins at start; respects \\-escapes and %."""
        s, j, n = self.s, start, len(self.s)
        while j < n:
            if s.startswith(closer, j):
                return j
            ch = s[j]
            if ch == "\\":
                j += 2
                continue
            if ch == "%":
                k = s.find("\n", j)
                j = n if k < 0 else k
                continue
            if ch == "\n" and closer in ("$", "\\)") and re.match(r"\n[ \t]*\n", s[j:j + 80]):
                break
            j += 1
        self.err(f"maths not closed by {closer}", start)

    def emit_inline_math(self, tex: str, start: int, after: int):
        tex = self.strip_comments(tex).strip()
        tex = "\n".join(l.strip() for l in tex.split("\n") if l.strip())
        if not tex:
            return
        if "$" in tex.replace("\\$", ""):
            self.err("a $ inside inline maths (e.g. \\text{$x$}) cannot be written in Markdown", start)
        nxt = self.s[after:after + 1]
        if nxt.isdigit():
            self.err("inline maths followed directly by a digit", start)
        self.math_seen.append(tex)
        self.out.text(f"{PROT_OPEN}${tex}${PROT_CLOSE}")

    def inline_math_dollar(self, t: Tok):
        if self.s[t.end:t.end + 1] == "$":
            a = t.end + 1
            b = self.scan_math(a, "$$")
            self.i = b + 2
            self.emit_display(self.s[a:b], None, t.start)
            return
        a = t.end
        b = self.scan_math(a, "$")
        self.i = b + 1
        self.emit_inline_math(self.s[a:b], t.start, b + 1)

    def take_labels(self, tex: str, pos: int, kind="eq") -> tuple[str, list[str]]:
        """Remove \\label{...} from tex; return (tex, house ids)."""
        ids = []

        def rep(m):
            hid = self.define_label(m.group(1), kind, pos)
            ids.append(hid)
            return ""
        tex = re.sub(r"\\label\s*\{([^{}]*)\}", rep, tex)
        return tex, ids

    def rename_labels(self, tex: str, pos: int) -> str:
        """Keep \\label inside a multi-line display, with the key normalised."""
        def rep(m):
            return "\\label{" + self.define_label(m.group(1), "eq", pos) + "}"
        return re.sub(r"\\label\s*\{([^{}]*)\}", rep, tex)

    def define_label(self, key: str, kind: str, pos: int) -> str:
        hid = norm_label(key, kind)
        if key in self.labels:
            self.err(f"label {key} defined twice", pos)
        if hid in self.ids:
            self.err(f"label {key} gives the id {hid}, already used", pos)
        self.labels[key] = hid
        self.ids.add(hid)
        return hid

    def emit_display(self, tex: str, env: str | None, pos: int, numbered=False):
        tex = self.strip_comments(tex)
        attr = ""
        if env is None or env in ("equation", "equation*"):
            tex, ids = self.take_labels(tex, pos)
            if len(ids) > 1:
                self.err("two \\label in one equation", pos)
            if numbered and "\\tag" not in tex:
                if ids:
                    attr = " {#" + ids[0] + "}"
                else:
                    self.auto_eq += 1
                    attr = " {#eq-auto-%d}" % self.auto_eq
            elif ids:
                attr = " {#" + ids[0] + "}"
            body = tex
        else:
            body = "\\begin{%s}%s\\end{%s}" % (env, self.rename_labels(tex, pos), env)
        lines = [l.rstrip() for l in body.split("\n")]
        lines = [l for l in lines if l.strip()]
        if not lines:
            self.err("empty display", pos)
        # leading spaces are kept as written; a line of maths never starts a Markdown block
        disp = "\n".join(lines)
        self.math_seen.append(disp)
        if "$$" in disp:
            self.err("$$ inside a display", pos)
        self.out.text(f"\n{PROT_OPEN}$$\n{disp}\n$${attr}{PROT_CLOSE}\n")

    # ── commands ──
    def command(self, t: Tok):
        name = t.val
        h = getattr(self, "c_" + name.replace("*", "_star"), None) if name.rstrip("*").isalpha() else None
        if name in CONTROL_SYMBOLS:
            self.out.text(CONTROL_SYMBOLS[name])
            return
        if name == "\\":
            self.arg(optional=True)  # \\[2pt]
            self.out.text("\\\n")
            return
        if name == "[":
            a = t.end
            b = self.scan_math(a, "\\]")
            self.i = b + 2
            self.emit_display(self.s[a:b], None, t.start)
            return
        if name == "(":
            a = t.end
            b = self.scan_math(a, "\\)")
            self.i = b + 2
            self.emit_inline_math(self.s[a:b], t.start, b + 2)
            return
        if name in ACCENTS:
            self.accent(name)
            return
        if name in self.local_macros:
            self.expand_local(t)
            return
        if h:
            h(t)
            return
        if name in LAYOUT:
            self.skip_cs_space()
            return
        if name in LAYOUT_ARG:
            for _ in range(LAYOUT_ARG[name]):
                self.arg()
            return
        if name in TEXT_SYMBOLS:
            self.skip_cs_space()
            if self.s[self.i:self.i + 2] == "{}":
                self.i += 2
            if name == "S":
                self.section_sign()
                return
            self.out.text(TEXT_SYMBOLS[name])
            return
        if name in shared_macros() or name in self.fm_macros:
            self.err(f"maths macro \\{name} outside maths", t.start)
        self.err(f"unknown macro \\{name}", t.start)

    def accent(self, name):
        sp = self.arg()
        base = self.s[sp[0]:sp[1]]
        if base == "\\i":
            base = "i"
        if base == "\\j":
            base = "j"
        if len(base) != 1 or not base.isalpha():
            self.err(f"accent \\{name} on {base!r}")
        self.out.text(unicodedata.normalize("NFC", base + ACCENTS[name]))

    def section_sign(self):
        t = self.peek()
        if t.kind == "cs" and t.val == "ref":
            self.next()
            key = self.raw_arg().strip()
            self.add_ref(key, "@")
            return
        self.out.text("§")

    def add_ref(self, key: str, mode: str):
        """mode '@': @id (§n or (n)); '-': [-@id] bare number."""
        self.refs.append((key, self.line()))
        self.out.text(f"{REF_OPEN}{mode}{key}{REF_CLOSE}")

    def expand_local(self, t: Tok):
        nargs, default, body = self.local_macros[t.val]
        args = []
        for k in range(nargs):
            if k == 0 and default is not None:
                a = self.raw_arg(optional=True)
                args.append(default if a is None else a)
            else:
                args.append(self.raw_arg())
        text = body
        for k, a in enumerate(args, 1):
            text = text.replace(f"#{k}", a)
        self.depth_expand = getattr(self, "depth_expand", 0) + 1
        if self.depth_expand > 50:
            self.err(f"macro \\{t.val} expands recursively", t.start)
        save = (self.s, self.i, self.nl, self.line_override)
        self.s, self.i, self.nl = text, 0, []
        self.line_override = save[3] if save[3] is not None else self.line(t.start)
        try:
            self.body()
        finally:
            self.s, self.i, self.nl, self.line_override = save
            self.depth_expand -= 1

    # simple text-style macros
    def styled(self, mark_l, mark_r):
        sp = self.arg()
        inner = self.convert_span(sp).strip("\n")
        if not inner.strip():
            return
        lead = inner[: len(inner) - len(inner.lstrip())]
        trail = inner[len(inner.rstrip()):]
        self.out.text(f"{lead}{mark_l}{inner.strip()}{mark_r}{trail}")

    def c_emph(self, t):
        self.styled("*", "*")

    c_textit = c_textsl = c_emph

    def c_textbf(self, t):
        self.styled("**", "**")

    def c_textsc(self, t):
        self.styled("[", "]{.smallcaps}")

    def c_textsf(self, t):
        self.styled("[", "]{.sf}")

    def c_textup(self, t):
        self.out.text(self.convert_span(self.arg()))

    c_textrm = c_textnormal = c_mbox = c_text = c_textup

    def c_textsuperscript(self, t):
        self.styled("^", "^")

    def c_footnote(self, t):
        self.styled("^[", "]")

    def c_texttt(self, t):
        sp = self.arg()
        raw = self.s[sp[0]:sp[1]]
        plain = re.sub(r"\\([_#&%$\{\}])", r"\1", raw)
        plain = plain.replace("\\,", "\u202f")
        if plain.strip() in self.node_ids and re.fullmatch(r"[a-z]+-[a-z0-9-]+", plain.strip()):
            self.out.text(f"[{plain.strip()}]{{.node}}")
            return
        if "\\" not in plain and "$" not in plain and "{" not in plain and "}" not in plain \
                and "~" not in plain and "\n" not in plain:
            self.out.text(code_span(plain))
            return
        inner = self.convert_span(sp)
        self.out.text(f"[{inner}]{{.tt}}")

    def c_path(self, t):
        self.out.text(code_span(self.raw_arg()))

    c_nolinkurl = c_path

    def c_url(self, t):
        u = self.raw_arg()
        self.out.text(f"<{u}>")

    def c_href(self, t):
        u = self.raw_arg().replace("\\#", "#").replace("\\%", "%").replace("\\_", "_")
        txt = self.convert_span(self.arg())
        self.out.text(f"[{txt}]({u})")

    def c_verb(self, t):
        d = self.s[self.i]
        j = self.s.find(d, self.i + 1)
        if j < 0 or "\n" in self.s[self.i:j]:
            self.err("unterminated \\verb")
        self.out.text(code_span(self.s[self.i + 1:j]))
        self.i = j + 1

    def c_par(self, t):
        self.out.par()

    def c_today(self, t):
        self.out.text("8 December 2026")

    def c_ref(self, t):
        self.add_ref(self.raw_arg().strip(), "-")

    def c_eqref(self, t):
        self.add_ref(self.raw_arg().strip(), "@")

    c_autoref = c_cref = c_Cref = c_eqref

    def c_label(self, t):
        key = self.raw_arg().strip()
        if self.pending_heading_label is not None:
            blk_index, kind = self.pending_heading_label
            hid = self.define_label(key, kind, t.start)
            blocks = self.out.blocks
            blocks[blk_index] = attach_id(blocks[blk_index], hid)
            self.pending_heading_label = None
            return
        if self.fig_block is not None:
            hid = self.define_label(key, "fig", t.start)
            self.out.blocks[self.fig_block] = "::: {#" + hid + " .figure}"
            num = self.fig_numbers.get(f"#{self.fig_block}")
            if num is None:
                self.err("\\label in a figure before its \\caption", t.start)
            self.fig_numbers[hid] = num
            return
        self.err(f"\\label{{{key}}} not after a section heading or inside an equation", t.start)

    def c_usehyp(self, t):
        self.out.text(f"[{self.inline_one_line(self.arg())}]{{.usehyp}}")

    def c_hyp(self, t):
        name = self.raw_arg().strip()
        text = self.convert_span(self.arg(), inline=False)
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9.]*", name):
            self.err(f"hypothesis name {name!r} is not a plain tag")
        hid = name
        if hid in self.ids:
            self.err(f"hypothesis {name} defined twice")
        self.ids.add(hid)
        self.close_check()
        self.out.block(f"::: {{.hyp #{hid}}}\n\n{text}\n\n:::")

    def c_nodehead(self, t):
        if self.meta.get("id"):
            self.err("second \\nodehead")
        nid = self.raw_arg().strip()
        title = self.inline_one_line(self.arg())
        status_span = self.arg()
        status = self.inline_one_line(status_span)
        deps = self.inline_one_line(self.arg())
        self.meta["id"] = nid
        self.meta["title"] = title
        raw_status = self.s[status_span[0]:status_span[1]].strip()
        m = re.match(r"[A-Za-z]+", raw_status)
        self.meta["status"] = m.group(0).lower() if m else raw_status
        rest = status[len(m.group(0)):].strip() if m and status.startswith(m.group(0)) else ""
        if rest:
            self.meta["status_note"] = rest
        self.meta["depends"] = deps
        self.skip_cs_space()

    # sectioning
    def heading(self, level, starred):
        self.close_check()
        title = self.inline_one_line(self.arg())
        cls = " {.unnumbered}" if starred else ""
        self.out.block("#" * level + " " + title + cls)
        self.pending_heading_label = (len(self.out.blocks) - 1, "sec")
        self.skip_space()
        if self.peek().val != "label":
            self.pending_heading_label = None

    def c_section(self, t):
        self.heading(2, False)

    def c_subsection(self, t):
        self.heading(3, False)

    def c_subsubsection(self, t):
        self.heading(4, False)

    def c_section_star(self, t):
        self.heading(2, True)

    def c_subsection_star(self, t):
        self.heading(3, True)

    def c_subsubsection_star(self, t):
        self.heading(4, True)

    def c_catcode(self, t):
        """\\catcode`\\_=12 before a verbatim \\input: no effect on Markdown output."""
        m = re.match(r"`\\?.=\d+\s*", self.s[self.i:])
        if not m:
            self.err("\\catcode in an unsupported form", t.start)
        self.i += m.end()

    def c_IfFileExists(self, t):
        path = self.raw_arg().strip()
        yes = self.arg()
        no = self.arg()
        span = yes if self.find_file(path) else no
        save = self.i
        self.i = span[0]
        self.body(stop=span[1])
        self.i = save

    def c_fbox(self, t):
        sp = self.arg()
        inner = self.s[sp[0]:sp[1]].strip()
        if inner.startswith("\\parbox"):
            content = self.convert_span(sp, inline=False)
            self.out.block("::: box\n\n" + content + "\n\n:::")
        else:
            self.out.text("[" + self.convert_span(sp) + "]{.box}")

    def c_parbox(self, t):
        self.arg(optional=True)
        self.arg()
        sp = self.arg()
        save = self.i
        self.i = sp[0]
        self.body(stop=sp[1])
        self.i = save

    def c_paragraph(self, t):
        sp = self.arg()
        title = self.inline_one_line(sp)
        self.close_check()
        self.out.par()
        raw = self.s[sp[0]:sp[1]].strip()
        if re.match(r"(Exact |Two-qubit )?[Cc]heck\b", raw):
            self.out.block("::: check")
            self.check_open = len(self.outs)
        self.out.text(f"**{title}**")
        self.skip_cs_space()
        self.out.text(" ")

    def close_check(self):
        if self.check_open is not None and self.check_open == len(self.outs):
            self.check_open = None
            self.out.block(":::")

    # preamble
    def c_documentclass(self, t):
        self.arg(optional=True)
        self.arg()

    def c_usepackage(self, t):
        self.arg(optional=True)
        self.arg()

    def c_title(self, t):
        parts = [p.strip() for p in self.convert_span(self.arg()).split("\\\n")]
        parts = [" ".join(p.split("\n")) for p in parts]
        self.meta["title"] = parts[0]
        if len(parts) > 1:
            self.meta["subtitle"] = " ".join(parts[1:])

    def c_author(self, t):
        a = self.inline_one_line(self.arg()).strip()
        if a:
            self.meta["author"] = a

    def c_date(self, t):
        self.meta["date"] = self.inline_one_line(self.arg()).strip()

    def c_tableofcontents(self, t):
        self.meta["toc"] = True

    def c_input(self, t):
        path = self.raw_arg().strip()
        if re.search(r"(^|/)nodes/macros(\.tex)?$", path):
            self.uses_shared = True
            return
        self.include_file(path, None)

    def c_InputIfFileExists(self, t):
        path = self.raw_arg().strip()
        self.arg()
        fb_span = self.arg()
        found = self.find_file(path)
        if found:
            self.include_file(path, found)
            return
        # the fallback: another \InputIfFileExists, an \input, or text
        save = self.i
        self.i = fb_span[0]
        self.body(stop=fb_span[1])
        self.i = save

    def find_file(self, path) -> Path | None:
        for base in (self.cur_dir(), REPO, self.path.parent, self.path.parent.parent):
            for cand in (base / path, base / (path + ".tex")):
                if cand.is_file():
                    return cand
        return None

    def cur_dir(self) -> Path:
        return self.incl[-1].parent if self.incl else self.path.parent

    def include_tex(self, found: Path):
        """\\input of a .tex file: its text is converted in place; errors name that file."""
        if len(self.incl) > 5:
            self.err("\\input nested too deeply")
        save = (self.s, self.i, self.nl, self.line_override, self.rel)
        self.incl.append(found)
        self.s = found.read_text()
        self.i, self.nl, self.line_override = 0, [k for k, c in enumerate(self.s) if c == "\n"], None
        self.rel = str(found.resolve().relative_to(REPO))
        try:
            self.body()
        finally:
            self.s, self.i, self.nl, self.line_override, self.rel = save
            self.incl.pop()

    def include_file(self, path, found):
        found = found or self.find_file(path)
        if found is None:
            self.err(f"\\input{{{path}}}: file not found")
        if found.suffix == ".tex":
            self.include_tex(found)
            return
        text = found.read_text().rstrip("\n")
        rel = found.resolve().relative_to(REPO)
        self.out.block(code_block(text, f'.output src="{rel}"'))

    def c_newcommand(self, t, provide=False, renew=False):
        star = self.s[self.i:self.i + 1] == "*"
        if star:
            self.i += 1
        name = self.raw_arg().strip()
        if not name.startswith("\\"):
            self.err("\\newcommand without a control sequence")
        name = name[1:]
        n = self.raw_arg(optional=True)
        default = self.raw_arg(optional=True)
        body = self.raw_arg()
        nargs = int(n) if n else 0
        if provide and ((self.uses_shared and name in shared_macros()) or name in self.local_macros):
            return
        if not provide and not renew and self.uses_shared and name in shared_macros():
            self.err(f"\\newcommand redefines the shared macro \\{name}")
        self.local_macros[name] = (nargs, default, body)
        self.fm_macros["\\" + name] = body.strip()

    def c_providecommand(self, t):
        self.c_newcommand(t, provide=True)

    def c_renewcommand(self, t):
        self.c_newcommand(t, renew=True)

    def c_newtheorem(self, t):
        self.s[self.i:self.i + 1] == "*" and setattr(self, "i", self.i + 1)
        self.arg()
        self.arg(optional=True)
        self.arg()
        self.arg(optional=True)

    def c_setlist(self, t):
        self.arg(optional=True)
        self.arg()

    def c_hypersetup(self, t):
        self.arg()

    def c_definecolor(self, t):
        self.arg(), self.arg(), self.arg()

    def c_pgfplotsset(self, t):
        self.arg()

    def c_usetikzlibrary(self, t):
        self.arg()

    # environments
    def c_begin(self, t):
        name = self.raw_arg().strip()
        if name in MATH_ENVS:
            closer = "\\end{%s}" % name
            a = self.i
            b = self.s.find(closer, a)
            if b < 0:
                self.err(f"\\begin{{{name}}} not closed", t.start)
            self.i = b + len(closer)
            numbered = name in ("equation",)
            env = None if name in ("equation", "equation*") else name
            self.emit_display(self.s[a:b], env if env else name, t.start, numbered)
            return
        h = getattr(self, "e_" + name.replace("*", "_star"), None)
        if h is None:
            self.err(f"unknown environment {name}", t.start)
        h(t, name)

    def e_document(self, t, name):
        self.in_document = True
        self.preamble_end = t.start
        self.body(end_env="document")
        self.i = len(self.s)

    def theorem_like(self, t, name, cls):
        title_span = self.arg(optional=True)
        self.close_check()
        attrs = "." + cls
        if title_span:
            title = " ".join(self.convert_span(title_span).split("\n"))
            attrs += f' title="{attr_escape(title)}"'
        self.skip_space()
        lab = self.leading_label(cls)
        if lab:
            attrs = "#" + lab + " " + attrs
        self.out.block(f"::: {{{attrs}}}")
        self.body(end_env=name)
        self.close_check()
        self.out.block(":::")

    def leading_label(self, kind):
        t = self.peek()
        if t.kind == "cs" and t.val == "label":
            self.next()
            return self.define_label(self.raw_arg().strip(), kind, t.start)
        return None

    def e_statement(self, t, name):
        self.theorem_like(t, name, "statement")

    def e_remark(self, t, name):
        self.theorem_like(t, name, "remark")

    def e_definition(self, t, name):
        self.theorem_like(t, name, "definition")

    def e_proof(self, t, name):
        if self.proof is not None:
            self.err("proof inside a proof", t.start)
        title_span = self.arg(optional=True)
        self.close_check()
        self.nproofs += 1
        attrs = ".proof"
        if title_span:
            title = " ".join(self.convert_span(title_span).split("\n"))
            attrs += f' title="{attr_escape(title)}"'
        self.out.block(f"::: {{{attrs}}}")
        self.proof = Proof(prefix="" if self.nproofs == 1 else f"p{self.nproofs}-", depth=len(self.outs))
        self.body(end_env=name)
        self.close_check()
        self.close_steps(0)
        self.proof = None
        self.out.block(":::")

    def close_steps(self, level):
        """Close every open step of level >= level (and its pf)."""
        st = self.proof.stack
        while st and st[-1].level >= level:
            s = st.pop()
            if s.pf_open:
                self.out.block(":::")
            self.out.block(":::")

    def c_step(self, t, qed_level=None):
        if self.proof is None or len(self.outs) != self.proof.depth:
            self.err("\\step outside a proof (or inside a list or argument)", t.start)
        if qed_level is None:
            lev = self.raw_arg().strip()
            num = self.raw_arg().strip()
        else:
            lev, num = qed_level, "qed"
        if not lev.isdigit():
            self.err(f"step level {lev!r} is not a number", t.start)
        L = int(lev)
        self.close_check()
        self.close_steps(L)
        st = self.proof.stack
        if len(st) != L - 1:
            self.err(f"step ⟨{L}⟩{num} jumps a level (the enclosing step is at level {len(st)})", t.start)
        parent = st[-1] if st else None
        if parent and parent.pf_open:
            self.out.block(":::")
            parent.pf_open = False
        done = parent.qed_done if parent else self.proof.top_qed
        if done:
            self.err(f"step ⟨{L}⟩{num} after the Q.E.D. step of its level", t.start)
        if num == "qed":
            if parent:
                parent.qed_done = True
            else:
                self.proof.top_qed = True
            self.out.block("::: {.step .qed}")
            st.append(Step(L, (parent.path if parent else []) + ["qed"]))
        else:
            if not num.isdigit():
                self.err(f"step number {num!r} is not a number", t.start)
            expect = (parent.children if parent else self.proof.top_children) + 1
            if int(num) != expect:
                self.err(f"step ⟨{L}⟩{num}: expected ⟨{L}⟩{expect} here", t.start)
            if parent:
                parent.children = expect
            else:
                self.proof.top_children = expect
            path = (parent.path if parent else []) + [str(expect)]
            sid = self.proof.prefix + "s" + "-".join(path)
            if sid in self.ids:
                self.err(f"step id {sid} used twice", t.start)
            self.ids.add(sid)
            self.out.block(f"::: {{.step #{sid}}}")
            st.append(Step(L, path))
        self.skip_cs_space()

    def c_qedstep(self, t):
        lev = self.raw_arg().strip()
        self.c_step(t, qed_level=lev)

    def c_pf(self, t):
        if self.proof is None or not self.proof.stack or len(self.outs) != self.proof.depth:
            self.err("\\pf outside a step", t.start)
        s = self.proof.stack[-1]
        if s.pf_open:
            self.err("second \\pf in one step", t.start)
        self.close_check()
        self.out.block("::: pf")
        s.pf_open = True
        self.skip_cs_space()

    # lists
    def list_items(self, name):
        """Spans of the items of the list environment name (cursor after \\begin{name}[opt])."""
        items = []
        depth_env = 0
        cur = None
        while True:
            t = self.next()
            if t.kind == "eof":
                self.err(f"\\begin{{{name}}} not closed")
            if t.kind == "lbrace":
                self.i = self.group_end(t.start) + 1
                continue
            if t.kind == "char" and t.val == "$":
                if self.s[t.end:t.end + 1] == "$":
                    self.i = self.scan_math(t.end + 1, "$$") + 2
                else:
                    self.i = self.scan_math(t.end, "$") + 1
                continue
            if t.kind != "cs":
                if t.kind not in ("ws", "nl", "par") and cur is None:
                    self.err(f"text before the first \\item of {name}", t.start)
                continue
            if t.val == "verb":
                self.skip_verb()
            elif t.val in ("[", "("):
                self.i = self.scan_math(t.end, "\\]" if t.val == "[" else "\\)") + 2
            elif t.val == "begin":
                env = self.raw_arg()
                if env in MATH_ENVS:
                    self.i = self.s.find("\\end{%s}" % env, self.i)
                    if self.i < 0:
                        self.err(f"\\begin{{{env}}} not closed", t.start)
                    self.i += len("\\end{%s}" % env)
                else:
                    depth_env += 1
            elif t.val == "end":
                save = self.i
                env = self.raw_arg()
                if depth_env == 0:
                    if env != name:
                        self.err(f"\\end{{{env}}} inside {name}", t.start)
                    if cur:
                        items.append((cur[0], cur[1], t.start, cur[2]))
                    return items
                depth_env -= 1
            elif t.val == "item" and depth_env == 0:
                if cur:
                    items.append((cur[0], cur[1], t.start, cur[2]))
                lab = self.arg(optional=True)
                cur = (lab, self.i, t.start)

    def e_itemize(self, t, name):
        self.list_env(t, name, "itemize")

    def e_enumerate(self, t, name):
        self.list_env(t, name, "enumerate")

    def e_description(self, t, name):
        self.list_env(t, name, "description")

    def list_env(self, t, name, kind):
        opt = self.raw_arg(optional=True)
        style = self.enum_style(opt, t.start) if kind == "enumerate" else None
        self.out.par()
        items = self.list_items(name)
        after = self.i
        labels = None
        if kind != "description" and any(it[0] is not None for it in items):
            labels = [None if it[0] is None else self.s[it[0][0]:it[0][1]].strip() for it in items]
            style = self.native_sequence(labels)
            if style is None:
                kind = "description"
        parts = []
        for k, (lab, a, b, ipos) in enumerate(items, 1):
            self.outs.append(Out())
            save = self.i
            self.i = a
            self.body(stop=b)
            self.close_check()
            self.i = save
            content = self.outs.pop().result()
            if kind == "description":
                if lab is None:
                    self.err("\\item without [label] in description", ipos)
                term = " ".join(self.convert_span(lab).split("\n")).strip()
                parts.append(term + "\n:   " + indent(content, 4).lstrip())
            else:
                marker = "-" if kind == "itemize" else style[0](k)
                w = max(4, len(marker) + 1)
                parts.append(marker + " " * (w - len(marker)) + indent(content, w).lstrip())
        self.i = after
        md = "\n\n".join(parts)
        if style and style[1]:
            md = f'::: {{.enum label="{style[1]}"}}\n\n{md}\n\n:::'
        elif kind == "description" and name != "description":
            md = f'::: {{.enum}}\n\n{md}\n\n:::'
        self.out.block(md)

    def native_sequence(self, labels):
        """If explicit item labels are (a),(b),… / (i),(ii),… / (1),(2),… / a. / 1. etc., the style."""
        for fmt in ((lambda k: f"({chr(96 + k)})"), (lambda k: f"({roman(k)})"), (lambda k: f"({k})"),
                    (lambda k: f"{chr(96 + k)})"), (lambda k: f"{chr(96 + k)}."), (lambda k: f"{k}."),
                    (lambda k: f"{roman(k)}."), (lambda k: f"{k})")):
            if all(l == fmt(k) for k, l in enumerate(labels, 1)):
                return (fmt, "")
        return None

    def enum_style(self, opt, pos):
        """(marker function, label pattern or '') from an enumitem option string."""
        if not opt:
            return (lambda k: f"{k}.", "")
        m = re.search(r"label=\{?([^,}]*)\}?", opt)
        if not m:
            return (lambda k: f"{k}.", "")
        lab = m.group(1).strip()
        native = {r"(\alph*)": lambda k: f"({chr(96 + k)})", r"\alph*)": lambda k: f"{chr(96 + k)})",
                  r"\alph*.": lambda k: f"{chr(96 + k)}.", r"(\roman*)": lambda k: f"({roman(k)})",
                  r"\roman*.": lambda k: f"{roman(k)}.", r"\roman*)": lambda k: f"{roman(k)})",
                  r"\arabic*.": lambda k: f"{k}.", r"(\arabic*)": lambda k: f"({k})",
                  r"\arabic*)": lambda k: f"{k})"}
        if lab in native:
            return (native[lab], "")
        mm = re.fullmatch(r"([A-Za-z]*)\\(arabic|alph|roman)\*([.)]?)", lab)
        if mm:
            pat = mm.group(1) + {"arabic": "1", "alph": "a", "roman": "i"}[mm.group(2)] + mm.group(3)
            fn = {"arabic": lambda k: f"{k}.", "alph": lambda k: f"{chr(96 + k)}.",
                  "roman": lambda k: f"{roman(k)}."}[mm.group(2)]
            return (fn, pat)
        self.err(f"enumerate label {lab!r} not supported", pos)

    def e_abstract(self, t, name):
        self.out.block("::: abstract")
        self.body(end_env=name)
        self.out.block(":::")

    def e_center(self, t, name):
        self.out.block("::: center")
        self.body(end_env=name)
        self.out.block(":::")

    def e_quote(self, t, name):
        self.outs.append(Out())
        self.body(end_env=name)
        content = self.outs.pop().result()
        self.out.block("\n".join("> " + l if l else ">" for l in content.split("\n")))

    e_quotation = e_quote

    def e_tabularx(self, t, name):
        self.arg()
        self.e_tabular(t, name, x=True)

    def e_minipage(self, t, name):
        self.arg(optional=True)
        self.arg()
        self.out.block("::: minipage")
        self.body(end_env=name)
        self.out.block(":::")

    def e_figure(self, t, name):
        self.arg(optional=True)
        if self.fig_block is not None:
            self.err("figure inside a figure", t.start)
        self.out.block("::: figure")
        self.fig_block = len(self.out.blocks) - 1
        self.body(end_env=name)
        self.fig_block = None
        self.out.block(":::")

    def c_caption(self, t):
        if self.fig_block is None:
            self.err("\\caption outside a figure", t.start)
        n = len(self.fig_numbers) + 1
        self.fig_numbers[f"#{self.fig_block}"] = n
        text = self.convert_span(self.arg(), inline=False)
        self.out.block(f"::: caption\n\n**Figure {n}.** {text}\n\n:::")

    def e_tikzpicture(self, t, name):
        a = t.start
        b = self.find_env_end(name)
        self.i = b + len("\\end{%s}" % name)
        self.out.text(self.tikz_svg(self.s[a:self.i], a))

    def tikz_svg(self, tikz: str, pos: int) -> str:
        """Compile one TikZ picture with the document's own preamble to SVG (cached by content)."""
        import hashlib
        import shutil
        import tempfile
        if self.preamble_end is None:
            self.err("tikzpicture outside \\begin{document}", pos)
        pre = self.src[:self.preamble_end]
        pre = re.sub(r"\\documentclass(\[[^]]*\])?\{[^}]*\}", "", pre, count=1)
        doc = ("\\documentclass[border=2pt]{standalone}\n" + pre +
               "\n\\begin{document}\n" + tikz + "\n\\end{document}\n")
        h = hashlib.sha1(doc.encode()).hexdigest()[:12]
        figdir = (self.outdir or BUILD / "reports") / "fig"
        figdir.mkdir(parents=True, exist_ok=True)
        svg = figdir / f"{self.path.parent.name}-{h}.svg"
        if not svg.exists():
            tmp = Path(tempfile.mkdtemp(prefix="tikz-", dir=PRINT / "build"))
            try:
                (tmp / "f.tex").write_text(doc)
                r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "f.tex"],
                                   cwd=tmp, capture_output=True, text=True, timeout=300)
                if r.returncode != 0:
                    log = "\n".join(l for l in r.stdout.splitlines() if l.startswith("!"))[:300]
                    self.err(f"tikzpicture does not compile: {log}", pos)
                subprocess.run(["pdftocairo", "-svg", "f.pdf", str(svg)], cwd=tmp, check=True,
                               capture_output=True, timeout=120)
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
        return f"![](fig/{svg.name}){{.tikz}}"

    def e_tabular(self, t, name, x=False):
        self.arg(optional=True)
        spec = self.raw_arg()
        widths = [float(w) for w in re.findall(r"p\{([0-9.]+)\\(?:textwidth|linewidth)\}", spec)]
        if x and widths:
            ncol_spec = len(re.findall(r"(?<![\\{.0-9a-z])[lcrpX](?![a-z])", re.sub(r"\{[^{}]*\}", "", spec)))
            if ncol_spec == len(widths) + 1:
                widths.append(max(0.1, 1 - sum(widths)))
        a = self.i
        b = self.find_env_end(name)
        rows, header_rows = self.table_rows(a, b)
        self.i = b + len("\\end{%s}" % name)
        ncols = max(len(r) for r in rows)
        for r in rows:
            if len(r) != ncols:
                self.err("table rows of different lengths", a)
        if header_rows == 0:
            self.err("a table needs a header row (put \\midrule or \\hline after it)", a)
        if header_rows > 1:
            self.err("more than one header row", a)
        if widths and len(widths) == ncols:
            seps = ["-" * max(3, int(round(w * 100))) for w in widths]
        else:
            seps = ["---"] * ncols
        lines = ["| " + " | ".join(rows[0]) + " |", "|" + "|".join(seps) + "|"]
        for r in rows[1:]:
            lines.append("| " + " | ".join(r) + " |")
        self.out.block("\n".join(lines))

    def find_env_end(self, name):
        save = self.i
        depth = 0
        while True:
            t = self.next()
            if t.kind == "eof":
                self.err(f"\\begin{{{name}}} not closed")
            if t.kind == "cs" and t.val in ("begin", "end"):
                env = self.raw_arg()
                if env == name:
                    if t.val == "begin":
                        depth += 1
                    elif depth == 0:
                        self.i = save
                        return t.start
                    else:
                        depth -= 1
            elif t.kind == "cs" and t.val == "verb":
                self.skip_verb()

    def table_rows(self, a, b):
        """Split the body of a tabular into rows of converted cells; count header rows."""
        rows, cells, cell_start = [], [], a
        header_rows = 0
        self.i = a
        depth = 0
        pending_rule_after = False

        def cell(end):
            return escape_cell_pipes(" ".join(self.convert_span((cell_start, end)).split("\n")).strip())

        while self.i < b:
            t = self.next()
            if t.kind == "lbrace":
                self.i = self.group_end(t.start) + 1
            elif t.kind == "char" and t.val == "$":
                self.i = self.scan_math(t.end, "$") + 1
            elif t.kind == "char" and t.val == "&":
                cells.append(cell(t.start))
                cell_start = self.i
            elif t.kind == "cs" and t.val == "\\":
                cells.append(cell(t.start))
                rows.append(cells)
                cells = []
                self.arg(optional=True)
                cell_start = self.i
            elif t.kind == "cs" and t.val in ("toprule", "midrule", "bottomrule", "hline"):
                if t.val in ("midrule", "hline") and rows and header_rows == 0:
                    header_rows = len(rows)
                # rules are not content: blank them out of the next cell
                cell_start = self.i
        rest = self.s[cell_start:b].strip()
        if rest:
            cells.append(cell(b))
        if cells:
            rows.append(cells)
        return rows, header_rows

    # figures and bibliography (reports)
    def e_thebibliography(self, t, name):
        self.arg()
        self.out.block("## References {.unnumbered}")
        items = self.list_items_generic(name, "bibitem")
        parts = []
        for n, (key, a, b) in enumerate(items, 1):
            txt = self.convert_span((a, b), inline=False)
            self.bib_order.append(key)
            parts.append(f"[\\[{n}\\]]{{#ref-{norm_label(key, '')} .bibkey}} {txt}")
        self.out.block("::: references\n\n" + "\n\n".join(parts) + "\n\n:::")

    def list_items_generic(self, name, itemcs):
        items, cur = [], None
        b = self.find_env_end(name)
        while self.i < b:
            t = self.next()
            if t.kind == "lbrace":
                self.i = self.group_end(t.start) + 1
            elif t.kind == "char" and t.val == "$":
                self.i = self.scan_math(t.end, "$") + 1
            elif t.kind == "cs" and t.val == itemcs:
                if cur:
                    items.append((cur[0], cur[1], t.start))
                key = self.raw_arg().strip()
                cur = (key, self.i)
        if cur:
            items.append((cur[0], cur[1], b))
        self.i = b + len("\\end{%s}" % name)
        return items

    def c_cite(self, t):
        opt = self.arg(optional=True)
        keys = [k.strip() for k in self.raw_arg().split(",")]
        note = (", " + self.inline_one_line(opt)) if opt else ""
        self.cites.append((keys, self.line(t.start)))
        self.out.text(f"{REF_OPEN}c{','.join(keys)}{REF_CLOSE}{note}\\]")

    # ── documents ──
    def run(self) -> str:
        self.i = 0
        self.body()
        if self.proof is not None:
            self.err("proof not closed")
        self.close_check()
        body = self.out.result()
        body = self.resolve_refs(body)
        # references in front-matter values (a node's "depends" argument cites equations too)
        for k, v in list(self.meta.items()):
            if isinstance(v, str) and REF_OPEN in v:
                self.meta[k] = self.resolve_refs(v)
        return self.front_matter() + "\n" + body + "\n"

    def math_macros_used(self) -> set:
        """Local macros that maths needs: used in a formula, or in the body of one that is."""
        names = {k[1:] for k in self.fm_macros}
        used, todo = set(), []
        for tex in self.math_seen:
            for m in re.finditer(r"\\([A-Za-z]+)", tex):
                if m.group(1) in names:
                    todo.append(m.group(1))
        while todo:
            n = todo.pop()
            if "\\" + n in used:
                continue
            used.add("\\" + n)
            for m in re.finditer(r"\\([A-Za-z]+)", self.fm_macros["\\" + n]):
                if m.group(1) in names:
                    todo.append(m.group(1))
        return used

    def resolve_refs(self, body: str) -> str:
        for key, line in self.refs:
            if key not in self.labels and not self.collect_only:
                if key not in self.ext_labels:
                    raise TexError(self.rel, line, f"reference to undefined label {key}")
                if self.ext_labels[key] is None:
                    raise TexError(self.rel, line, f"label {key} is defined in more than one node")

        for keys, line in self.cites:
            for k in keys:
                if k not in self.bib_order:
                    raise TexError(self.rel, line, f"citation of unknown key {k}")

        def rep(m):
            mode, key = m.group(1), m.group(2)
            if mode == "c":
                return "\\[" + cite_list([(self.bib_order.index(k) + 1, norm_label(k, ""))
                                          for k in key.split(",")])
            if key in self.fig_numbers:
                return f"[{self.fig_numbers[key]}](#{key})" if mode == "-" else f"Figure {self.fig_numbers[key]}"
            if key in self.labels:
                hid = self.labels[key]
            elif self.collect_only:
                hid = "unresolved"
            else:
                node, h = self.ext_labels[key]
                hid = f"{node}:{h}"
            if mode == "-":
                return f"[-@{hid}]"
            nxt = m.string[m.end():m.end() + 2]
            # a key character right after @id would be read as part of the key: bracket it
            if nxt[:1].isalnum() or nxt[:1] == "_" or (nxt[:1] and nxt[:1] in ":.#$%&-+?<>~/"
                                                         and (nxt[1:2].isalnum() or nxt[1:2] == "_")):
                return f"[@{hid}]"
            # at a line start, `@id.` or `@id)` opens a pandoc example list: bracket it
            st = m.start()
            if (st == 0 or m.string[st - 1] == "\n") and nxt[:1] in (".", ")") and re.fullmatch(r"[\w-]+", hid):
                return f"[@{hid}]"
            return f"@{hid}"
        for k, hid in self.labels.items():
            if hid in self.fig_numbers:
                self.fig_numbers[k] = self.fig_numbers[hid]
        body = re.sub(REF_OPEN + r"([@c-])(.*?)" + REF_CLOSE, rep, body)
        return body

    def front_matter(self) -> str:
        m = dict(self.meta)
        lines = ["---"]
        order = ["id", "title", "subtitle", "status", "status_note", "depends", "companion", "doc", "shorttitle",
                 "docnumber", "date", "author", "toc", "source"]
        if self.kind and self.kind != "node":
            m["doc"] = self.kind
            for k, v in DOCS.get(self.kind, {}).items():
                m.setdefault(k, v)
        if self.kind == "node" and "id" not in m:
            # a node file without \nodehead (a fragment) still names itself, so the Markdown is a
            # node in the house format after the switch
            m["id"] = Path(self.rel).stem
        m["source"] = self.rel
        for k in order:
            if k in m:
                v = m[k]
                lines.append(f"{k}: " + (("true" if v else "false") if isinstance(v, bool) else yq(v)))
        used = self.math_macros_used()
        if used:
            lines.append("macros:")
            for k, v in self.fm_macros.items():
                if k not in used:
                    continue
                lines.append(f"  {yq(k)}: {yq(v)}")
        lines.append("---")
        return "\n".join(lines) + "\n"


def code_span(s: str) -> str:
    n = 1
    while "`" * n in s:
        n += 1
    fence = "`" * n
    pad = " " if s.startswith("`") or s.endswith("`") else ""
    return f"{PROT_OPEN}{fence}{pad}{s}{pad}{fence}{PROT_CLOSE}"


def code_block(text: str, attrs: str) -> str:
    n = 3
    while "`" * n in text:
        n += 1
    return f"{'`' * n}{{{attrs}}}\n{text}\n{'`' * n}"


def attr_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def attach_id(block: str, hid: str) -> str:
    if block.endswith("{.unnumbered}"):
        return block[: -len("{.unnumbered}")] + "{#" + hid + " .unnumbered}"
    return block + " {#" + hid + "}"


def indent(s: str, w: int) -> str:
    pad = " " * w
    return "\n".join(pad + l if l else "" for l in s.split("\n"))


# ── node Markdown files (nodes/<id>.md): normalised, front matter added ───────────────────────

HOUSE_KEY = re.compile(r"^(id|doc):[ \t]*\S", re.M)


def house_md(path: Path, nid: str | None = None) -> str | None:
    """A file already in the house format (its front matter has `id:` or `doc:`): itself, with
    `source:` set to its path, so nothing the author wrote (title, status_note, depends, macros)
    is rebuilt from dag.md. None if the file is not in the house format."""
    text = path.read_text()
    rel = str(path.resolve().relative_to(REPO))
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        raise TexError(rel, 1, "front matter not closed")
    fm, body = text[4:end], text[end:]
    if not HOUSE_KEY.search(fm):
        return None
    m = re.search(r'^id:[ \t]*"?([^"\n]*?)"?[ \t]*$', fm, re.M)
    if nid and m and m.group(1) != nid:
        raise TexError(rel, 2, f"front matter id {m.group(1)!r} is not the file name's {nid!r}")
    if re.search(r"^source:", fm, re.M):
        fm = re.sub(r"^source:.*$", f"source: {yq(rel)}", fm, count=1, flags=re.M)
    else:
        fm = fm.rstrip("\n") + f"\nsource: {yq(rel)}"
    return "---\n" + fm + body


def normalise_md_node(path: Path, nid: str, dag: dict, companion: str | None = None) -> str:
    house = house_md(path, nid)
    if house is not None:
        return house
    text = path.read_text()
    rel = str(path.resolve().relative_to(REPO))
    meta = {}
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end < 0:
            raise TexError(rel, 1, "front matter not closed")
        text = text[end + 4:].lstrip("\n")
    lines = text.split("\n")
    title = nid
    k = 0
    while k < len(lines) and not lines[k].strip():
        k += 1
    if k < len(lines) and lines[k].startswith("# "):
        title = lines[k][2:].strip()
        title = re.sub(r"^" + re.escape(nid) + r"\s*[—–:-]\s*", "", title)
        lines = lines[k + 1:]
    body = "\n".join(lines).strip("\n")
    row = dag.get(companion or nid)
    status = None
    if row and not companion:
        status = row["status"]
    m = re.search(r"^Status:\s*([A-Za-z]+)", body, re.M)
    if status is None:
        status = m.group(1).lower() if m else ("draft" if not companion else
                                               (dag.get(companion, {}).get("status") or "draft"))
    meta = {"id": nid, "title": title, "status": status}
    if row and not companion:
        meta["depends"] = row["depends"]
    if companion:
        meta["companion"] = companion
    meta["source"] = rel
    fm = ["---"] + [f"{k}: {yq(v)}" for k, v in meta.items()] + ["---"]
    return "\n".join(fm) + "\n\n" + body + "\n"


# ── driver ───────────────────────────────────────────────────────────────────────────────────

NOT_NODES = {"main.tex", "macros.tex"}
REPORTS = {"measures-on-cpn": REPO / "explore/measures-on-cpn/report.tex",
           "measures-on-cpn-2": REPO / "explore/measures-on-cpn-2/report.tex"}


def kind_of(path: Path) -> str:
    p = path.resolve()
    if p.parent == (REPO / "nodes").resolve():
        return "node"
    for k, src in (("dictionary", REPO / "dictionary.tex"), ("summary", REPO / "summary/summary.tex"),
                   ("plan", REPO / "plan/plan.tex"), ("overview", REPO / "overview/overview.tex")):
        if p == src.resolve():
            return k
    if p.name == "report.tex":
        return "report"
    return "node" if "\\nodehead" in path.read_text() else "document"


def convert_file(path: Path, node_ids=None, ext_labels=None) -> str:
    if ext_labels is None:
        ext_labels = node_labels(exclude=path)
    md = Converter(path, node_ids, kind_of(path), ext_labels).run()
    # no internal placeholder may survive into the output (it would print as a stray mark)
    for ch, name in ((PROT_OPEN, "protect"), (PROT_CLOSE, "protect"), (REF_OPEN, "reference"), (REF_CLOSE, "reference")):
        esc = "\\u%04x" % ord(ch)
        if ch in md or esc in md:
            k = md.find(ch) if ch in md else md.find(esc)
            raise TexError(Path(path).resolve().relative_to(REPO) if Path(path).resolve().is_relative_to(REPO) else path,
                           0, f"internal {name} placeholder left in the output near: {md[max(0, k - 40):k + 20]!r}")
    return md


def node_labels(exclude: Path | None = None, node_ids=None) -> dict:
    """Labels of every node .tex (LaTeX sees them all in nodes/main.tex): key -> (node id, house id);
    None when a key is defined by two nodes."""
    out: dict = {}
    nodes, _ = node_files()
    for nid, p in nodes.items():
        if p.suffix != ".tex" or (exclude is not None and p.resolve() == Path(exclude).resolve()):
            continue
        c = Converter(p, node_ids, "node", collect_only=True)
        try:
            c.run()
        except TexError:
            pass
        for key, hid in c.labels.items():
            out[key] = None if key in out else (nid, hid)
    return out


def node_id(p: Path) -> str:
    """The id of the node a file holds: its stem, unless its head names `<stem>-<n>`. That is a
    restatement (dag.md row `<stem>-<n>`) kept in the file of the node it restates, so that links
    to the file stay good; the node is built under the head's id, and `restates(p)` gives the
    file's id, which the HTML keeps as a second anchor (print/FORMAT.md, deviation 9)."""
    head = p.read_text()[:4000]
    m = (re.search(r"\\nodehead\{([\w-]+)\}", head) if p.suffix == ".tex" else
         re.search(r'\A---\n(?:.*\n)*?id:[ \t]*"?([\w-]+)"?[ \t]*\n', head))
    if m and re.fullmatch(re.escape(p.stem) + r"-[0-9]+", m.group(1)):
        return m.group(1)
    return p.stem


def restates(p: Path) -> str | None:
    """The id a restatement in file p restates (its stem), or None (see node_id)."""
    return p.stem if node_id(p) != p.stem else None


def with_restates(md: str, old: str) -> str:
    """The front matter of a restatement gets `restates: <old id>` after its `id:` line."""
    return re.sub(r"\A(---\n(?:.*\n)*?id:.*\n)", lambda m: m.group(1) + f"restates: {yq(old)}\n", md, count=1)


def node_files() -> tuple[dict[str, Path], dict[str, tuple[Path, str]]]:
    """Nodes present: id -> .tex or .md path; and the companion notes (.md whose id has a .tex)."""
    nodes, notes = {}, {}
    files = sorted(p for p in (REPO / "nodes").iterdir()
                   if p.suffix in (".tex", ".md") and p.name not in NOT_NODES and p.name != "WORKER.md")
    tex_ids = {}
    for p in files:
        if p.suffix == ".tex":
            nodes[node_id(p)] = p
            tex_ids[p.stem] = node_id(p)
    for p in files:
        if p.suffix == ".md":
            # a note: beside a .tex of the same id (before the switch), or a file that names its
            # node in the front matter, `companion: <id>` (after it: nodes/<id>-note.md)
            m = re.search(r'^companion:[ \t]*"?([\w-]+)"?', p.read_text()[:2000], re.M)
            if p.stem in tex_ids:
                notes[tex_ids[p.stem] + "-note"] = (p, tex_ids[p.stem])
            elif m and p.read_text().startswith("---\n"):
                notes[p.stem] = (p, m.group(1))
            else:
                nodes[node_id(p)] = p
    return nodes, notes


def run_all() -> int:
    dag_rows = read_dag()
    dag = {r["id"]: r for r in dag_rows}
    nodes, notes = node_files()
    node_ids = set(dag) | set(nodes)
    ext = node_labels(node_ids=node_ids)
    errors: list[str] = []
    written = []
    (BUILD / "nodes").mkdir(parents=True, exist_ok=True)
    (BUILD / "reports").mkdir(parents=True, exist_ok=True)

    def emit(out: Path, fn):
        try:
            md = fn()
        except TexError as e:
            errors.append(str(e))
            # never leave the last good conversion behind: a stale copy would be built as if current
            if out.exists():
                out.unlink()
            return
        out.write_text(md)
        written.append(out)

    def source(tex: Path):
        """A document's source: its .tex, or after the switch (print/SWITCH.md) the house
        Markdown beside it, which is taken as it stands."""
        md = tex.with_suffix(".md")
        if tex.exists():
            return lambda: convert_file(tex, node_ids, ext)
        if md.exists():
            def take():
                out = house_md(md)
                if out is None:
                    raise TexError(str(md.relative_to(REPO)), 1, "no house front matter (doc: …)")
                return out
            return take
        return None

    docs = {"dictionary": REPO / "dictionary.tex", "summary": REPO / "summary/summary.tex",
            "plan": REPO / "plan/plan.tex", "overview": REPO / "overview/overview.tex"}
    for name, src in docs.items():
        fn = source(src)
        if fn:
            emit(BUILD / f"{name}.md", fn)
    for nid, p in nodes.items():
        if p.suffix == ".tex":
            conv = lambda p=p: convert_file(p, node_ids, ext)  # noqa: E731
        else:
            conv = lambda p=p, nid=nid: normalise_md_node(p, nid, dag)  # noqa: E731
        old = restates(p)
        emit(BUILD / "nodes" / f"{nid}.md", (lambda conv=conv, old=old: with_restates(conv(), old)) if old else conv)
    for nid, (p, comp) in notes.items():
        emit(BUILD / "nodes" / f"{nid}.md", lambda p=p, nid=nid, comp=comp: normalise_md_node(p, nid, dag, comp))
    for name, src in REPORTS.items():
        fn = source(src)
        if fn:
            emit(BUILD / "reports" / f"{name}.md", fn)
    # stale outputs go: everything in print/build/md/ that this run did not write (a node or
    # report removed, a document renamed, a file left by an older converter)
    keep = set(written) | {BUILD / "nodes" / "_order.json"}
    for f in list(BUILD.rglob("*.md")) + list(BUILD.rglob("*.json")):
        if f not in keep:
            f.unlink()
    # the order of the collection
    order = []
    placed = set()
    for r in dag_rows:
        if r["id"] in nodes and r["id"] not in placed:
            order.append({"id": r["id"], "status": r["status"], "in_dag": True})
            if restates(nodes[r["id"]]):
                order[-1]["restates"] = restates(nodes[r["id"]])
            placed.add(r["id"])
            for note, (_, comp) in notes.items():
                if comp == r["id"]:
                    order.append({"id": note, "status": r["status"], "in_dag": False, "companion": comp})
                    placed.add(note)
    for nid in list(nodes) + list(notes):
        if nid not in placed:
            comp = notes[nid][1] if nid in notes else None
            e = {"id": nid, "status": (dag.get(comp, {}).get("status") if comp else None) or "draft",
                 "in_dag": False}
            if comp:
                e["companion"] = comp
            if nid in nodes and restates(nodes[nid]):
                e["restates"] = restates(nodes[nid])
            order.append(e)
            placed.add(nid)
    (BUILD / "nodes" / "_order.json").write_text(json.dumps(order, indent=1) + "\n")
    for e in errors:
        print(e, file=sys.stderr)
    print(f"tex2md: {len(written)} files written to {BUILD.relative_to(REPO)}, {len(errors)} errors",
          file=sys.stderr)
    return 1 if errors else 0


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    if argv[0] == "--all":
        return run_all()
    src = Path(argv[0])
    out = None
    if "-o" in argv:
        out = Path(argv[argv.index("-o") + 1])
    try:
        md = convert_file(src)
    except TexError as e:
        print(e, file=sys.stderr)
        return 1
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md)
    else:
        sys.stdout.write(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
