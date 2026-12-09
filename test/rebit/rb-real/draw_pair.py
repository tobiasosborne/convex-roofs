"""How does a pair of conjugate pure qubit rays prepare its real projection?

Run from the repo root: bin/light -- .venv/bin/python -B test/rebit/rb-real/draw_pair.py
Reads the centre and first strictly interior nonzero mean for the 1-y² cost in
runs/rebit/rb-real/check.json and writes reflected-pair.svg beside it.
"""

import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "rebit/figures"))
import figkit as fig


def main():
    directory = ROOT / "runs/rebit/rb-real"
    run = json.loads((directory / "check.json").read_text())
    means = [row["mean_zx"] for row in run["results"] if row["case"] == "one_minus_y_squared"]
    centre = next(mean for mean in means if math.hypot(*mean) == 0)
    interior = next(mean for mean in means if 0 < math.hypot(*mean) < 1)

    radius = 52
    cx, cy = 98, 60
    tilt = math.radians(26)

    def project(z, x, y):
        return cx + radius * z, cy - radius * (x * math.sin(tilt) + y * math.cos(tilt))

    def rim(theta):
        return project(math.cos(theta), math.sin(theta), 0)

    angles = [2 * math.pi * i / 180 for i in range(180)]
    palette = fig.C
    body = [
        fig.circle(cx, cy, radius, stroke=palette["rule"], w=fig.AXIS),
        fig.line([rim(t) for t in angles], palette["ink_2"], w=fig.AXIS, close=True),
    ]

    for (z, x), colour, name in [(centre, palette["ink_2"], "0"),
                                  (interior, palette["accent"], "m")]:
        h = math.sqrt(1 - z*z - x*x)
        upper, lower = project(z, x, h), project(z, x, -h)
        middle = project(z, x, 0)
        body.extend([fig.line([upper, lower], colour, w=0.9),
                     fig.atom(*upper), fig.atom(*lower), fig.state(*middle)])
        if name == "0":
            body.append(fig.text(middle[0] - 5, middle[1] + 2.5, [("0", "up")], anchor="end"))
            labels = [(upper, "+y pole"), (lower, "−y pole")]
            for (px, py), label in labels:
                body.append(fig.line([(49, py), (px - 4, py)], palette["rule"]))
                body.append(fig.text(46, py + 2.5, label, anchor="end"))
        else:
            body.append(fig.text(middle[0] + 5, middle[1] + 2.5, [("m", "math")]))
            for (px, py), sign in [(upper, "+"), (lower, "−")]:
                body.append(fig.line([(px + 4, py), (154, py)], palette["rule"]))
                body.append(fig.text(157, py + 2.5, [(f"(m, {sign}h)", "math")]))

    edge = rim(5 * math.pi / 4)
    body.append(fig.line([(47, edge[1] + 6), (54, edge[1] + 6), edge], palette["rule"]))
    body.append(fig.text(44, edge[1] + 8.5, "real circle", anchor="end"))
    drawing = fig.svg(192, 120, body, "A reflected pair prepares its projection",
                      "The real circle lies in the equator of the sphere. The poles average to "
                      "zero. The highlighted chord joins two reflected rays whose midpoint is m.")
    (directory / "reflected-pair.svg").write_text(drawing)


if __name__ == "__main__":
    main()
