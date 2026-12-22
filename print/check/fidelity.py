#!/usr/bin/env python3
"""The fidelity check: the .tex sources against the built HTML.

For every document (dictionary, summary, plan, overview if present, and every node) it proves

1. every formula of the source arrives in the HTML unchanged: the maths extracted here from the
   source and the TeX annotations of the HTML's <math> elements are equal as ordered sequences,
   after the same normalisation on both sides (macro expansion, removal of \\label, \\nonumber,
   \\notag, \\tag, TeX-insignificant whitespace);
2. Temml reported no error (no <merror>, .math-error, temml-error, or Temml's red error text);
3. no equation number or reference is lost: every numbered display has its number in the HTML,
   in the same order and with the same value; every \\eqref, \\ref and \\usehyp of the text has a
   resolved link in the same order, pointing at an id that exists; every referenced \\label is an
   id of the HTML.

Independent of the converter and the renderer by design: it imports nothing from print/convert,
print/tex2md or print/render, and parses both the TeX and the HTML itself (standard library only).

    .venv/bin/python print/check/fidelity.py --all [--json print/build/fidelity.json] [-v]
    .venv/bin/python print/check/fidelity.py --doc rf-duality
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# ---------------------------------------------------------------------------------------------
# TeX tokens
# ---------------------------------------------------------------------------------------------

SP = " "  # the one whitespace token (kept only in text mode)
TEXT_CMDS = {"\\text", "\\textrm", "\\textit", "\\textbf", "\\textsf", "\\texttt", "\\textsc",
             "\\textup", "\\textnormal", "\\textmd", "\\textsl", "\\emph", "\\mbox", "\\hbox"}
DROP_WITH_ARG = {"\\label", "\\tag", "\\tag*"}
DROP_BARE = {"\\nonumber", "\\notag"}


def tokenize(s: str) -> list[str]:
    """TeX tokens: control words, control symbols, #n parameters, single characters, and SP for
    any run of whitespace. `%` comments are removed (TeX semantics)."""
    out: list[str] = []
    i, n = 0, len(s)
    while i < n:
        c = s[i]
        if c == "\\":
            j = i + 1
            if j < n and s[j].isalpha():
                while j < n and s[j].isalpha():
                    j += 1
                out.append(s[i:j])
                i = j
            elif j < n:
                ch = s[j]
                out.append("\\ " if ch in " \t\n\r" else "\\" + ch)
                i = j + 1
            else:
                out.append("\\")
                i = j
        elif c == "%":
            while i < n and s[i] != "\n":
                i += 1
        elif c in " \t\n\r":
            while i < n and s[i] in " \t\n\r":
                i += 1
            out.append(SP)
        elif c == "#" and i + 1 < n and s[i + 1].isdigit():
            out.append(s[i:i + 2])
            i += 2
        else:
            out.append(c)
            i += 1
    # `\tag*` as one token
    res: list[str] = []
    for t in out:
        if t == "*" and res and res[-1] == "\\tag":
            res[-1] = "\\tag*"
        else:
            res.append(t)
    return res


def _skip_sp(toks: list[str], i: int) -> int:
    while i < len(toks) and toks[i] == SP:
        i += 1
    return i


def _group_end(toks: list[str], i: int) -> int:
    """toks[i] == '{'; index after the matching '}' (or len)."""
    depth = 0
    for j in range(i, len(toks)):
        if toks[j] == "{":
            depth += 1
        elif toks[j] == "}":
            depth -= 1
            if depth == 0:
                return j + 1
    return len(toks)


def _read_arg(toks: list[str], i: int) -> tuple[list[str], int]:
    """An undelimited macro argument at i: a brace group (braces stripped) or one token."""
    i = _skip_sp(toks, i)
    if i >= len(toks):
        return [], i
    if toks[i] == "{":
        e = _group_end(toks, i)
        return toks[i + 1:e - 1], e
    return [toks[i]], i + 1


def _read_opt(toks: list[str], i: int) -> tuple[list[str] | None, int]:
    j = _skip_sp(toks, i)
    if j < len(toks) and toks[j] == "[":
        depth = 0
        for k in range(j, len(toks)):
            if toks[k] == "{":
                depth += 1
            elif toks[k] == "}":
                depth -= 1
            elif toks[k] == "]" and depth == 0:
                return toks[j + 1:k], k + 1
    return None, i


@dataclass
class Macro:
    nargs: int
    body: list[str]
    default: list[str] | None = None  # optional first argument's default


def macro_from_body(body: str, nargs: int | None = None, default: str | None = None) -> Macro:
    toks = tokenize(body)
    if nargs is None:
        nargs = max([int(t[1]) for t in toks if re.fullmatch(r"#\d", t)] or [0])
    return Macro(nargs, toks, tokenize(default) if default is not None else None)


def expand(toks: list[str], macros: dict[str, Macro], depth: int = 0) -> list[str]:
    if depth > 30:
        raise RecursionError("macro expansion too deep")
    out: list[str] = []
    i = 0
    changed = False
    while i < len(toks):
        t = toks[i]
        m = macros.get(t)
        if m is None:
            out.append(t)
            i += 1
            continue
        changed = True
        i += 1
        args: list[list[str]] = []
        k = 0
        if m.default is not None:
            opt, i = _read_opt(toks, i)
            args.append(opt if opt is not None else m.default)
            k = 1
        while k < m.nargs:
            a, i = _read_arg(toks, i)
            args.append(a)
            k += 1
        for b in m.body:
            if re.fullmatch(r"#\d", b) and int(b[1]) <= len(args):
                out.extend(args[int(b[1]) - 1])
            else:
                out.append(b)
        # a control word swallows the spaces after it; a macro used as `\R x` must not leave one
        if t[1:].isalpha():
            i = _skip_sp(toks, i)
    return expand(out, macros, depth + 1) if changed else out


STAR_ENVS = {"align", "gather", "multline", "flalign", "alignat", "eqnarray", "equation"}
ENV_ALIAS = {"aligned": "align", "gathered": "gather"}


def normalise(tex: str, macros: dict[str, Macro]) -> tuple[str, ...]:
    """The canonical token sequence of a formula, the same on both sides."""
    toks = expand(tokenize(tex), macros)
    # drop \label{..}, \tag{..}, \tag*{..}, \nonumber, \notag
    res: list[str] = []
    i = 0
    while i < len(toks):
        t = toks[i]
        if t in DROP_WITH_ARG:
            _, i = _read_arg(toks, i + 1)
            continue
        if t in DROP_BARE:
            i += 1
            continue
        res.append(t)
        i += 1
    toks = res
    # whitespace: dropped in maths; in a text argument a run is one space, none after a control word
    res = []
    text_depth: list[int] = []  # brace depths at which a text argument opened
    depth = 0
    pending_text = False
    inner_math = False  # $..$ inside a text argument
    for t in toks:
        if t == SP:
            if text_depth and not inner_math and res and res[-1] != SP and not _is_cword(res[-1]):
                res.append(SP)
            continue
        if t == "{":
            depth += 1
            if pending_text:
                text_depth.append(depth)
                pending_text = False
        elif t == "}":
            if text_depth and text_depth[-1] == depth:
                text_depth.pop()
                inner_math = False
            depth -= 1
        elif t == "$" and text_depth:
            inner_math = not inner_math
        elif t in TEXT_CMDS:
            pending_text = True
        elif pending_text:
            pending_text = False  # \text x: a one-token argument
        res.append(t)
    toks = res
    # unwrap a whole-display equation environment; starred and unstarred forms are one
    toks = _env_normalise(toks)
    while toks and toks[0] == SP:
        toks.pop(0)
    while toks and toks[-1] == SP:
        toks.pop()
    return tuple(toks)


def _env_normalise(toks: list[str]) -> list[str]:
    out: list[str] = []
    i = 0
    while i < len(toks):
        if toks[i] in ("\\begin", "\\end") and i + 1 < len(toks) and toks[i + 1] == "{":
            e = _group_end(toks, i + 1)
            name = "".join(toks[i + 2:e - 1])
            base = name.rstrip("*")
            if base in STAR_ENVS or name in ENV_ALIAS:
                name = ENV_ALIAS.get(name, base)
            out.extend([toks[i], "{", *tokenize(name), "}"])
            i = e
            continue
        out.append(toks[i])
        i += 1
    # \begin{equation} X \end{equation}  ->  X   (also displaymath)
    s = [t for t in out]
    for env in ("equation", "displaymath"):
        b = ["\\begin", "{", *tokenize(env), "}"]
        en = ["\\end", "{", *tokenize(env), "}"]
        core = [t for t in s if t != SP]
        if core[:len(b)] == b and core[-len(en):] == en:
            # strip the wrapper only (spaces at the ends are trimmed by the caller)
            k0 = next(k for k in range(len(s)) if s[k] != SP) + len(b)
            k1 = max(k for k in range(len(s)) if s[k] != SP) + 1 - len(en)
            s = s[k0:k1]
            break
    return s


def _is_cword(t: str) -> bool:
    return t.startswith("\\") and t[1:].isalpha()


# ---------------------------------------------------------------------------------------------
# Macro tables
# ---------------------------------------------------------------------------------------------

DEF_RE = re.compile(r"\\(newcommand|renewcommand|providecommand|DeclareRobustCommand)\*?\s*")


def parse_defs(src: str) -> tuple[dict[str, Macro], list[tuple[int, int]]]:
    """\\newcommand-like definitions of a TeX file (comments already blanked): the macros, and the
    spans of the definitions (to be blanked before extracting maths)."""
    macros: dict[str, Macro] = {}
    spans: list[tuple[int, int]] = []
    for m in DEF_RE.finditer(src):
        i = m.end()
        if src.startswith("{", i):
            j = src.index("}", i)
            name = src[i + 1:j].strip()
            i = j + 1
        else:
            mm = re.match(r"\\[A-Za-z@]+|\\.", src[i:])
            if not mm:
                continue
            name = mm.group(0)
            i += mm.end()
        nargs, default = 0, None
        mm = re.match(r"\s*\[(\d)\]", src[i:])
        if mm:
            nargs = int(mm.group(1))
            i += mm.end()
            mm = re.match(r"\s*\[([^\]]*)\]", src[i:])
            if mm:
                default = mm.group(1)
                i += mm.end()
        mm = re.match(r"\s*\{", src[i:])
        if not mm:
            continue
        b0 = i + mm.end() - 1
        b1 = _brace_end(src, b0)
        body = src[b0 + 1:b1 - 1]
        if m.group(1) == "providecommand" and name in macros:
            pass
        else:
            macros[name] = macro_from_body(body, nargs, default)
        spans.append((m.start(), b1))
    # \def\name#1#2{body}
    for m in re.finditer(r"\\def\s*(\\[A-Za-z@]+)((?:#\d)*)\s*\{", src):
        b0 = m.end() - 1
        b1 = _brace_end(src, b0)
        macros[m.group(1)] = macro_from_body(src[b0 + 1:b1 - 1], len(m.group(2)) // 2)
        spans.append((m.start(), b1))
    for m in re.finditer(r"\\(newtheorem\*?|DeclareMathOperator\*?|usepackage|documentclass|input|title|author|date)\b", src):
        pass  # handled by the extractor where it matters
    return macros, spans


def _brace_end(s: str, i: int) -> int:
    """s[i] == '{'; index after the matching brace (backslash escapes respected)."""
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return len(s)


def shared_tex_macros() -> dict[str, Macro]:
    f = ROOT / "nodes/macros.tex"
    if not f.exists():
        # after the switch (print/SWITCH.md) print/macros.js is the one table
        return shared_js_macros() or {}
    return parse_defs(blank_comments(f.read_text()))[0]


def shared_js_macros() -> dict[str, Macro] | None:
    """The table the renderer gives Temml (print/macros.js), through print/macros_dump.mjs."""
    dump = ROOT / "print/macros_dump.mjs"
    if not dump.exists():
        return None
    try:
        out = subprocess.run(["node", str(dump)], cwd=ROOT, capture_output=True, text=True,
                             timeout=60, check=True).stdout
        data = json.loads(out)
    except Exception as e:  # noqa: BLE001
        print(f"warning: print/macros_dump.mjs failed ({e}); using nodes/macros.tex", file=sys.stderr)
        return None
    table: dict[str, Macro] = {}
    for k, v in data.items():
        name = k if k.startswith("\\") else "\\" + k
        if isinstance(v, dict):
            table[name] = macro_from_body(v.get("body", v.get("expansion", "")), v.get("nargs"))
        else:
            table[name] = macro_from_body(str(v))
    return table


# ---------------------------------------------------------------------------------------------
# Source extraction (.tex)
# ---------------------------------------------------------------------------------------------

DISPLAY_ENVS = ["equation", "equation*", "align", "align*", "gather", "gather*", "multline",
                "multline*", "flalign", "flalign*", "alignat", "alignat*", "eqnarray", "eqnarray*",
                "displaymath", "math"]
NUMBERED_LINES = {"align", "gather", "flalign", "alignat", "eqnarray"}


@dataclass
class Formula:
    tex: str
    display: bool
    line: int
    env: str | None = None


@dataclass
class Numbered:
    label: str | None
    number: str  # "3" or the tag's text
    line: int


@dataclass
class Ref:
    kind: str  # eq | ref | hyp
    target: str
    line: int


@dataclass
class Source:
    path: Path
    formulas: list[Formula] = field(default_factory=list)
    numbered: list[Numbered] = field(default_factory=list)
    refs: list[Ref] = field(default_factory=list)
    math_refs: list[Ref] = field(default_factory=list)  # \eqref etc. inside maths
    labels: dict[str, str] = field(default_factory=dict)  # label -> number
    macros: dict[str, Macro] = field(default_factory=dict)  # document-local


def blank_comments(src: str) -> str:
    """Remove % comments, keeping offsets (comment characters become spaces)."""
    out = []
    for line in src.split("\n"):
        i = 0
        cut = None
        while i < len(line):
            if line[i] == "\\":
                i += 2
                continue
            if line[i] == "%":
                cut = i
                break
            i += 1
        out.append(line if cut is None else line[:cut] + " " * (len(line) - cut))
    return "\n".join(out)


def _blank(s: str, a: int, b: int) -> str:
    return s[:a] + "".join(c if c == "\n" else " " for c in s[a:b]) + s[b:]


def blank_verbatim(src: str) -> str:
    for m in list(re.finditer(r"\\begin\{(verbatim\*?|lstlisting|minted)\}.*?\\end\{\1\}", src, re.S)):
        src = _blank(src, m.start(), m.end())
    for m in list(re.finditer(r"\\verb\*?([^A-Za-z\s])", src)):
        d = m.group(1)
        e = src.find(d, m.end())
        if e > 0:
            src = _blank(src, m.start(), e + 1)
    return src


def line_of(src: str, i: int) -> int:
    return src.count("\n", 0, i) + 1


def _find_math_end(s: str, i: int, closer: str) -> int:
    """Index of `closer` at brace depth 0, from i (escapes skipped)."""
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            if closer.startswith("\\") and s.startswith(closer, j) and depth <= 0:
                return j
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        elif s.startswith(closer, j) and depth <= 0:
            return j
        j += 1
    raise ValueError(f"unclosed maths, expected {closer!r}")


def split_lines(tex: str) -> list[str]:
    """The rows of an align-like body: split at top-level \\\\ (not inside braces or inner envs)."""
    rows, depth, env, start, j = [], 0, 0, 0, 0
    while j < len(tex):
        if tex.startswith("\\begin{", j):
            env += 1
            j += 7
            continue
        if tex.startswith("\\end{", j):
            env -= 1
            j += 5
            continue
        c = tex[j]
        if c == "\\":
            if tex.startswith("\\\\", j) and depth == 0 and env == 0:
                rows.append(tex[start:j])
                j += 2
                m = re.match(r"\s*\[[^\]]*\]", tex[j:])  # \\[2pt]
                if m:
                    j += m.end()
                start = j
                continue
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        j += 1
    rows.append(tex[start:])
    return rows


def _tag_text(t: str) -> str:
    return re.sub(r"[\s$]", "", t)


def _numbering(body: str, env: str | None, line: int, counter: list[int], src: Source) -> None:
    """Record the numbers a display gets in LaTeX. env None means \\[..\\] or $$..$$."""
    base = (env or "").rstrip("*")
    starred = env is None or env.endswith("*") or base in ("displaymath", "math")
    rows = split_lines(body) if base in NUMBERED_LINES else [body]
    if rows and len(rows) > 1 and not rows[-1].strip():
        rows = rows[:-1]
    for k, row in enumerate(rows):
        tag = re.search(r"\\tag\*?\{((?:[^{}]|\{[^{}]*\})*)\}", row)
        labels = re.findall(r"\\label\{([^}]*)\}", row)
        if base == "multline" and len(rows) > 1:
            pass
        nonum = bool(re.search(r"\\(nonumber|notag)\b", row))
        if tag:
            num = _tag_text(tag.group(1))
        elif starred or nonum:
            for lab in labels:
                src.labels.setdefault(lab, "?")
            continue
        else:
            counter[0] += 1
            num = str(counter[0])
        lab = labels[0] if labels else None
        for la in labels:
            src.labels[la] = num
        src.numbered.append(Numbered(lab, num, line + body[: body.find(row)].count("\n") if row else line))


REF_RE = re.compile(r"\\(eqref|ref|usehyp|cref|Cref|autoref)\s*\{([^}]*)\}")


def extract_tex(path: Path, extra_local: dict[str, Macro] | None = None) -> Source:
    raw = path.read_text()
    src = blank_verbatim(blank_comments(raw))
    local, spans = parse_defs(src)
    for a, b in spans:
        src = _blank(src, a, b)
    # \newtheorem lines, \usepackage, \documentclass, \input: no maths
    for m in list(re.finditer(r"\\(newtheorem\*?\{[^}]*\}(\[[^\]]*\])?\{[^}]*\}|usepackage(\[[^\]]*\])?\{[^}]*\}|documentclass(\[[^\]]*\])?\{[^}]*\})", src)):
        src = _blank(src, m.start(), m.end())
    src = _resolve_ifexists(src, path)
    out = Source(path, macros={**(extra_local or {}), **local})
    counter = [0]
    i = 0
    n = len(src)
    while i < n:
        c = src[i]
        if c == "\\":
            if src.startswith("\\[", i):
                e = _find_math_end(src, i + 2, "\\]")
                body = src[i + 2:e]
                out.formulas.append(Formula(body, True, line_of(src, i)))
                _numbering(body, None, line_of(src, i), counter, out)
                _math_refs(body, line_of(src, i), out)
                i = e + 2
                continue
            if src.startswith("\\(", i):
                e = _find_math_end(src, i + 2, "\\)")
                body = src[i + 2:e]
                out.formulas.append(Formula(body, False, line_of(src, i)))
                _math_refs(body, line_of(src, i), out)
                i = e + 2
                continue
            m = re.match(r"\\begin\{([A-Za-z]+\*?)\}", src[i:])
            if m and m.group(1) in DISPLAY_ENVS:
                env = m.group(1)
                endtok = "\\end{" + env + "}"
                e = src.find(endtok, i)
                if e < 0:
                    raise ValueError(f"{path}:{line_of(src, i)}: unclosed {env}")
                inner = src[i + m.end():e]
                whole = src[i:e + len(endtok)]
                ln = line_of(src, i)
                tex = inner if env.rstrip("*") in ("equation", "displaymath", "math") else whole
                out.formulas.append(Formula(tex, env != "math", ln, env))
                _numbering(inner, env, ln, counter, out)
                _math_refs(inner, ln, out)
                i = e + len(endtok)
                continue
            m = re.match(r"\\input\s*\{([^}]*)\}", src[i:])
            if m:
                inc = _resolve_input(m.group(1), path)
                if inc is not None and inc.stem != "macros":
                    sub = extract_tex(inc)
                    out.formulas += sub.formulas
                    out.refs += sub.refs
                    out.math_refs += sub.math_refs
                    for n in sub.numbered:  # continue this file's numbering
                        if n.number.isdigit():
                            counter[0] += 1
                            n.number = str(counter[0])
                        out.numbered.append(n)
                        if n.label:
                            out.labels[n.label] = n.number
                    out.macros.update(sub.macros)
                i += m.end()
                continue
            m = REF_RE.match(src, i)
            if m:
                kind = {"eqref": "eq", "usehyp": "hyp"}.get(m.group(1), "ref")
                for t in m.group(2).split(","):
                    out.refs.append(Ref(kind, t.strip(), line_of(src, i)))
                i = m.end()
                continue
            # a text macro whose body holds maths (overview: \exresid -> $2\times10^{-8}$):
            # LaTeX sets its formulas where the macro is used, so they count there
            mm = re.match(r"\\[A-Za-z@]+", src[i:])
            if mm:
                mac = out.macros.get(mm.group(0))
                if mac is not None and mac.nargs == 0 and "$" in mac.body:
                    body = "".join(mac.body)
                    for fm in re.finditer(r"\$([^$]+)\$", body):
                        out.formulas.append(Formula(fm.group(1), False, line_of(src, i)))
                i += mm.end()
                continue
            i += 2
            continue
        if c == "$":
            if src.startswith("$$", i):
                e = _find_math_end(src, i + 2, "$$")
                body = src[i + 2:e]
                out.formulas.append(Formula(body, True, line_of(src, i)))
                _numbering(body, None, line_of(src, i), counter, out)
                _math_refs(body, line_of(src, i), out)
                i = e + 2
                continue
            e = _find_math_end(src, i + 1, "$")
            body = src[i + 1:e]
            out.formulas.append(Formula(body, False, line_of(src, i)))
            _math_refs(body, line_of(src, i), out)
            i = e + 1
            continue
        i += 1
    return out


def _resolve_input(name: str, base: Path) -> Path | None:
    for d in (base.parent, ROOT):
        for cand in (d / name, d / (name + ".tex")):
            if cand.is_file():
                return cand.resolve()
    return None


def _resolve_ifexists(src: str, base: Path) -> str:
    """\\IfFileExists{f}{yes}{no}: keep the branch LaTeX would take, blank the rest (offsets kept)."""
    while True:
        m = re.search(r"\\IfFileExists\s*\{", src)
        if not m:
            return src
        a0 = m.end() - 1
        a1 = _brace_end(src, a0)
        b0 = src.index("{", a1)
        b1 = _brace_end(src, b0)
        c0 = src.index("{", b1)
        c1 = _brace_end(src, c0)
        exists = _resolve_input(src[a0 + 1:a1 - 1].strip(), base) is not None
        keep = (b0 + 1, b1 - 1) if exists else (c0 + 1, c1 - 1)
        src = _blank(src, keep[1], c1)
        src = _blank(src, m.start(), keep[0])


def _math_refs(body: str, line: int, out: Source) -> None:
    for m in REF_RE.finditer(body):
        kind = {"eqref": "eq", "usehyp": "hyp"}.get(m.group(1), "ref")
        out.math_refs.append(Ref(kind, m.group(2).strip(), line))


# ---------------------------------------------------------------------------------------------
# Markdown extraction (node .md files and the converter's output, for blame)
# ---------------------------------------------------------------------------------------------

def _yaml_str(v: str) -> str:
    """A YAML scalar as the front matter writes it (plain, '...' or "...")."""
    v = v.strip()
    if v.startswith('"') and v.endswith('"'):
        try:
            return json.loads(v)
        except ValueError:
            return v[1:-1]
    if v.startswith("'") and v.endswith("'"):
        return v[1:-1].replace("''", "'")
    return v


def extract_md(path: Path) -> Source:
    raw = path.read_text()
    text = raw
    out = Source(path)
    # front matter: macros:  '\x': 'body'
    fm = re.match(r"---\n(.*?)\n---\n", text, re.S)
    head = ""
    if fm:
        for m in re.finditer(r"^\s+(['\"]?)(\\[A-Za-z]+)\1\s*:\s*(.*?)\s*$", fm.group(1), re.M):
            out.macros[m.group(2)] = macro_from_body(_yaml_str(m.group(3)))
        # the head's inline Markdown (title, subtitle, depends) carries maths too, in this order
        for m in re.finditer(r"^(title|subtitle|depends)\s*:\s*(.*?)\s*$", fm.group(1), re.M):
            head += _yaml_str(m.group(2)) + "\n\n"
        text = _blank(text, 0, fm.end())
        text = head + text[len(head):] if len(head) <= fm.end() else head + text
    # quoted attribute values of fenced divs and spans: pandoc reads \\ as \ and \" as "
    def _unq(mo: re.Match) -> str:
        return re.sub(r'="((?:[^"\\]|\\.)*)"', lambda q: '="' + re.sub(r"\\([\\\"])", r"\1", q.group(1)) + '"', mo.group(0))
    text = re.sub(r"\{[^{}\n]*=\"(?:[^\"\\\n]|\\.)*\"[^{}\n]*\}", _unq, text)
    # blank fenced code and inline code
    for m in list(re.finditer(r"^(```|~~~).*?^\1\s*$", text, re.S | re.M)):
        text = _blank(text, m.start(), m.end())
    for m in list(re.finditer(r"(`+)(?!`).+?(?<!`)\1(?!`)", text, re.S)):
        text = _blank(text, m.start(), m.end())
    counter = [0]
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "\\" and i + 1 < n:
            i += 2
            continue
        if c == "$":
            ln = line_of(text, i)
            if text.startswith("$$", i):
                e = text.find("$$", i + 2)
                if e < 0:
                    break
                body = text[i + 2:e]
                out.formulas.append(Formula(body, True, ln))
                after = re.match(r"[ \t]*\{#([^\s}]+)[^}]*\}", text[e + 2:])
                env = None
                me = re.match(r"\s*\\begin\{([A-Za-z]+\*?)\}", body)
                if me and me.group(1) in DISPLAY_ENVS:
                    env = me.group(1)
                inner = body
                if after and not (env and env.rstrip("*") in NUMBERED_LINES):
                    # pandoc-crossref style numbered display
                    counter[0] += 1
                    out.numbered.append(Numbered(after.group(1), str(counter[0]), ln))
                    out.labels[after.group(1)] = str(counter[0])
                elif env:
                    inner = re.sub(r"^\s*\\begin\{[^}]*\}|\\end\{[^}]*\}\s*$", "", body)
                    _numbering(inner, env, ln, counter, out)
                else:
                    _numbering(inner, None, ln, counter, out)
                i = e + 2 + (after.end() if after else 0)
                continue
            # inline: $ followed by non-space, closing $ preceded by non-space, not followed by an
            # ASCII digit (pandoc's rule: `s$_1$²` is maths, the superscript two is not a digit to it)
            if i + 1 < n and text[i + 1] not in " \t\n":
                j = i + 1
                while j < n:
                    if text[j] == "\\":
                        j += 2
                        continue
                    if text[j] == "$" and text[j - 1] not in " \t\n" and not (j + 1 < n and text[j + 1] in "0123456789"):
                        break
                    if text[j] == "\n" and j + 1 < n and text[j + 1] == "\n":
                        j = n
                        break
                    j += 1
                if j < n:
                    out.formulas.append(Formula(text[i + 1:j], False, ln))
                    i = j + 1
                    continue
        if c == "@" and (i == 0 or not text[i - 1].isalnum()):
            m = re.match(r"@((?:[a-z][a-z0-9]*(?:-[a-z0-9]+)*:)?)((?:eq|sec|H|fig|thm-|lem-|prop-|cor-|def-|st-|s\d|p\d+-s\d)(?:[-A-Za-z0-9_:.]*[A-Za-z0-9])?)", text[i:])
            if m:
                # @eq-x, or @node:eq-x for a display of another node
                out.refs.append(Ref("eq" if m.group(2).startswith("eq") else "ref", m.group(2), line_of(text, i)))
                i += m.end()
                continue
        m = re.match(r"\[([^\]]+)\]\{\.usehyp\}", text[i:]) if c == "[" else None
        if m:
            out.refs.append(Ref("hyp", m.group(1), line_of(text, i)))
            i += m.end()
            continue
        i += 1
    return out


# ---------------------------------------------------------------------------------------------
# HTML extraction
# ---------------------------------------------------------------------------------------------

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source",
        "track", "wbr", "param"}


@dataclass
class HMath:
    tex: str
    display: bool
    line: int


@dataclass
class HPart:
    """The HTML of one document, or of one node's section of nodes.html."""
    name: str
    maths: list[HMath] = field(default_factory=list)
    numbers: list[tuple[str, int]] = field(default_factory=list)  # (number or '#auto', line)
    refs: list[tuple[str, str, str, int, bool]] = field(default_factory=list)  # kind, href, text, line, unresolved
    ids: set[str] = field(default_factory=set)


