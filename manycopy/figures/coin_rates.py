"""How fast do repeated blocks of the coin source close the window of sh-rates-2, Statement 1?

Question: for the source that draws |00> or the Bell vector with probability 1/2 each and emits N
pairs in the drawn state, how do the two computable lower bounds on its one-way distillable
entanglement per pair (hashing; Alice's type measurement with no message) approach the mean
entropy 1/2, against the window edge 1/2 - log2(N+1)/N?
Data: runs/sh-rates/check_sh-rates.json, "A_repeated_blocks" (exact spectra and type probabilities).
Command (repository root): bin/light -- .venv/bin/python -B manycopy/figures/coin_rates.py
Writes manycopy/figures/coin-rates.svg.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "design/figures"))
import roofsfig as rf  # noqa: E402

rf.use()
rows = json.loads((ROOT / "runs/sh-rates/check_sh-rates.json").read_text())["A_repeated_blocks"]
N = [r["N"] for r in rows]
hashing = [r["hashing_over_N"] for r in rows]
schur = [r["schur_over_N"] for r in rows]
edge = [r["lower_dim"] for r in rows]
sbar = rows[0]["sbar"]

fig, ax = rf.figure("column", height=1.9)
ax.axhline(sbar, color=rf.c("ink_2"), linewidth=0.8)
ax.annotate("mean entropy", (N[-1], sbar), xytext=(0, 4), textcoords="offset points",
            ha="right", va="bottom", color=rf.c("ink_2"))
keep = [i for i, e in enumerate(edge) if e > 0]
ax.plot([N[i] for i in keep], [edge[i] for i in keep], color=rf.c("ink_2"), linewidth=0.9,
        linestyle=(0, (3, 2)))
ax.annotate("window edge", (N[8], edge[8]), xytext=(8, -8), textcoords="offset points",
            ha="left", va="top", color=rf.c("ink_2"))
for values, text, colour, marker, at, off, ha, va in [
    (hashing, "hashing", rf.cat(0), "o", 3, (4, -9), "left", "top"),
    (schur, "type measurement", rf.c("accent"), "s", 2, (-6, 6), "right", "bottom"),
]:
    ax.plot(N, values, color=colour, marker=marker, markersize=3.5, linewidth=1.1)
    ax.annotate(text, (N[at], values[at]), xytext=off, textcoords="offset points",
                ha=ha, va=va, color=colour)
ax.set_xscale("log", base=2)
ax.set_xticks(N, [str(n) for n in N])
ax.minorticks_off()
ax.set(xlabel="Pairs per block, $N$", ylabel="Ebits per pair", ylim=(0, 0.56))
rf.plt.rcParams["svg.hashsalt"] = "manycopy-coin-rates"
fig.savefig(ROOT / "manycopy/figures/coin-rates.svg", metadata={"Date": None})
rf.plt.close(fig)
