"""Pure, small reference front end for equal local dimensions. Arrays are binary64.
The input is a physical PSD matrix (positive trace) or a d×d×m amplitude factor.
A matrix input is normalized by its exact trace. A preparation record defines its
rays algebraically, so a rounded output array does not change the prepared mean.
"""
from hashlib import sha256
from time import perf_counter
import numpy as np
from bounds import defect,density,gamma,high,iv,low,mm,norm,polar,prepare,pt,spec_error,h2
from portfolio import ppt_log
from api import evaluate,pack
from primal import primal_upper


def roof(rho,dims,f="entropy",options=None):
    from costs import BoundedCost,upper as custom_upper
    if f!="entropy" and not isinstance(f,BoundedCost):
        raise ValueError("supply entropy or a BoundedCost enclosure oracle")
    start=perf_counter(); opt={} if options is None else dict(options)
    a=np.asarray(rho,dtype=complex)
    d,b=dims
    if d!=b or d<2 or not np.isfinite(a).all():
        raise ValueError("equal local dimensions >=2 and finite data required")
    allowance=0.; factor_error=0.;record={}
    skew_distance=0.
    if a.ndim==2:
        if a.shape!=(d*d,d*d):
            raise ValueError("matrix dimensions disagree with dims")
        if opt.get("hermitian_part",False) and not np.array_equal(a,a.conj().T):
            supplied=a
            a=(a+a.conj().T)/2
            skew_distance=norm(supplied-a)*np.sqrt(d*d)*(1+gamma(8))
        if not np.array_equal(a,a.conj().T):
            raise ValueError("Hermitian physical input required")
        trace=float(np.trace(a).real)
        if trace<=0 or np.max(np.abs(a))>1e60 or trace<1e-60:
            raise ValueError("input trace outside reference range")
        n=d*d;m=a/trace
        vals,v=np.linalg.eigh(m)
        renorm=gamma(4*n+16)*max(1.,norm(m))*(1+np.sum(abs(a.diagonal()))/trace)
        er=spec_error(m,v,vals,v.conj().T)+renorm
        if min(vals)<-er:
            raise ValueError("input has a verified negative eigenvalue")
        # Physicality is the domain premise at an unresolved zero eigenvalue.
        sig=np.sqrt(np.maximum(0.,vals))
        factor=(v*sig).reshape(d,d,n)
        g,ge=prepare(factor)
        ref,e=density(g,ge)
        fro=norm(m-ref)+e+renorm+gamma(8)*(norm(m)+norm(ref))
        td=min(1.,high(iv.sqrt(n)*fro/2))
        t=iv.sqrt(iv.mpf(td)*(2-iv.mpf(td)))
        allowance=high(t*iv.ln(d)/iv.ln(2)+(1+t)*h2(t/(1+t)))
        # R and polar(v) diag(sig²) polar(v)* differ by at most er+the negative part.
        # Operator monotonicity of sqrt gives a sqrt(error) spectral-norm bound.
        radius=er+max(0.,-min(vals))+gamma(16)*(1+max(abs(vals)))
        raw_norm=np.linalg.norm(factor)
        factor_error=(np.sqrt(n*radius)+defect(v)*norm(sig)+abs(raw_norm-1)
                      +gamma(8*a.size+32)*(2+raw_norm))
        record={"form":"sqrt(exact normalized rho) @ polar(axes) @ polar(frame)","axes":pack(v)}
    else:
        if a.ndim!=3 or a.shape[:2]!=(d,b):
            raise ValueError("expected a density matrix or a three-dimensional amplitude factor")
        factor=a
        record={"form":"exact normalized factor @ polar(frame)"}
    g,ge=prepare(factor)
    r=g.shape[-1]
    frame=np.asarray(opt.get("frame",np.eye(r)),dtype=complex)
    if isinstance(f,BoundedCost):
        upper=custom_upper(factor,frame,f,factor_error)
        lower=f.minimum;proof={"kind":"cost_range","name":f.name}
        if f.lower_for_input is not None:
            v,rec=f.lower_for_input(a,tuple(dims))
            if not np.isfinite(v) or v>upper:raise ValueError("contradictory custom-cost endpoints")
            if v>lower:lower=float(v);proof=rec
        record["frame"]=pack(frame)
        return dict(interval=[lower,upper],preparation=record,lower_proof=proof,cost=f.name,input_hermitian_part_distance=skew_distance,
                    input_sha256=sha256(np.ascontiguousarray(a).tobytes()).hexdigest(),seconds=perf_counter()-start)
    upper=primal_upper(factor,frame,external_error=factor_error)
    candidates=[("conditional",{})]
    if d*d<=opt.get("dense_limit",500):
        candidates.extend([("partial_transpose",{}),("realignment",{})])
        density0,_=density(g,ge)
        _,u=np.linalg.eigh(pt(density0,d))
        axis=polar(u[:,0].reshape(d,d))
        candidates.extend(("werner",{"axis":pack(u0)}) for u0 in (axis,axis.conj(),axis.T,axis.conj().T))
        if opt.get("log_steps",0)>0:
            _,z,t=ppt_log(factor,opt["log_steps"],record=True)
            candidates.append(("ppt_log",{"factor_y":pack(z),"step":t}))
    candidates+=list(opt.get("candidates",[]))
    best=0.;proof={"kind":"nonnegativity"}
    for kind,params in candidates:
        value,rec=evaluate(factor,(d,b),kind,params)
        adjusted=low(iv.mpf(value)-allowance)
        if adjusted>best:
            best=adjusted;proof=rec
    if opt.get("support_caps") is not None:
        if a.ndim!=3:
            raise ValueError("support caps require an explicit full-column-rank amplitude factor")
        cfg=dict(opt["support_caps"])
        cfg["field"]=pack(cfg["field"])
        cfg["anchors"]=[pack(z) for z in cfg.get("anchors",())]
        if cfg.get("polynomial") is not None:
            cfg["polynomial"]={"nodes":[float(x) for x in cfg["polynomial"]["nodes"]],
                               "orders":[int(x) for x in cfg["polynomial"]["orders"]]}
        value,receipt=evaluate(factor,(d,b),"support_caps",cfg)
        if value>best:
            best=value;proof=receipt
    record["frame"]=pack(frame)
    templates=opt.get("templates", ("isotropic","Werner") if d*d<=opt.get("dense_limit",500) else ())
    if templates and r==d*d:
        from design import certificate,fit,design_size
        from_form=record["form"]
        right=polar(g.reshape(r,r)).conj().T
        for family in templates:
            param,axes=fit(factor,family)
            score=certificate(factor,family,param,axes,right=right)
            direct=False
            if opt.get("direct_templates",design_size(d,family,param)<=opt.get("template_column_budget",4096)) and score["U"]-score["L"]>1e-8:
                from direct import direct_upper
                streamed=direct_upper(factor,family,param,axes,right=right)
                if streamed["U"]<score["U"]:
                    score["U"]=streamed["U"];direct=True
            top=high(iv.mpf(score["U"])+4*iv.sqrt(d)/(iv.exp(1)*iv.ln(2))*factor_error)
            if top<upper:
                upper=top
                record={"form":from_form.replace("polar(frame)", "polar(right) @ template_coisometry"),
                        "family":family,"parameter":param,"local_axes":pack(axes),"right":pack(right)}
                if direct:
                    record.update(form=from_form.replace("polar(frame)", "polar(streamed_binary_frame)"),batch_size=streamed["batch_size"])
                if a.ndim==2:
                    record["axes"]=pack(v)
            trial=low(iv.mpf(score["L"])-allowance)
            if trial>best:
                best=trial
                _,proof=evaluate(factor,(d,b),"werner" if family=="Werner" else "isotropic",{"axis":pack(axes)})

    return dict(interval=[best,upper],preparation=record,lower_proof=proof,
                input_sha256=sha256(np.ascontiguousarray(a).tobytes()).hexdigest(),
                input_hermitian_part_distance=skew_distance,lower_continuity_allowance=allowance,seconds=perf_counter()-start)
