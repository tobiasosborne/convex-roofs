"""Rigorous positive field pricing by covering only global maximizing directions."""
import json,math,sys,time,itertools
import numpy as np
from noise_data import iv,low,high,norm,gamma,OUT,save,save_field,cols,signal,entropy_law,gradient_field,comp_means,mean
from direct import log2_enclosed
from bounds import spec_error
class Tables:
    def __init__(self,shift,Btop=1.1,localdim=20,ngrid=768):
        self.c=shift;self.top=Btop;self.n=ngrid
        self.v=np.r_[0.,np.geomspace(.008,.22,29),.3,.5,1.]
        p=np.arange(ngrid+1)*Btop/ngrid
        self.d=localdim
        self.axes=np.unique(np.r_[0.,.20,.38,.55,.72,.88,1.])
        self.reg=[];cache={}
        for lo,hi in zip(self.axes[:-1],self.axes[1:]):
            # 2^c/e^2 is the curvature change. Optional; rounding it UP
            # preserves the enclosure. The range ordering alone suffices.
            cap=min(hi,1-lo,2**shift/math.exp(2)*(1+1e-10))
            out=[]
            for l,h in [(0.,cap),(lo,hi)]:
                if (l,h) not in cache:
                    q=np.unique(np.r_[l,np.linspace(l,h,1401),np.clip(np.geomspace(1e-18,1,1000),l,h),h])
                    lg=log2_enclosed(q[1:]);slope=1/(shift-lg-2e-12*(1+abs(lg)))
                    # Concave upper hull of the grid rectangles. Propose a
                    # majorant of slope as a function of the LEFT q endpoint,
                    # then check the upper polygon against EVERY discarded point.
                    x=q[:-1];active=[]
                    for i in range(len(x)):
                        while len(active)>=2:
                            a,b=active[-2:]
                            if (slope[b]-slope[a])*(x[i]-x[b])>=(slope[i]-slope[b])*(x[b]-x[a]):break
                            active.pop()
                        active.append(i)
                    inds=np.array(active);res=max(0.,max(slope-np.interp(x,x[inds],slope[inds])))+1e-11
                    # For increasing p/v the best vertex increases. The
                    # following maximum is explicit, for every retained point.
                    grid=np.empty((len(self.v),len(p)))
                    for i,v in enumerate(self.v):
                        grid[i]=np.max(p[:,None]*slope[inds]-v*x[inds],axis=1)+res*Btop+1e-11
                    cache[l,h]=grid.T.copy()
                out.append(cache[l,h])
            self.reg.append(out)
    def score(self,p):
        """Upper on max sum p_i/(c-log q_i) for descending componentwise upper p."""
        a=np.asarray(p)*self.n/self.top
        if np.max(a)>self.n:raise ValueError("table does not cover singular values")
        ix=np.minimum(np.maximum(0,np.floor(a).astype(int)),self.n-1);w=np.clip(a-ix,0.,1.)
        result=np.zeros(len(a))
        for tail,peak in self.reg:
            tailv=np.zeros((len(a),len(self.v)))
            for j in range(1,a.shape[1]):
                t=tail[ix[:,j]];tailv+=t+(tail[ix[:,j]+1]-t)*w[:,j,None]
            pp=peak[ix[:,0]]
            value=pp+(peak[ix[:,0]+1]-pp)*w[:,0,None]+tailv+self.v
            result=np.maximum(result,np.min(value,axis=1))
        return result+1e-9*(1+self.top/self.c)*self.d
    def homogeneous(self,p):
        p=np.asarray(p); scale=p.sum(axis=1)
        if np.any(scale<=0): raise ValueError("nonzero directions required")
        unit=p/scale[:,None]*(1+gamma(8))
        return self.score(unit)*scale*(1+gamma(16))

