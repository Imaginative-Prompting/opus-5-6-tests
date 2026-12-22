# Gives the sauce surfaces a smooth speed for the motion blur: blended from the nearest strand points (one point alone breaks the blur into cells), speeds smoothed along each strand.  sauce_vel.py [frames ...]
import sys, os, numpy as np; from scipy.ndimage import gaussian_filter1d as g1; from scipy.spatial import cKDTree; from concurrent.futures import ProcessPoolExecutor
ns,npp=150,78; N=ns*npp; rec=N*25; LIM=480.
def one(i):
    b=np.memmap('work/sim/film.out',np.uint8,'r'); r=b[i*rec:(i+1)*rec].tobytes(); x=np.frombuffer(r[:N*12],np.float32).reshape(-1,3); v=np.frombuffer(r[N*12:N*24],np.float32).reshape(ns,npp,3); c=np.frombuffer(r[N*24:],np.uint8)
    v=g1(v.astype(np.float64),2.,axis=1,mode='nearest').reshape(-1,3); v*=np.minimum(1.,LIM/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-6)); m=c==0
    p=f'work/sauce/f{i:04d}.npz'; q=np.load(p); V=q['V']; d,j=cKDTree(x[m]).query(V,k=10,workers=1); w=1/(d*d+1.5)**2; w/=w.sum(1,keepdims=True); vel=(v[m][j]*w[...,None]).sum(1); o=q['vel']
    np.savez(f'work/sauce/tmpv{i:04d}.npz',V=V,Q=q['Q'],vel=vel.astype(np.float32)); os.replace(f'work/sauce/tmpv{i:04d}.npz',p); e=q['Q']; return i,float(np.percentile(np.linalg.norm(o[e[:,0]]-o[e[:,1]],axis=1),99.9)),float(np.percentile(np.linalg.norm(vel[e[:,0]]-vel[e[:,1]],axis=1),99.9))
if __name__=='__main__':
    n=os.path.getsize('work/sim/film.out')//rec; F=[int(a) for a in sys.argv[1:]] or [i for i in range(n) if os.path.exists(f'work/sauce/f{i:04d}.npz')]
    with ProcessPoolExecutor(int(os.environ.get('NP','6'))) as ex: R=list(ex.map(one,F,chunksize=2))
    a=np.array([r[1:] for r in R]); print(len(F),'frames; speed step between neighbours (99.9%%): before %.0f after %.0f mm/s (worst frame)'%tuple(a.max(0)))
