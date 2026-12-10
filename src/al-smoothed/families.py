"""Numerical Wootters contact manifolds. Run from repository root with bin/light."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import null_space

J=np.kron([[0,-1j],[1j,0]],[[0,-1j],[1j,0]])


def entropy_curve(c):
    p=(1-np.sqrt(max(0.,1-min(1.,c)**2)))/2
    return -p*np.log2(max(1e-300,p))-(1-p)*np.log2(max(1e-300,1-p))


def takagi(b):
    q=b.T@J@b
    vals,u=np.linalg.eigh(np.block([[q.real,-q.imag],[-q.imag,-q.real]]))
    r=b.shape[1];t=u[:r,-1:-r-1:-1]+1j*u[r:,-1:-r-1:-1]
    t[:,1:]*=1j
    return b@t,vals[-1:-r-1:-1]


def null_frame(a,rng):
    # Pick a random rotation before each trace-zero diagonalisation.
    basis=np.linalg.qr(rng.normal(size=a.shape))[0]
    rows=[]
    while basis.shape[1]>1:
        s,v=np.linalg.eigh(basis.T@a@basis)
        if max(abs(s))<1e-12:
            rows.extend(basis.T)
            return np.array(rows)
        lo,hi=s[0],s[-1]
        z=(np.sqrt(max(0,hi))*v[:,0]+np.sqrt(max(0,-lo))*v[:,-1])/np.sqrt(hi-lo)
        rows.append(basis@z)
        basis=basis@null_space(z[None,:])
    return np.array(rows+[basis[:,0]])


def check(rank,seed):
    rng=np.random.default_rng(seed)
    while True:
        orig=rng.normal(size=(4,rank))+1j*rng.normal(size=(4,rank))
        orig/=np.linalg.norm(orig)
        b,s=takagi(orig)
        C=s[0]-s[1:].sum()
        if C>.08 and C<.85 and s[-1]>.005:
            break
    d=np.diag(np.r_[s[0],-s[1:]]);g=b.conj().T@b;a=d-C*g.real
    ell,v=np.linalg.eigvalsh(g)[[0,-1]]
    T=1+s[0]/ell; f=entropy_curve(C)
    root=np.sqrt(1-C*C);b1=C*np.arctanh(root)/(root*np.log(2))
    Y=np.sqrt(v/(2*s[-1]*b1))
    Z=v*(np.sqrt(6*np.log(2))+np.sqrt(T/b1))+3*np.linalg.norm(d-C*g,2)*Y
    ev=np.linalg.eigvalsh(a)
    mu=min(1/(4*Y**2),ell/v/(Y+2*Z/np.sqrt(ev[-1]*min(abs(ev))))**2)
    inv=np.linalg.pinv(b)
    def slack(t):
        t=t/np.linalg.norm(b@t)
        return entropy_curve(abs(t@d@t))-f-b1*(np.vdot(t,d@t).real-C)
    # A null frame formed by diagonalising A alone would repeat the same
    # extremal eigenvectors. Split the cone using different null directions.
    def sample_basis():
        eig,rot=np.linalg.eigh(a)
        x=rng.normal(size=rank-1)
        z=rot@np.r_[x,np.sqrt(-np.dot(eig[:-1],x*x)/eig[-1])]
        z/=np.linalg.norm(z)
        q=null_space(z[None,:])
        return np.vstack([z,null_frame(q.T@a@q,rng)@q.T])
    t=np.concatenate([sample_basis() for _ in range(4)])
    atoms=t@b.T
    weights=np.linalg.norm(atoms,axis=1)**2/4
    atoms/=np.linalg.norm(atoms,axis=1)[:,None]
    proj=atoms[:,:,None]*atoms[:,None,:].conj()
    pmat=np.vstack([proj.reshape(len(t),-1).real.T,proj.reshape(len(t),-1).imag.T])
    fs=np.linalg.svd(pmat,compute_uv=False)
    m=len(t);n=2*rank-2
    # Work in an orthonormal basis of the support for the mean and its jets.
    qv=np.linalg.qr(b)[0]
    hs=[]; mean_cols=[]; jaccols=[]; profiles=[]
    for wt,z in zip(weights,atoms):
        u=qv@null_space((z.conj()@qv)[None,:])
        angular=np.column_stack([u,1j*u])
        z0=qv.conj().T@z
        def hermvec(p):
            ans=list(np.diag(p).real)
            for i in range(rank):
                for j in range(i):
                    ans.extend([np.sqrt(2)*p[i,j].real,np.sqrt(2)*p[i,j].imag])
            return np.array(ans)
        mean_cols.append(hermvec(np.outer(z0,z0.conj())))
        jaccols.extend([wt*hermvec(qv.conj().T@(np.outer(x,z.conj())+np.outer(z,x.conj()))@qv) for x in angular.T])
        h=2e-4;mat=np.zeros((n,n))
        for i in range(n):
            for j in range(i+1):
                mat[i,j]=mat[j,i]=sum(si*sj*slack(inv@(z+h*(si*angular[:,i]+sj*angular[:,j])))
                                for si in [-1,1] for sj in [-1,1])/(4*h*h)
        hs.append(wt*mat)
        profiles.append(np.linalg.eigvalsh(mat))
    from scipy.linalg import block_diag
    Bmat=np.array(mean_cols+jaccols).T
    H=block_diag(np.zeros((m,m)),*hs)
    jac=np.block([[H,Bmat.T],[Bmat,np.zeros((rank**2,rank**2))]])
    sv=np.linalg.svd(jac,compute_uv=False)
    grid=rng.normal(size=(2000,rank))+1j*rng.normal(size=(2000,rank))
    return dict(rank=rank,seed=seed,concurrence=float(C),value=f,growth_lower=float(mu),
                frame_atoms=m,frame_dimension=int((fs>1e-8).sum()),frame_min_sv=float(min(fs[fs>1e-8])),
                sliced_min_sv=float(min(sv[sv>1e-6])),min_weight=float(min(weights)),
                face_inradius_lower=float(ell),max_tangent_hessian=float(np.max(np.abs(np.array(profiles)[:,:rank-2]))),
                min_normal_hessian=float(np.min(np.array(profiles)[:,rank-2])),
                max_contact_slack=float(max(abs(slack(x)) for x in t)),
                reconstructed_mean_error=float(np.linalg.norm(np.einsum("i,ijk->jk",weights,proj)-orig@orig.conj().T)),
                min_random_slack=float(min(slack(x) for x in grid)))


if __name__=="__main__":
    data=[check(r,317+i) for r in [3,4] for i in range(3)]
    p=Path(__file__).resolve().parents[2]/"runs/al-smoothed/wootters-families.json"
    p.write_text(json.dumps(data,indent=2)+"\n")
