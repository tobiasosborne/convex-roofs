"""Compact, portable preparation: exact row polar of binary16 coordinates."""
import json,sys,time,hashlib
import numpy as np
from noise_data import OUT,save,entropy_law,prepare,fixture,norm,gamma,mm,defect,iv,high

def pack(f,path):
    np.savez_compressed(path,real=f.real.astype(np.float16),imag=f.imag.astype(np.float16))

def replay(a,ae,path):
    tic=time.perf_counter()
    with np.load(path,allow_pickle=False) as data:
        if data['real'].dtype!=np.float16 or data['imag'].dtype!=np.float16:raise ValueError("binary16 frame required")
        Z=data['real'].astype(float)+1j*data['imag'].astype(float)
    if Z.shape[0]!=a.shape[1] or not np.isfinite(Z).all():raise ValueError("wrong frame")
    initial=defect(Z.conj().T)
    if initial>=.1:raise ArithmeticError("row Gram too far from identity")
    error=0.;I=np.eye(len(Z))
    for _ in range(2):
        gram,ge=mm(Z,Z.conj().T);T=I-gram
        C,ce=mm(T,Z)
        rounded=.5*(ce+(ge+gamma(8)*(1+norm(gram)))*1.1)+gamma(16)*(norm(Z)+norm(C))
        # On the operator ball 1.1 the exact update has Lipschitz constant
        # (3+3*1.1²)/2<3.32, by expanding the three factors.
        error=high(iv.mpf(3.32)*error+rounded)
        Z=Z+.5*C
        if error>.005:raise ArithmeticError("polar iteration failed its norm budget")
    # Exact iterates have the same polar as the original frame and decreasing
    # singular defect. Compare the last exact iterate with its own polar.
    gramerr=defect(Z.conj().T)+error*(2.2+error)
    fe=error+gramerr
    y,ye=mm(a,Z);end=entropy_law(y,ye+fe+1.1*ae)
    return dict(U=end,atoms=Z.shape[1],initial_gram_error=initial,frame_error=fe,
                factor_error=ye+fe+1.1*ae,seconds=time.perf_counter()-tic,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())

def run(path):
    a,e=prepare(fixture(400));rec=replay(a.reshape(400,400),e,path)
    save('generic-packed.json',dict(input_seed=20281610,frame=path.name,**rec))
    print(rec,flush=True)
if __name__=='__main__':run(OUT/sys.argv[1])