def rayscores(B,z,tab):
    d=tab.d;k=B.shape[1];op=norm(B)
    a=(z@B.T).reshape(-1,d,d)
    # Fast SVD with explicit polar-frame residual and both unitary defects.
    from direct import spectral_models
    _,s,_,e,_,_=spectral_models(a)
    err=e+gamma(32*k+64)*op+2e-12*op
    return tab.score((s+err[:,None])**2)
def cp2(B,tab,m):
    """Bloch polar midpoint grid. FS angle is half the spherical angle."""
    z=[];radii=[]
    for j in range(m):
        h=np.pi/m;t=(j+.5)*h
        count=max(1,int(np.ceil(2*m*math.sin(t))))
        for f in np.arange(count)*(2*np.pi/count):
            z.append([math.cos(t/2),np.exp(1j*f)*math.sin(t/2)])
            # Path down a meridian then along the mid-latitude.
            radii.append(h/4+math.sin(t)*np.pi/(2*count)+3e-12)
    z=np.array(z);vals=[]
    for j in range(0,len(z),128):vals.extend(rayscores(B,z[j:j+128],tab))
    return max(np.array(vals)/(np.cos(radii)**2))*(1+1e-10),len(z)
def chart(B,tab,budget,batch=192):
    from heapq import heappush,heappop
    k=B.shape[1];n=2*(k-1);heap=[];uid=0
    lim=norm(B)**2/tab.c
    def push(boxes):
        nonlocal uid
        zs=[];rads=[];good=[]
        for i,x,h,parent in boxes:
            near=np.maximum(0,abs(x)-h)
            if np.any(near[:k-1]**2+near[k-1:]**2>1+1e-13):continue
            u=x[:k-1]+1j*x[k-1:];z=np.insert(u,i,1.);z/=np.linalg.norm(z)
            d2=float(h@h)/(1+near@near)*(1+1e-12)+1e-13
            zs.append(z);rads.append(d2);good.append((parent,i,x,h))
        if not zs:return
        vals=rayscores(B,np.array(zs),tab)
        for (parent,i,x,h),v,r in zip(good,vals,rads):
            bound=min(parent,v/(1-r)*(1+1e-10) if r<1 else lim)
            heappush(heap,(-bound,uid,i,x,h));uid+=1
    push([(i,np.zeros(n),np.ones(n),lim) for i in range(k)])
    splits=0
    while splits<budget:
        boxes=[]
        for _ in range(min(batch,len(heap),budget-splits)):
            b,_,i,x,h=heappop(heap);j=h.argmax();hw=h.copy();hw[j]/=2
            y=x.copy();y[j]+=hw[j];z=x.copy();z[j]-=hw[j]
            boxes.extend([(i,y,hw,-b),(i,z,hw,-b)]);splits+=1
        push(boxes)
    return -heap[0][0],uid
def direct(k,c,trans,shift,budget,name=None):
    a,e,f=signal(k);B=gradient_field(a,f,c,trans);B/=np.linalg.norm(B,2)
    start=time.perf_counter();tab=Tables(shift)
    bound,count=cp2(B,tab,budget) if k==2 else chart(B,tab,budget)
    m=comp_means(B,a,e)
    if name:save_field(f"logical-{name}.npz",B=B)
    return dict(k=k,c=c,trans=trans,shift=shift,budget=budget,cap=bound,count=count,seconds=time.perf_counter()-start,
                endpoints=[dict(local=s,noise=p,L=low(iv.mpf(mean(m,p,s))/bound-shift)) for s in (False,True) for p in (0.,.01,.05,.2)])
if __name__=="__main__":
    for case in sys.argv[1:]:
        k,c,t,shift,budget=case.split(":");name="cover-"+case.replace(":","-")
        row=direct(int(k),float(c),float(t),float(shift),int(budget),name)
        save(name+".json",row)
        print(case,row["cap"],[(x["noise"],round(x["L"],4)) for x in row["endpoints"][:4]],row["seconds"],flush=True)

