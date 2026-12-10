"""Solve one JSON instance and check its interval before returning.
Command: bin/light -- .venv/bin/python src/al-simplex/reference.py INSTANCE.json 1/100
"""
import argparse
import json
from fractions import Fraction

from bloch import Bloch
from exchange import solve
from formation import Formation
from verify import EnclosureOverlap, verify


def roof(instance, tolerance):
    kinds = {"bloch":Bloch,"formation":Formation}
    if instance.get("kind") not in kinds:
        raise ValueError("unsupported instance kind")
    model = kinds[instance["kind"]](instance)
    eps = Fraction(tolerance)
    result = solve(model,eps)
    try:
        verify(instance,result,eps)
    except EnclosureOverlap:
        # Reserve strict slack for the independent interval evaluation. Every
        # uncertain comparison then resolves as its rational enclosures shrink.
        result = solve(model,eps/2)
        result["L"] = str(Fraction(result["L"])-eps/8)
        result["U"] = str(Fraction(result["U"])+eps/8)
        if result["method"] in ("pure","purity","fidelity","bell_tangent"):
            alpha,beta = map(Fraction,result["witness"])
            if result["method"]=="bell_tangent":
                beta = max(0,beta-eps/32)
            result["witness"] = [str(alpha-eps/32),str(beta)]
        result["verification_bits"] = max(72,2*eps.denominator.bit_length()+48)
        while True:
            try:
                verify(instance,result,eps)
                break
            except EnclosureOverlap:
                result["verification_bits"] *= 2
    result["status"] = "certified"
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instance")
    parser.add_argument("tolerance")
    args = parser.parse_args()
    with open(args.instance) as stream:
        print(json.dumps(roof(json.load(stream),args.tolerance),indent=2))
