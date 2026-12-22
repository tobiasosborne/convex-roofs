"""An atlas on a small subspace gives a field on the WHOLE physical space.
One validated Schmidt test at each center, followed by a k by k Schur complement.
"""
import sys,time,json,math
import numpy as np
from noise_data import OUT,ROOT,save,save_field,cols,signal,iv,low,high,norm,gamma,defect,mean,comp_means
from direct import spectral_models,log2_enclosed
from directions import Tables

def tangent(v,z,c):
    d=int(np.sqrt(len(v)));a=(z@v.T).reshape(-1,d,d)
    u,s,w=np.linalg.svd(a,full_matrices=False)
    t=s*(c-np.log2(np.maximum(s*s,1e-300)))
    return ((u*t[:,None,:])@w).reshape(len(z),-1)
def samples(k,n,rng):
    z=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k));return z/np.linalg.norm(z,axis=1)[:,None]

def setup(a,frame,c,seed=51):
    d=int(np.sqrt(len(a)));k=a.shape[1];v=np.linalg.qr(a)[0]
    rng=np.random.default_rng(seed);sample=samples(k,800,rng)
    y=a@frame;ma=np.sum(abs(y)**2,axis=0);atoms=(y/np.sqrt(ma)).T@v.conj()
    z=np.r_[atoms,sample];weights=np.r_[.60*ma/ma.sum(),np.full(len(sample),.40/len(sample))]
    b=tangent(v,z,c);b-= (b@v.conj())@v.T
    C=((b.T*weights)@z.conj())@np.linalg.inv((z.T*weights)@z.conj())
    res=b-z@C.T
    P,sv,_=np.linalg.svd(res.T*np.sqrt(weights),full_matrices=False)
    keep=min(len(v)-k,70);P=P[:,:keep]
    P-=v@(v.conj().T@P);P,_=np.linalg.qr(P)
    co=np.linalg.lstsq(v,y/np.sqrt(ma),rcond=None)[0].T
    gx=tangent(v,co,0.)@v.conj()
    from scipy.linalg import solve_sylvester
    rho=(co.T*ma)@co.conj();rhs=(gx.T*ma)@co.conj()
    W=solve_sylvester(rho,rho,rhs+rhs.conj().T);W=(W+W.conj().T)/2
    return v,C,P,sv[:keep],W

def bloch_grid(m):
    z=[];delta=[]
    for j in range(m):
        h=np.pi/m;t=(j+.5)*h;cnt=max(1,int(np.ceil(2*m*math.sin(t))))
        for f in np.arange(cnt)*(2*np.pi/cnt):
            z.append([math.cos(t/2),np.exp(1j*f)*math.sin(t/2)])
            delta.append(math.sin(h/4+math.sin(t)*np.pi/(2*cnt))+2e-12)
    return np.array(z),np.array(delta)

def base_data(v,C,P,z,c,tab):
    # Literal physical gradient candidates, not an assumption about derivatives.
    g=tangent(v,z,c);d=tab.d
    _,s,_,er,_,_=spectral_models(g.reshape(-1,d,d))
    alpha=tab.homogeneous((s+er[:,None])**2)
    vg=g@v.conj();qg=g-vg@v.T
    qc=C-v@(v.conj().T@C)
    qnorm=np.sum(abs(qg)**2,axis=1)
    return (vg,alpha,qnorm,qg@P.conj(),qg.conj()@qc,P.conj().T@qc,qc.conj().T@qc)

def local_matrices(z,base,c,W,h0,hs):
    vg,alpha,qnorm,qp,gC,PC,CC=base
    w=(hs/(h0+hs))/h0
    qhh=qnorm/h0-(abs(qp)**2)@w
    mixed=gC/h0-(qp.conj()*w)@PC
    cterm=CC/h0-PC.conj().T@(w[:,None]*PC)
    # E = V*G z* + z G*V - (alpha + QG* H^-1 QG) zz* - cI-W
    #     + z G*Q H^-1 QC + adjoint - C*Q H^-1 QC.
    right=vg.conj()+mixed
    cross=z[:,:,None]*right[:,None,:]
    return (cross+cross.conj().transpose(0,2,1)-
            (alpha+qhh)[:,None,None]*z[:,:,None]*z[:,None,:].conj()-
            (c*np.eye(len(W))+W+cterm)[None])
