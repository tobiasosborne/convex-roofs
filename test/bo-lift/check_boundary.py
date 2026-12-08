import numpy as np
# rf-duality St.6: H_h = W_h + e(W_h) I, f(q) = -sqrt q
for h in [-0.5,-1,-3,-10]:
    q=np.linspace(0,1,200001); e=np.min(-np.sqrt(q)-h*q)
    assert abs(e+1/(4*abs(h)))<1e-6, (h,e)
    assert np.all(h*q+e <= -np.sqrt(q)+1e-9)
print("rf-duality St.6 family feasible, values", [-1/(4*abs(h)) for h in [-0.5,-1,-3,-10]])
# bo-lift qubit nonattainment: Sym^2 C^2 basis |2,0>=|00>, |1,1>, |0,2>=|11>
def G(W):
    # dGamma(W) on Sym^2 in occupation basis for diagonal-free general W
    w00,w01,w11=W[0,0],W[0,1],W[1,1]
    s2=np.sqrt(2)
    dG=np.array([[2*w00, s2*np.conj(w01),0],[s2*w01, w00+w11, s2*np.conj(w01)],[0,s2*w01,2*w11]])
    H=np.zeros((3,3),complex); H[0,2]=H[2,0]=1
    return H-dG/2
best=-np.inf
rng=np.random.default_rng(0)
for _ in range(20000):
    A=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); W=(A+A.conj().T)*rng.uniform(0,20)
    v=W[0,0].real+np.linalg.eigvalsh(G(W))[0]; best=max(best,v)
assert best<0
for t in [1,10,100,1000]:
    W=np.diag([0,-t]).astype(complex); v=np.linalg.eigvalsh(G(W))[0]
    assert abs(v+2/(t+np.sqrt(t*t+4)))<1e-12
print("bo-lift qubit: random fields all <0 (best %.3g); W=-t|1><1| gives -2/(t+sqrt(t^2+4))"%best)
