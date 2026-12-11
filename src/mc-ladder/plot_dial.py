"""How much of the on-site penalty does correlation recover on the house dial?
From the repository root: bin/light -- .venv/bin/python -B src/mc-ladder/plot_dial.py
Reads runs/mc-ladder/examples.json and writes runs/mc-ladder/dial.svg.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "design/figures"))
import roofsfig as rf

rf.use()
rows = json.loads((ROOT / "runs/mc-ladder/examples.json").read_text())["house"]["rows"]
angles = [row["angle_over_pi"] for row in rows]
fig, ax = rf.figure("column", height=2.15)
for values, label, colour, marker in [
    ([row["free"] - rows[0]["cost"] for row in rows], "On-site excess", rf.cat(0), "o"),
    ([row["correlation"] for row in rows], "Correlation", rf.c("accent"), "s"),
]:
    ax.plot(angles, values, color=colour, marker=marker, markersize=4, linewidth=1.1)
    ax.annotate(label, (angles[-1], values[-1]), xytext=(5, 0), textcoords="offset points",
                va="center", color=colour)
ax.set(xlabel="Rotation angle (degrees)", ylabel="Bits per block", ylim=(-.02, .60), xlim=(-.008, .35))
ax.set_xticks(angles, [f"{value * 180:g}" for value in angles])
rf.plt.rcParams["svg.hashsalt"] = "mc-ladder-dial"
fig.savefig(ROOT / "runs/mc-ladder/dial.svg", metadata={"Date": None})
rf.plt.close(fig)
