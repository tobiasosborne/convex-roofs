"""Evaluate and replay one lower certificate without relying on search convergence.
Command: bin/light -- .venv/bin/python -B -m pytest -p no:cacheprovider test/al-lower
"""
from hashlib import sha256
import numpy as np
from bounds import (prepare, density, aligned, conditional, spectral_norm_bounds, blocks,
                    h2, iv, low)
from portfolio import subspace, target_field, two_copy, _log_score, continuity, entropy_modulus


def pack(a):
    a=np.asarray(a,dtype=complex)
    return {"shape":list(a.shape),"real":a.real.ravel().tolist(),"imag":a.imag.ravel().tolist()}


def unpack(x):
    return (np.asarray(x["real"])+1j*np.asarray(x["imag"])).reshape(x["shape"])


def evaluate(factor,dims,kind,options=None,*,f="entropy"):
    """All numerical domain values are bits; options hold explicit candidate matrices.
    For continuity with another f supply its rigorous modulus and a checked reference bound.
    The scalar result of a user-supplied modulus must support outward interval operations.
    """
    factor=np.ascontiguousarray(factor,dtype=np.complex128)
    options={} if options is None else dict(options)
    if tuple(dims)!=factor.shape[:2] or len(dims)!=2:
        raise ValueError("factor and dimensions disagree")
    d=dims[0]
    g,ge=prepare(factor)
    if kind=="continuity":
        t=options["trace_distance_upper"]
        if f=="entropy" and "modulus" not in options:
            delta=iv.mpf(min(2.,t))/2
            v=iv.sqrt(delta*(2-delta))
            def modulus(x):
                return min(float((v*iv.ln(d)/iv.ln(2)+(1+v)*h2(v/(1+v))).b)+1e-13,
                           float(entropy_modulus(d)(x).b)+1e-13)
        else:
            modulus=options["modulus"]
        value=continuity(options["reference_lower"],t,modulus)
    elif f!="entropy":
        raise ValueError("this candidate requires pure marginal entropy")
    elif kind=="support_caps":
        from support_caps import price
        cfg=dict(options)
        field=unpack(cfg.pop("field"))
        cfg["anchors"]=[unpack(z) for z in cfg.get("anchors",())]
        result=price(factor,field,**cfg)
        value=result["L"]
    elif kind=="marginal_tree":
        from marginals import marginal_price
        from bounds import norm,gamma
        w=unpack(options['w']); floor,_=marginal_price(w,d,d,options.get('splits',0),fit_cuts=options.get('fit_cuts',False))
        rho,e=density(g,ge); t=np.vdot(w,rho).real
        value=max(0.,low(iv.mpf(float(t))+floor-norm(w)*(e+gamma(8*w.size+16)*norm(rho))))
    elif kind=="conditional":
        value=conditional(g,ge)
    elif kind in ("partial_transpose","realignment"):
        rho,e=density(g,ge);value=spectral_norm_bounds(rho,e,d)[0][kind]
    elif kind in ("isotropic","werner"):
        value=aligned(g,ge,unpack(options["axis"]),kind=="werner")
    elif kind=="blocks":
        att=options.get("attenuation")
        value=blocks(g,ge,unpack(options["u"]),unpack(options["v"]),
                     None if att is None else tuple(np.asarray(z) for z in att))
    elif kind=="subspace":
        value=subspace(factor)
    elif kind=="target":
        value=target_field(factor,unpack(options["target"]))
    elif kind=="fitted_two_copy":
        from fitted_price import fitted_price
        value=fitted_price(factor,options["spectrum"],unpack(options["axes"]),unpack(options["w"]) if "w" in options else None,options.get("limit",128))
    elif kind=="two_copy":
        value=two_copy(factor,unpack(options["w"]) if "w" in options else None,
                       options.get("max_symmetric",650),polygon=options.get("polygon",True),
                       copy_cut=unpack(options["copy_cut"]) if "copy_cut" in options else None)
    elif kind=="ppt_log":
        if options["step"]<0:
            raise ValueError("the logarithmic direction must be positive")
        value=_log_score(g,ge,unpack(options["factor_y"]),[options["step"]])
    else:
        raise ValueError("unknown lower method")
    record={"kind":kind,"dims":list(dims),"cost":f,"options":options,
                         "factor_sha256":sha256(factor.tobytes()).hexdigest(),
                         "arithmetic":"binary64 kernels, validated residuals and interval scalar bounds"}
    if kind=="support_caps":
        record.update(price_lower=result["price_lower"],splits=result["splits"],
                      frame_basis="polar(G inverse(R))")
    return float(value),record


def replay(factor,record):
    value,other=evaluate(factor,record["dims"],record["kind"],record["options"],f=record["cost"])
    if other["factor_sha256"]!=record["factor_sha256"]:
        raise ValueError("the record belongs to a different factor")
    return value
