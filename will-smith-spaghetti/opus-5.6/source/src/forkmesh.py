# The fork as one stamped piece of steel: plan outline (tines, rounded slots, neck, handle) extruded along the centre line with soft edges.  -> work/fork.npz
import sys, numpy as np, time; sys.path.insert(0,'src'); import forkgeo as fg; from sdf import Field, mesh, vnormals
t0=time.time(); h=.30; lo=np.array([-13.6,-9.6,-1.2]); hi=np.array([13.6,8.4,199.4]); f=Field(lo,hi,h); nx,ny,nz=f.F.shape; x=(f.lo[0]+np.arange(nx)*h)[:,None]; z=(f.lo[2]+np.arange(nz)*h)[None]; Z=z[0]
smin=lambda a,b,k:(lambda q:np.minimum(a,b)-q*q*k*.25)(np.maximum(k-np.abs(a-b),0)/k); smax=lambda a,b,k:-smin(-a,-b,k)
w=np.interp(Z,[-2,0,3,12,30,51],[1.45,1.45,2.0,2.7,3.25,3.70]); xo=9.75*(1-.05*np.clip(1-Z/20,0,1)); zk=np.array([-2.,0,3,8,14,22,30,38,45,51,57,63,70,78,88,100,125,155,180,192,198,201.])
wk=np.r_[np.interp(zk[:9],Z,xo+w/2),[11.95,11.85,10.9,8.75,5.8,3.85,3.2,3.7,5.2,7.1,7.0,4.6,2.4]]; W=fg._spl(np.clip(Z,-2,201),zk,wk); outer=(np.abs(x)-W[None])/np.sqrt(1+np.gradient(W,h)**2)[None]
plan=smax(outer,z-198.,5.); END=45.8
for c in(-6.5,0.,6.5):      # three slots with round ends
    xc=c*(1-.05*np.clip(1-Z/20,0,1)); g=(6.5*(1-.05*np.clip(1-Z/20,0,1))-w)/2; ge=np.interp(END,Z,g); dx=np.abs(x-xc[None]); s_=np.where(z<END,dx-g[None],np.hypot(dx,z-END)-ge); plan=smax(plan,-s_,.35)
plan=smax(plan,-z,1.1)
T=np.interp(Z,[0,3,20,47,62,80,100,140,180,198],[.95,1.4,1.8,2.1,2.5,3.6,3.9,3.1,2.5,1.9]); cy=fg.cy(Z); y=f.lo[1]+np.arange(ny)*h
for j,yy in enumerate(y):
    dish=.10*np.clip(1-((Z-60)/26)**2,0,1)*(np.abs(x)/6.)**2      # slightly hollowed bowl
    b=np.abs(yy-cy[None]-dish)-T[None]/2; r=np.minimum(.80,T[None]*.42); qa,qb=plan+r,b+r; f.F[:,j,:]=np.sqrt(np.maximum(qa,0)**2+np.maximum(qb,0)**2)+np.minimum(np.maximum(qa,qb),0)-r
V,Q=mesh(f,relax=3,keep=1); np.savez('work/fork.npz',V=V.astype(np.float32),Q=Q.astype(np.int32)); print('fork',V.shape,Q.shape,V.min(0).round(2),V.max(0).round(2),'%.1f s'%(time.time()-t0))
