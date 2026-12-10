"""Budget gate for proposed entropy minorants, before allocating copy operators."""
import math
import numpy as np
from bounds import gamma
from moment_caps import entropy_coeff
from nodes import radau

def forecast(d,r,k,N):
    """Conservative per-unit-coefficient prediction for normalised support columns.
    Counts all words before occupation symmetrisation. Can over-reject heavily.
    Independent post-build residual checks are still required.
    """
    if not (2<=d and 1<=r and 1<=k<=N):raise ValueError("invalid shape")
    result=[]
    for j in range(1,k+1):
        mag=math.sqrt(d)*1.02**j
        # Each factor brings a d-term complex dot, <=r sums per occupied slot,
        # then two error-weighted half words meet in a d²-term dot.
        perword=64*mag**2*(j*gamma(32*d+64*r+128)+gamma(16*d*d+128)
                            +gamma(8*math.comb(j,j//2)**2+128))
        # Multinomial normalization bounds the entrywise word count by
        # sqrt(mult_alpha mult_beta); its Frobenius norm is r^j.
        native=perword*r**j
        lifts=(N-j)*gamma(32*r+128)*r*(1+4*math.sqrt(math.comb(r+N-1,N))*(1.02**(2*j)+native))
        result.append(native+lifts)
    return np.array(result)

def stress(d):
    return np.stack([np.r_[p,np.full(d-1,(1-p)/(d-1))]
                     for p in (max(1/d,.4),.75,.95,.99,.9999)])
def check(nodes,spectra,mass,trials,width,errors,offlaw):
    if width<=0 or len(errors)<2*len(nodes):raise ValueError("invalid screening budget")
    try:
        co=entropy_coeff(nodes)
        if not np.all(np.isfinite(co)):raise ArithmeticError("nonfinite coefficient")
    except (ValueError,ArithmeticError,TypeError):
        return dict(ok=False,reason="unresolved coefficients")
    predicted=float(abs(co)@np.asarray(errors[:len(co)]))*(1+gamma(8*len(co)+64))
    def losses(s):
        x=np.asarray(s,np.longdouble)
        H=-np.sum(x*np.log2(np.maximum(x,np.longdouble(1e-300))),axis=1)
        P=np.polynomial.polynomial.polyval(x,np.r_[np.longdouble(0),co.astype(np.longdouble)]).sum(axis=1)
        return H-P
    laws=losses(spectra);trial=max(losses(np.vstack([trials,offlaw]))) if len(trials)+len(offlaw) else 0
    atom=float(laws@mass/sum(mass));peak=float(max(max(laws),trial))
    return dict(ok=bool(predicted<=width/4 and max(atom,peak)<=width),arithmetic=predicted,
                mean_atom_loss=atom,largest_test_loss=peak,degree=len(co))
def select(spec,mass,trials,nodes,width,errors,offlaw=None):
    spec=np.asarray(spec);d=spec.shape[1];mass=np.asarray(mass)
    if offlaw is None:offlaw=stress(d)
    checked=[]
    for count in range(len(nodes),0,-1):
        for guard in (0.,.001):
            ns=np.asarray(nodes) if count==len(nodes) and guard==0 else radau(spec,mass,count,guard)
            row=check(ns,spec,mass,trials,width,errors,offlaw);row.update(nodes=ns.tolist(),guard=guard)
            checked.append(row)
            if row['ok']:return dict(method='trace polynomial',nodes=ns.tolist(),trials=checked)
    return dict(method='top Schmidt weight and tail',nodes=None,trials=checked)

