"""The prover's one-call reference (src/al-lower/interface.py, `roof`) as a race member.

We do not edit the prover's code; we call it and keep its lower endpoint, which the prover
evaluates with interval scalars and a verified trace-distance allowance (nodes/al-lower.md,
"Implementation and replay"). Its candidates: conditional entropy, partial transpose,
realignment, an aligned Werner axis and, with log_steps > 0, the logarithmic PPT product test
(the log T field family, nodes/al-lower.md Statement 3). Equal local dimensions only.
"""
import os
import sys
import time

from .bounds import Result

_AL_LOWER = os.path.join(os.path.dirname(__file__), "..", "..", "al-lower")


def _roof():
    if _AL_LOWER not in sys.path:
        sys.path.append(_AL_LOWER)
    from interface import roof          # noqa: E402  (the prover's module)
    return roof


def prover_roof(state, log_steps=6):
    dA, dB = state.dims
    if dA != dB:
        raise ValueError("the prover's reference takes equal local dimensions")
    t0 = time.perf_counter()
    import numpy as np
    rho = np.asarray(state.rho, complex)
    rho = 0.5 * (rho + rho.conj().T)           # the reference requires exact Hermitian symmetry
    out = _roof()(rho, (dA, dB), options={"log_steps": log_steps})
    lo, up = out["interval"]
    kind = out["lower_proof"].get("kind")
    return Result("prover_roof", float(lo), time=time.perf_counter() - t0, record=dict(
        statement=f"the prover's reference lower bound, winning method '{kind}'",
        source="nodes/al-lower.md; src/al-lower/interface.py (called, not edited)",
        numerics="the prover's: binary64 kernels, validated residuals, interval scalars",
        prover_upper=float(up), winner=kind,
        allowance=out.get("lower_continuity_allowance")))
