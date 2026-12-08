"""Rebuild the figure with NumPy, SciPy and Matplotlib; run beside spectrum.csv."""
from pathlib import Path
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.stats import binom, norm
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from formation_fluctuations import local_parameters, schur_diagonal

here = Path(__file__).resolve().parent
t = 0.1
b, freq, width, _, _ = local_parameters(t)
N = 4096
n = np.arange(N+1)
off = -b*np.sqrt((n[:-1]+1)*(N-n[:-1]))
_, vec = eigh_tridiagonal(schur_diagonal(N), off, select='i', select_range=(0,1))
prob = np.mean(abs(vec)**2, axis=1)
prob[n >= N//2] = 0
prob /= prob.sum()
x = (n - N*t)/np.sqrt(N)
keep = abs(x) < 1.65
data = np.genfromtxt(here/'spectrum.csv', delimiter=',', names=True)
plt.rcParams.update({'font.size':9,'axes.spines.top':False, 'axes.spines.right':False,
                     'axes.labelcolor':'#253445','axes.edgecolor':'#576472',
                     'font.family':'DejaVu Sans','svg.fonttype':'none'})
fig, (ax, bx) = plt.subplots(1,2,figsize=(7.1,2.85),layout='constrained')
ax.plot(x[keep], np.sqrt(N)*prob[keep], color='#005e60', lw=2, label='Schur ground doublet')
ax.plot(x[keep], norm.pdf(x[keep],scale=np.sqrt(width)), color='#172a3e',
        linestyle='--', lw=1.5, label='Oscillator limit')
ax.plot(x[keep], np.sqrt(N)*binom.pmf(n[keep],N,t), color='#a74a28',lw=1.5,
        label='i.i.d. pure source')
ax.set(xlabel=r'Local coordinate $(n-Nt_*)/\sqrt{N}$',ylabel='Conditional density',
       title='Inside one formation well')
ax.legend(frameon=False,fontsize=7.5)
for key, label, c, marker in [('schur_gap','Schur yield','#005e60','o'),
                              ('type_gap','Empirical entropy','#a74a28','s')]:
    bx.plot(data['N'],data[key],color=c,marker=marker,ms=3.5,lw=1.2,label=label)
bx.axhline(freq,color='#172a3e',ls='--',lw=1.2,label='Oscillator limit')
bx.set(xscale='log', xlabel='Boson number', ylabel='Doublet spacing',
       title='Approach to the same frequency', ylim=(.87,2.15))
bx.legend(frameon=False,fontsize=7.5,loc='lower right')
for a in (ax,bx):
    a.grid(axis='y',alpha=.13)
fig.savefig(here/'Formation_fluctuations.pdf',bbox_inches='tight')
