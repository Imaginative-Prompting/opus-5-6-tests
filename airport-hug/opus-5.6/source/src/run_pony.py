"""Ponytail as a rope hung from the hair tie: whole take at 240 Hz -> work/pony.npz (world cm)"""
import sys,time; sys.path.insert(0,'src/lib')
import numpy as np, perf as PF, rig as K, cast, dress as D
from multiprocessing import Pool
CH=np.array([(0,16.4,3.4),(0,18.6,3.9),(0,20.2,1.6),(0,20.4,-2.4),(0,19.6,-7.0),(0,18.9,-11.5),(0,18.6,-15.5)],float)
def st(t):
    A=PF.pose('NORA',t)[0]; Rh,ph=cast.head_xf('NORA',*A); c=K.NORA.capsules(*A); p=K.PAPA.capsules(*PF.pose('PAPA',t)[0]) if t>9.0 else None; return Rh,ph,c,p
if __name__=='__main__':
    t0=time.time(); T=np.arange(PF.T0,float(sys.argv[1]) if len(sys.argv)>1 else 24.8,1/60); PF.raw()
    with Pool(10) as p: S=p.map(st,T,chunksize=20)
    n=len(CH); L=np.linalg.norm(np.diff(CH,axis=0),axis=1); Rh,ph=S[0][:2]; x=CH@Rh.T+ph; v=np.zeros_like(x); X=[]; sub=6; h=1/60/sub; stiff=np.array([1,1,.55,.16,.07,.035,.02]); prev=S[0]
    own=[i for i,g in enumerate(S[0][2][4]) if g in (0,6,7)]; oth=[i for i,g in enumerate(K.PAPA.caps) if g[6] in (1,2,3)]
    for k in range(-90,len(T)):
        cur=S[max(k,0)]
        for q in range(sub):
            u=(q+1)/sub; R=prev[0]*(1-u)+cur[0]*u; p=prev[1]*(1-u)+cur[1]*u; tgt=CH@R.T+p; x0=x.copy(); v[:,2]-=981*h; v*=np.exp(-h*3.2); x=x+v*h; x[:2]=tgt[:2]
            for _ in range(8):
                x[2:]+=((tgt-x)*stiff[:,None]*0.06)[2:]
                for i in range(1,n-1): d=x[i+1]-x[i]; l=np.linalg.norm(d); c=(l-L[i])/l; x[i+1]-=d*c if i<2 else d*c*0.65; x[i]+=0 if i<2 else d*c*0.35
                a=cur[2]; d,N=D.capsurf(x[2:],a,own,2.6); x[2:]+=N*np.maximum(-d,0)[:,None]
                if cur[3] is not None: d,N=D.capsurf(x[2:],cur[3],oth,1.3); x[2:]+=0.6*N*np.maximum(-d,0)[:,None]
                x[:2]=tgt[:2]
            v=(x-x0)/h; sp=np.linalg.norm(v,axis=1,keepdims=True); v*=np.minimum(1,900/np.maximum(sp,1e-6))
        prev=cur
        if k>=0: X.append(x.copy())
    X=np.array(X); np.savez('work/pony.npz',t=T,x=X); print('pony',X.shape,round(time.time()-t0,1),'s; tip travel per frame max',np.abs(np.diff(X[:,-1],axis=0)).max().round(2),'nan',np.isnan(X).any())
