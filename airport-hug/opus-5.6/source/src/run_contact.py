"""Solve the contact offsets along the embrace (several processes) and smooth them -> work/settled.npz"""
import sys,os,time; sys.path.insert(0,'src/lib')
os.environ.setdefault('OPENBLAS_NUM_THREADS','1'); os.environ.setdefault('VECLIB_MAXIMUM_THREADS','1'); os.environ.setdefault('NUMBA_NUM_THREADS','1')
import numpy as np
from multiprocessing import Pool
def one(t):
    import perf as PF
    a,b,m=PF.solve_contact(float(t)); return a,b,m
if __name__=='__main__':
    import perf as PF
    t0=time.time(); PF.raw(); T=np.r_[np.arange(PF.TC-0.45,10.45,1/40),np.arange(10.45,PF.T1-0.05,1/10),PF.T1-0.05]
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 16) as p: r=p.map(one,T,chunksize=1)
    A=np.array([x[0] for x in r]); B=np.array([x[1] for x in r]); M=np.array([x[2] for x in r]); print('solved',len(T),round(time.time()-t0,1),'s  worst overlap p50/p90/max',np.percentile(M,[50,90,100]).round(2))
    # smooth on an even grid, tighter near the impact
    g=np.arange(T[0],T[-1],1/120); f=lambda X:np.stack([np.interp(g,T,X[:,i]) for i in range(X.shape[1])],1)
    from scipy.ndimage import gaussian_filter1d as G
    def sm(X):
        X=f(X); a=G(X,0.030*120,axis=0,mode='nearest'); b=G(X,0.16*120,axis=0,mode='nearest'); w=np.clip((g-10.3)/0.9,0,1)[:,None]; return a*(1-w)+b*w
    A_,B_=sm(A),sm(B); j=lambda X:np.abs(np.diff(f(X),axis=0)).max(); print('largest step raw',round(j(A),2),round(j(B),2),'max offset',np.abs(A).max().round(2),np.abs(B).max().round(2))
    np.savez('work/settled.npz',t=g,PAPA=A_,NORA=B_)
    # what is left after smoothing
    import settle as ST, rig as K
    gp=np.array([c[6] for c in K.PAPA.caps]); gn=np.array([c[6] for c in K.NORA.caps]); out=[]
    for t in (9.2,9.35,9.45,9.6,9.8,10.0,10.4,11,12,13.5,15,17,20,24):
        (R1,P1),_=PF.pose('PAPA',t); (R2,P2),_=PF.pose('NORA',t); a=K.PAPA.capsules(R1,P1); b=K.NORA.capsules(R2,P2); D=ST.pairs(a[0],a[1],a[2],a[3],b[0],b[1],b[2],b[3]); q=ST.summary(D,None); out.append((t,{k:v for k,v in q.items() if v<1.6}))
    for o in out: print(*o)
    print('total',round(time.time()-t0,1))
