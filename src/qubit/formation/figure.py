"""Where do equal-formation chords lie for two product rays of overlap 3/5?
Command from the repository root: bin/light -- .venv/bin/python -B src/qubit/formation/figure.py
"""
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "design/figures"))
import roofsfig as rf


def main():
    rf.use()
    rf.plt.rcParams["svg.hashsalt"] = "qb-formation-chords"
    fig, (side, end) = rf.plt.subplots(1, 2, figsize=(rf.width("column"), 2.45))
    fig.subplots_adjust(left=.04, right=.95, top=.87, bottom=.08, wspace=.28)
    angle = np.linspace(0, 2*np.pi, 721)
    b, k = 3/5, 4/5
    root_color, chord_color = rf.cat(1), rf.cat(0)
    for ax in (side, end):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.13, 1.15)
        ax.set_ylim(-1.12, 1.13)
        ax.plot(np.cos(angle), np.sin(angle), color=rf.c("ink_2"), lw=.9)
    side.set_title("A slice through the roots")
    end.set_title("Looking along the chords")
    for x in [-.84, -.64, -.42, -.24, .24, .42, .90]:
        z = np.sqrt(1-x*x)
        side.plot([-z, z], [x, x], color=rf.c("rule"), lw=.72)
    x = .04
    width = np.sqrt(1-x*x)
    side.plot([-width, width], [x, x], color=chord_color, lw=1.5)
    side.plot([-width, width], [x, x], "o", ms=3, color=chord_color)
    side.plot([.22], [x], "o", ms=4, color=rf.c("ink"))
    side.annotate("state", (.22, x), xytext=(3, -9), textcoords="offset points")
    side.plot([-k, k], [b, b], color=root_color, lw=1.55)
    side.plot([-k, k], [b, b], "o", ms=4, color=root_color)
    side.text(0, b+.075, "product chord", ha="center", va="bottom")
    # D²=(x-b)²+k²y² in the projection. Clip each level to the projected ball.
    boundary = rf.plt.Circle((0, 0), 1, transform=end.transData)
    for distance in [.15, .31, b-x, .80, 1.05, 1.32]:
        color = chord_color if distance == b-x else rf.c("ink_2")
        line, = end.plot(distance*np.cos(angle)/k, b+distance*np.sin(angle),
                         color=color, lw=1.5 if distance == b-x else .65)
        line.set_clip_path(boundary)
    end.plot([0], [b], "o", ms=4, color=root_color)
    end.plot([0], [x], "o", ms=4, color=rf.c("ink"))
    for ax, horizontal in ((side, "z"), (end, "y")):
        ax.text(1.05, -.015, horizontal, ha="left", va="center")
        ax.text(-.015, 1.045, "x", ha="right", va="bottom")
    fig.savefig(ROOT/"runs/qubit/qb-formation/chords.svg",
                metadata={"Date": None, "Title": "The product chord and the equal-formation ellipses"})
    rf.plt.close(fig)


if __name__ == "__main__":
    main()
