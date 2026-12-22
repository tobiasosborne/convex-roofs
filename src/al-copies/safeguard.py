"""Budget gate for proposed entropy minorants, before any elevation in the copy number.

Two stages for each proposed set of nodes. The loss at the atoms and at low-price rays needs no
copy operator. A design that passes there has its native operator built (order = degree), and the
coefficient error computed during that assembly is compared with a quarter of the width budget.
Nothing is forecast. Synthetic spectra never refuse a design; a large loss there is a warning.
The gate only chooses which polynomial is tried. Its outcome is never used as a certificate.
"""
import math,warnings
import numpy as np
from moment_caps import entropy_coeff
from nodes import radau

def stress(d):
    return np.stack([np.r_[p,np.full(d-1,(1-p)/(d-1))]
                     for p in (max(1/d,.4),.75,.95,.99,.9999)])
def check(nodes,spectra,mass,trials,width,offlaw):
    """Loss tests only: atoms and trial rays can refuse, the synthetic spectra offlaw can only warn.
    The arithmetic is tested by select on the operator itself."""
    if not width>0:raise ValueError("invalid screening budget")
    try:
        co=entropy_coeff(nodes)
        if not np.all(np.isfinite(co)):raise ArithmeticError("nonfinite coefficient")
    except (ValueError,ArithmeticError,TypeError):
        return dict(ok=False,reason="unresolved coefficients")
    def losses(s):
        x=np.asarray(s,np.longdouble)
        H=-np.sum(x*np.log2(np.maximum(x,np.longdouble(1e-300))),axis=1)
        P=np.polynomial.polynomial.polyval(x,np.r_[np.longdouble(0),co.astype(np.longdouble)]).sum(axis=1)
        return H-P
    def largest(s):return float(max(losses(s))) if len(s) else 0.
    laws=losses(spectra)
    atom=float(laws@mass/sum(mass));ray=largest(trials);off=largest(offlaw)
    peak=max(float(max(laws)),ray);note=None
    if off>width:
        note=(f"the polynomial alone loses {off:.3g} bits on a synthetic spectrum of this kind "
              "(broad, or one large probability and equal remaining ones); the field is ignored in this number")
    return dict(ok=bool(max(atom,peak)<=width),mean_atom_loss=atom,largest_test_loss=peak,
                largest_ray_loss=ray,largest_offlaw_loss=off,warning=note,degree=len(co))
def select(spec,mass,trials,nodes,width,native_error,offlaw=None):
    """native_error(nodes) builds the native operator and returns its computed error bound.
    It is called only for a design that has passed the loss tests."""
    spec=np.asarray(spec);d=spec.shape[1];mass=np.asarray(mass)
    if offlaw is None:offlaw=stress(d)
    checked=[]
    for count in range(len(nodes),0,-1):
        for guard in (0.,.001):
            try:ns=np.asarray(nodes) if count==len(nodes) and guard==0 else radau(spec,mass,count,guard)
            except ArithmeticError as e:
                checked.append(dict(ok=False,nodes=None,guard=guard,reason=str(e)));continue
            row=check(ns,spec,mass,trials,width,offlaw);row.update(nodes=ns.tolist(),guard=guard)
            checked.append(row)
            if not row['ok']:continue
            er=float(native_error(ns.tolist()))
            row.update(arithmetic=er if math.isfinite(er) else None,ok=bool(er<=width/4))
            if row['ok']:
                if row['warning']:warnings.warn(row['warning'],stacklevel=2)
                return dict(method='trace polynomial',nodes=ns.tolist(),trials=checked)
            row['reason']="native coefficient error above a quarter of the width"
    return dict(method='top Schmidt weight and tail',nodes=None,trials=checked)
