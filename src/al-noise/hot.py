"""Separate a known thermal ball part, then pay the entropy of positive excess."""
import json,numpy as np
from thermal import probabilities
from noise_data import OUT,save,iv,high,low
def run():
    h=np.load(OUT/'thermal-model.npz')['energies'];D=len(h);out=[]
    # Bisection only proposes bracketing points. The signs are checked with
    # interval arithmetic on the literal Gibbs energies below.
    left,right=0.,.1
    for _ in range(50):
        beta=(left+right)/2
        w=np.exp(-beta*(h-h[0]));w/=w.sum()
        if w@w<1/(D-1):left=beta
        else:right=beta
    trial=[left-1e-9,right+1e-9]
    bracket=[]
    for beta in sorted([.014,.035,.036,.04,.055,.08,.15,.4,1.,*trial]):
        p,s,er,purity=probabilities(h,beta)
        xs=[iv.exp(-iv.mpf(beta)*(iv.mpf(float(x))-float(h[0]))) for x in h];z=sum(xs)
        probs=[x/z for x in xs];rad=iv.sqrt(sum((q-1/iv.mpf(D))**2 for q in probs))
        rs=1/iv.sqrt(iv.mpf(D)*(D-1));ball=high(rad)<=low(rs)
        if beta in trial:
            if beta==trial[0] and not ball:raise ArithmeticError("lower bracket is outside the separable ball")
            if beta==trial[1] and low(rad)<=high(rs):raise ArithmeticError("upper bracket is unresolved")
            bracket.append(beta)
        if ball:U=weight=0.
        else:
            width=1-D*probs[-1];dist=rad/width
            weight=high((rad-rs)/(dist-rs));U=high(iv.mpf(weight)*iv.ln(20)/iv.ln(2))
        out.append(dict(beta=beta,ground=p[0],ball=bool(ball),residual_weight=weight,U=U))
    save('thermal-hot.json',out)
    save('thermal-ball-bracket.json',dict(beta_inside=bracket[0],beta_outside=bracket[1]))
if __name__=='__main__':run()

