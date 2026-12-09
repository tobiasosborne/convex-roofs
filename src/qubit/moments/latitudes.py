"""Where on the sphere would the four-copy list put its mass and third moments?
Command from the repository root: bin/light -- .venv/bin/python -B src/qubit/moments/latitudes.py
"""
import json
import sys
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "design/figures"))
import roofsfig as rf


def main():
    directory = ROOT / "runs/qubit/qb-moments"
    moments = json.loads((directory / "exact.json").read_text())["tura"]["moments_wk_zj"]
    height = np.sqrt(float(sp.Rational(moments["0"][2])))
    w3, w3z = (float(sp.sympify(v)) for v in moments["3"])
    radius = np.sqrt(1-height**2)
    rf.use()
    rf.plt.rcParams["svg.hashsalt"] = "qb-moments-latitudes"
    fig, (sphere, disk) = rf.plt.subplots(1, 2, figsize=(rf.width("column"), 2.05))
    fig.subplots_adjust(left=0.02, right=0.97, bottom=0.05, top=0.86, wspace=0.25)
    angle = np.linspace(0, 2*np.pi, 241)
    for ax in (sphere, disk):
        ax.set_aspect("equal")
        ax.axis("off")
    sphere.set_xlim(-1.22, 1.22)
    sphere.set_ylim(-1.12, 1.2)
    sphere.plot(np.cos(angle), np.sin(angle), color=rf.c("ink_2"), lw=0.9)
    sphere.plot([-1, 1], [0, 0], color=rf.c("rule"), lw=0.65)
    sphere.text(1.05, 0, "z", va="center")
    sphere.text(0, 1.05, "x", ha="center")
    sphere.set_title("Two required latitudes", loc="center")
    disk.set_xlim(-1.13, 1.00)
    disk.set_ylim(-0.94, 0.94)
    disk.fill(radius**3*np.cos(angle), radius**3*np.sin(angle), color=rf.c("rule"), alpha=0.35)
    disk.plot(radius**3*np.cos(angle), radius**3*np.sin(angle), color=rf.c("ink_2"), lw=0.9)
    disk.plot([-radius**3, radius**3], [0, 0], color=rf.c("rule"), lw=0.65)
    disk.set_title("Allowed averages of w³", loc="center")
    for sign, name, color, marker in ((1, "North", rf.cat(0), "o"), (-1, "South", rf.cat(1), "D")):
        sphere.plot([sign*height]*2, [-radius, radius], color=color, lw=2)
        sphere.text(sign*height, -1.02, name, ha="center", va="top")
        mean = w3 + sign*w3z/height
        disk.plot(mean, 0, marker=marker, ms=4, color=color)
        disk.annotate(name, (mean, 0), xytext=(3 if sign > 0 else -2, 10),
                      textcoords="offset points", ha="left" if sign > 0 else "right",
                      va="bottom", color=rf.c("ink"))
    fig.savefig(directory / "latitudes.svg", metadata={
        "Date": None, "Title": "Two compulsory latitudes and an impossible third moment"})
    rf.plt.close(fig)


if __name__ == "__main__":
    main()
