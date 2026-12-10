"""Pure cost-oracle contract for the small reference interface."""
from dataclasses import dataclass
from typing import Callable
import numpy as np
from bounds import gamma,high,iv
from primal import _preparation_columns


@dataclass(frozen=True)
class BoundedCost:
    name:str
    minimum:float
    maximum:float
    # Upper bound on f for every unit-amplitude matrix within Frobenius
    # distance radius of the proposed matrix, including its rounding error.
    upper_on_ball:Callable
    # Optional independent lower value and proof on the *original* input.
    lower_for_input:Callable|None=None


def upper(factor,frame,cost,external_error):
    if not np.isfinite([cost.minimum,cost.maximum]).all() or cost.minimum>cost.maximum:
        raise ValueError("finite ordered cost range required")
    z,err,d=_preparation_columns(factor,frame,external_error)
    total=iv.mpf(cost.minimum)
    for col in z.T:
        length=np.linalg.norm(col)
        rad=err+gamma(8*d*d+16)*length+1e-130
        hi=cost.maximum
        if length>2*rad:
            vec_error=2*rad/(length-rad)+gamma(16)
            ball_upper=float(cost.upper_on_ball(col.reshape(d,d)/length,vec_error))
            if not np.isfinite(ball_upper) or ball_upper<cost.minimum:
                raise ValueError("cost oracle returned an invalid upper enclosure")
            hi=min(hi,ball_upper)
        mass=iv.mpf(float(length))+rad
        total+=mass*mass*(iv.mpf(hi)-cost.minimum)
    return high(total)


def average_branches(probability_intervals,child_lowers):
    """For costs with pure-state local monotonicity; each child supplies a checked bound."""
    from bounds import low
    out=iv.mpf(0)
    if len(probability_intervals)!=len(child_lowers):
        raise ValueError("each branch requires a probability interval and a lower bound")
    for (lo,hi),value in zip(probability_intervals,child_lowers):
        if not (0<=lo<=hi<=1 and np.isfinite(value)):
            raise ValueError("invalid branch record")
        out+=iv.mpf(float(lo if value>=0 else hi))*float(value)
    return low(out)
