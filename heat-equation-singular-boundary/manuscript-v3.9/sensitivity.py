"""Finite-box regularization sensitivity; independent of singular solvability."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from math import gamma
from pathlib import Path
critical=2*gamma(.75)**2/gamma(.25)**2
fig,ax=plt.subplots(figsize=(7,4))
for eps in [.2,.1]:
 for ratio in [.5,1,2]:
  h=.1; dt=.0007; x=np.linspace(-2,2,41); z=np.linspace(0,2,21); X,Y=np.meshgrid(x,x,indexing='ij'); u=np.exp(-((X[:,:,None]-.15)**2+Y[:,:,None]**2)/.5**2-(z[None,None,:]-.45)**2/.35**2)
  def zero():
   u[[0,-1],:,:]=0; u[:,[0,-1],:]=0; u[:,:,-1]=0
  zero(); vals=[]; times=[]
  for n in range(401):
   if n%10==0: vals.append(u[:,:,0].max()); times.append(n*dt)
   if n==400: break
   V=ratio*critical/np.sqrt((X-1.5*n*dt)**2+Y**2+eps**2)
   lap=(np.roll(u,1,0)+np.roll(u,-1,0)+np.roll(u,1,1)+np.roll(u,-1,1)-4*u)/h**2
   lap[:,:,1:-1]+=(u[:,:,2:]-2*u[:,:,1:-1]+u[:,:,:-2])/h**2
   lap[:,:,0]+=2*(u[:,:,1]-u[:,:,0])/h**2+2*V*u[:,:,0]/h
   u+=dt*lap; zero()
  ax.plot(times,vals,label=f'ratio={ratio:g}, eps={eps:g}',linestyle='-' if eps==.2 else '--')
ax.set(xlabel='Time',ylabel='Maximum boundary temperature'); ax.legend(fontsize=8,ncol=2); fig.tight_layout(); fig.savefig(Path(__file__).parent/'figures/sensitivity.pdf')
