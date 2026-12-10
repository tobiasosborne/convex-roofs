"""Formation in bits for a rational preparation of a bipartite state.
Command: bin/light -- .venv/bin/pytest -p no:cacheprovider test/al-simplex
"""
from itertools import product
from functools import lru_cache
import sympy as s

Q = s.Rational


def read_vector(values):
    def entry(v):
        return Q(v[0])+s.I*Q(v[1]) if isinstance(v, list) else Q(v)
    return s.Matrix([entry(v) for v in values])


def encode(v):
    return [[str(s.re(x)), str(s.im(x))] for x in v]


def norm2(v):
    return s.expand_complex(v.dot(v.conjugate()))


def ceil_sqrt(x):
    return int(s.ceiling(s.sqrt(x)))


@lru_cache(maxsize=8192)
def log_bounds(x, bits):
    """log2(x) by range reduction and the positive atanh series."""
    x = Q(x)
    if x <= 0:
        raise ValueError("positive log argument required")
    k = int(x.p).bit_length()-int(x.q).bit_length()
    if x < Q(2)**k:
        k -= 1
    def natural(m):
        u = (m-1)/(m+1)
        n = max(6, bits//2+3)
        v = 2*sum(u**(2*j+1)/(2*j+1) for j in range(n))
        return v, v+2*u**(2*n+1)/((2*n+1)*(1-u*u))
    lo, hi = natural(x/Q(2)**k)
    a, b = natural(Q(2))
    return k+lo/b, k+hi/a


def entropy(v, a, b, eta):
    """Isolate eigenvalues over the rationals. Bound -x log2 x by endpoint products."""
    z = v.reshape(a,b)
    sig = (z*z.H).applyfunc(s.expand_complex)/norm2(v)
    return state_entropy(sig,eta)


def state_entropy(sig,eta):
    bits = 12
    while True:
        lo = hi = Q(0)
        for (u,w), multiplicity in s.Poly(sig.charpoly().as_expr()).intervals(eps=Q(1,2**bits)):
            u, w = max(Q(0),u), min(Q(1),w)
            if w == 0:
                continue
            if u == 0:
                # -x ln x <= (2/e) sqrt(x), ln 2 >= 1/2.
                hi += multiplicity*2*Q(1,2**(bits//2))
                continue
            lo += multiplicity*u*max(0,-log_bounds(w,bits)[1])
            hi += multiplicity*w*(-log_bounds(u,bits)[0])
        step = Q(1,2**bits)
        low, high = s.floor(lo/step)*step, s.ceiling(hi/step)*step
        if high-low <= eta:
            return low, high
        bits *= 2


def purity_cap(basis, a, b):
    """Largest swap expectation on two symmetric copies, bounded by exact Sylvester tests."""
    from scipy.linalg import eigvalsh
    import numpy as np
    vecs = []
    for i, u in enumerate(basis):
        for v in basis[:i+1]:
            vecs.append(s.kronecker_product(u,v)+s.kronecker_product(v,u))
    t = s.Matrix.hstack(*vecs)
    # Swap the two Alice indices, retaining their respective Bob indices.
    perm = [((k*b+j)*a+i)*b+l for i,j,k,l in product(range(a),range(b),range(a),range(b))]
    g, m = (t.H*t).expand(complex=True), (t.H*t[perm,:]).expand(complex=True)
    try:
        approx = eigvalsh(np.array(m,complex),np.array(g,complex))[-1]
    except (ValueError, OverflowError, np.linalg.LinAlgError):
        return None
    q = Q(int(np.ceil(approx*4096))+1,4096)
    if 0 < q < 1 and (q*g-m).is_positive_definite:
        return q
    return None


class Formation:
    def __init__(self, data):
        self.a, self.b = data["dims"]
        if any(type(x) is not int or x < 1 for x in (self.a,self.b)):
            raise ValueError("positive subsystem dimensions required")
        self.atoms = [(Q(p),read_vector(v)) for p,v in data["preparation"]]
        if (not self.atoms or any(p <= 0 or len(v)!=self.a*self.b or norm2(v)<=0 for p,v in self.atoms)
                or sum(p for p,_ in self.atoms)!=1):
            raise ValueError("invalid input preparation")
        self.cached = {}
        self.basis = s.GramSchmidt(s.Matrix.hstack(*(v for _,v in self.atoms)).columnspace())
        self.B = s.Matrix.hstack(*self.basis)
        self.r = len(self.basis)
        self.norms = [norm2(v) for v in self.basis]
        self.coords = [tuple(s.expand_complex(v.dot(w.conjugate())/g)
                             for w,g in zip(self.basis,self.norms)) for _,v in self.atoms]
        self.target = tuple(sum(p*x for (p,_),x in zip(self.atoms,entries))
                            for entries in zip(*(self.column(z) for z in self.coords)))
        self.options = data.get("shortcuts", ["fidelity","purity","conditional"])
        if any(opt not in ("fidelity","purity","conditional") for opt in self.options):
            raise ValueError("unknown pricing shortcut")

    def ambient(self,z):
        return (self.B*s.Matrix(z)).applyfunc(s.expand_complex)

    def column(self,z):
        den = sum(g*s.expand_complex(x*s.conjugate(x)) for g,x in zip(self.norms,z))
        out = [s.expand_complex(x*s.conjugate(x))/den for x in z]
        for j in range(len(z)):
            for k in range(j+1,len(z)):
                t = s.expand_complex(z[j]*s.conjugate(z[k]))/den
                out.extend((s.re(t),s.im(t)))
        return tuple(out)

    def bounds(self,z,eta):
        key = (tuple(z),eta)
        if key not in self.cached:
            self.cached[key] = entropy(self.ambient(z),self.a,self.b,eta)
        return self.cached[key]

    def encode(self,z):
        return encode(self.ambient(z))

    def shortcut(self,eps):
        upper = sum(p*self.bounds(z,eps/16)[1] for (p,_),z in zip(self.atoms,self.coords))
        d = min(self.a,self.b)
        # Each candidate represents alpha I + beta |Phi><Phi|, Phi the embedded Bell ray.
        bits = max(20, int(Q(eps).q).bit_length()+10)
        candidates = [(Q(0),Q(0),"nonnegative",{})]
        if self.r == 1:
            candidates.append((self.bounds(self.coords[0],eps/16)[0],Q(0),"pure",{}))
        if "fidelity" in self.options:
            candidates.append((log_bounds(Q(d),bits)[0]-4*d,4*d,"fidelity",{}))
        fid = sum(p*s.expand_complex(abs(sum(v[i*self.b+i] for i in range(d)))**2)/
                  (d*norm2(v)) for p,v in self.atoms)
        if d==2 and "fidelity" in self.options and fid>Q(1,2):
            # Choose a rational Schmidt ratio near the measured overlap. The float
            # only suggests the tangent point; the inequality below is rational.
            import math
            conc = float(2*fid-1)
            ratio = Q(conc/(1+math.sqrt(max(0,1-conc*conc)))).limit_denominator(128)
            ratio = max(Q(1,128),min(Q(127,128),ratio))
            c = 2*ratio/(1+ratio**2)
            small = ratio**2/(1+ratio**2)
            factor = ratio/(1-ratio**2)
            loglo,loghi = log_bounds((1-small)/small,bits)
            slope_lo,slope_hi = factor*loglo,factor*loghi
            at_contact = -small*log_bounds(small,bits)[1]-(1-small)*log_bounds(1-small,bits)[1]
            step = Q(1,2**bits)
            alpha = step*s.floor((at_contact-c*slope_hi-slope_lo)/step)
            beta = step*s.floor(2*slope_lo/step)
            candidates.append((alpha,beta,"bell_tangent",{"ratio":str(ratio)}))
        def result():
            alpha,beta,kind,proof = max(candidates,key=lambda row:row[0]+row[1]*fid)
            l = alpha+beta*fid
            self.floor_record = dict(method=kind,L=str(l),witness=[str(alpha),str(beta)],proof=proof)
            if upper-l <= eps:
                return dict(**self.floor_record,U=str(upper),additions=0,
                            ensemble=[(str(p),encode(v)) for p,v in self.atoms])
        ans = result()
        if ans is None and "purity" in self.options and self.r<=3:
            cap = purity_cap(self.basis,self.a,self.b)
            if cap is not None:
                candidates.append((-log_bounds(cap,bits)[1],Q(0),"purity",{"cap":str(cap)}))
                ans = result()
        if ans is None and "conditional" in self.options:
            rho = sum((p*(v*v.H)/norm2(v) for p,v in self.atoms),s.zeros(self.a*self.b))
            mixed_upper = state_entropy(rho.applyfunc(s.expand_complex),eps/64)[1]
            for side,n in (("A",self.a),("B",self.b)):
                def entry(i,j):
                    if side=="A":
                        return sum(rho[i*self.b+k,j*self.b+k] for k in range(self.b))
                    return sum(rho[k*self.b+i,k*self.b+j] for k in range(self.a))
                marginal = s.Matrix(n,n,entry).applyfunc(s.expand_complex)
                lower = state_entropy(marginal,eps/64)[0]-mixed_upper
                if lower > Q(self.floor_record["L"]):
                    self.floor_record = dict(method="conditional",L=str(lower),
                                             witness={"at":"input","marginal":side},proof={})
                if upper-lower <= eps:
                    return dict(**self.floor_record,U=str(upper),additions=0,
                                ensemble=[(str(p),encode(v)) for p,v in self.atoms])
        return ans

    def seed(self):
        # +/- cancels both cross terms. Positive weights on all seeds can be reserved.
        cols = list(self.coords)
        for i,u in enumerate(self.coords):
            for v in self.coords[:i]:
                for t in (1,-1,s.I,-s.I):
                    z = tuple(s.expand_complex(x+t*y) for x,y in zip(u,v))
                    if any(z):
                        cols.append(z)
        self.initial = list(dict.fromkeys(cols))
        return self.initial

    def price(self,y,eps):
        # W has diagonal y_i and off-diagonal (y_R+i y_I)/2 in the basis form B* W B.
        offset = sum(map(abs,y[self.r:]))/min(self.norms)
        maximum = max(y[i]/self.norms[i] for i in range(self.r))+offset
        metadata = {"basis":[encode(v) for v in self.basis]}
        if maximum <= eps:
            return None,min(0,-maximum),dict(kind="nonnegative_field",**metadata)
        spread = 2*sum(map(abs,y))/min(self.norms)
        lip = 6*min(self.a,self.b)+spread
        scale = ceil_sqrt(2*(self.r-1)*max(self.norms)/min(self.norms))
        m = 1
        while True:
            sample_lo = None
            for pivot in range(self.r):
                ticks = [Q(2*i+1-m,m) for i in range(m)]
                for coords in product(ticks,repeat=2*(self.r-1)):
                    z = [a+s.I*b for a,b in zip(coords[::2],coords[1::2])]
                    z.insert(pivot,Q(1))
                    z = tuple(z)
                    price = sum(a*b for a,b in zip(y,self.column(z)))
                    lo,hi = self.bounds(z,eps/16)
                    if hi-price < -eps/2:
                        return z,None,None
                    sample_lo = lo-price if sample_lo is None else min(sample_lo,lo-price)
            lower = sample_lo-lip*Q(scale,m)
            if lower >= -eps:
                return None,min(0,lower),{"kind":"chart_cover","subdivisions":m,**metadata}
            m *= 2
