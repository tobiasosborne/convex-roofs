"""Exact rational data and certificate verifier for the finite Husimi-density SDP.

X contains tensor entries per ordered pair of sequences of occupation alpha,beta.
In the orthonormal occupation basis Gamma = diag(sqrt(c)) X diag(sqrt(c)),
where c_alpha = multinomial(alpha). See THEORY.md for the accuracy bound.
"""
from math import factorial, prod
import sympy as sp
from roof import exact_matrix, powers, plus, multinomial, psd_terms


def toeplitz_cost(K,k,m,r):
    K=exact_matrix(K)
    a=powers(r,k)
    b=powers(r,m)
    if K.rows!=len(a) or m<1 or k<0:
        raise ValueError("check dimensions and degrees")
    ix={h:i for i,h in enumerate(b)}
    dim=len(b)
    c=[multinomial(h) for h in b]
    scale=sp.Rational(dim*factorial(r-1),factorial(m+k+r-1))
    C=sp.zeros(dim)
    for (u,v),entry in K.todok().items():
        for i,alpha in enumerate(b):
            h=plus(alpha,a[v])
            beta=tuple(x-y for x,y in zip(h,a[u]))
            j=ix.get(beta)
            if j is not None:
                C[i,j]+=entry*(c[i]*c[j]*prod(factorial(x) for x in h))
    return (scale*C).applyfunc(sp.expand)


def indices(r,m):
    ix={h:i for i,h in enumerate(powers(r,m))}
    for delta in powers(r,m-1):
        ids=[ix[tuple(t+int(j==i) for j,t in enumerate(delta))] for i in range(r)]
        yield ids,multinomial(delta)


def marginal(X,r,m):
    B=sp.zeros(r)
    for ids,n in indices(r,m):
        B+=n*X.extract(ids,ids)
    return B


def adjoint(W,m):
    r=W.rows
    C=sp.zeros(len(powers(r,m)))
    for ids,n in indices(r,m):
        for i in range(r):
            for j in range(r):
                C[ids[i],ids[j]]+=n*W[i,j]
    return C


def corrected(rho,m):
    rho=exact_matrix(rho)
    if rho.trace()!=1 or m<1:
        raise ValueError("expected trace one, positive order")
    psd_terms(rho)
    r=rho.rows
    gamma=((m+r)*rho-sp.eye(r))/m
    psd_terms(gamma)
    return gamma


def level_certificate(rho,m,C,X,W,bias):
    """Return rigorous roof endpoints for a caller-proved uniform level bias."""
    rho=exact_matrix(rho)
    X,W,C=map(exact_matrix,(X,W,C))
    bias=sp.sympify(bias)
    if not bias.is_Rational or bias<0:
        raise ValueError("expected a rational upper bound on the level bias")
    gamma=corrected(rho,m)
    if marginal(X,rho.rows,m)!=gamma:
        raise ValueError("incorrect one-body marginal")
    psd_terms(X)
    psd_terms(C-adjoint(W,m))
    L=(W*gamma).trace().expand()-bias
    U=(C*X).trace().expand()
    if L>U:
        raise ValueError("inconsistent endpoints")
    return L,U


def demo(m):
    # For pure qubits Var(Z)=4 |z_0 z_1|^2 on the unit sphere.
    K=sp.diag(0,4,0)
    rho=sp.eye(2)/2
    C=toeplitz_cost(K,2,m,2)
    U=sp.Rational(4*(m+1),(m+2)*(m+3))
    X=sp.zeros(m+1)
    X[0,0]=X[m,m]=sp.Rational(1,2)
    W=U*sp.eye(2)
    return level_certificate(rho,m,C,X,W,bias=U)


if __name__=='__main__':
    for m in (1,2,4,8,16,32):
        print(m,demo(m))
