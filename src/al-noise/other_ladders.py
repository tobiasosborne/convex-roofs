"""Apply archived full-space fields to replacements in arbitrary axes at every k."""
import json,numpy as np
from noise_data import OUT,save,cols,signal,entropy_law,iv,low,high,norm,gamma,prepare,fixture,comp_means,mean
from remainders import dephased_means
def run():
    rng=np.random.default_rng(20281285);d=20
    l=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));r=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    pf,pe=prepare(np.kron(l,r).reshape(d,d,-1));pf=pf.reshape(400,-1);pe+=1e-13
    gf,ge=prepare(fixture(400));gf=gf.reshape(400,-1)
    genU=min(json.loads(q.read_text())['cold_U'] for q in OUT.glob('separable-*.json'))
    out=[]
    for k in (2,3,4,8):
        a,ae,f=signal(k);y,ye=cols(a,ae,f);u=entropy_law(y,ye);fields=[]
        for path in OUT.glob(f'field-k{k}-*.npz'):
            B=np.load(path)['B'];rec=json.loads(path.with_suffix('.json').read_text())
            W=B@B.conj().T
            md=sum(dephased_means(W,q[:,None],0.) for q in a.T)
            md-=(gamma(64*len(W)+128)+3*ae)*(1+norm(B)**2)*(2+norm(a)**2)
            ms=comp_means(B,a,ae)[0];pr=comp_means(B,pf,pe)[0];wi=comp_means(B,gf,ge)[0]
            for row in rec['rows']:fields.append((path.name,row['shift'],row['cap'],md,ms,pr,wi))
        for t in (.01,.05,.2):
            tt=iv.mpf(str(t))
            for kind in ['dephasing','product','wishart']:
                v=[]
                for name,c,cap,md,ms,pr,wi in fields:
                    base=mean(md,t,True) if kind=='dephasing' else low((1-tt)*float(ms)+tt*float(pr if kind=='product' else wi))
                    v.append((low(iv.mpf(base)/cap-c),name,c,cap))
                L,name,c,cap=max(v);U=high((1-tt)**(2 if kind=='dephasing' else 1)*u+(tt*genU if kind=='wishart' else 0))
                out.append(dict(rank=k,kind=kind,t=t,L=max(0.,L),U=U,field=name,shift=c,cap=cap))
    save('other-ladders.json',dict(product_seed=20281285,generic_upper=genU,rows=out))
if __name__=='__main__':run()

