"""Exact polynomial certificate routines reused from the projective-roof solver."""
import math
from functools import lru_cache
import numpy as np
import sympy as sp
from scipy.linalg import eigvalsh
I=sp.I

@lru_cache(None)
def powers(d, k):
    if d == 1:
        return ((k,),)
    return tuple((j,) + a for j in range(k, -1, -1) for a in powers(d - 1, k - j))


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def multinomial(a):
    return math.factorial(sum(a)) // math.prod(math.factorial(j) for j in a)


def monomials(z, k):
    return sp.Matrix([sp.prod(x**j for x, j in zip(z, a)) for a in powers(len(z), k)])


def gram_product(A, k, B, l, d):
    """Polynomial product in the unnormalised monomial basis."""
    ij = {a: i for i, a in enumerate(powers(d, k + l))}
    out = sp.zeros(len(ij))
    ab = powers(d, k)
    cd = powers(d, l)
    for (i, j), a in A.todok().items():
        for (u, v), b in B.todok().items():
            out[ij[plus(ab[i], cd[u])], ij[plus(ab[j], cd[v])]] += a*b
    return out.applyfunc(sp.expand_complex)


def change_of_variables(K, V, k):
    if V == sp.eye(V.rows):
        return K
    x = sp.symbols('x:'+str(V.cols))
    z = V * sp.Matrix(x)
    rows = []
    for p in monomials(z, k):
        poly = sp.Poly(p, *x)
        rows.append([poly.coeff_monomial(a) for a in powers(V.cols, k)])
    M = sp.Matrix(rows)
    return (M.H * K * M).applyfunc(sp.expand_complex)


def exact_matrix(A):
    A = sp.Matrix(A).applyfunc(lambda x: sp.expand_complex(x))
    if any(not (x.as_real_imag()[0].is_Rational and x.as_real_imag()[1].is_Rational) for x in A):
        raise ValueError("use exact rational real and imaginary parts")
    if A != A.H:
        raise ValueError("a Hermitian matrix is required")
    return A


def psd_terms(A):
    """Exact rank-one Gaussian elimination. Raises for an indefinite matrix."""
    R = A.copy()
    terms = []
    for i in range(A.rows):
        t = R[i,i]
        if t < 0:
            raise ValueError("negative pivot")
        if t == 0:
            if any(R[:,i]):
                raise ValueError("nonzero column at zero pivot")
            continue
        v = (R[:,i]/t).applyfunc(sp.expand_complex)
        terms.append((t, v))
        R = (R - t*v*v.H).applyfunc(sp.expand_complex)
    return terms


def floating(A):
    return np.array(A.tolist(), dtype=complex)


def rounded(x, bits):
    return sp.Rational(round(float(x)*(1 << bits)), 1 << bits)


def rational_ray(z, bits=23):
    z = np.asarray(z, complex).copy()
    i = np.argmax(abs(z))
    z /= z[i]
    return sp.Matrix([rounded(x.real,bits)+I*rounded(x.imag,bits) for x in z])


class Problem:
    def __init__(self, rho, K, degree=2):
        self.rho = exact_matrix(rho)
        self.K = exact_matrix(K)
        self.k = int(degree)
        d = self.rho.rows
        if self.k < 1 or len(powers(d,self.k)) != self.K.rows or sp.trace(self.rho) != 1:
            raise ValueError("check polynomial degree, basis size and trace one")
        terms = psd_terms(self.rho)
        self.r = len(terms)
        self.V = sp.eye(d) if self.r == d else sp.Matrix.hstack(*[v for _,v in terms])
        self.D = self.rho if self.r == d else sp.diag(*[w for w,_ in terms])
        self.G = (self.V.H*self.V).applyfunc(sp.expand_complex)
        self.A = change_of_variables(self.K,self.V,self.k)
        self.exponents = np.array(powers(self.r,self.k))
        self.Af, self.Gf = floating(self.A), floating(self.G)
        if self.G == sp.eye(self.r):
            self.gmin = self.gmax = sp.S.One
        else:
            self.gmin = 1/sp.trace(self.G.inv())
            self.gmax = sp.trace(self.G)

    def cost(self, z):
        """Homogeneous logical cost on a unit ray in the support."""
        v = np.prod(z[None,:]**self.exponents, axis=1)
        return float(np.vdot(v,self.Af@v).real / np.vdot(z,self.Gf@z).real**(self.k-1))

    def physical_cost(self, ray):
        v = monomials(ray,self.k)
        return sp.cancel(sp.expand_complex((v.H*self.K*v)[0]) / (ray.H*ray)[0].expand()**self.k)

    def residual_gram(self, W):
        P = W
        for j in range(1,self.k):
            P = gram_product(P,j,self.G,1,self.r)
        return self.A-P


