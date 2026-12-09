"""Check the PDF text at every page turn, allowing rewrapping and hyphenation."""
import re
import subprocess
import sys
import unicodedata
from pathlib import Path


def body_lines(page, number):
    lines = [line.strip() for line in page.splitlines() if line.strip()]
    if number == 1 and lines and lines[-1] == "1":
        lines.pop()
    elif number > 1 and lines and re.search(rf"^(?:{number}(?:\s|$))|(?:\s{number}$)", lines[0]):
        lines.pop(0)
    return lines


def joined(lines):
    text = unicodedata.normalize("NFKC", "\n".join(lines))
    text = re.sub(r"(?<=\w)[‐\u00ad-]\n(?=\w)", "", text)
    return "".join(text.split())


def repeated_tail(left, right):
    head = joined(right)
    for i in range(len(left)):
        tail = joined(left[i:])
        # An isolated glyph, folio, or generic step label can legitimately recur.
        whole_line = right and tail == joined(right[:1]) and len(tail) > 1
        if (len(tail) >= 12 or whole_line) and head.startswith(tail):
            return " ".join(left[i:])[:130]
    return None


def scan(file):
    raw = subprocess.check_output(["pdftotext", "-layout", str(file), "-"]).decode()
    pages = raw.split("\f")
    if pages and not pages[-1].strip():
        pages.pop()
    bodies = [body_lines(page, n) for n, page in enumerate(pages, 1)]
    faults = []
    for n, (left, right) in enumerate(zip(bodies, bodies[1:]), 1):
        repeat = repeated_tail(left, right)
        if repeat:
            faults.append(f"{file.name}, pp. {n}–{n+1}: repeated page text: {repeat}")
    return len(pages), faults


if __name__ == "__main__":
    total = 0
    faults = []
    for argument in sys.argv[1:]:
        count, findings = scan(Path(argument))
        total += count
        faults.extend(findings)
    print(f"PDF text: {total} pages, {len(faults)} repeated page boundaries")
    for finding in faults:
        print(finding)
    sys.exit(bool(faults) or not total)
