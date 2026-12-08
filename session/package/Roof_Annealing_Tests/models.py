"""Objectives and reference decompositions. The solver receives only cost, gradient and rho."""
from itertools import combinations
import numpy as np
from scipy.linalg import qr


def unit(z):
    return z/np.linalg.norm(z,axis=-1,keepdims=True)


def haar(rng,n,d):
    return unit(rng.normal(size=(n,d))+1j*rng.normal(size=(n,d)))


def projectors(z):
    return z[..., :,None]*z[...,None,:].conj()


def hermitian_basis(d):
    B=[]
    for j in range(1,d):
        a=np.zeros(d)
        a[:j]=1
        a[j]=-j
        B.append(np.diag(a/np.linalg.norm(a)).astype(complex))
    for j,k in combinations(range(d),2):
        a=np.zeros((d,d),complex); a[j,k]=a[k,j]=1/np.sqrt(2)
        B.append(a)
        a=a.copy(); a[j,k]*=-1j; a[k,j]*=1j
        B.append(a)
    return np.array(B)


def features(z,basis):
    return (projectors(z).reshape(-1,z.shape[-1]**2)@basis.transpose(0,2,1).reshape(len(basis),-1).T).real


def coords(mat,basis):
    return np.einsum('ij,aji->a',mat,basis).real


class Variance:
    name='variance4'
    def __init__(self):
        V=np.array([[4,1+1j,-1j,1],[1j,4,1-1j,0],[1,-1j,4,1+1j],[0,1,1j,4]],complex)
        self.rays=unit(V.T)
        self.weights=np.array([.42,.29,.19,.10])
        self.rho=self.weights@projectors(self.rays).reshape(4,-1)
        self.rho=self.rho.reshape(4,4)
        B=V@np.diag([-1.35,-.4,.45,1.3])@np.linalg.inv(V)
        self.A=(B+B.conj().T)/2
        self.A2=self.A@self.A
        self.witness=self.A2-B.conj().T@B
        self.truth=float(np.trace(self.rho@self.witness).real)
        self.decoy=None
    def cost(self,z):
        Az=z@self.A.T
        return np.sum(abs(Az)**2,axis=-1)-np.sum(z.conj()*Az,axis=-1).real**2
    def costgrad(self,z):
        Az=self.A@z; e=np.vdot(z,Az).real
        return np.vdot(Az,Az).real-e*e,self.A2@z-2*e*Az


class Sextic:
    def __init__(self,flat=False):
        self.flat=flat
        self.name='flat6' if flat else 'six3'
        self.rot=qr(haar(np.random.default_rng(591),3,3).T)[0]
        self.pairs=[(0,1),(0,2),(1,2)]
        base=np.eye(3)
        rays=unit(np.array(list(base)+[base[j]+base[k] for j,k in self.pairs]))
        self.rays=rays@self.rot.T
        self.weights=np.array([.28,.21,.17,.15,.11,.08])
        self.rho=np.einsum('i,ijk->jk',self.weights,projectors(self.rays))
        self.witness=np.zeros((3,3),complex)
        self.truth=0.
        self.decoy=unit(np.ones(3))@self.rot.T
    def cost(self,z):
        x=z@self.rot.conj()
        s=4*abs(x[...,0]*x[...,1]*x[...,2])**2
        for i,j in self.pairs:
            s+=abs(x[...,i]*x[...,j]*(x[...,i]-x[...,j]))**2
        return s*(1-abs(x[...,0])**2) if self.flat else s
    def costgrad(self,z):
        x=self.rot.conj().T@z
        a,b,c=x
        p=a*b*c
        val=4*abs(p)**2
        grad=4*p*np.array([b*c,a*c,a*b]).conj()
        for i,j in self.pairs:
            a,b=x[i],x[j]
            t=a*b*(a-b)
            val+=abs(t)**2
            grad[i]+=t*np.conj(2*a*b-b*b)
            grad[j]+=t*np.conj(a*a-2*a*b)
        if self.flat:
            h=1-abs(x[0])**2
            grad*=h
            grad[0]-=val*x[0]
            val*=h
        return val,self.rot@grad
