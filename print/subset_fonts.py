"""Subset the house text faces for a single-file page (print/single.mjs).

    .venv/bin/python print/subset_fonts.py CHARS_FILE OUT_DIR FONT.woff2 …

Keeps every character of CHARS_FILE (UTF-8 text: the page) plus printable ASCII and the step-tag
brackets, with every OpenType layout feature (small capitals, ligatures, figures), so the page
sets exactly as with the full face. Writes OUT_DIR/<name>.woff2 and prints one line per face:
name, size before, size after. The maths face is never passed here: its stretchy variants are
reached through its MATH table, not through characters, so it ships whole.
"""
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont


def main(chars_file: str, out_dir: str, *fonts: str) -> None:
    text = Path(chars_file).read_text(encoding="utf-8")
    cps = {ord(c) for c in text} | set(range(0x20, 0x7F)) | {0xA0, 0x202F, 0x27E8, 0x27E9, 0x2013, 0x2014,
                                                             0x2018, 0x2019, 0x201C, 0x201D, 0x2026, 0xAD}
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for f in fonts:
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["*"]
        opts.name_IDs = ["*"]
        opts.name_languages = ["*"]
        opts.notdef_outline = True
        opts.hinting = False
        opts.desubroutinize = True
        font = TTFont(f)
        s = subset.Subsetter(opts)
        s.populate(unicodes=sorted(cps))
        s.subset(font)
        dest = out / Path(f).name
        font.flavor = "woff2"
        font.save(dest)
        print(f"{Path(f).name}\t{Path(f).stat().st_size}\t{dest.stat().st_size}")


if __name__ == "__main__":
    main(*sys.argv[1:])