class _HTMLScan(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, set[str], dict]] = []
        self.parts: dict[str, HPart] = {"": HPart("")}
        self.node_stack: list[tuple[int, str]] = []  # (stack depth, node id)
        self.all_ids: set[str] = set()
        self.hrefs: list[tuple[str, int]] = []
        self.errors: list[tuple[int, str]] = []
        self.capture: list[dict] = []  # open capture frames: {kind, depth, text, ...}
        self.math_open: list[dict] = []

    # helpers
    def _part(self) -> HPart:
        return self.parts[self.node_stack[-1][1]] if self.node_stack else self.parts[""]

    def _in(self, tag: str, cls: str | None = None) -> bool:
        return any(t == tag and (cls is None or cls in c) for t, c, _ in self.stack)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = set((a.get("class") or "").split())
        line = self.getpos()[0]
        if tag == "merror" or cls & {"math-error", "temml-error"} or \
                (tag == "mtext" and "b22222" in (a.get("style") or "").lower()):
            self.errors.append((line, tag + "." + ".".join(sorted(cls)) + (" " + a.get("data-tex", "") if a.get("data-tex") else "")))
        if a.get("id"):
            self.all_ids.add(a["id"])
            self._part().ids.add(a["id"])
        if tag == "section" and "node" in cls and a.get("id"):
            self.node_stack.append((len(self.stack) + 1, a["id"]))
            self.parts.setdefault(a["id"], HPart(a["id"]))
            self._part().ids.add(a["id"])
        if tag == "a":
            href = a.get("href") or ""
            if href.startswith("#") or re.fullmatch(r"nodes-[a-z0-9]+\.html#.+", href):
                self.hrefs.append((href.removeprefix("#"), line))
        in_nav = self._in("nav")
        in_math = self._in("math")
        if tag == "math" and "math-cont" in cls:
            pass  # the continuation of a split inline formula: its TeX is the piece before it
        elif tag == "math" and not in_nav:
            self.math_open.append({"display": a.get("display") == "block", "line": line, "tex": None,
                                   "depth": len(self.stack) + 1})
        if tag == "annotation" and self.math_open and a.get("encoding") == "application/x-tex":
            self.capture.append({"kind": "tex", "depth": len(self.stack) + 1, "text": ""})
        if not in_nav and ("eqno" in cls or ("tml-tag" in cls and in_math)):
            self.capture.append({"kind": "num", "depth": len(self.stack) + 1, "text": "", "line": line})
        if not in_nav and tag == "span" and "tml-eqn" in cls and in_math:
            self._part().numbers.append(("#auto", line))
        if not in_nav and tag == "a" and not in_math:
            href = (a.get("href") or "")
            if "ref" in cls:
                kind = "eq" if "ref-eq" in cls else "sec" if "ref-sec" in cls else \
                    "node" if "ref-node" in cls else "dict" if "ref-dict" in cls else "ref"
                self.capture.append({"kind": "ref", "rk": kind, "href": href, "line": line,
                                     "unresolved": "unresolved" in cls,
                                     "depth": len(self.stack) + 1, "text": ""})
            elif self._in("strong", "usehyp"):
                self.capture.append({"kind": "ref", "rk": "hyp", "href": href, "line": line,
                                     "unresolved": "unresolved" in cls,
                                     "depth": len(self.stack) + 1, "text": ""})
        if tag in VOID:
            return
        self.stack.append((tag, cls, a))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        # pop to the matching tag
        k = len(self.stack) - 1
        while k >= 0 and self.stack[k][0] != tag:
            k -= 1
        if k < 0:
            return
        while len(self.stack) > k:
            depth = len(self.stack)
            self._close(depth)
            self.stack.pop()

    def _close(self, depth: int) -> None:
        while self.capture and self.capture[-1]["depth"] == depth:
            fr = self.capture.pop()
            if fr["kind"] == "tex" and self.math_open:
                self.math_open[-1]["tex"] = fr["text"]
            elif fr["kind"] == "num":
                self._part().numbers.append((fr["text"].strip(), fr["line"]))
            elif fr["kind"] == "ref":
                self._part().refs.append((fr["rk"], fr["href"], fr["text"].strip(), fr["line"], fr["unresolved"]))
        if self.math_open and self.math_open[-1]["depth"] == depth:
            m = self.math_open.pop()
            if m["tex"] is None:
                self.errors.append((m["line"], "math without a TeX annotation"))
                m["tex"] = ""
            self._part().maths.append(HMath(m["tex"], m["display"], m["line"]))
        if self.node_stack and self.node_stack[-1][0] == depth:
            self.node_stack.pop()

    def handle_data(self, data):
        for fr in self.capture:
            fr["text"] += data


