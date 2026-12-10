"""White and local-depolarizing ladders on the same Wishart signals as al-copies."""
import sys,json,time,numpy as np
from noise_data import OUT,save,signal,cols,entropy_law,gradient_field,comp_means,mean,iv,high,low
from resolvent import moments,certificate

def run(k,degree,N,c,t,steps=9):
    a,e,f=signal(k);y,er=cols(a,e,f);upper=entropy_law(y,er)
    B=gradient_field(a,f,c,t)
    # Literal normalization shrinks evaluation coefficients. The returned scale
    # multiplies B B*, so no isometry convention is needed for this field.
    B=B/np.linalg.norm(B,2)
    start=time.perf_counter();pre=moments(B,degree,N)
    m=comp_means(B,a,e)
    name=f"field-k{k}-c{c}-t{t}-j{degree}-n{N}"
    np.savez_compressed(OUT/(name+".npz"),B=B)
    rows=[]
    for shift in sorted(set([c,1.3,2.,3.])):
        cap,proof=certificate(B,shift,pre,[0.,.32,.56,.78,1.],steps)
        endpoints=[]
        for loc in (False,True):
            for noise in (0.,.01,.05,.2):
                L=low(iv.mpf(mean(m,noise,loc))/cap-shift)
                U=high(iv.mpf(upper)*(1-iv.mpf(str(noise)))**(2 if loc else 1))
                endpoints.append(dict(local=loc,noise=noise,L=L,U=U))
        rows.append(dict(shift=shift,cap=cap,regions=proof,endpoints=endpoints))
        print(k,shift,round(cap,5),[round(x["L"],4) for x in endpoints[:4]],flush=True)
    save(name+".json",dict(rank=k,degree=degree,N=N,c=c,transverse=t,means=m.tolist(),
                           top=pre[0],root_U=upper,rows=rows,seconds=time.perf_counter()-start))
if __name__=="__main__":
    for case in sys.argv[1:]:
        k,j,n,c,t,steps=case.split(":");run(int(k),int(j),int(n),float(c),float(t),int(steps))

