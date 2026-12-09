"""Data for the rebit figures, interactive pages and film (wave 4).

Question: for each of the five costs, the tiling of the disc (every chord and flat polygon as its
corner angles), the sampled space curve, and for chosen states (m = 0.35+0.2i, m = 0 and a few
more) the optimal ensemble, the witness y = a + Re(conj(b) e^{iθ}), e = min(f - y) and the curve
t = f - y - e ≥ 0 on the circle (zero exactly at the atoms); for polynomial costs also t̂ and q
with t = |q(e^{iθ})|².

Command (repo root): bin/light -- .venv/bin/python src/rebit/run_pictures.py
Writes runs/rebit/core/pictures/<cost>.json (one file per cost; keys documented in "about").
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rebit                       # noqa: E402
from run_table import commit       # noqa: E402

OUT = ROOT / "runs" / "rebit" / "core" / "pictures"
STATES = [0.35 + 0.2j, 0j, -0.5 + 0.1j, 0.6j, 0.8 + 0.1j]
N_CURVE, N_TILE, N_WIT = 720, 720, 720


def cplx(z):
    return [float(np.real(z)), float(np.imag(z))]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for key in rebit.KEYS:
        cost = rebit.get_cost(key)
        th, f = rebit.curve(key, N_CURVE)
        T = rebit.tiling(key, N=N_TILE)
        states = []
        for m in STATES:
            s = rebit.solve(key, m)
            w = rebit.witness(key, m, n=N_WIT)
            st = {"m": cplx(m), "roof": s["value"], "err_est": s["err_est"],
                  "atoms": [[float(a), float(p)] for a, p in zip(s["angles"], s["weights"])],
                  "witness": {"a": float(w["a"]), "b": cplx(w["b"]), "e": float(w["e"])},
                  "t_on_circle": [float(x) for x in w["t"]],
                  "t_at_atoms": [float(x) for x in
                                 cost.f(s["angles"]) - w["a"] - w["b"].real * np.cos(s["angles"])
                                 - w["b"].imag * np.sin(s["angles"]) - w["e"]],
                  "by_method": {k: r.upper for k, r in s["by_method"].items()}}
            if "q" in w:
                st["t_hat"] = [cplx(z) for z in w["t_hat"]]
                st["q"] = [cplx(z) for z in w["q"]]
                qv = np.exp(1j * np.multiply.outer(w["theta"], np.arange(len(w["q"])))) @ w["q"]
                st["max_abs_t_minus_q2"] = float(np.max(np.abs(np.abs(qv) ** 2 - w["t"])))
            states.append(st)
        doc = {
            "about": {
                "question": "tiling, curve and chosen states for the rebit roof of one cost",
                "command": "bin/light -- .venv/bin/python src/rebit/run_pictures.py",
                "commit": commit(),
                "conventions": "explore/rebit/rebit.md §1: m = z + i x, P(θ) = (I + cos θ Z + "
                               "sin θ X)/2, f̂_ℓ = (1/2π)∫ f e^{-iℓθ}; witness y(θ) = a + "
                               "Re(conj(b) e^{iθ}); t = f - y - e ≥ 0; |q(e^{iθ})|² = t, "
                               "q(w) = Σ q_j w^j; complex numbers as [re, im]; angles in rad",
                "keys": "curve.theta/f: the sampled curve; tiling.faces[].corners: flat polygons "
                        "(exact corners, refined=True when Newton converged); tiling.chords: "
                        "[θ, θ', refined] (θ a sample angle, θ' its exact partner); "
                        "states[]: m, roof, atoms [[θ, p]], witness, t_on_circle at "
                        "theta = 2πi/N_WIT",
                "N_curve": N_CURVE, "N_tile": N_TILE, "N_witness": N_WIT,
            },
            "cost": {"key": key, "label": cost.label,
                     "fourier": None if cost.fourier is None else [cplx(z) for z in cost.fourier]},
            "curve": {"theta": th.tolist(), "f": f.tolist()},
            "tiling": T,
            "states": states,
        }
        (OUT / f"{key}.json").write_text(json.dumps(doc, default=float))
        print(key, len(T["faces"]), "faces", len(T["chords"]), "chords",
              [round(s["roof"], 6) for s in states], flush=True)


if __name__ == "__main__":
    main()