def scan_html(path: Path) -> _HTMLScan:
    p = _HTMLScan()
    p.feed(path.read_text())
    p.close()
    return p


def scan_errors(paths: list[Path]) -> list[str]:
    """Check 2 over many files: Temml errors, by a parser and by a plain text search."""
    found = []
    for f in paths:
        s = f.read_text(errors="replace")
        for m in re.finditer(r"<merror|math-error|temml-error|color:\s*#b22222", s, re.I):
            ln = s.count("\n", 0, m.start()) + 1
            snippet = s[m.start():m.start() + 160].replace("\n", " ")
            found.append(f"{f.relative_to(ROOT) if f.is_relative_to(ROOT) else f}:{ln}: {snippet}")
    return found


# ---------------------------------------------------------------------------------------------
# Comparison
# ---------------------------------------------------------------------------------------------

def _nlabel(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def _num_text(s: str) -> str:
    s = s.strip()
    if s.startswith("(") and s.endswith(")"):
        s = s[1:-1]
    return re.sub(r"[\s$]", "", s).replace("∗", "*")


@dataclass
class Result:
    doc: str
    source: str
    n_src: int = 0
    n_html: int = 0
    n_numbered: int = 0
    n_refs: int = 0
    formula_mismatches: list[dict] = field(default_factory=list)
    number_problems: list[str] = field(default_factory=list)
    ref_problems: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    blame: list[dict] = field(default_factory=list)
    stale: bool = False  # the source changed after the build it is compared with

    @property
    def ok(self) -> bool:
        return not (self.formula_mismatches or self.number_problems or self.ref_problems or self.errors)

    def line(self) -> str:
        state = "OK" if self.ok else "FAIL"
        extra = "" if self.ok else (
            f" ({len(self.formula_mismatches)} formula, {len(self.number_problems)} number, "
            f"{len(self.ref_problems)} ref, {len(self.errors)} error problems)")
        cnt = f"{self.n_src} formulas" if self.n_src == self.n_html else f"{self.n_src} formulas (HTML {self.n_html})"
        st = " [source newer than the build]" if self.stale else ""
        return f"{self.doc}: {cnt}, {self.n_numbered} numbered, {self.n_refs} refs — {state}{extra}{st}"


def compare_formulas(src: Source, src_macros: dict[str, Macro], html: HPart, html_macros: dict[str, Macro],
                     res: Result) -> None:
    rel = src.path.relative_to(ROOT) if src.path.is_relative_to(ROOT) else src.path
    a = []
    for f in src.formulas:
        try:
            a.append(normalise(f.tex, src_macros))
        except Exception as e:  # noqa: BLE001
            res.errors.append(f"{rel}:{f.line}: cannot normalise source formula: {e}")
            a.append(("<error>",))
    b = []
    for h in html.maths:
        try:
            b.append(normalise(h.tex, html_macros))
        except Exception as e:  # noqa: BLE001
            res.errors.append(f"HTML line {h.line}: cannot normalise: {e}")
            b.append(("<error>",))
    res.n_src, res.n_html = len(a), len(b)
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        for k in range(max(i2 - i1, j2 - j1)):
            si, hj = i1 + k, j1 + k
            ent = {"op": op if op != "replace" else "changed"}
            if si < i2:
                f = src.formulas[si]
                ent.update(src=f"{rel}:{f.line}", src_tex=f.tex.strip(), src_norm=" ".join(a[si]))
            else:
                ent["op"] = "extra in HTML"
            if hj < j2:
                h = html.maths[hj]
                ent.update(html_line=h.line, html_tex=h.tex.strip(), html_norm=" ".join(b[hj]))
            else:
                ent["op"] = "missing in HTML"
            res.formula_mismatches.append(ent)


def compare_numbers(src: Source, html: HPart, res: Result) -> None:
    rel = src.path.relative_to(ROOT) if src.path.is_relative_to(ROOT) else src.path
    res.n_numbered = len(src.numbered)
    a = [n.number for n in src.numbered]
    b = [_num_text(t) if t != "#auto" else "#auto" for t, _ in html.numbers]
    if any(x == "#auto" for x in b):
        res.notes.append(f"{sum(x == '#auto' for x in b)} display number(s) left to Temml's CSS counter "
                         "(span.tml-eqn): number not in the HTML text")
    sm = difflib.SequenceMatcher(a=a, b=[x if x != "#auto" else None for x in b], autojunk=False)
    if len(a) == len(b):
        for k, (x, y) in enumerate(zip(a, b)):
            if y != "#auto" and x != y:
                n = src.numbered[k]
                res.number_problems.append(f"{rel}:{n.line}: display numbered ({x}) in the source"
                                           f"{' (label ' + n.label + ')' if n.label else ''} is ({y}) in the HTML (line {html.numbers[k][1]})")
        return
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        for k in range(i1, i2):
            n = src.numbered[k]
            res.number_problems.append(f"{rel}:{n.line}: numbered display ({n.number})"
                                       f"{' label ' + n.label if n.label else ''}: "
                                       f"{'number lost in the HTML' if op == 'delete' else 'HTML has ' + str(b[j1:j2])}")
        if op == "insert":
            for k in range(j1, j2):
                res.number_problems.append(f"HTML line {html.numbers[k][1]}: extra equation number ({b[k]})")


def compare_refs(src: Source, html: HPart, all_ids: set[str], res: Result) -> None:
    rel = src.path.relative_to(ROOT) if src.path.is_relative_to(ROOT) else src.path
    res.n_refs = len(src.refs)
    want = {"eq": {"eq"}, "ref": {"sec", "eq", "ref"}, "hyp": {"hyp"}}
    hrefs = [r for r in html.refs if r[0] in ("eq", "sec", "ref", "hyp")]
    for kind, href, text, line, unres in html.refs:
        if unres:
            res.ref_problems.append(f"HTML line {line}: unresolved reference a.ref.unresolved {href!r} {text!r}")
    a = [(r.kind, _nlabel(r.target)) for r in src.refs]

    def key(h):  # map HTML refs onto the source's keys for alignment
        kind, href, text = h[0], h[1], h[2]
        k = "eq" if kind == "eq" else "hyp" if kind == "hyp" else "ref"
        tgt = _nlabel(href.lstrip("#"))
        return k, tgt

    b = [key(h) for h in hrefs]

    def match(x, y):
        return (x[0] == y[0] or (x[0] == "ref" and y[0] == "eq")) and \
            (y[1].endswith(x[1]) or (x[0] == "hyp" and y[1].endswith(x[1].lower())))
    # align: greedy in order (exact sequence when everything matches)
    i = j = 0
    while i < len(a) or j < len(hrefs):
        if i < len(a) and j < len(hrefs) and match(a[i], b[j]):
            r, h = src.refs[i], hrefs[j]
            if r.kind == "eq":
                exp = src.labels.get(r.target)
                got = _num_text(h[2])
                if exp and exp != "?" and got != exp:
                    res.ref_problems.append(f"{rel}:{r.line}: \\eqref{{{r.target}}} should read ({exp}), "
                                            f"HTML line {h[3]} reads {h[2]!r}")
            tgt = h[1].lstrip("#")
            if tgt not in all_ids:
                res.ref_problems.append(f"{rel}:{r.line}: \\{ {'eq':'eqref','ref':'ref','hyp':'usehyp'}[r.kind] }"
                                        f"{{{r.target}}} links to #{tgt}, which is no id of the HTML")
            i += 1
            j += 1
            continue
        # find whether a[i] appears later in b (then b[j] is extra) or not (a[i] lost)
        if i < len(a):
            later = next((k for k in range(j, min(len(b), j + 30)) if match(a[i], b[k])), None)
            if later is None:
                r = src.refs[i]
                res.ref_problems.append(f"{rel}:{r.line}: \\{ {'eq':'eqref','ref':'ref','hyp':'usehyp'}[r.kind] }"
                                        f"{{{r.target}}}: no resolved link in the HTML at this position")
                i += 1
                continue
        if j < len(hrefs):
            h = hrefs[j]
            res.ref_problems.append(f"HTML line {h[3]}: link {h[0]} {h[1]} {h[2]!r} has no reference in the source at this position")
            j += 1
    # every referenced label is an id: of this part, or (a label of another node, which LaTeX's
    # global labels allowed) of another part of the same HTML file
    targets = {r.target for r in src.refs if r.kind in ("eq", "ref")}
    nids = {_nlabel(x) for x in set(html.ids) | set(all_ids)}
    for t in sorted(targets):
        if not any(x.endswith(_nlabel(t)) for x in nids):
            res.ref_problems.append(f"{rel}: label {t!r} is referenced but no id of the HTML carries it")
    for r in src.math_refs:
        res.notes.append(f"{rel}:{r.line}: reference inside maths \\{r.kind}{{{r.target}}} (checked as part of the formula)")


# ---------------------------------------------------------------------------------------------
# Documents
# ---------------------------------------------------------------------------------------------

BUILD = ROOT / "print/build"


def node_name(p: Path) -> str:
    """The section a node file is built into: its stem, or `<stem>-<n>` when its head names that id
    (a restatement kept in the file of the node it restates, print/FORMAT.md, deviation 9)."""
    head = p.read_text()[:4000]
    m = (re.search(r"\\nodehead\{([\w-]+)\}", head) if p.suffix == ".tex" else
         re.search(r'\A---\n(?:.*\n)*?id:[ \t]*"?([\w-]+)"?[ \t]*\n', head))
    return m.group(1) if m and re.fullmatch(re.escape(p.stem) + r"-[0-9]+", m.group(1)) else p.stem


def node_sources() -> dict[str, Path]:
    out: dict[str, Path] = {}
    for p in sorted((ROOT / "nodes").glob("*.md")):
        if p.name in ("WORKER.md",):
            continue
        out[node_name(p)] = p
    for p in sorted((ROOT / "nodes").glob("*.tex")):
        if p.name in ("main.tex", "macros.tex"):
            continue
        name = node_name(p)
        if p.stem in out:
            # both exist: the .tex is node <id>, the .md its companion note <id>-note
            # (print/FORMAT.md, deviation 7), a section of the collection of its own
            out[f"{name}-note"] = out.pop(p.stem)
        out[name] = p  # .tex wins when both exist (it is the source of truth until the switch)
    return out


def documents() -> list[tuple[str, Path, str]]:
    """(name, source, html doc) for every document."""
    # the .tex, or after the switch (print/SWITCH.md) the house Markdown that replaced it
    docs = []
    for name, tex in (("dictionary", "dictionary.tex"), ("summary", "summary/summary.tex"),
                      ("plan", "plan/plan.tex"), ("overview", "overview/overview.tex")):
        p = ROOT / tex
        if not p.exists() and p.with_suffix(".md").exists():
            p = p.with_suffix(".md")
        if p.exists() or name != "overview":
            docs.append((name, p, name))
    for nid, p in node_sources().items():
        docs.append((nid, p, "nodes"))
    # native house Markdown (no .tex behind it): the source itself against its HTML, formula for
    # formula (the rb-* nodes are native too and come in through node_sources above). The test
    # fixture is checked when its HTML has been built.
    for name, rel in NATIVE.items():
        p = ROOT / rel
        if p.exists() and (name not in TEST_DOCS or (BUILD / "print" / f"{name}.html").exists()):
            docs.append((name, p, name))
    return docs


# the native documents of print/render/render.mjs (DOCS[name].src)
NATIVE = {"rebit-paper": "rebit/paper.md", "rebit-summary": "rebit/summary.md", "algorithm-summary": "algorithm/summary.md", "manycopy-paper": "manycopy/paper.md", "book-notes": "explore/book/BOOK.md",
          "native-fixture": "print/test/fixtures/native/fixture.md",
          "layout-fixture": "print/test/fixtures/layout/layout.md"}
TEST_DOCS = ("native-fixture", "layout-fixture")   # checked only when their HTML has been built


def load_source(path: Path) -> Source:
    return extract_md(path) if path.suffix == ".md" else extract_tex(path)


def macro_tables_diff(tex: dict[str, Macro], js: dict[str, Macro] | None) -> list[str]:
    if js is None:
        return []
    out = []
    for name, m in tex.items():
        if name not in js:
            # text-only macros (\step, \pf, \hyp, \nodehead, ...) need not be in the maths table
            continue
        if normalise("".join(t if t != SP else " " for t in m.body), {}) != \
                normalise("".join(t if t != SP else " " for t in js[name].body), {}) or m.nargs != js[name].nargs:
            out.append(f"macro {name}: nodes/macros.tex has [{m.nargs}]{{{''.join(m.body)}}}, "
                       f"print/macros.js has [{js[name].nargs}]{{{''.join(js[name].body)}}}")
    return out


def check(names: list[str] | None, verbose: bool = False, html_dir: Path | None = None,
          md_dir: Path | None = None) -> tuple[list[Result], dict]:
    html_dir = html_dir or BUILD / "print"
    md_dir = md_dir or BUILD / "md"
    tex_m = shared_tex_macros()
    js_m = shared_js_macros()
    # source side: the LaTeX truth; plus any alias the renderer adds for a package command
    src_shared = dict(tex_m)
    html_shared = dict(tex_m)
    if js_m is not None:
        html_shared = dict(js_m)
        for k, v in js_m.items():
            if k not in tex_m:
                src_shared[k] = v
        for k, v in tex_m.items():
            if k not in js_m:
                html_shared[k] = v  # a text macro of the .tex (\step, \hyp, ...) not used in maths
    summary: dict = {"macros_js": js_m is not None,
                     "macro_table_differences": macro_tables_diff(tex_m, js_m)}
    scans: dict[str, _HTMLScan] = {}
    targets: dict[str, set[str]] = {}

    def scan(doc):
        if doc not in scans:
            scans[doc] = scan_html(html_dir / f"{doc}.html")
        return scans[doc]

    def link_targets(doc):
        if doc not in targets:
            page = scan(doc)
            valid = page.all_ids.copy()
            for href in {h for h, _ in page.hrefs if ".html#" in h}:
                file, anchor = href.split("#", 1)
                if (html_dir / file).is_file() and anchor in scan(file[:-5]).all_ids:
                    valid.add(href)
            targets[doc] = valid
        return targets[doc]

    results: list[Result] = []
    for name, path, hdoc in documents():
        if names and name not in names and not (hdoc == "nodes" and "nodes" in names):
            continue
        res = Result(name, str(path.relative_to(ROOT)))
        is_node = hdoc == "nodes"
        if is_node:
            hdoc = "nodes-" + name.split("-", 1)[0]
        hpath = html_dir / f"{hdoc}.html"
        if not hpath.exists():
            res.errors.append(f"no HTML: {hpath.relative_to(ROOT)}")
            results.append(res)
            continue
        sc = scan(hdoc)
        part = sc.parts.get(name) if is_node else sc.parts[""]
        if part is None:
            res.errors.append(f"no <section class=\"node\" id=\"{name}\"> in {hpath.relative_to(ROOT)}")
            results.append(res)
            continue
        try:
            src = load_source(path)
        except Exception as e:  # noqa: BLE001
            res.errors.append(f"source cannot be read: {e}")
            results.append(res)
            continue
        sm = {**src_shared, **src.macros}
        hm = {**html_shared, **src.macros}
        compare_formulas(src, sm, part, hm, res)
        res.stale = path.stat().st_mtime > hpath.stat().st_mtime
        compare_numbers(src, part, res)
        compare_refs(src, part, link_targets(hdoc), res)
        res.errors.extend(f"{hpath.relative_to(ROOT)}:{ln}: Temml error {what}"
                          for ln, what in sc.errors if _line_in_part(sc, part, ln))
        if res.formula_mismatches:
            res.blame = blame(name, src, sm, hm, md_dir, res)
        results.append(res)
    stray = [f"{doc}.html:{m.line}: {m.tex}" for doc, sc in scans.items()
             if doc.startswith("nodes-") for m in sc.parts[""].maths]
    if stray:
        summary["nodes_outside_sections"] = stray
    # dangling in-page links in each print document
    dangling = {}
    for hdoc, sc in list(scans.items()):
        valid = link_targets(hdoc)
        bad = sorted({f"{h} (line {ln})" for h, ln in sc.hrefs if h and h not in valid})
        if bad:
            dangling[hdoc] = bad
    summary["dangling_links"] = dangling
    # check 2 over every built HTML file, print and site
    files = sorted(html_dir.glob("*.html"))
    site = BUILD / "site"
    if site.exists():
        files += sorted(site.rglob("*.html"))
    summary["html_files_scanned"] = len(files)
    summary["temml_errors"] = scan_errors(files)
    # the renderer's totals mean the whole build: compared only when every document is checked
    summary["report_json"] = cross_check_report(html_dir / "report.json", results) if not names else []
    return results, summary


def check_pair(src_path: Path, html_path: Path, node: str | None = None,
               macros: dict[str, Macro] | None = None) -> Result:
    """One source file against one HTML file (or the node's section of it). For tests and ad hoc use."""
    macros = shared_tex_macros() if macros is None else macros
    sc = scan_html(html_path)
    res = Result(node or src_path.stem, str(src_path))
    part = sc.parts.get(node) if node else sc.parts[""]
    if part is None:
        res.errors.append(f"no node section {node}")
        return res
    src = load_source(src_path)
    m = {**macros, **src.macros}
    compare_formulas(src, m, part, m, res)
    compare_numbers(src, part, res)
    compare_refs(src, part, sc.all_ids, res)
    res.errors.extend(f"{html_path}:{ln}: Temml error {what}" for ln, what in sc.errors
                      if node is None or _line_in_part(sc, part, ln))
    return res


def md_path(name: str, src_path: Path, md_dir: Path) -> Path:
    return md_dir / ("nodes/" + name + ".md" if src_path.parent.name == "nodes" else name + ".md")


def compare_md(src: Source, mds: Source, sm: dict, mm: dict, res: Result) -> None:
    """Source against the converter's Markdown: formulas, numbers, references (by sequence)."""
    rel = src.path.relative_to(ROOT) if src.path.is_relative_to(ROOT) else src.path
    a = [normalise(f.tex, sm) for f in src.formulas]
    b = [normalise(f.tex, mm) for f in mds.formulas]
    res.n_src, res.n_html = len(a), len(b)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        for k in range(max(i2 - i1, j2 - j1)):
            ent = {"op": "changed" if op == "replace" else op}
            if i1 + k < i2:
                f = src.formulas[i1 + k]
                ent.update(src=f"{rel}:{f.line}", src_tex=f.tex.strip())
            else:
                ent["op"] = "extra in Markdown"
            if j1 + k < j2:
                g = mds.formulas[j1 + k]
                ent.update(html_line=g.line, html_tex=g.tex.strip())
            else:
                ent["op"] = "missing in Markdown"
            res.formula_mismatches.append(ent)
    res.n_numbered = len(src.numbered)
    sa = [n.number for n in src.numbered]
    sb = [n.number for n in mds.numbered]
    if sa != sb:
        res.number_problems.append(f"{rel}: numbers in the source {sa}, in the Markdown {sb}")
    res.n_refs = len(src.refs)
    ka = [(r.kind if r.kind != "ref" else "ref", _nlabel(r.target)) for r in src.refs]
    kb = [(r.kind if r.kind != "ref" else "ref", _nlabel(r.target)) for r in mds.refs]
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(a=ka, b=kb, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        for k in range(max(i2 - i1, j2 - j1)):
            sa_ = src.refs[i1 + k] if i1 + k < i2 else None
            sb_ = mds.refs[j1 + k] if j1 + k < j2 else None
            res.ref_problems.append(
                f"{rel}:{sa_.line if sa_ else '-'}: source {sa_.kind + ' ' + sa_.target if sa_ else '(none)'}"
                f" -> Markdown line {sb_.line if sb_ else '-'}: {sb_.kind + ' ' + sb_.target if sb_ else '(none)'}")


def check_md(names: list[str] | None, md_dir: Path | None = None) -> list[Result]:
    md_dir = md_dir or BUILD / "md"
    tex_m = shared_tex_macros()
    js_m = shared_js_macros() or {}
    results = []
    for name, path, hdoc in documents():
        if names and name not in names and not (hdoc == "nodes" and "nodes" in names):
            continue
        res = Result(name, str(path.relative_to(ROOT)))
        mp = md_path(name, path, md_dir)
        if not mp.exists():
            res.errors.append(f"no Markdown: {mp.relative_to(ROOT) if mp.is_relative_to(ROOT) else mp}")
            results.append(res)
            continue
        try:
            src = load_source(path)
            mds = extract_md(mp)
        except Exception as e:  # noqa: BLE001
            res.errors.append(f"cannot read: {e}")
            results.append(res)
            continue
        sm = {**tex_m, **{k: v for k, v in js_m.items() if k not in tex_m}, **src.macros}
        mm = {**tex_m, **js_m, **src.macros, **mds.macros}
        compare_md(src, mds, sm, mm, res)
        res.stale = path.stat().st_mtime > mp.stat().st_mtime
        results.append(res)
    return results


def _line_in_part(sc: _HTMLScan, part: HPart, ln: int) -> bool:
    if part.name == "":
        return True
    lines = [m.line for m in part.maths]
    return bool(lines) and min(lines) - 50 <= ln <= max(lines) + 5


def blame(name: str, src: Source, sm: dict, hm: dict, md_dir: Path, res: Result) -> list[dict]:
    """Where a mismatch arises: compare the source with the converter's Markdown, if present."""
    md = md_path(name, src.path, md_dir)
    if not md.exists():
        return [{"note": f"no converter output {md.relative_to(ROOT) if md.is_relative_to(ROOT) else md}; cannot assign blame"}]
    try:
        mds = extract_md(md)
    except Exception as e:  # noqa: BLE001
        return [{"note": f"cannot read {md}: {e}"}]
    a = [normalise(f.tex, sm) for f in src.formulas]
    m = [normalise(f.tex, {**hm, **mds.macros}) for f in mds.formulas]
    out = []
    smx = difflib.SequenceMatcher(a=a, b=m, autojunk=False)
    conv_bad = set()
    for op, i1, i2, j1, j2 in smx.get_opcodes():
        if op != "equal":
            conv_bad.update(range(i1, i2))
            out.append({"stage": "converter", "op": op, "src": [f"{src.path.name}:{src.formulas[k].line}" for k in range(i1, i2)],
                        "src_tex": [src.formulas[k].tex.strip() for k in range(i1, i2)],
                        "md_tex": [mds.formulas[k].tex.strip() for k in range(j1, j2)]})
    if not out:
        out.append({"stage": "renderer", "note": "the converter's Markdown agrees with the source; the difference arises in the renderer"})
    return out


def cross_check_report(path: Path, results: list[Result]) -> dict | None:
    if not path.exists():
        return None
    try:
        rep = json.loads(path.read_text())
    except Exception as e:  # noqa: BLE001
        return {"error": f"cannot read {path}: {e}"}
    out: dict = {"read": True, "differences": []}
    by = {r.doc: r for r in results}
    totals: dict[str, int] = {}
    for r in results:
        key = r.doc if r.doc in ("dictionary", "summary", "plan", "overview") or r.doc in NATIVE else "nodes"
        totals[key] = totals.get(key, 0) + r.n_html
    docs = rep.get("docs", rep) if isinstance(rep, dict) else {}
    if isinstance(docs, list):
        docs = {d.get("doc") or d.get("name"): d for d in docs if isinstance(d, dict)}
    for d, v in (docs.items() if isinstance(docs, dict) else []):
        if not isinstance(v, dict):
            continue
        for k in ("formulas", "maths", "math", "nmath", "math_count"):
            if k in v and isinstance(v[k], int):
                mine = totals.get(d, by[d].n_html if d in by else None)
                if mine is not None and mine != v[k]:
                    out["differences"].append(f"{d}: report.json {k}={v[k]}, HTML has {mine} <math>")
                break
    return out


# ---------------------------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--all", action="store_true")
    g.add_argument("--doc", action="append", help="dictionary | summary | plan | overview | nodes | <node id>")
    ap.add_argument("--json", type=Path, help="write the full result as JSON")
    ap.add_argument("--html-dir", type=Path)
    ap.add_argument("--stage", choices=["html", "md"], default="html",
                    help="html: source against the built HTML (the check); md: source against the "
                         "converter's Markdown in print/build/md/ (to tell converter from renderer)")
    ap.add_argument("-v", "--verbose", action="store_true", help="print every problem")
    args = ap.parse_args(argv)
    if args.stage == "md":
        results, summary = check_md(None if args.all else args.doc), {}
    else:
        results, summary = check(None if args.all else args.doc, args.verbose, args.html_dir)
    fail = False
    for r in results:
        print(r.line())
        fail |= not r.ok
        if args.verbose and not r.ok:
            for m in r.formula_mismatches:
                print(f"   formula {m['op']}: {m.get('src', '-')}\n      src : {m.get('src_tex', '')}\n"
                      f"      html: {m.get('html_tex', '')} (line {m.get('html_line', '-')})")
            for p in r.number_problems + r.ref_problems + r.errors:
                print("   " + p)
    for k in ("macro_table_differences", "temml_errors"):
        if summary.get(k):
            fail = True
            print(f"{k}: {len(summary[k])}")
            for x in summary[k][:50 if args.verbose else 5]:
                print("   " + x)
    if summary.get("dangling_links"):
        fail = True
        for d, bad in summary["dangling_links"].items():
            print(f"{d}.html: {len(bad)} link(s) to no id: " + ", ".join(bad[:8]))
    if summary.get("nodes_outside_sections"):
        print(f"nodes.html: {len(summary['nodes_outside_sections'])} formula(s) outside the node sections")
    rep = summary.get("report_json")
    if rep and rep.get("differences"):
        fail = True
        for x in rep["differences"]:
            print("report.json: " + x)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps({"ok": not fail, "summary": summary,
                                         "documents": [r.__dict__ | {"ok": r.ok} for r in results]},
                                        indent=1, ensure_ascii=False, default=str))
    print("fidelity: " + ("FAIL" if fail else "OK") + f" ({len(results)} documents)")
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
