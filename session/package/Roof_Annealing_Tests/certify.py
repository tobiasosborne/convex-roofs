"""Convert the discovered ensemble to an exactly feasible one, and verify its roof gap."""
import argparse,json
from pathlib import Path
import numpy as np
import sympy as sp
from models import Sextic

I=sp.I
Q=sp.Rational


def trace_real(x):
    return sp.expand_complex(x).expand()


def norm2(x):
    return trace_real((x.H*x)[0])


def rank_one(A):
    left=A.applyfunc(trace_real)
    terms=[]
    for j in range(A.rows):
        p=left[j,j]
        if p<0 or (p==0 and any(left[:,j])):
            raise ValueError('indefinite residual')
        if p:
            x=(left[:,j]/p).applyfunc(trace_real)
            terms.append((p,x))
            left=(left-p*x*x.H).applyfunc(trace_real)
    return terms


def physical(case):
    if case=='variance4':
        V=sp.Matrix([[4,1+I,-I,1],[I,4,1-I,0],[1,-I,4,1+I],[0,1,I,4]])
        vs=[V[:,i] for i in range(4)]
        weights=[42,29,19,10]
        B=V*sp.diag(-Q(27,20),-Q(2,5),Q(9,20),Q(13,10))*V.inv()
        A=(B+B.H).applyfunc(trace_real)/2
        W=(A*A-B.H*B).applyfunc(trace_real)
        def f(v):
            Av=A*v;n=norm2(v)
            return norm2(Av)/n-(trace_real((v.H*Av)[0])/n)**2
    else:
        vs=[sp.eye(3)[:,i] for i in range(3)]
        vs.extend([vs[0]+vs[1],vs[0]+vs[2],vs[1]+vs[2]])
        weights=[28,21,17,15,11,8]
        W=sp.zeros(3)
        def f(v):
            n=norm2(v);a,b,c=v
            s=sum(trace_real(t*sp.conjugate(t)) for t in (a*b*(a-b),a*c*(a-c),b*c*(b-c),2*a*b*c))/n**3
            return s*(1-trace_real(a*a.conjugate())/n) if case=='flat6' else s
    R=sum((Q(w,100)*v*v.H/norm2(v) for w,v in zip(weights,vs)),sp.zeros(len(vs[0]))).applyfunc(trace_real)
    L=trace_real((R*W).trace())
    if L!=sum(Q(w,100)*f(v) for w,v in zip(weights,vs)):
        raise ArithmeticError('calibration analytic contact failed')
    return R,f,L


def compress(data):
    case=data['case']; s=data['levels'][-1]
    R,f,L=physical(case)
    x=np.array(s['estimated_rays']);x=x[...,0]+1j*x[...,1]
    if case!='variance4':
        x=x@Sextic().rot.conj()
    # Cholesky transports the empirical barycentre exactly in real arithmetic;
    # following this numerical step we round and repair over the rationals.
    X=x.T*np.sqrt(s['fitted_mode_weights'])
    S=X@X.conj().T
    Y=np.linalg.cholesky(np.array(R,complex))@np.linalg.solve(np.linalg.cholesky(S),X)
    den=2**50
    vs=[sp.Matrix([Q(round(v.real*den),den)+I*Q(round(v.imag*den),den) for v in column]) for column in Y.T]
    S=sum((v*v.H for v in vs),sp.zeros(R.rows))
    for k in range(52,-1,-1):
        alpha=1-Q(1,2**k)
        try:
            repair=rank_one(R-alpha*S)
            break
        except ValueError: pass
    terms=[(alpha,v) for v in vs if alpha>0]+repair
    if (sum((w*v*v.H for w,v in terms),sp.zeros(R.rows))-R).applyfunc(trace_real)!=sp.zeros(R.rows):
        raise ArithmeticError('exact reconstruction failed')
    upper=sum(w*norm2(v)*f(v) for w,v in terms)
    if upper<L: raise ArithmeticError('inconsistent interval')
    gap=sp.ceiling(10**16*(upper-L))/10**16
    return dict(case=case,seed=data['seed'],roof_exact=str(L),upper_gap_outward=str(gap),
                upper_gap_float=float(gap),repaired_atoms=len(terms),shrink_power=k)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('directory',type=Path)
    p=parser.parse_args().directory
    out=[]
    for file in sorted(p.glob('*_sobol_contour_*.json')):
        result=compress(json.loads(file.read_text()))
        print(result['case'],result['seed'],result['upper_gap_float'],flush=True)
        out.append(result)
    (p/'certificates.json').write_text(json.dumps(out,indent=2))
