"""The two figures of the native-format fixture (print/test/fixtures/native/fixture.md).

Question: none; these are test pictures for the typesetting pipeline, drawn exactly from two
formulas (no data): the cost f(θ) = cos 3θ on the circle, and a state m = 0.35 + 0.2i inside the
disc with the chord through it between the circle points at angles 0.4 and 0.4 + 2.3.
Command:  .venv/bin/python print/test/fixtures/native/make_figures.py
Writes:   print/test/fixtures/native/figures/{cost,chord}.svg
Colours are house tokens only (the renderer maps them to CSS custom properties).
"""
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "design" / "figures"))
import roofsfig as rf  # noqa: E402

rf.use("series")
ink, ink2, ink3, acc = rf.c("ink"), rf.c("ink_2"), rf.c("ink_3"), rf.c("accent")
out = HERE / "figures"

# Fig. 1: the cost cos 3θ against θ
fig, ax = rf.figure("working", height=1.9)
th = np.linspace(0, 2 * np.pi, 721)
ax.plot(th, np.cos(3 * th), color=ink, lw=1.4)
ax.axhline(0, color=ink3, lw=0.6)
ax.set_xlim(0, 2 * np.pi)
ax.set_xticks([0, np.pi, 2 * np.pi], ["0", r"$\pi$", r"$2\pi$"])
ax.set_yticks([-1, 0, 1])
ax.set_xlabel(r"$\theta$", color=ink2)
ax.annotate(r"$f(\theta) = \cos 3\theta$", (2 * np.pi / 3, 1), xytext=(0, 5), textcoords="offset points",
            color=ink2, va="bottom", ha="center")
ax.set_ylim(-1.12, 1.45)
rf.save(fig, out / "cost", formats=("svg",))

# Fig. 2: the disc, a state and the chord through it
fig, ax = rf.figure("half", height=2.2)
ax.set_aspect("equal")
ax.plot(np.cos(th), np.sin(th), color=ink, lw=1.0)
a, b = 0.4, 0.4 + 2.3
pa, pb = np.exp(1j * a), np.exp(1j * b)
ax.plot([pa.real, pb.real], [pa.imag, pb.imag], color=acc, lw=1.4)
ax.plot([pa.real, pb.real], [pa.imag, pb.imag], "o", color=acc, ms=3.5)
t = 0.45
m = (1 - t) * pa + t * pb
ax.plot([m.real], [m.imag], "o", color=ink, ms=3)
ax.annotate(r"$m$", (m.real, m.imag), xytext=(-4, -9), textcoords="offset points", color=ink2)
ax.set_xlim(-1.15, 1.15)
ax.set_ylim(-1.15, 1.15)
ax.axis("off")
rf.save(fig, out / "chord", formats=("svg",))
print("wrote", *(p.name for p in sorted(out.glob("*.svg"))))
