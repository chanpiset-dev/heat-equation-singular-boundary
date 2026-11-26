import numpy as np
import matplotlib.pyplot as plt
from math import factorial
from pathlib import Path
p=Path(__file__).parent/'figures'
plt.rcParams.update({'font.family':'serif','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
def save(name):
 plt.tight_layout(); plt.savefig(p/(name+'.pdf')); plt.close()
t=np.linspace(0,2,300)
plt.figure(figsize=(5.8,2.7))
for n in [1,2,3,5]: plt.plot(t,sum(t**k/factorial(k) for k in range(n)),label=f'n={n}')
plt.plot(t,np.exp(t),'k--',label='exact'); plt.xlabel('t'); plt.ylabel('iterate'); plt.legend(ncol=3); save('example_iteration')
h=np.logspace(-5,0,200); plt.figure(figsize=(5.8,2.7))
for g in [.25,.5,.75]: plt.loglog(h,h**(g-.5),label=fr'$\gamma={g}$')
plt.xlabel('time increment'); plt.ylabel('normalized displacement'); plt.legend(); save('example_trajectory')
r=np.linspace(-4,4,401); plt.figure(figsize=(5.8,2.7))
for y in [.2,.5,1,2]:
 v=np.empty_like(r); np.divide(2*np.arctan(r/y),np.pi*r,out=v,where=r!=0); v[r==0]=2/(np.pi*y); plt.plot(r,v,label=f'y={y}')
plt.xlabel('tangential coordinate'); plt.ylabel('harmonic profile'); plt.legend(); save('example_harmonic')
