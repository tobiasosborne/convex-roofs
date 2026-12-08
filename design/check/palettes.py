#!/usr/bin/env python3
"""Check the data palettes of every direction.

Question: can each hue be told apart, by people with colour-vision deficiency too, and do the
ramps read as ordered?

Command (from the repo root):
    .venv/bin/python design/check/palettes.py
Checks, per direction and mode:
  * categorical, the same rule as the dataviz validator (scripts/validate_palette.js of the dataviz
    skill): under normal vision every pair at least 0.08 apart in OKLab; under simulated protanopia
    and deuteranopia (Machado et al. 2009, severity 1.0) every *adjacent* pair at least 0.06 apart
    (slots 1–2, 2–3, 3–4: the order in which series are drawn); contrast at least 3:1 against the
    paper (WCAG 1.4.11, non-text). Non-adjacent pairs and tritanopia are printed for information:
    where they are close, the two hues must never be told apart by colour alone (DESIGN §3);
  * sequential: OKLab lightness strictly decreasing from first to last step;
  * diverging: lightness rises to the middle step and falls after it, and the two arms differ by
    at most 0.06 in lightness at mirrored steps.
Exit status 1 if any check fails. The figures also carry direct labels, so hue is never the only cue.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parents[1] / "tokens" / "out"

MACHADO = {  # Machado, Oliveira & Fernandes 2009, severity 1.0, linear RGB
    "protan": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
    "deutan": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
    "tritan": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]],
}


def lin(hexc: str) -> np.ndarray:
    c = np.array([int(hexc[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def oklab(rgb: np.ndarray) -> np.ndarray:
    m1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929], [0.2119034982, 0.6806995451, 0.1073969566],
                   [0.0883024619, 0.2817188376, 0.6299787005]])
    m2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468], [1.9779984951, -2.4285922050, 0.4505937099],
                   [0.0259040371, 0.7827717662, -0.8086757660]])
    return m2 @ np.cbrt(m1 @ np.clip(rgb, 0, 1))


def lum(hexc: str) -> float:
    return float(np.dot([0.2126, 0.7152, 0.0722], lin(hexc)))


def contrast(a: str, b: str) -> float:
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main() -> int:
    fails = []
    for d in sorted(p.name for p in OUT.iterdir() if p.is_dir()):
        T = json.loads((OUT / d / "tokens.json").read_text())
        for mode in ("light", "dark"):
            pal = T["data"]["categorical"][mode]
            paper = T["color"][mode]["paper"]
            for h in pal:
                if contrast(h, paper) < 3:
                    fails.append(f"{d}/{mode}: {h} contrast {contrast(h, paper):.2f} < 3 on {paper}")
            notes = []
            for vision in ("normal", *MACHADO):
                labs = [oklab(lin(h) if vision == "normal" else np.array(MACHADO[vision]) @ lin(h)) for h in pal]
                pairs = {(i, j): float(np.linalg.norm(labs[i] - labs[j])) for i, j in itertools.combinations(range(len(pal)), 2)}
                if vision == "normal":
                    worst = min(pairs.values())
                    if worst < 0.08:
                        fails.append(f"{d}/{mode}: normal-vision ΔE_ok {worst:.3f} < 0.08")
                elif vision in ("protan", "deutan"):
                    adj = min(v for (i, j), v in pairs.items() if j == i + 1)
                    if adj < 0.06:
                        fails.append(f"{d}/{mode}: adjacent ΔE_ok {adj:.3f} < 0.06 under {vision}")
                close = [f"{i + 1}–{j + 1}" for (i, j), v in pairs.items() if v < 0.06]
                if close:
                    notes.append(f"{vision}: slots {', '.join(close)} close")
            print(f"{d:8s} {mode:5s} categorical: " + ("; ".join(notes) if notes else "all pairs apart"))
        seq = [oklab(lin(h))[0] for h in T["data"]["sequential"]]
        if not all(a > b for a, b in zip(seq, seq[1:])):
            fails.append(f"{d}: sequential lightness not decreasing: {np.round(seq, 3)}")
        div = [oklab(lin(h))[0] for h in T["data"]["diverging"]]
        mid = len(div) // 2
        if not (all(a < b for a, b in zip(div[:mid], div[1:mid + 1])) and all(a > b for a, b in zip(div[mid:], div[mid + 1:]))):
            fails.append(f"{d}: diverging lightness not peaked at the middle: {np.round(div, 3)}")
        asym = max(abs(div[i] - div[-1 - i]) for i in range(mid))
        if asym > 0.06:
            fails.append(f"{d}: diverging arms differ by {asym:.3f} in lightness")
    for f in fails:
        print("FAIL", f)
    print("palettes check", "FAILED" if fails else "ok")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
