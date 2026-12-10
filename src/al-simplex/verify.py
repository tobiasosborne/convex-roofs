"""Independent verifier for the rational witnesses and preparations. Imports no solver code.
Command: bin/light -- .venv/bin/pytest -p no:cacheprovider test/al-simplex
"""
from itertools import product
from functools import lru_cache
from math import comb
import sympy as sp

R = sp.Rational


def require(ok):
    if not ok:
        raise ValueError("certificate check failed")



class EnclosureOverlap(ValueError):
    """The available enclosure does not decide the proposed inequality."""


def above(interval, target):
    lower, upper = interval
    if lower < target:
        require(upper >= target)
        raise EnclosureOverlap("refine the spectral or logarithm enclosure")


def vector(v):
    return sp.Matrix([R(x[0])+sp.I*R(x[1]) if isinstance(x,list) else R(x) for x in v])


def projector(v):
    require(v.norm()!=0)
    return (v*v.H/(v.H*v)[0]).applyfunc(sp.expand_complex)


@lru_cache(maxsize=16384)
def log2range(x, bits):
    # ln v = sum_{j>=1}(1-1/v)^j/j, after reduction to [1,2].
    x = R(x)
    n = 0
    while x<1:
        x *= 2
        n -= 1
    while x>=2:
        x /= 2
        n += 1
    def series(v):
        t = 1-1/v
        val = sum(t**j/j for j in range(1,bits+1))
        return val, val+t**(bits+1)/((bits+1)*(1-t))
    a,b = series(x)
    c,d = series(R(2))
    return n+a/d,n+b/c


def entropy_range(v,a,b,bits):
    p = projector(v)
    reduced = sp.Matrix(a,a,lambda j,k:sum(p[j*b+h,k*b+h] for h in range(b)))
    return spectral_range(reduced,bits)


def spectral_range(reduced,bits):
    variable = sp.Symbol("l")
    poly = sp.Poly(reduced.charpoly(variable).as_expr(),variable)
    low = high = 0
    for (x,y),mult in poly.intervals(eps=R(1,2**bits)):
        x,y = max(x,0),min(y,1)
        if y==0:
            continue
        if x==0:
            high += mult*2*sp.sqrt(y)
        else:
            low -= mult*x*log2range(y,bits)[1]
            high -= mult*y*log2range(x,bits)[0]
    return low, high


def polynomial_check(problem, cert, L, U):
    mean = tuple(map(R,problem["mean"]))
    d = len(mean)
    terms = [(R(c),p) for c,p in problem["terms"]]
    degree = max(1,*(sum(p) for _,p in terms))
    plane = list(map(R,cert["witness"]))
    def cost(n):
        return sum(c*sp.prod(v**k for v,k in zip(n,p)) for c,p in terms)
    actual = [R(0)]*d
    value = mass = 0
    for weight,ray in cert["ensemble"]:
        w,n = R(weight),list(map(R,ray))
        require(w>=0 and len(n)==d and sum(v*v for v in n)==1)
        mass += w
        value += w*cost(n)
        actual = [a+w*b for a,b in zip(actual,n)]
    require(mass==1 and tuple(actual)==mean and value<=U)
    if cert["method"]=="pure_bloch":
        require(sum(x*x for x in mean)==1 and len(plane)==1 and L<=plane[0]<=cost(mean))
        return
    require(len(plane)==d+1)
    base = plane[0]+sum(a*b for a,b in zip(mean,plane[1:]))
    t = sp.symbols(f"x:{d-1}")
    denom = 1+sum(v*v for v in t)
    for sign in (-1,1):
        nums = [2*v for v in t]+[sign*(2-denom)]
        expr = sum(c*sp.prod(v**k for v,k in zip(nums,p))*denom**(degree-sum(p)) for c,p in terms)
        expr += ((base-L-plane[0])*denom-sum(a*b for a,b in zip(plane[1:],nums)))*denom**(degree-1)
        poly = sp.Poly(expr,*t)
        if poly.is_zero:
            continue
        powers = poly.degree_list()
        stack = [(tuple((R(-1),R(1)) for _ in t),0)]
        while stack:
            box,k = stack.pop()
            # Homogenise each interval using t=(lo+hi*s)/(1+s), s>=0.
            # Coefficients in the positive orthant prove positivity.
            coeffs = {}
            for mon,c in poly.terms():
                vs = []
                for n,j,(lo,hi) in zip(powers,mon,box):
                    vs.append([sum(comb(j,l)*lo**(j-l)*hi**l*comb(n-j,h-l)
                                   for l in range(max(0,h-(n-j)),min(h,j)+1)) for h in range(n+1)])
                for idx in product(*(range(n+1) for n in powers)):
                    coeffs[idx] = coeffs.get(idx,0)+c*sp.prod(v[h] for v,h in zip(vs,idx))
            if min(coeffs.values())>=0:
                continue
            require(k<cert["proof"]["max_depth"])
            axis = k%len(t)
            lo,hi = box[axis]
            for interval in ((lo,(lo+hi)/2),((lo+hi)/2,hi)):
                stack.append((box[:axis]+(interval,)+box[axis+1:],k+1))


