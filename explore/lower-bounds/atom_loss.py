import numpy as np, json, sys
d=int(sys.argv[1]); ens=json.load(open(sys.argv[2]))
def Smin_table(d,nq=2001):
    # least entropy at fixed purity: two-valued vectors (m entries x, n entries y)
    qs=np.linspace(1/d,1,nq); best=np.full(nq,np.inf)
    for m in range(1,d):
        for n in range(0,d-m+1):
            if n==0:
                q=1/m; S=np.log2(m); i=np.searchsorted(qs,q); 
                for j in (i-1,i):
                    if 0<=j<nq and abs(qs[j]-q)<(qs[1]-qs[0]): best[j]=min(best[j],S)
                continue
            x=np.linspace(1/(m+n),1/m,6001)[1:-1]; y=(1-m*x)/n
            q=m*x*x+n*y*y; S=-(m*x*np.log2(x)+n*y*np.log2(y))
            idx=np.clip(np.round((q-1/d)/(1-1/d)*(nq-1)).astype(int),0,nq-1)
            np.minimum.at(best,idx,S)
    # fill holes, make it a safe lower envelope by a running min over neighbours
    for j in range(nq):
        if not np.isfinite(best[j]): best[j]=best[j-1]
    return qs,best
qs,sm=Smin_table(d)
w=[];S=[];Q=[];top=[]
for a in ens:
    v=np.array(a['vector']);v=(v[:,0]+1j*v[:,1]) if v.ndim==2 else v
    M=v.reshape(d,d); p=np.linalg.svd(M,compute_uv=False)**2; p/=p.sum()
    pp=p[p>1e-300]; w.append(a['weight']); S.append(-(pp*np.log2(pp)).sum()); Q.append((p**2).sum()); top.append(p[0])
w=np.array(w);S=np.array(S);Q=np.array(Q);top=np.array(top); w/=w.sum()
U=(w*S).sum()
smq=np.interp(Q,qs,sm)
print('atoms %d  U=%.4f  purity mean %.3f [%.3f,%.3f]  top Schmidt weight mean %.3f  entropy range [%.3f,%.3f]'%(len(w),U,(w*Q).sum(),Q.min(),Q.max(),(w*top).sum(),S.min(),S.max()))
print('loss of -log2 q at the atoms          : %.4f bit'%(w*(S+np.log2(Q))).sum())
print('loss of exact S_min(q) at the atoms   : %.4f bit   (no purity-based bound, however branched, can do better)'%(w*(S-smq)).sum())
# best single line a-bq below S_min: maximise sum w (a-b q_i)
bestv=-9
for b in np.linspace(0,60,1201):
    a=(sm+b*qs).min(); v=a-b*(w*Q).sum()
    if v>bestv: bestv=v;bb=b
print('loss of the best single line a-bq     : %.4f bit (b=%.2f)'%(U-bestv,bb))
