#!/usr/bin/env python3
"""Convert a theory node (nodes/<id>.tex, the format of nodes/WORKER.md) into pandoc Markdown
with fenced divs, so that pandoc can render it to HTML with MathML.

Question: how does a node file's structure (\\nodehead, \\hyp, statement, Lamport steps \\step and
\\pf, \\qedstep, remark) become HTML that keeps that structure?

Command: python3 design/web/tex2md.py nodes/<id>.tex > out.md
It understands only the node format; anything else is passed through for pandoc's LaTeX math.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

MACRO_SKIP = {"step", "pf", "qedstep", "hyp", "usehyp", "nodehead"}


def math_macros(macros_tex: Path) -> str:
    """The math macros of nodes/macros.tex, as \\newcommand lines pandoc applies to $...$."""
    out = []
    for line in macros_tex.read_text().splitlines():
        m = re.match(r"\\newcommand\{\\(\w+)\}", line)
        if m and m.group(1) not in MACRO_SKIP:
            out.append(line.split("%")[0].rstrip())
    return "\n".join(out)


def braced(s: str, i: int) -> tuple[str, int]:
    """Return the content of the brace group starting at s[i] == '{' and the index after it."""
    assert s[i] == "{", s[i:i + 20]
    depth, j = 0, i
    while True:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1


def inline(t: str, eqnum: dict[str, int]) -> str:
    t = re.sub(r"\\eqref\{([^}]*)\}", lambda m: f"({eqnum.get(m.group(1), '?')})", t)
    t = re.sub(r"\\usehyp\{([^}]*)\}", r"[\1]{.hypref}", t)
    t = re.sub(r"\\texttt\{([^}]*)\}", r"`\1`", t)
    t = re.sub(r"\\emph\{([^}]*)\}", r"*\1*", t)
    t = re.sub(r"\\textsc\{qed\}", "QED", t)
    t = t.replace("~", "\u00a0").replace("``", "\u201c").replace("''", "\u201d")
    t = t.replace("---", "\u2014").replace("--", "\u2013")
    return t


def convert(src: str) -> str:
    src = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith("%"))
    # number equations in order
    eqnum: dict[str, int] = {}
    n = 0
    for m in re.finditer(r"\\begin\{equation\}(.*?)\\end\{equation\}", src, re.S):
        n += 1
        lab = re.search(r"\\label\{([^}]*)\}", m.group(1))
        if lab:
            eqnum[lab.group(1)] = n

    counter = iter(range(1, 1000))

    def eq(m):
        body = re.sub(r"\\label\{[^}]*\}", "", m.group(1)).strip()
        k = next(counter)
        return f"\n\n::: {{.equation n={k}}}\n$$\n{body}\n$$\n:::\n\n"

    src = re.sub(r"\\begin\{equation\}(.*?)\\end\{equation\}", eq, src, flags=re.S)
    # a display's trailing punctuation goes inside it, so a narrow screen cannot strand it on a line
    src = re.sub(r"\\\[(.*?)\\\]\s*([.,;])", lambda m: f"\\[{m.group(1).rstrip()}{m.group(2)}\\]", src, flags=re.S)
    src = re.sub(r"\\\[(.*?)\\\]", lambda m: f"\n\n$$\n{m.group(1).strip()}\n$$\n\n", src, flags=re.S)

    out: list[str] = []
    i = 0
    open_step = False   # inside a step div
    open_pf = False

    def close_step():
        nonlocal open_step, open_pf
        if open_pf:
            out.append("\n:::\n")
            open_pf = False
        if open_step:
            out.append("\n::::\n")
            open_step = False

    buf = []

    def flush():
        if buf:
            out.append(inline("".join(buf), eqnum))
            buf.clear()

    while i < len(src):
        if src.startswith("\\nodehead", i):
            flush()
            j = i + len("\\nodehead")
            args = []
            for _ in range(4):
                while src[j] in " \n":
                    j += 1
                a, j = braced(src, j)
                args.append(a)
            nid, title, status, deps = args
            out.append(f"\n::: {{.nodehead id=\"{nid}\" status=\"{status}\"}}\n"
                       f"[{nid}]{{.node-id}}\n\n# {inline(title, eqnum)}\n\n"
                       f"[Status]{{.key}} [{inline(status, eqnum)}]{{.status}}\n\n"
                       f"[Depends on]{{.key}} {inline(' '.join(deps.split()), eqnum)}\n:::\n\n")
            i = j
        elif src.startswith("\\hyp{", i):
            flush()
            j = i + 4
            name, j = braced(src, j)
            text, j = braced(src, j)
            out.append(f"\n::: {{.hyp name=\"{name}\"}}\n[{name}]{{.hyp-name}} {inline(text, eqnum)}\n:::\n")
            i = j
        elif src.startswith("\\begin{statement}", i):
            flush()
            out.append("\n::: statement\n[Statement.]{.label} ")
            i += len("\\begin{statement}")
        elif src.startswith("\\end{statement}", i):
            flush()
            out.append("\n:::\n")
            i += len("\\end{statement}")
        elif src.startswith("\\begin{remark}", i):
            flush()
            out.append("\n::: remark\n[Remark.]{.label} ")
            i += len("\\begin{remark}")
        elif src.startswith("\\end{remark}", i):
            flush()
            out.append("\n:::\n")
            i += len("\\end{remark}")
        elif src.startswith("\\begin{proof}", i):
            flush()
            out.append("\n::::: proof\n[Proof.]{.label}\n")
            i += len("\\begin{proof}")
        elif src.startswith("\\end{proof}", i):
            flush()
            close_step()
            out.append("\n:::::\n")
            i += len("\\end{proof}")
        elif src.startswith("\\step{", i) or src.startswith("\\qedstep{", i):
            flush()
            close_step()
            if src.startswith("\\qedstep", i):
                lvl, j = braced(src, i + len("\\qedstep"))
                num = "QED"
            else:
                lvl, j = braced(src, i + len("\\step"))
                num, j = braced(src, j)
            out.append(f"\n:::: {{.step level={lvl}}}\n[⟨{lvl}⟩{num}.]{{.tag}} ")
            open_step = True
            i = j
        elif src.startswith("\\pf", i) and not src[i + 3:i + 4].isalpha():
            flush()
            out.append("\n\n::: pf\n[Proof:]{.label} ")
            open_pf = True
            i += 3
        else:
            buf.append(src[i])
            i += 1
    flush()
    close_step()
    md = "".join(out)
    md = re.sub(r"\n{3,}", "\n\n", md)
    # inline maths keeps the punctuation that follows it on the same line
    md = re.sub(r"(?<![$\\])\$(?!\$)([^$\n]+?)\$([.,;:])", r"[$\1$\2]{.nobr}", md)
    return md


def main():
    path = Path(sys.argv[1])
    macros = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("nodes/macros.tex")
    sys.stdout.write(math_macros(macros) + "\n\n" + convert(path.read_text()))


if __name__ == "__main__":
    main()
