"""Where does two-copy binding start in the laboratory, and how sure are we of its size?

Question: for the antisymmetric (Werner) state of two d-level systems, with the Renyi entropy of
order p as the cost, plot the proved interval for the two-copy binding b_2 = 1 - m_2/2 against p:
its lower end is the closed-form cost of an explicit vector (product or trial vector), its upper
end 1 - L/2 with L a proved lower bound on m_2. Both ends are proved only at the sampled orders,
which are marked; lines and band edges merely join them. Lower ends for d = 3, 4, 6, 8; band: the
whole interval for d = 3 and d = 8.
Data: runs/mc-renyi/twocopy_d<d>.json, fields rows[].p, b2_lo, b2_hi (finite p only).
Command (repository root): bin/light -- .venv/bin/python -B manycopy/figures/lab_binding.py
Writes manycopy/figures/lab-binding.svg.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "design/figures"))
import roofsfig as rf  # noqa: E402

rf.use()
fig, ax = rf.figure("column", height=2.0)
for i, d in enumerate([3, 4, 6, 8]):
    data = json.loads((ROOT / f"runs/mc-renyi/twocopy_d{d}.json").read_text())
    rows = sorted((r for r in data["rows"] if r["p"] != "inf" and 1 <= r["p"] <= 6),
                  key=lambda r: r["p"])
    p = [r["p"] for r in rows]
    lo = [r["b2_lo"] for r in rows]
    hi = [r["b2_hi"] for r in rows]
    colour = rf.cat(i)
    if d in (3, 8):
        ax.fill_between(p, lo, hi, color=colour, alpha=0.16, linewidth=0)
        ax.plot(p, hi, linestyle="none", marker="o", markersize=1.4, color=colour, alpha=0.7)
    ax.plot(p, lo, color=colour, linewidth=1.0, marker="o", markersize=1.6)
    ax.annotate(f"$d={d}$", (p[-1], lo[-1]), xytext=(3, 0), textcoords="offset points",
                ha="left", va="center", color=colour)
ax.set(xlabel="Rényi order $p$", ylabel="Binding $b_2$, bits per site", xlim=(1, 6.55),
       ylim=(0, 0.4))
rf.plt.rcParams["svg.hashsalt"] = "manycopy-lab-binding"
fig.savefig(ROOT / "manycopy/figures/lab-binding.svg", metadata={"Date": None})
rf.plt.close(fig)