def cap_floor(z,delta,mat):
    mz=(mat@z[:,:,None])[:,:,0];value=(z.conj()*mz).sum(axis=1).real
    grad=np.linalg.norm(mz-value[:,None]*z,axis=1)
    eigen,frame=np.linalg.eigh(mat)
    adj=frame.conj().transpose(0,2,1);k=mat.shape[1]
    eps=gamma(64*k+128);fn=lambda a:np.linalg.norm(a,axis=(1,2))
    basis=2*fn(adj@frame-np.eye(k))+eps*(1+fn(frame)**2)
    if np.max(basis)>.25:raise ArithmeticError("cap eigensystem failed polar replay")
    residual=2*fn((frame*eigen[:,None,:])@adj-mat)
    lowev=eigen[:,0]-residual-(3*basis+eps)*(1+fn(mat)+np.max(abs(eigen),axis=1))
    return np.maximum(lowev,value-2*delta*grad-delta**2*np.maximum(0.,value-lowev))
def field_means(W,a,err):
    d=int(np.sqrt(len(a)));W=(W+W.conj().T)/2
    ba=np.einsum("abcb->ac",W.reshape(d,d,d,d));bb=np.einsum("abad->bd",W.reshape(d,d,d,d))
    g=a.reshape(d,d,-1);pa=np.einsum("abk,cbk->ac",g,g.conj());pb=np.einsum("abk,ack->bc",g,g.conj())
    out=[np.vdot(a,W@a).real,np.vdot(ba,pa).real/d,np.vdot(bb,pb).real/d,np.trace(W).real/d**2]
    return np.array(out)-(gamma(64*(d*d+a.shape[1])+128)+3*err)*(1+norm(W))*(1+norm(a)**2)

def run(k,c,m,steps=None):
    if k!=2:raise ValueError("use chart_atlas for other ranks")
    start=time.perf_counter();a,e,f=signal(k);v,C,P,sv,W=setup(a,f,c);d=20
    z,rad=bloch_grid(m);tab=Tables(c,1.01,d,1536)
    batches=[(z[i:i+128],rad[i:i+128],base_data(v,C,P,z[i:i+128],c,tab)) for i in range(0,len(z),128)]
    # The exact columns [V,L] are the polar of the literal concatenated frame.
    ve=defect(np.column_stack([v,P]));qc=C-v@(v.conj().T@C)
    rows=[]
    for noise in [.01,.05,.2]:
        opts=[]
        for scale in [.5,1.,2.,4.]:
            for h0 in [.15,.50,1.5,4.]:
                hs=np.maximum(0.,scale*np.sqrt(d*d/noise)*sv-h0)
                pad=(ve+gamma(128*d*d+1024)+1e-12)*100*(1+norm(C)+norm(W)+c+16)**2*(1+1/h0+max(hs))
                shift=min(np.min(cap_floor(zz,dd,local_matrices(zz,bb,c,W,h0,hs))) for zz,dd,bb in batches)-pad
                tail=c+h0;ww=v@(W+(shift+tail)*np.eye(k))@v.conj().T+qc@v.conj().T+v@qc.conj().T-tail*np.eye(d*d)-(P*hs)@P.conj().T
                mm=field_means(ww,a,e)-pad
                opts.append((mean(mm,noise,False),mean(mm,noise,True),mm,h0,scale,shift,pad))
        for local in (False,True):
            x=max(opts,key=lambda x:x[int(local)])
            rows.append(dict(local=local,noise=noise,L=x[int(local)],h0=x[3],scale=x[4],shift=x[5],pad=x[6]))
    save_field(f"logical-atlas-{k}-{c}-{m}.npz",V=v,W=W,C=qc,P=P,sv=sv)
    save(f"atlas-{k}-{c}-{m}.json",dict(rows=rows,rank=k,c=c,m=m,centers=len(z),seconds=time.perf_counter()-start))
    print(k,c,m,[(a["local"],a["noise"],round(a["L"],4)) for a in rows],flush=True)
if __name__=="__main__":
    for case in sys.argv[1:]:
        k,c,m=case.split(":");run(int(k),float(c),int(m))

