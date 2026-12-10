"""Price the squared norm of a mixed holomorphic/antiholomorphic feature."""
import math,numpy as np
from noise_data import norm,gamma,mm,comp_means,defect
from operators import lift,spectral_floor
from polynomial_price import occupations
from moment_caps import weights

def gram_symbol(D,k,n):
    I,J=occupations(k,n+1),occupations(k,n);occ=occupations(k,2*n+1)
    where={a:i for i,a in enumerate(occ)}
    iz=np.repeat(np.arange(len(I)),len(J));jz=np.tile(np.arange(len(J)),len(I))
    wt=weights(I)[iz]*weights(J)[jz];end=weights(occ)
    ix=np.array([[where[tuple(x+y for x,y in zip(a,b))] for b in J] for a in I])
    G=np.zeros((len(occ),len(occ)),complex);absolute=np.zeros(G.shape,float)
    for l in range(0,len(wt),64):
        sl=slice(l,l+64);a=ix[iz[sl,None],jz[None,:]];b=ix[iz[None,:],jz[sl,None]]
        scale=(wt[sl,None]*wt[None,:])/(end[a]*end[b])
        dot=D[:,sl].conj().T@D
        np.add.at(G,(a,b),dot*scale)
        cn=np.linalg.norm(D[:,sl],axis=0)[:,None]*np.linalg.norm(D,axis=0)
        np.add.at(absolute,(a,b),cn*scale)
    count=math.comb(2*n+1,n)**2
    er=gamma(64*(D.shape[0]+count+2*n+30))*norm(absolute)
    return (G+G.conj().T)/2,er+gamma(8)*norm(G),occ
def factor_options(R,re,v,a,ae,k,n,N):
    if R.shape[1]>1500 or np.linalg.norm(R)<1e-9:return []
    u,s,h=np.linalg.svd(R,full_matrices=False)
    keep=s>1e-8;u=u[:,keep];s=s[keep];h=h[keep]
    opts=[]
    for power in (0.,.5):
        F=u*s**power;D=s[:,None]**(1-power)*h
        S,er=mm(F,D);df=norm(R-S)+er+re+gamma(16)*(norm(S)+norm(R))
        op,er,occ=gram_symbol(D,k,n)
        for _ in range(2*n+1,min(N,2*n+3)):op,er,occ=lift(op,er,occ)
        top=-spectral_floor(-op,er)['lo']
        fm=comp_means(F,a,ae)
        fm+=2*(gamma(128*max(len(v),F.shape[1],a.shape[1])+256)+4*ae)*(1+norm(F)**2)*(1+norm(a)**2)
        vf,xe=mm(v.conj().T,F)
        qerror=norm(vf)+xe+defect(v)*norm(F)
        fm+=qerror*(2*norm(F)+qerror)
        opts.append((top,fm,df))
    return opts

