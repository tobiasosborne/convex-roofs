"""Lobatto odd degree on a compressed spectrum, with a proved truncation charge."""
import json,sys,time,math
import numpy as np
from scipy.linalg import solve_sylvester
from noise_data import ROOT,OUT,save,save_field,cols,entropy_law,iv,low,high,norm,gamma,defect,signal
from cubic import ceiling
from operators import moment,lift,spectral_floor
from nodes import radau
from moment_caps import entropy_coeff
from refit import optimize,field_matrix,remove_indices
from thermal import probabilities,mix

def odd_coeff(B,nodes):
    pts=[(x,der) for x in nodes for der in [False,True]]+[(B,False)]
    n=len(pts);M=[];rhs=[]
    for a,der in pts:
        x=iv.mpf(float(a)); powers=range(1,n+1)
        M.append([i*x**(i-1) if der else x**i for i in powers])
        rhs.append(-(1+iv.ln(x))/iv.ln(2) if der else -x*iv.ln(x)/iv.ln(2))
    ans=iv.lu_solve(iv.matrix(M),iv.matrix(rhs))
    return np.array([low(ans[i]) for i in range(n)])

def project_price(v,rho,z,m,degree,N,steps,basis_error,band=False,keep=None):
    """rho is the nominal normalized logical density, in v coordinates."""
    start=time.perf_counter();D,k=v.shape;d=int(np.sqrt(D))
    amplitude=(z@v.T).reshape(-1,d,d);U,sv,Vh=np.linalg.svd(amplitude)
    p=sv*sv
    if degree%2:
        B=ceiling(v,d)
        # Gaussian nodes of x(B-x) times the empirical eigenvalue measure.
        x=p.ravel();weights=(p*np.maximum(0.,B-p)*m[:,None]).ravel()
        q=np.sqrt(weights/weights.sum());basis=[q]
        for j in range(1,(degree-1)//2):
            t=x*basis[-1]
            for _ in range(2):
                for b in basis:t-=b*(b@t)
            basis.append(t/np.linalg.norm(t))
        q=np.stack(basis,axis=1);nodes=np.linalg.eigvalsh(q.T@(x[:,None]*q))
        co=odd_coeff(B,nodes)
    else:B=None;nodes=radau(p,m,degree//2);co=entropy_coeff(nodes)
    phi=np.polynomial.polynomial.polyval(p,np.r_[0.,co])
    der=np.polynomial.polynomial.polyval(p,co*np.arange(1,degree+1))
    rad=phi.sum(axis=1)-(p*der).sum(axis=1)
    g=((U*(sv*(der+rad[:,None]))[:,None,:])@Vh).reshape(len(z),-1)@v.conj()
    law=(z.T*m)@z.conj();rhs=(g.T*m)@z.conj()
    w=solve_sylvester(law,law,rhs+rhs.conj().T);w=(w+w.conj().T)/2
    op=-w.copy();er=0.
    for j in range(1,N+1):
        if j<=degree:
            t,e,occ=moment(v.reshape(d,d,k),j);c=co[j-1]
            er+=abs(c)*e+gamma(16)*(norm(op)+abs(c)*norm(t));op+=c*t
        if j<N:op,er,occ=lift(op,er,occ)
    if steps:
        ch,history=optimize(op,occ,rho,steps);new=w+ch;new=(new+new.conj().T)/2
        update=field_matrix(new-w,*remove_indices(occ),len(op)).tocoo()
        er+=gamma(64*k+128)*np.sqrt(len(op))*(1+norm(new-w))+gamma(16)*(norm(op)+norm(update.data))
        op[update.row,update.col]-=update.data;w=new
    bound=spectral_floor(op,er)
    band_rows=[]
    if band:
        from cuts import split
        from noise_data import mm
        idx,wt=split(occ,N//2)
        from scipy.linalg import eigh
        eigen,vecs=eigh(op,subset_by_index=[0,min(240,len(op)-1)],check_finite=False)
        for modes in ((12,48,120) if idx.size>5000 else (12,48,120,240)):
            if modes>=len(op):continue
            Z=vecs[:,:modes]*np.sqrt(np.maximum(0.,eigen[modes]-eigen[:modes]))
            q,qe=mm(Z,Z.conj().T)
            bottom=spectral_floor(op+q,er+qe+gamma(8)*(norm(op)+norm(q)))['lo']
            splitZ=(Z[idx,:]*wt[:,:,None]).reshape(idx.size,modes)
            n1,n2=idx.shape
            if idx.size>5000:
                if n1!=n2:raise ValueError("use a smaller rectangular split")
                from ppt import upper_map
                cs=splitZ.T.reshape(modes,n1,n2)
                upper=upper_map(cs)+gamma(64*(N+1))*(1+norm(Z)**2)
            else:
                g,ge=mm(splitZ,splitZ.conj().T)
                pt=g.reshape(n1,n2,n1,n2).transpose(2,1,0,3).reshape(idx.size,idx.size)
                upper=-spectral_floor(-pt,ge+gamma(64*(N+1))*(1+norm(Z)**2))['lo']
            lower=bottom-upper-1e-12
            band_rows.append(dict(modes=modes,lower=lower,overlap_upper=upper))
        bound['lo']=max([bound['lo']]+[r['lower'] for r in band_rows])
    L=np.vdot(rho,w).real+bound['lo']-(3.1*np.sqrt(d)+3*norm(w)+2)*basis_error-gamma(32*k*k+128)*(1+norm(rho)*norm(w))
    loss=float(np.sum(m[:,None]*(-p*np.log2(np.maximum(p,1e-300))-phi)))
    if keep is not None:keep['W']=w
    return dict(rank=k,N=N,degree=degree,side=len(op),L=L,atom_loss=loss,seconds=time.perf_counter()-start,
                nodes=nodes.tolist(),B=B,bands=band_rows,shift=bound['lo'])
def cold_laws(k,degree,N,steps,band=0):
    a,e,f=signal(k);v=np.linalg.qr(a)[0];b=v.conj().T@a;rho=b@b.conj().T
    y=a@f;m=np.linalg.norm(y,axis=0)**2;z=(v.conj().T@y/np.sqrt(m)).T
    from common import fixture,Support
    from common import prepare
    basis=Support(fixture(k),np.zeros((k,k)))
    # Reuse the QR basis of the validated support by construction.
    assert np.array_equal(v,basis.v)
    row=project_price(v,rho,z,m,degree,N,steps,basis.qerr+e+gamma(32*len(a)+128),band)
    yp,ye=cols(a,e,f);row['U']=entropy_law(yp,ye);row['refit']=steps
    save(('band-' if band else '')+f'cheap-k{k}-j{degree}-n{N}.json',row)
    print('cheap',k,degree,N,row['L'],row['seconds'],flush=True)
def thermal(task):
    start=time.perf_counter();rec=np.load(OUT/'thermal-model.npz');h=rec['energies'];v=rec['frame'];D=len(v);d=int(np.sqrt(D))
    vd=defect(v);old=json.loads((OUT/'thermal.json').read_text())['rows'];rows=[];fields={}
    for k,j,n in task:
        for row in old[:4]:
            p,sq,sqe,_=probabilities(h,row['beta'])
            xs=[iv.exp(-iv.mpf(row['beta'])*(iv.mpf(float(x))-float(h[0]))) for x in h]
            ratio=sum(xs[k:])/sum(xs);t=high(ratio);mass=1-t;pk=p[:k]/sum(p[:k])
            if mass<.1:continue
            R=np.diag(pk);a=v[:,:k]*np.sqrt(pk);f=mix(a,24);y=np.sqrt(pk)[:,None]*f
            m=np.sum(abs(y)**2,axis=0);z=(y/np.sqrt(m)).T
            kept={};rec=project_price(v[:,:k],R,z,m,j,n,6,vd+1e-12+4*sqe/mass,keep=kept)
            fields[f"W-{row['target']}-{k}-{j}-{n}"]=kept['W']
            # Semiconvexity, with a simple variance bound (useful for t tiny).
            C=high(2/iv.ln(2)*iv.sqrt(iv.ln(d)**2+4/iv.exp(2)))
            charge=high(C*(iv.sqrt(t)+(iv.pi/2-1)*t))
            L=low((1-ratio)*rec['L']-charge)
            rec.update(target=row['target'],tail=t,truncation_charge=charge,full_L=L)
            rows.append(rec);print('thermal',k,row['target'],t,L,flush=True)
        save_field('logical-thermal-truncation.npz',**fields)
        save('thermal-truncation.json',dict(rows=rows,seconds=time.perf_counter()-start))
if __name__=='__main__':
    if sys.argv[1]=='thermal':thermal([tuple(map(int,x.split(':'))) for x in sys.argv[2:]])
    else:
        for case in sys.argv[1:]:cold_laws(*map(int,case.split(':')))

