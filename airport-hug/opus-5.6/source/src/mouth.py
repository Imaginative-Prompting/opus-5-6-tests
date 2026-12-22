"""NORA's mouth, seen close: the sculpt left an open pocket half a centimetre deep at each corner of the mouth, and the groove under the nose ran in a step onto the lip.
Each pocket gets a small roll of skin just under the surface that follows the lips round it; the groove is smoothed. Both are stored in work/static_NORA.npz (applied by lib/earfix.apply), then src/scalp.py has to run again.
python3 src/mouth.py"""
import sys,os; sys.path.insert(0,'src/lib')
import numpy as np, head as H
from scipy.spatial import cKDTree
S=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1)); C=H.NORA; fn='work/static_NORA.npz'; d=dict(np.load(fn)); ne=len(d['ear_v'])
if 'nose_v' in d:                                      # an earlier run: take its piece off again
    k=len(d['rest'])-len(d['nose_v']); d['Q']=d['Q'][(d['Q']<k).all(1)]
    for a in ('rest','col','wet','scalp','sss'): d[a]=d[a][:k]
N=len(d['rest']); m=N-ne; X=d['rest'][:m].astype(float)*100; mz,mw=C['mouth_z'],C['mouth_w']
# ---- the rolls in the corners
def roll(sd,na=16,nl=22):
    P=np.array([[1.80,-2.24],[1.99,-2.36],[2.18,-2.27],[2.34,-2.10]]); t=np.linspace(0,1,nl); s=np.linspace(0,1,len(P)); c=np.stack([np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1]),np.full(nl,mz+.02)],1)
    for _ in range(3): c[1:-1]=.5*c[1:-1]+.25*(c[:-2]+c[2:])
    r=.135*np.interp(t,[0,.25,.55,.85,1],[.10,.55,1,.85,.12]); T=np.gradient(c,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); up=np.array([0,0,1.0]); b=np.cross(T,up); a=np.linspace(0,2*np.pi,na,endpoint=False)
    V=(c[:,None]+r[:,None,None]*(np.cos(a)[None,:,None]*b[:,None]+1.15*np.sin(a)[None,:,None]*up)).reshape(-1,3); V[:,0]*=sd
    F=[]; 
    for i in range(nl-1):
        for j in range(na): q=[i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j]; F.append(q if sd<0 else q[::-1])
    return V,np.array(F)
A,FA=roll(1); B,FB=roll(-1); V=np.vstack([A,B]); F=np.vstack([FA,FB+len(A)])
near=np.where((np.abs(np.abs(X[:,0])-mw)<1.0)&(np.abs(X[:,2]-mz)<.8)&(X[:,1]<-1.2))[0]; dd,j=cKDTree(X[near]).query(V,k=24); w=1/(dd**2+.02); w/=w.sum(1,keepdims=True); nn=near[j]
d['nose_v']=(V*.01).astype(np.float32); d['nose_nn']=nn.astype(np.int32); d['nose_w']=w.astype(np.float32)
d['rest']=np.vstack([d['rest'],d['nose_v']]).astype(np.float32); d['Q']=np.vstack([d['Q'],F+N]).astype(d['Q'].dtype); c=np.ones((len(V),d['col'].shape[1]),np.float32); q=S((np.abs(V[:,0])-1.90)/.30)[:,None]; c[:,:3]=q*np.array([.26,.105,.080])+(1-q)*np.array([.12,.038,.032]); d['col']=np.concatenate([d['col'],c]); d['wet']=np.concatenate([d['wet'],np.zeros(len(V),np.float32)])
for a in ('scalp','sss'): d[a]=np.concatenate([d[a],np.zeros(len(V),np.float32)])
# ---- the groove: relax the skin there towards its neighbours
Q=d['Q']; Q=Q[(Q<m).all(1)]; w=S((.66-np.abs(X[:,0]))/.28)*S((X[:,2]+5.32)/.22)*S((-4.02-X[:,2])/.16)*(X[:,1]<-2.62); r=w>0; E=np.vstack([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); E=np.vstack([E,E[:,::-1]]); E=E[r[E[:,0]]]; Y=X.copy(); ids=np.where(r)[0]; pos=np.full(m,-1); pos[ids]=np.arange(len(ids)); e0=pos[E[:,0]]; cnt=np.bincount(e0,minlength=len(ids))[:,None]
for it in range(int(sys.argv[1]) if len(sys.argv)>1 else 34):
    av=np.stack([np.bincount(e0,Y[E[:,1],k],minlength=len(ids)) for k in range(3)],1)/cnt; Y[ids]+=.6*w[ids][:,None]*(av-Y[ids])
o=Y-X; j=np.where(np.linalg.norm(o,axis=1)>.002)[0]; d['lift_i']=j.astype(np.int32); d['lift_d']=(o[j]*.01).astype(np.float32); print('groove points',len(j),'moved up to cm',np.linalg.norm(o,axis=1).max().round(2),'| rolls',len(V),'points')
np.savez(fn+'.tmp.npz',**d); os.replace(fn+'.tmp.npz',fn)
