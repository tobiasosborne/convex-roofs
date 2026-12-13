"""Every table row of a document is in its PDF: the text of each row of the HTML is looked for in
the text of the PDF, so that a row the paginator loses at a page turn (as it once did in the
compact tables of al-fast and al-race) cannot pass silently.

    .venv/bin/python print/check/table_rows.py [--html-dir DIR] [--all-tables] PDF...

The HTML of print/out/<doc>.pdf is <html-dir>/<doc>.html (default print/build/print). By default
only documents with a compact table (`<div class="compact-table">`) are checked, every table in
them; --all-tables checks every table of every PDF given. Documents without one are skipped.

A row is what the reader sees as one line of a table in print: in a compact table each source
row becomes a group (print/paginate.js, prepare): its question row (the first column's label and
cell) and one row per other column (the label and the answer); in any other table a row is its
cells. Each row is the text of its cells, in order, with maths as a wildcard (MathML in the PDF
text is not the TeX), case, white space, hyphens and invisible characters ignored. The row must
occur in the PDF text (pdftotext -raw, which follows the drawing order) as often as the HTML has
it. A row with fewer than three characters of text outside maths is not distinctive and is not
counted (the summary says how many).

Exit status 1 if a row is missing.
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
import unicodedata
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INVISIBLE = re.compile("[\\s­​-‍⁠-⁤﻿\\-‐‑]+")


# print adds the page of a cross-reference after it, "rb-closed (p. 64)" (print.css): dropped on
# both sides, as is any "(p. 12)" the source writes
PAGE_REF = re.compile(r"\(pp?\.[0-9]+(?:[–-][0-9]+)?\)")


def norm(s: str) -> str:
    return PAGE_REF.sub("", INVISIBLE.sub("", unicodedata.normalize("NFKC", s)).lower())


class _Tables(HTMLParser):
    """Tables of an HTML page: each a dict {compact, head: [cells], rows: [[cells]], spans}; a cell
    is a list of pieces ('t', text) or ('m', maths text)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tables: list[dict] = []
        self.stack: list[dict] = []       # open tables
        self.compact_depth: list[int] = []  # depths of open div.compact-table
        self.depth = 0                    # of open divs
        self.cell: list | None = None
        self.math = 0
        self.skip = 0                     # inside <annotation>
        self.section = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "div":
            self.depth += 1
        cls = (a.get("class") or "").split()
        if tag == "section" and "node" in cls:
            self.section = a.get("id")
        if tag == "div" and "compact-table" in cls:
            self.compact_depth.append(self.depth)
        if tag == "table":
            t = {"compact": bool(self.compact_depth), "head": [], "rows": [], "spans": False,
                 "foot": False, "section": self.section, "part": None}
            self.stack.append(t)
            self.tables.append(t)
        elif self.stack:
            t = self.stack[-1]
            if tag in ("thead", "tbody", "tfoot"):
                t["part"] = tag
                t["foot"] |= tag == "tfoot"
            elif tag == "tr" and self.math == 0:
                t.setdefault("cur", [])
                t["cur"] = []
                (t["head"] if t["part"] == "thead" else t["rows"]).append(t["cur"])
            elif tag in ("td", "th") and self.math == 0:
                if "colspan" in a or "rowspan" in a:
                    t["spans"] = True
                if "cur" not in t:      # a row outside thead/tbody
                    t["cur"] = []
                    t["rows"].append(t["cur"])
                self.cell = []
                t["cur"].append(self.cell)
        if tag == "math":
            self.math += 1
            if self.cell is not None:
                self.cell.append(["m", ""])
        if tag == "annotation":
            self.skip += 1

    def handle_endtag(self, tag):
        if tag == "div":
            if self.compact_depth and self.compact_depth[-1] == self.depth:
                self.compact_depth.pop()
            self.depth -= 1
        if tag == "annotation":
            self.skip -= 1
        elif tag == "math":
            self.math -= 1
        elif tag in ("td", "th") and self.math == 0:
            self.cell = None
        elif tag == "table" and self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self.cell is None or self.skip:
            return
        if self.math:
            self.cell[-1][1] += data
        elif self.cell and self.cell[-1][0] == "t":
            self.cell[-1][1] += data
        else:
            self.cell.append(["t", data])


