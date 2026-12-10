"""Does a certificate for a bounded random polynomial perturbation transfer to its original cost?
Command: bin/light -- .venv/bin/python -B src/al-smoothed/transport.py
"""
from fractions import Fraction
import json
from pathlib import Path
import random
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src/al-simplex"))
from reference import roof
from verify import verify


def experiment(seed, epsilon=Fraction(1, 10)):
    if not isinstance(epsilon, Fraction) or epsilon <= 0:
        raise ValueError("the tolerance must be a positive fraction")
    rng = random.Random(seed)
    original = {"kind": "bloch", "mean": ["1/3", "1/5"], "terms": [[1, [2,0]]]}
    # A spanning restriction to the circle is supplied by x^j and y*x^j.
    powers = [[j,0] for j in range(6)] + [[j,1] for j in range(5)]
    noise = [rng.randint(-4, 4)*epsilon/(16*len(powers)) for _ in powers]
    radius = sum(map(abs, noise))
    changed = {**original, "terms": original["terms"]+
               [[str(c),power] for c,power in zip(noise,powers) if c]}
    inner = roof(changed, str(epsilon/2))
    # Every monomial is bounded by one on the circle. Transfer the lower shift
    # and recompute the actual upper cost exactly on the same rays.
    lower = Fraction(inner["L"])-radius
    upper = sum(Fraction(w)*Fraction(ray[0])**2 for w,ray in inner["ensemble"])
    output = {**inner, "L": str(lower), "U": str(upper),
              "proof": {"kind":"bernstein", "max_depth":max(16,inner["proof"]["max_depth"])}}
    # The independent checker re-prices on the original domain and checks its mean.
    verify(original, output, str(epsilon))
    return {"seed":seed, "tolerance":str(epsilon), "original":original, "perturbed":changed,
            "sup_norm_upper":str(radius), "perturbed_certificate":inner,
            "original_certificate":output, "original_exact":"1/9"}


if __name__ == "__main__":
    data = {"command":"bin/light -- .venv/bin/python -B src/al-smoothed/transport.py",
            "base_revision":subprocess.check_output(
                ["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip(),
            "cases":[experiment(seed) for seed in [392043, 392044]]}
    (ROOT/"runs/al-smoothed/transport.json").write_text(json.dumps(data, indent=2)+"\n")
