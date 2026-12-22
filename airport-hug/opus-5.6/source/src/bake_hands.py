"""bake_hands.py SHOTS PROCS : recomputes only the hands inside frames that are already baked"""
import sys,os,glob,time; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib')
for k in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMBA_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(k,'2')
import numpy as np
from multiprocessing import Pool
D={}
def job(a):
    f,who=a; import dress as DR, bake_shot as B
    z=np.load(f); o={k:z[k] for k in z.files}; t=float(o['t']); m=0.0
    for q,w in (('P','PAPA'),('N','NORA')):
        if q not in who: continue
        if w not in D: D[w]=DR.Dress(w)
        n={}; B.pack(w,D[w].all(t,{'hands'}),n)
        for k in (f'{q}_handsL',f'{q}_handsR'): assert o[k].shape==n[k].shape; m=max(m,float(np.abs(o[k]-n[k]).max())); o[k]=n[k].astype(o[k].dtype)
    np.savez(f+'.tmp.npz',**o); os.replace(f+'.tmp.npz',f); return os.path.basename(f),round(t,2),round(m*100,2)
if __name__=='__main__':
    import shots as SH
    t0=time.time(); J=[(f,SH.SHOTS[n]['who']) for n in sys.argv[1].split(',') for f in sorted(glob.glob(f'work/bake/{n}/[0-9][0-9][0-9][0-9].npz'))]
    with Pool(min(int(sys.argv[2]),len(J))) as p: R=p.map(job,J,chunksize=4)
    print('hands done',len(R),'frames',round(time.time()-t0,1),'s; largest move cm every 8th:',R[::8])