def printed_rows(t: dict) -> list[list]:
    """The rows of one table as print shows them: lists of cells."""
    head = t["head"][0] if len(t["head"]) == 1 else None
    rows = t["rows"]
    if (t["compact"] and head and len(head) >= 2 and rows and not t["foot"] and not t["spans"]
            and all(len(r) == len(head) for r in rows)):
        out = []
        for r in rows:
            out.extend([head[i], r[i]] for i in range(len(head)))
        return out
    return [r for r in t["head"] + rows if r]


def pieces(cells: list) -> list[tuple[str, str]]:
    """A printed row as pieces: ('t', normalised text) or ('m', normalised maths text)."""
    out = []
    for cell in cells:
        for kind, text in cell:
            n = norm(text)
            if n or kind == "m":
                out.append((kind, n))
    return out


def count(ps: list[tuple[str, str]], text: str) -> int:
    """How often the row occurs in text: at each place of its longest literal piece (the anchor),
    the whole row is tried in a window around it; maths matches any short stretch."""
    k = max((i for i, p in enumerate(ps) if p[0] == "t"), key=lambda i: len(ps[i][1]))
    width = lambda p: len(p[1]) if p[0] == "t" else 2 * len(p[1]) + 8  # noqa: E731
    pre, post = sum(width(p) for p in ps[:k]), sum(width(p) for p in ps[k + 1:])
    rx = re.compile("".join(re.escape(t) if kind == "t" else ".{0,%d}?" % (2 * len(t) + 8) for kind, t in ps))
    anchor, n, i = ps[k][1], 0, text.find(ps[k][1])
    while i >= 0:
        window = text[max(0, i - pre):i + len(anchor) + post]
        if rx.search(window):
            n += 1
        i = text.find(anchor, i + 1)
    return n


def row_text(cells: list) -> str:
    return " | ".join("".join(t if k == "t" else f"${t.strip()}$" for k, t in c).strip() for c in cells)


def pdf_text(pdf: Path) -> str:
    raw = subprocess.check_output(["pdftotext", "-raw", str(pdf), "-"]).decode()
    return norm(raw)


def check(pdf: Path, html: Path, all_tables: bool) -> tuple[list[str], dict] | None:
    p = _Tables()
    p.feed(html.read_text(encoding="utf-8"))
    tables = p.tables
    if not all_tables and not any(t["compact"] for t in tables):
        return None
    text = pdf_text(pdf)
    want: Counter = Counter()
    rows: dict[tuple, list] = {}
    where: dict[tuple, str] = {}
    weak = 0
    for t in tables:
        for cells in printed_rows(t):
            ps = pieces(cells)
            if sum(len(x) for kind, x in ps if kind == "t") < 3:
                weak += 1
                continue
            key = tuple(ps)
            want[key] += 1
            where.setdefault(key, f"{t['section'] or ''}: {row_text(cells)[:110]}")
    lost = []
    for key, n in want.items():
        found = count(list(key), text)
        if found < n:
            lost.append(f"{pdf.name}: row not in the PDF text ({found} of {n}): {where[key]}")
    return lost, {"tables": len(tables), "compact": sum(t["compact"] for t in tables),
                  "rows": sum(want.values()), "weak": weak}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("pdfs", nargs="+", type=Path)
    ap.add_argument("--html-dir", type=Path, default=ROOT / "print/build/print")
    ap.add_argument("--all-tables", action="store_true")
    a = ap.parse_args(argv)
    bad, checked = [], 0
    for pdf in a.pdfs:
        html = a.html_dir / (pdf.stem + ".html")
        if not html.exists():
            print(f"{pdf.name}: no HTML {html}", file=sys.stderr)
            bad.append(pdf.name)
            continue
        r = check(pdf, html, a.all_tables)
        if r is None:
            continue
        lost, s = r
        checked += 1
        short = f", {s['weak']} too short to tell" if s["weak"] else ""
        print(f"{pdf.name}: {s['tables']} tables ({s['compact']} compact), {s['rows']} rows looked for"
              f"{short}: {len(lost) or 'none'} missing")
        for line in lost:
            print("  ✗ " + line)
        bad.extend(lost)
    print(f"table rows: {checked} document(s) checked, {len(bad)} row(s) missing")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
