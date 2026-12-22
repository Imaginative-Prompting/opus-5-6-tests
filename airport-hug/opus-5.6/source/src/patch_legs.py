"""patch_legs.py : puts the separately simulated jeans (sim_take.py legs) into the joint take and into every frame already baked from it"""
import sys,os,glob; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib')
import numpy as np, perf as PF, rig as K, chk_leg as C
from multiprocessing import Pool
L=np.load('work/sim/legs_x.npy',mmap_mode='r'); TL=np.load('work/sim/legs_t.npy'); a,b=np.load('work/sim/hugb_rng.npz')['rng'][3]; NC=len(np.load('work/NORA_coat.npz')['V'])
SO=np.load('work/sim/nora_x.npy',mmap_mode='r'); TS=np.load('work/sim/nora_end.npz')['t']
def at(t):
    X,T,off=(L,TL,0) if t>=TL[0] else (SO,TS,NC); x=np.clip(np.interp(t,T,np.arange(len(T))),0,len(T)-1); i=min(int(x),len(T)-2); f=x-i; return np.asarray(X[i][off:],float)*(1-f)+np.asarray(X[i+1][off:],float)*f
def gaps():
    V=np.load('work/NORA_pants.npz')['V']
    for s in 'LR':
        kn,an,hi=K.JI['sh'+s],K.JI['ft'+s],K.JI['th'+s]; m=np.sign(V[:,0])==np.sign(K.NORA.rest[an][0]); G=[]
        for t in TL[::6]:
            R,P=PF.pose('NORA',float(t))[0]; Q=at(t)[m]; G.append(max(C.wrap(Q,P[kn],P[an])+C.wrap(Q,P[hi],P[kn])[1:]))
        print('jeans leg',s,'largest open angle',round(max(G),1),'deg')
def job(f):
    z=np.load(f); t=float(z['t'])
    if t<8.9-1e-6 or 'N_pants' not in z.files: return 0
    o={k:z[k] for k in z.files}; o['N_pants']=(at(t)*.01).astype(np.float32); np.savez(f+'.tmp.npz',**o); os.replace(f+'.tmp.npz',f); return 1
if __name__=='__main__':
    gaps()
    if '-n' not in sys.argv:
        X=np.load('work/sim/hugb_x.npy',mmap_mode='r+'); T=np.load('work/sim/hugb_t.npy')
        for i,t in enumerate(T): X[i,a:b]=at(float(t))
        X.flush(); J=[f for n in ('S12','S13','S14','S15','S16','S17','S18','S19','S20','S21') for f in sorted(glob.glob(f'work/bake/{n}/[0-9][0-9][0-9][0-9].npz'))]
        with Pool(8) as p: print('patched',sum(p.map(job,J,chunksize=8)),'of',len(J))
