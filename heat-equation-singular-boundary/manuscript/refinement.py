import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from math import gamma
from pathlib import Path
import csv
root=Path(__file__).parent
critical=2*gamma(.75)**2/gamma(.25)**2
T=.28
cases=[('fixed',.1,.0007,0),('linear',.1,.0007,1),('holder 0.75',.1,.0007,.75),('holder 0.5',.1,.0007,.5),('holder 0.3',.1,.0007,.3),('coarse',.2,.0007,1),('half time step',.1,.00035,1),('fine',.05,.000175,1)]
fig,axs=plt.subplots(2,3,figsize=(10,6)); rows=[]
for name,h,dt,p in cases:
 x=np.linspace(-2,2,round(4/h)+1); z=np.linspace(0,2,round(2/h)+1); X,Y=np.meshgrid(x,x,indexing='ij'); u=np.exp(-((X[:,:,None]-.15)**2+Y[:,:,None]**2)/.5**2-(z[None,None,:]-.45)**2/.35**2)
 def zero():
  u[[0,-1],:,:]=0;u[:,[0,-1],:]=0;u[:,:,-1]=0
 zero(); nsteps=round(T/dt); dt=T/nsteps; ts=[]; vals=[]
 for n in range(nsteps+1):
  if n%max(1,nsteps//80)==0 or n==nsteps:
   ts.append(n*dt); vals.append([h**3*(u.sum()-.5*u[:,:,0].sum()),h**3*((u*u).sum()-.5*(u[:,:,0]**2).sum()),u.max()])
  if n==nsteps: break
  a=0 if p==0 else .42*(n*dt/T)**p
  V=critical/np.sqrt((X-a)**2+Y**2+.2**2)
  lap=(np.roll(u,1,0)+np.roll(u,-1,0)+np.roll(u,1,1)+np.roll(u,-1,1)-4*u)/h**2
  lap[:,:,1:-1]+=(u[:,:,2:]-2*u[:,:,1:-1]+u[:,:,:-2])/h**2
  lap[:,:,0]+=2*(u[:,:,1]-u[:,:,0])/h**2+2*V*u[:,:,0]/h
  u+=dt*lap;zero()
 assert np.isfinite(u).all() and u.min()>=-1e-12
 rows.append([name,h,dt,*vals[-1]])
 for j in range(3):
  if name in ['fixed','linear','holder 0.75','holder 0.5','holder 0.3']: axs[0,j].plot(ts,np.array(vals)[:,j],label=name)
  if name in ['linear','coarse','half time step','fine']: axs[1,j].plot(ts,np.array(vals)[:,j],label=name)
for i in range(2):
 for j,label in enumerate(['Mass','Squared L2 norm','Peak temperature']): axs[i,j].set(xlabel='Time',title=label);axs[i,j].grid(alpha=.2)
 axs[i,0].legend(fontsize=7)
fig.tight_layout();fig.savefig(root/'figures/refinement.pdf')
with open(root/'refinement.csv','w') as f:
 w=csv.writer(f);w.writerow(['case','h','dt','mass','L2_squared','peak']);w.writerows(rows)
