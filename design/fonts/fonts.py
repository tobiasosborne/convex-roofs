#!/usr/bin/env python3
"""Assemble the free font tier of the design package: copy or download each face, keep its
licence beside it, and make WOFF2 files for the web.

Question: which font files does the package ship, from where, under which licence?

Command (from the repo root; needs network only for faces not in TeX Live):
    .venv/bin/python design/fonts/fonts.py          # fetch missing faces, rebuild web/*.woff2
    .venv/bin/python design/fonts/fonts.py --check  # verify every listed file exists with its licence
Only faces under the SIL Open Font License or the GUST Font License are listed. The owner's
proprietary faces are never copied here; the LaTeX class finds them on the system (`house`).
"""
from __future__ import annotations

import argparse
import gzip
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
WEB = HERE / "web"
TL = Path("/usr/share/texlive/texmf-dist/fonts/opentype")
TL2 = Path("/usr/share/texmf/fonts/opentype")
UA = "Mozilla/5.0 (X11; Linux x86_64) font-fetch"
GH = "https://raw.githubusercontent.com"
GUST_URL = "https://www.gust.org.pl/projects/e-foundry/licenses/GUST-FONT-LICENSE.txt"

# family dir -> (licence file name, licence source, [(file, source), ...])
FAMILIES = {
    "newcomputermodern": ("GUST-FONT-LICENSE.txt", GUST_URL, [
        (f, TL / "public/newcomputermodern" / f) for f in [
            "NewCM10-Book.otf", "NewCM10-BookItalic.otf", "NewCM10-Bold.otf", "NewCM10-BoldItalic.otf",
            "NewCMMath-Book.otf", "NewCMMono10-Book.otf", "NewCMMono10-BookItalic.otf", "NewCMMono10-Bold.otf"]]),
    "librefranklin": ("OFL.txt", Path("/usr/share/texlive/texmf-dist/doc/fonts/librefranklin/OFL.txt.gz"), [
        (f, TL / "impallari/librefranklin" / f) for f in [
            "LibreFranklin-Regular.otf", "LibreFranklin-Italic.otf", "LibreFranklin-Medium.otf",
            "LibreFranklin-SemiBold.otf", "LibreFranklin-SemiBoldItalic.otf"]]),
    "texgyreschola": ("GUST-FONT-LICENSE.txt", GUST_URL, [
        (f, TL2 / "public/tex-gyre" / f) for f in [
            "texgyreschola-regular.otf", "texgyreschola-italic.otf", "texgyreschola-bold.otf",
            "texgyreschola-bolditalic.otf"]] + [("texgyreschola-math.otf", TL2 / "public/tex-gyre-math/texgyreschola-math.otf")]),
    "leaguespartan": ("OFL.txt", f"{GH}/theleagueof/league-spartan/master/OFL.txt", [
        (f, f"{GH}/theleagueof/league-spartan/master/fonts/otf/{f}") for f in [
            "LeagueSpartan-Regular.otf", "LeagueSpartan-Medium.otf", "LeagueSpartan-SemiBold.otf",
            "LeagueSpartan-Bold.otf"]]),
    "courierprime": ("OFL.txt", f"{GH}/google/fonts/main/ofl/courierprime/OFL.txt", [
        (f, f"{GH}/google/fonts/main/ofl/courierprime/{f}") for f in [
            "CourierPrime-Regular.ttf", "CourierPrime-Italic.ttf", "CourierPrime-Bold.ttf"]]),
    "baskervillef": ("OFL.txt", None, [
        (f, TL / "public/baskervillef" / f) for f in [
            "BaskervilleF-Regular.otf", "BaskervilleF-Italic.otf", "BaskervilleF-Bold.otf",
            "BaskervilleF-BoldItalic.otf"]]),
    "stixtwo": ("OFL.txt", f"{GH}/stipub/stixfonts/master/OFL.txt", [
        ("STIXTwoMath-Regular.otf", TL / "public/stix2-otf/STIXTwoMath-Regular.otf")]),
    "newscycle": ("OFL.txt", f"{GH}/google/fonts/main/ofl/newscycle/OFL.txt", [
        (f, f"{GH}/google/fonts/main/ofl/newscycle/{f}") for f in ["NewsCycle-Regular.ttf", "NewsCycle-Bold.ttf"]]),
    "ibmplexmono": ("OFL.txt", Path("/usr/share/texlive/texmf-dist/doc/fonts/plex/LICENSE.txt.gz"), [
        (f, TL / "ibm/plex" / f) for f in ["IBMPlexMono-Regular.otf", "IBMPlexMono-Italic.otf", "IBMPlexMono-SemiBold.otf"]]),
}



def fetch(src, dst: Path) -> None:
    if isinstance(src, Path):
        if src.suffix == ".gz":
            dst.write_bytes(gzip.decompress(src.read_bytes()))
        else:
            shutil.copy2(src, dst)
        return
    subprocess.run(["curl", "-sSLf", "-A", UA, "-o", str(dst), src], check=True)
    time.sleep(3)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    missing = []
    for fam, (licname, licsrc, files) in FAMILIES.items():
        d = HERE / fam
        lic = d / licname
        if a.check:
            if not lic.exists():
                missing.append(str(lic))
            missing += [str(d / f) for f, _ in files if not (d / f).exists()]
            continue
        d.mkdir(exist_ok=True)
        if not lic.exists():
            if licsrc is None:  # BaskervilleF: OFL text from the Libre Baskerville upstream
                licsrc = f"{GH}/google/fonts/main/ofl/librebaskerville/OFL.txt"
            fetch(licsrc, lic)
        for f, src in files:
            if not (d / f).exists():
                fetch(src, d / f)
    if a.check:
        for m in missing:
            print("missing:", m)
        print("fonts check", "FAILED" if missing else "ok")
        return 1 if missing else 0
    WEB.mkdir(exist_ok=True)
    for fam, (_, _, files) in FAMILIES.items():
        for f, _ in files:
            src = HERE / fam / f
            out = WEB / (src.stem + ".woff2")
            if out.exists() and out.stat().st_mtime > src.stat().st_mtime:
                continue
            # Whole-font conversion to WOFF2, no subsetting: OFL faces with a Reserved Font Name
            # may not be modified under the same name, and a subset is a modification.
            from fontTools.ttLib import TTFont
            ft = TTFont(str(src))
            ft.flavor = "woff2"
            ft.save(str(out))
            print("woff2", out.name, out.stat().st_size // 1024, "KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
