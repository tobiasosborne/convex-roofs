"""What upper tails are observed under the three perturbations?
Command: bin/light -- .venv/bin/python -B src/al-smoothed/figure.py
"""
import json
import os
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / "scratch/al-smoothed/matplotlib"))
sys.path.insert(0, str(ROOT / "design/figures"))
import roofsfig as rf


def main():
    directory = ROOT / "runs/al-smoothed"
    data = json.loads((directory / "tails.json").read_text())
    rf.use()
    rf.plt.rcParams["svg.hashsalt"] = "al-smoothed-tails"
    fig, axes = rf.plt.subplots(1, 3, figsize=(7.1, 2.65), sharex=True, sharey=True)
    titles = {"rebit": "Rebit cost", "cut": "Rotated cut", "within_support": "Perturbed mean"}
    for ax, (model, title) in zip(axes, titles.items()):
        for i, (sigma, values) in enumerate(data["models"].items()):
            counts = np.asarray(values[model]["geometry_exceedances"])
            valid = counts > 0
            x = np.asarray(data["thresholds"])[valid]
            frequency = counts[valid] / data["draws_per_model_and_scale"]
            ax.plot(x, frequency, marker=["o","s","^"][i], color=rf.cat(i),
                    ms=3, label=f"Scale {sigma}")
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_title(title)
        ax.set_xlabel("Geometric condition")
        ax.spines[["top","right"]].set_visible(False)
    axes[0].set_ylabel("Fraction at or above")
    axes[-1].legend(fontsize=7, loc="upper right", frameon=False)
    fig.tight_layout()
    fig.savefig(directory/"tails.svg", metadata={"Date":None, "Title":"Measured condition tails"})
    rf.plt.close(fig)


if __name__ == "__main__":
    main()
