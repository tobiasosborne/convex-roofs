"""A polynomial matrix upper certificate for a low-rank full-space field.
The small polynomial lives on the field factor's columns, not on the ambient state.
"""
import math,time
import numpy as np
from scipy.optimize import linprog
from scipy.sparse.linalg import eigsh
from noise_data import iv,low,high,norm,gamma
from direct import log2_enclosed
from operators import moment,lift,spectral_floor
from cubic import ceiling
from polynomial_price import occupations

def moments(B,degree,N):
    d=int(np.sqrt(len(B)));k=B.shape[1];top=ceiling(B,d)
    # Choose the scale first. beta_i(Bz)^2 / top belongs to [0,1].
    mats=[];errs=[];occ=None
    for j in range(1,N+1):
        for i in range(len(mats)):mats[i],errs[i],_=lift(mats[i],errs[i],occ)
        if j<=degree:
            m,e,occ=moment(B.reshape(d,d,k),j)
            sc=top**(-j);e=e*abs(sc)+gamma(16*j+32)*norm(m)*abs(sc)
            mats.append(m*sc);errs.append(e)
        else:occ=occupations(k,j)
    return top,np.array(mats),np.array(errs)

def envelope(x,shift,v,lo,hi,fine):
    # For q in a closed interval, bound x*g(q) by its upper endpoint and
    # -v*q by its lower endpoint. This needs v>=0. A convex function of x.
    if not 0<=lo<=hi<=1 or not v>=0 or not shift>=.1:raise ValueError("invalid scalar envelope")
    if hi==0:return np.zeros_like(x),np.zeros_like(x)
    n=4096 if fine else 180
    qs=np.unique(np.r_[lo,np.linspace(lo,hi,n+1),np.clip(np.geomspace(1e-14,1,n//3),lo,hi),hi])
    if len(qs)==1:qs=np.r_[lo,hi]
    right=qs[1:];left=qs[:-1] if fine else qs[1:]
    logs=log2_enclosed(right)
    recip=1/(shift-logs-2e-12*(1+abs(logs)))
    out=np.empty_like(x);win=np.empty_like(x)
    for i in range(0,len(x),80):
        a=x[i:i+80,None]*recip-v*left
        ids=np.argmax(a,axis=1);out[i:i+80]=np.max(a,axis=1);win[i:i+80]=right[ids]
    return out+gamma(64)*(1+max(x)/shift+v),win

def highest(mat):
    if len(mat)<=36:
        l,u=np.linalg.eigh(mat);return l[-1],u[:,-1]
    l,u=eigsh(mat,k=1,which="LA",v0=np.ones(len(mat)),tol=2e-6,maxiter=3000)
    return l[0],u[:,0]

def region(B,top,mats,errs,shift,lo,hi,initial,iters=8):
    # Sorted q. Once q_max in [lo,hi], every other q is <= min(hi,1-lo).
    deg=len(mats);d=int(np.sqrt(len(B)));tailmax=min(hi,1-lo)
    y=np.unique(np.r_[np.linspace(0,1,69)**2,np.linspace(0,1,46)])
    poly=np.vander(y,deg+1,increasing=True)
    optcuts=[initial];constraints=[];rhs=[]
    def add(v):
        for peak,(a,b) in enumerate([(0.,tailmax),(lo,hi)]):
            _,q=envelope(top*y,shift,v,a,b,False)
            g=np.where(q>0,1/(shift-log2_enclosed(np.maximum(q,1e-300))),0.)
            constraints.append(np.column_stack([-poly,-q,-np.full(len(q),float(peak)),np.zeros(len(q))]))
            rhs.append(-top*y*g)
    add(.03);add(.3);add(1.)
    choices=[]
    for _ in range(iters):
        uA=np.column_stack([np.full(len(optcuts),d),np.asarray(optcuts),np.zeros((len(optcuts),2)),-np.ones(len(optcuts))])
        sol=linprog(np.r_[np.zeros(deg+1),1.,1.,1.],A_ub=np.vstack(constraints+[uA]),
                    b_ub=np.r_[np.concatenate(rhs),np.zeros(len(optcuts))],
                    bounds=[(-2500,2500)]*(deg+1)+[(0,8),(-8,8),(-100,100)],method="highs")
        if not sol.success:raise ArithmeticError(sol.message)
        coef=sol.x[:deg+1];v,delta=sol.x[-3:-1]
        op=np.einsum("i,ijk->jk",coef[1:],mats)
        val,z=highest(op);optcuts.append(np.einsum("i,kij,j->k",z.conj(),mats,z,optimize=True).real)
        add(v)
        tail,_=envelope(top*y,shift,v,0.,tailmax,False)
        peak,_=envelope(top*y,shift,v,lo,hi,False)
        miss=max(0.,max(tail-poly@coef),max(peak-poly@coef-delta))
        choices.append((d*coef[0]+val+v+delta+d*miss,coef.copy(),float(v),float(delta)))
    _,coef,v,delta=min(choices,key=lambda z:z[0])
    # Certificate away from knots. The scalar envelopes being majorized are
    # convex in y, so only interpolation of the proposed polynomial costs error.
    y=np.linspace(0,1,1025);P=np.polynomial.polynomial.polyval(y,coef)
    tail,_=envelope(top*y,shift,v,0.,tailmax,True);peak,_=envelope(top*y,shift,v,lo,hi,True)
    der2=sum(i*(i-1)*abs(c) for i,c in enumerate(coef))
    rad=der2/(8*1024**2)+gamma(64*deg+128)*(1+sum(abs(coef))+abs(delta)+top/shift+v)
    et=max(0.,float(max(tail-P)+rad));ep=max(0.,float(max(peak-P-delta)+rad))
    op=np.einsum("i,ijk->jk",coef[1:],mats)
    er=float(abs(coef[1:])@errs)+gamma(32*deg+64)*sum(abs(c)*norm(m) for c,m in zip(coef[1:],mats))
    roof=-spectral_floor(-op,er)["lo"]
    cap=high(d*iv.mpf(coef[0])+roof+v+delta+(d-1)*iv.mpf(et)+ep)
    return dict(cap=cap,interval=[lo,hi],v=v,delta=delta,coeff=coef.tolist(),tail_error=et,peak_error=ep)

def certificate(B,shift,pre,parts,steps=8):
    top,m,e=pre
    init=np.trace(m,axis1=1,axis2=2).real/len(m[0])
    rows=[region(B,top,m,e,shift,x,y,init,steps) for x,y in zip(parts[:-1],parts[1:])]
    return max(a["cap"] for a in rows),rows

