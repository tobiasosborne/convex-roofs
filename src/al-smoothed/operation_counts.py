"""Three priced examples and bounds on the published enumeration count, not measured solver work."""
import json
import math
from pathlib import Path
from mpmath.ctx_iv import MPIntervalContext

iv=MPIntervalContext();iv.dps=40


def entropy(p):
    terms=[-x*iv.ln(x)/iv.ln(2) for x in p]
    return sum(terms)


def log_work(D,n,r,h):
    # Upper estimate of stated finite basis-enumeration term with explicit constants.
    A=(2/h)**n
    a=math.ceil(A)+2*r*(D-1)
    logbin=sum(math.log10(a-j)-math.log10(j+1) for j in range(D))
    lp=logbin+2*math.log10(a+1)+3*math.log10(D)
    net=math.log10(a+1)+math.log10(r)+n*math.log10(1+math.ceil(64*math.sqrt(n+1)/h))
    return max(lp,net)+math.log10(1+10**(-abs(lp-net)))


def record(label,d,r,n,D,lam,w,L,exact,atoms,log_calls,atol=1e-6):
    # Most favourable allowed values of the quantities not known. These bound
    # the explicit uniform T0 expression from below, not the runtime from below.
    R=1/128
    d0=1/64
    xi_max=min(d0*d0/2,lam*(d0/4)**2/(1+d0/4),w*w/8,
               lam/2,R*R/(2/lam+16/w+2))
    B0=4*math.sqrt(D)/lam
    h_best=xi_max/(16*(L+B0))
    h_uncond=atol/(8*(L+B0*(1+atol/16)))
    return dict(case=label,rank=r,rays_dimension=n,lambda_min=lam,tolerance=atol,
                one_time_distinct_entropies=log_calls,preparation_atoms=atoms,
                analytic_lower_evaluations=1,exact_interval=[float(exact.a)-1e-14,float(exact.b)+1e-14],
                best_possible_xi_for_displayed_generic_bound=xi_max,
                generic_setup_basis_term_log10_at_least=log_work(D,n,r,h_best)-.01,
                unconditional_basis_and_price_log10=log_work(D,n,r,h_uncond),
                unconditional_price_net= r*(1+math.ceil(64*math.sqrt(n+1)/h_uncond))**n)


if __name__=="__main__":
    data=[]
    lam=(1-math.sqrt(.05))/2
    data.append(record("rebit quadratic",2,2,1,3,lam,(1-.2/math.sqrt(.99))/2,2,iv.mpf(1)/100,2,0))
    data.append(record("rank-two maximally correlated two qubits",2,2,2,4,.2,.5,6,entropy([iv.mpf(9)/10,iv.mpf(1)/10]),2,1))
    data.append(record("rank-three maximally correlated two qutrits",3,3,4,9,4/33,1/3,8,
                       entropy([iv.mpf(9)/11,iv.mpf(1)/11,iv.mpf(1)/11]),3,1))
    ratio=4*((1+.2/math.sqrt(.99))/2)*.99
    out=dict(examples=data,asymptotic_rebit_cap_cost_coefficient=ratio)
    p=Path(__file__).resolve().parents[2]/"runs/al-smoothed/counts-round2.json"
    p.write_text(json.dumps(out,indent=2)+"\n")
