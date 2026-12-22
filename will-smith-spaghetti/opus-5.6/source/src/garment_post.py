# Heals crushed cloth: where the knit is squeezed far below its rest size it is smoothed into soft folds; light smoothing in time.  work/garment.npy -> work/garment_s.npy
import numpy as np, scipy.sparse as sp, time; from scipy.ndimage import gaussian_filter1d as g1
t=time.time(); G=np.load('work/garment.npy').astype(np.float32); m=np.load('work/garment_meta.npz'); Q=m['Q']; V0=m['V0'].astype(np.float32); n=len(V0); nf=len(G); E=np.unique(np.sort(np.concatenate([Q[:,[i,(i+1)%4]] for i in range(4)]),1),axis=0); L0=np.linalg.norm(V0[E[:,0]]-V0[E[:,1]],axis=1)
A=sp.coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); deg=np.asarray(A.sum(1)).ravel(); P=(sp.diags(1/np.maximum(deg,1))@A).astype(np.float32); kind=m['kind']; pin=kind>0
G=g1(G,.8,axis=0,mode='nearest'); X=G.transpose(1,0,2).copy()     # vertex, frame, xyz
r=np.linalg.norm(X[E[:,0]]-X[E[:,1]],axis=2)/L0[:,None]; I=sp.coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[np.arange(len(E))]*1 if False else np.r_[np.arange(len(E)),np.arange(len(E))])),shape=(n,len(E))).tocsr(); I=sp.diags(1/np.maximum(deg,1))@I; bad=np.clip((.84-r)/.34,0,1)**1.; d=(I@bad).astype(np.float32); d=np.clip(d*1.9,0,1)
for _ in range(5): d=np.maximum(d*.985,P@d)
for _ in range(4): d=.5*d+.5*(P@d)
reg=m['reg']; seam=np.zeros(n); q=reg[E[:,0]]!=reg[E[:,1]]; seam[np.unique(E[q])]=1; from scipy.sparse.csgraph import dijkstra; ge=sp.coo_matrix((np.r_[L0,L0],(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); D=dijkstra(ge,indices=np.where(seam>0)[0],min_only=True); sm=np.clip(1.25-D/85.,0,1).astype(np.float32); print('armhole verts',int(seam.sum()),(sm>.5).sum())
d=g1(d,5.,axis=1,mode='nearest'); d=np.maximum(d,sm[:,None]); d=np.clip(d*1.25-.06,0,1); el=np.linalg.norm(V0-m['J1'][1],axis=1)+400*(reg!=1); d=np.maximum(d,np.clip(1.35-el/95.,0,.95)[:,None].astype(np.float32)); d[pin]=0; print('distressed share %.3f'%(d>.3).mean(),'%.1f s'%(time.time()-t))
mul=lambda Y:(P@Y.reshape(n,-1)).reshape(n,nf,3); w=(.05+.95*d)[...,None]; w[pin]=0
for _ in range(10): X+=w*.50*(mul(X)-X); X-=w*.53*(mul(X)-X)
S=X.copy(); wd=d[...,None]
for _ in range(46): S+=wd*.62*(mul(S)-S)
S[pin]=G.transpose(1,0,2)[pin]; np.save('work/garment_h.npy',S.transpose(1,0,2).astype(np.float32)); print('done %.1f s'%(time.time()-t),np.isfinite(S).all(),np.abs(S-G.transpose(1,0,2)).max())