def ensemble_bound(p, rays, weights):
    """Return an exact physical ensemble, using a residual PSD correction."""
    active = [(rounded(w,36),u) for w,u in zip(weights,rays) if w>1e-12]
    columns = [(w/(u.H*u)[0].expand(),u) for w,u in active]
    S = sp.zeros(p.r)
    for w,u in columns:
        S += w*u*u.H
    S = S.applyfunc(sp.expand_complex)
    for shrink in [sp.S.One]+[1-sp.Rational(1,2**i) for i in range(36,-1,-1)]:
        try:
            repair = psd_terms((p.D-shrink*S).applyfunc(sp.expand_complex))
        except ValueError:
            continue
        result = []
        U = sp.S.Zero
        for w,u in [(shrink*w,u) for w,u in columns] + repair:
            if not w:
                continue
            v = (p.V*u).applyfunc(sp.expand_complex)
            prob = w*(v.H*v)[0].expand()
            result.append((prob,v))
            U += prob*p.physical_cost(v)
        return U,result
    raise ArithmeticError("residual repair failed")


def integer_parts(A):
    """Common denominator with arbitrary-precision integer real/imaginary parts."""
    nz = [(i,j,*v.expand(complex=True).as_real_imag()) for (i,j),v in A.todok().items()]
    den = math.lcm(*(int(x.q) for row in nz for x in row[2:]))
    R = np.zeros(A.shape,dtype=object)
    T = R.copy()
    for i,j,a,b in nz:
        R[i,j],T[i,j] = int(a*den),int(b*den)
    return R,T,den


def lift_integer(A,k,m,d):
    """Multiply homogeneous symbol by ||z||^(2(m-k)), exactly."""
    alpha, beta = powers(d,k), powers(d,m)
    loc = {b:i for i,b in enumerate(beta)}
    R,T,den = integer_parts(A)
    a = np.zeros((len(beta),len(beta)),dtype=object)
    b = a.copy()
    for h in powers(d,m-k):
        idx = [loc[plus(t,h)] for t in alpha]
        sub = np.ix_(idx,idx)
        w = multinomial(h)
        a[sub] += w*R
        b[sub] += w*T
    diag = np.array([multinomial(t) for t in beta],dtype=object)
    return a,b,den,diag


def _scaled_gram(A,k,m,d):
    if m < k:
        raise ValueError("lift order must be at least the degree")
    R,T,den,diag = lift_integer(A,k,m,d)
    scales = [1 << ((int(g).bit_length()-1)//2) for g in diag]
    common = max(scales)
    scale = np.array([common//s for s in scales],dtype=object)
    outer = np.outer(scale,scale)
    R,T = R*outer,T*outer
    den *= common**2
    B = diag*scale**2 # B/common**2 is the congruence of the monomial norm Gram
    return R,T,den,B,common


def _check_factor(scaled,s,lr,li,kden):
    R,T,den,B,common=scaled
    gr = lr@lr.T + li@li.T
    gi = li@lr.T - lr@li.T
    common_den = math.lcm(den,int(s.q)*common**2,kden**2)
    rr = R*(common_den//den)-gr*(common_den//kden**2)
    ri = T*(common_den//den)-gi*(common_den//kden**2)
    for i,b in enumerate(B):
        rr[i,i] -= int(s.p)*b*(common_den//(int(s.q)*common**2))
    error = sp.Rational(max((sum(abs(a)+abs(b) for a,b in zip(row,im)) for row,im in zip(rr,ri)),default=0),common_den)
    return s-error


def certified_min_symbol(A,k,m,d,with_proof=False):
    """Lower bound by an exact dyadic Gram factor and a rational residual."""
    scaled=_scaled_gram(A,k,m,d)
    R,T,den,B,common=scaled
    bf = np.array(B,dtype=float)/common**2
    af = (np.array(R,float)+1j*np.array(T,float))/den
    inv = 1/np.sqrt(bf)
    E = af*np.outer(inv,inv)
    lam = eigvalsh(E,subset_by_index=[0,0])[0]
    margin = 1e-9*max(1,np.linalg.norm(E,ord=np.inf))
    s = rounded(lam-margin,36)
    sf = float(s)
    for _ in range(8):
        try:
            L = np.linalg.cholesky(af-np.diag(sf*bf))
            break
        except np.linalg.LinAlgError:
            margin *= 10
            s = rounded(lam-margin,36)
            sf = float(s)
    else:
        L = np.zeros_like(af)
    kden = 1 << 35
    lr = np.array([[round(float(v)*kden) for v in row] for row in L.real],dtype=object)
    li = np.array([[round(float(v)*kden) for v in row] for row in L.imag],dtype=object)
    lower=_check_factor(scaled,s,lr,li,kden)
    if not with_proof:
        return lower
    return lower,dict(m=m,s=str(s),lr=lr.tolist(),li=li.tolist(),den=kden)


def verify_factor(A,k,d,proof):
    scaled=_scaled_gram(A,k,proof["m"],d)
    lr=np.asarray(proof["lr"],dtype=object)
    li=np.asarray(proof["li"],dtype=object)
    if lr.shape != scaled[0].shape or li.shape != lr.shape or proof["den"]<=0:
        raise ValueError("invalid factor shape or denominator")
    if any(type(x) is not int for x in [*lr.flat,*li.flat]) or type(proof["den"]) is not int:
        raise ValueError("factor must contain integers")
    return _check_factor(scaled,sp.Rational(proof["s"]),lr,li,proof["den"])