def formation_check(problem,cert,L,U,eps):
    a,b = problem["dims"]
    size = a*b
    def law(xs):
        rho = sp.zeros(size)
        atoms = []
        for weight,z in xs:
            w,v = R(weight),vector(z)
            require(w>=0 and len(v)==size)
            rho += w*projector(v)
            if w>0:
                atoms.append((w,v))
        require(rho.trace()==1)
        return rho,atoms
    rho,_ = law(problem["preparation"])
    output,atoms = law(cert["ensemble"])
    require(rho==output)
    bits = max(36,int(R(eps).q).bit_length()+24,cert.get("verification_bits",0))
    enclosures = [(w,entropy_range(v,a,b,bits)) for w,v in atoms]
    above((-sum(w*hi for w,(_,hi) in enclosures),-sum(w*lo for w,(lo,_) in enclosures)),-U)
    d = min(a,b)
    phi = sp.Matrix([int(i==j) for i in range(a) for j in range(b)])
    method = cert["method"]
    if method=="exchange":
        basis = sp.Matrix.hstack(*(vector(z) for z in cert["proof"]["basis"]))
        r = basis.cols
        gram = basis.H*basis
        require(basis.rank()==rho.rank()==r and basis.row_join(rho).rank()==r
                and gram.is_diagonal())
        co = list(map(R,cert["witness"]))
        require(len(co)==r*r)
        form = sp.diag(*co[:r])
        pos = r
        for j in range(r):
            for k in range(j+1,r):
                form[j,k] = (co[pos]+sp.I*co[pos+1])/2
                form[k,j] = sp.conjugate(form[j,k])
                pos += 2
        field = basis*gram.inv()*form*gram.inv()*basis.H
        objective = (rho*field).trace().expand(complex=True)
        if cert["proof"]["kind"]=="nonnegative_field":
            require(((objective-L)*gram-form).is_positive_semidefinite)
            return
        require(cert["proof"]["kind"]=="chart_cover")
        m = cert["proof"]["subdivisions"]
        require(type(m) is int and m>0)
        norms = list(gram.diagonal())
        # Use the exact chart radius and the sharper ray-entropy modulus.
        spread = 2*sum(map(abs,co))/min(norms)
        radius = sp.sqrt(2*(r-1)*max(norms)/min(norms))/m
        for pivot in range(r):
            for coords in product(range(m),repeat=2*(r-1)):
                t = [R(2*i+1-m,m) for i in coords]
                z = [x+sp.I*y for x,y in zip(t[::2],t[1::2])]
                z.insert(pivot,1)
                v = basis*sp.Matrix(z)
                threshold = L-objective+(field*projector(v)).trace()+(3*sp.sqrt(2*d)+spread)*radius
                above(entropy_range(v,a,b,bits),threshold)
        return
    if method=="conditional":
        which = cert["witness"]["marginal"]
        require(which in ("A","B") and cert["witness"]["at"]=="input")
        if which=="A":
            sub = sum((rho[j::b,j::b] for j in range(b)),sp.zeros(a))
        else:
            sub = sum((rho[i*b:(i+1)*b,i*b:(i+1)*b] for i in range(a)),sp.zeros(b))
        sub_lo,sub_hi=spectral_range(sub,bits)
        full_lo,full_hi=spectral_range(rho,bits)
        above((sub_lo-full_hi,sub_hi-full_lo),L)
        return
    alpha,beta = map(R,cert["witness"])
    require(L<=alpha+beta*(rho*projector(phi)).trace())
    if method=="nonnegative":
        require(beta==0 and alpha<=0)
    elif method=="pure":
        require(beta==0 and rho.rank()==1)
        above(entropy_range(atoms[0][1],a,b,bits),alpha)
    elif method=="bell_tangent":
        t = R(cert["proof"]["ratio"])
        require(d==2 and 0<t<1)
        p = t*t/(1+t*t)
        c = 2*t/(1+t*t)
        loglo,loghi = log2range(1/(t*t),2*bits)
        floor = -p*log2range(p,2*bits)[1]-(1-p)*log2range(1-p,2*bits)[1]
        lower,upper = t*loglo/(1-t*t),t*loghi/(1-t*t)
        ceiling = -p*log2range(p,2*bits)[0]-(1-p)*log2range(1-p,2*bits)[0]
        require(beta>=0)
        above((2*lower,2*upper),beta)
        above((floor-c*upper-beta/2,ceiling-c*lower-beta/2),alpha)

    elif method=="fidelity":
        require(beta==4*d)
        above(log2range(d,2*bits),alpha+4*d)
    elif method=="purity":
        q = R(cert["proof"]["cap"])
        require(0<q<=1 and beta==0)
        lo,hi=log2range(q,2*bits)
        above((-hi,-lo),alpha)
        # Test the compressed swap on an independently chosen, nonorthogonal symmetric basis.
        basis = rho.columnspace()
        pairs = [(v,w) for j,v in enumerate(basis) for w in basis[j:]]
        mats = []
        for v,w in pairs:
            mats.append(v*w.T+w*v.T)
        def entry(m,n):
            return sum(sp.conjugate(m[i*b+j,k*b+l])*
                       (q*n[i*b+j,k*b+l]-n[k*b+j,i*b+l])
                       for i,j,k,l in product(range(a),range(b),range(a),range(b)))
        check = sp.Matrix([[entry(m,n) for n in mats] for m in mats])
        require(check.is_positive_semidefinite)
    else:
        raise ValueError("unrecognised certificate")


def verify(instance,cert,tolerance):
    lo,hi,eps = map(R,(cert["L"],cert["U"],tolerance))
    require(eps>0 and 0<=hi-lo<=eps)
    if instance["kind"]=="bloch":
        require((cert["method"],cert["proof"]["kind"]) in
                (("exchange","bernstein"),("pure_bloch","rank_one")))
        polynomial_check(instance,cert,lo,hi)
    elif instance["kind"]=="formation":
        formation_check(instance,cert,lo,hi,eps)
    else:
        raise ValueError("unsupported input")
    return True
