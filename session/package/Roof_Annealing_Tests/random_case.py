"""One fixed unplanted random qutrit quadratic, with explicit global witness and ensemble checks."""
import argparse,json
from pathlib import Path
import numpy as np
import sympy as sp
from anneal import anneal,distances
from experiment import TEMPS,refit
from gram import Problem,powers,rational_ray,rounded,ensemble_bound,certified_min_symbol,verify_factor
from models import hermitian_basis

def instance():
    rng=np.random.default_rng(41)
    def draw(n):
        return sp.Matrix(rng.integers(-4,5,(n,n)).tolist())+sp.I*sp.Matrix(rng.integers(-4,5,(n,n)).tolist())
    V=draw(3)
    R=(V*V.H+4*sp.eye(3)).applyfunc(sp.expand)
    M=draw(6)
    K=(M+M.H).applyfunc(sp.expand)
    scale=max(sum(abs(sp.re(v))+abs(sp.im(v)) for v in K.row(i)) for i in range(6))
    return Problem(R/R.trace(),K/scale,2)


def pack(A):
    return [[[str(sp.re(v)),str(sp.im(v))] for v in A.row(i)] for i in range(A.rows)]


def unpack(data):
    return sp.Matrix([[sp.Rational(x)+sp.I*sp.Rational(y) for x,y in row] for row in data])


def verify_record(data):
    p=instance()
    W=unpack(data['witness'])
    if W!=W.H:
        raise ArithmeticError('non-Hermitian witness')
    val=verify_factor(p.residual_gram(W),2,3,data['gram_proof'])
    low=sp.expand_complex((p.rho*W).trace())+val
    rec=sp.zeros(3);upper=sp.S.Zero
    for prob,v in data['ensemble']:
        w=sp.Rational(prob);v=unpack(v);n=(v.H*v)[0].expand()
        if w<=0 or n<=0:raise ValueError('invalid ensemble term')
        rec+=(w*v*v.H/n).applyfunc(sp.cancel)
        upper+=w*p.physical_cost(v)
    level=data['levels'][-1]
    if ((rec-p.rho).applyfunc(sp.cancel)!=sp.zeros(3) or upper!=sp.Rational(level['upper'])
        or low!=sp.Rational(level['lower']) or low>upper):
        raise ArithmeticError('endpoint or barycentre check failed')


def main(seed,out,orders):
    p=instance()
    K=np.array(p.K,complex);rho=np.array(p.rho,complex)
    ii,jj=np.triu_indices(3)
    def cost(z):
        v=z[...,ii]*z[...,jj]
        return np.sum(v.conj()*(v@K.T),axis=-1).real
    def costgrad(z):
        v=z[ii]*z[jj];h=K@v
        grad=np.zeros(3,complex)
        np.add.at(grad,ii,h*z[jj].conj());np.add.at(grad,jj,h*z[ii].conj())
        return np.vdot(v,h).real,grad
    for st in anneal(rho,cost,costgrad,TEMPS,seed,65536,131072,26,'sobol','contour'):
        pass
    modes=np.array([v.ray for v in st['modes']])
    masses=np.bincount(distances(st['z'],modes).argmin(axis=1),weights=st['w'],minlength=len(modes))
    fitted,res=refit(modes,rho)
    rays=[rational_ray(v,bits=40) for v in modes]
    upper,ens=ensemble_bound(p,rays,fitted)
    R=sum((w*((v*v.H)/(v.H*v)[0]).applyfunc(sp.cancel) for w,v in ens),sp.zeros(3))
    if (R-p.rho).applyfunc(sp.cancel)!=sp.zeros(3):
        raise ArithmeticError('barycentre mismatch')
    W=sp.Matrix([[rounded(v.real,32)+sp.I*rounded(v.imag,32) for v in row] for row in st['W']])
    W=(W+W.H)/2
    gram=p.residual_gram(W);offset=sp.expand_complex((p.rho*W).trace())
    levels=[];best=None
    for m in orders:
        val,proof=certified_min_symbol(gram,2,m,3,with_proof=True)
        if val!=verify_factor(gram,2,3,proof):
            raise ArithmeticError('global certificate failed')
        if best is None or val>best:
            best=val
            bestproof=proof
        L=best+offset
        if L>upper: raise ArithmeticError('inverted bracket')
        levels.append(dict(m=m,lower=str(L),upper=str(upper),L=float(L),U=float(upper),gap=float(upper-L)))
        print(seed,len(modes),m,float(L),float(upper),float(upper-L),flush=True)
    spec=np.linalg.eigvalsh(st['C'])[::-1]
    result=dict(instance_seed=41,anneal_seed=seed,spectrum=spec.tolist(),rank=int(np.argmax(spec[:-1]/spec[1:])+1),
                peak_rays=np.stack((modes.real,modes.imag),axis=-1).tolist(),
                masses=masses.tolist(),refit=fitted.tolist(),rho_validation=st['rho_error'],
                refit_residual=res,levels=levels,witness=pack(W),gram_proof=bestproof,
                ensemble=[[str(w),pack(v)] for w,v in ens])
    verify_record(result)
    out.mkdir(exist_ok=True,parents=True)
    (out/('random41_'+str(seed)+'.json')).write_text(json.dumps(result,indent=2))

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('--verify',type=Path)
    a.add_argument('--seed',type=int,default=173)
    a.add_argument('--out',type=Path,default=Path('results/unplanted'))
    a.add_argument('--orders',type=int,nargs='+',default=[8,12,16,20])
    args=a.parse_args()
    if args.verify:
        verify_record(json.loads(args.verify.read_text()))
        print('Exact certificate verified.')
    else:
        main(args.seed,args.out,args.orders)
