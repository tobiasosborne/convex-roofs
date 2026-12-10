"""Deterministic four-angle cover of the rank-three signal rays."""
import sys,time,math,itertools
import numpy as np
from atlas import setup,base_data,local_matrices,cap_floor,field_means
from noise_data import OUT,save,signal,mean,defect,gamma,norm
from directions import Tables

def cells(m):
    # Sort moduli by a permutation. The first coordinate fixes global phase.
    top=math.atan(math.sqrt(2));step=top/m;z0=np.zeros(3,complex)
    for it in range(m):
        lt=it*step;ht=(it+1)*step;t=(lt+ht)/2
        n=max(1,math.ceil((math.pi/4)*math.sin(ht)/step))
        for iu in range(n):
            l=(math.pi/4)*iu/n;h=(math.pi/4)*(iu+1)/n;u=(l+h)/2
            if lt>math.atan(1/math.cos(h))+1e-12:continue
            a=math.sin(ht)*math.cos(l);b=math.sin(ht)*math.sin(h)
            na=max(1,math.ceil(2*math.pi*a/step));nb=max(1,math.ceil(2*math.pi*b/step))
            rad=min(1.,math.sqrt((step/2)**2+(math.sin(ht)*(h-l)/2)**2+(a*math.pi/na)**2+(b*math.pi/nb)**2)+2e-12)
            angles=np.meshgrid(np.arange(na)*(2*np.pi/na),np.arange(nb)*(2*np.pi/nb),indexing='ij')
            z=np.stack([np.full(na*nb,np.cos(t)),np.sin(t)*np.cos(u)*np.exp(1j*angles[0].ravel()),
                         np.sin(t)*np.sin(u)*np.exp(1j*angles[1].ravel())],axis=1)
            for perm in itertools.permutations(range(3)):yield z[:,perm],rad

def run(m,c):
    tic=time.perf_counter();a,e,f=signal(3);v,C,P,sv,W=setup(a,f,c)
    table=Tables(c,1.01,20,1536);ve=defect(np.column_stack([v,P]));qc=C-v@(v.conj().T@C)
    opts=[]
    for t in [.01,.05,.2]:
        for h0,scale in [(.2,.8),(.55,1.2),(1.2,1.8)]:
            hs=np.maximum(0.,scale*np.sqrt(400/t)*sv-h0)
            pad=(ve+gamma(128*400+1024)+1e-12)*100*(1+norm(C)+norm(W)+c+16)**2*(1+1/h0+max(hs))
            opts.append([t,h0,scale,hs,pad,float('inf')])
    count=0;worst=0.
    for grid,r in cells(m):
        for i in range(0,len(grid),256):
            z=grid[i:i+256];base=base_data(v,C,P,z,c,table);count+=len(z);worst=max(worst,r)
            for opt in opts:
                t,h0,scale,hs,pad,_=opt
                floor=cap_floor(z,r,local_matrices(z,base,c,W,h0,hs))
                opt[-1]=min(opt[-1],float(min(floor))-pad)
    rows=[]
    for t,h0,scale,hs,pad,l in opts:
        tail=c+h0;ww=v@(W+(l+tail)*np.eye(3))@v.conj().T+qc@v.conj().T+v@qc.conj().T-tail*np.eye(400)-(P*hs)@P.conj().T
        mm=field_means(ww,a,e)-pad
        for local in [False,True]:
            rows.append(dict(local=local,noise=t,L=mean(mm,t,local),h0=h0,scale=scale,shift=l,pad=pad))
    save(f'atlas-3-{c}-{m}.json',dict(rank=3,c=c,m=m,rows=rows,centers=count,radius=worst,seconds=time.perf_counter()-tic))
    print(m,count,[max(r['L'] for r in rows if r['noise']==t and not r['local']) for t in [.01,.05,.2]],flush=True)
if __name__=='__main__':run(int(sys.argv[1]),float(sys.argv[2]))

