import numpy as np, json, sys
d=int(sys.argv[1]); r=int(sys.argv[2]); out=sys.argv[3]
rng=np.random.default_rng(11)
G=rng.normal(size=(d*d,r))+1j*rng.normal(size=(d*d,r)); rho=G@G.conj().T; rho/=np.trace(rho).real
np.save(out+'.npy',rho)
json.dump({"kind":"formation","dims":[d,d],"rho":[[[float(x.real),float(x.imag)] for x in row] for row in rho]},open(out,'w'))
