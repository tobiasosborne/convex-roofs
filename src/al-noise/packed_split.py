"""Replay a continuum of explicit product subtractions using the portable cold law."""
import json,time,numpy as np
from noise_data import OUT,save,cols,entropy_law,prepare,fixture
from separable import rowpolar,top_products,weighted,extract,product_columns

def run():
    tic=time.perf_counter();a,ae=prepare(fixture(400));a=a.reshape(400,400)
    with np.load(OUT/'generic-9600-law.npz') as data:
        z=data['real'].astype(float)+1j*data['imag'].astype(float)
    u=rowpolar(z);y=a@u
    eig,V=np.linalg.eigh(a@a.conj().T)
    l,r=weighted(y,V[:,:36],np.minimum(2e4,eig[36]/np.maximum(eig[:36],1e-15)),cycles=3)
    records=[]
    # Stable recipe from the packed frame; literal product columns get their
    # own factor-error allowance in extract, independent of proposal quality.
    for load in (.05,.12,.19,.3,.6,.9):
        rec=extract(a,ae,u,l,r,load);rec['loading']=load;records.append(rec)
    save('generic-packed-splits.json',dict(input_seed=20281610,frame='generic-9600-law.npz',rows=records,seconds=time.perf_counter()-tic))
    print([(round(r['separable_weight'],5),round(r['U'],5)) for r in records],flush=True)
if __name__=='__main__':run()

