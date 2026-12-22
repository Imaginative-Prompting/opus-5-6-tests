"""bake_heads.py SHOTS PROCS [-t frames] : recomputes only the heads (skin, brows, lashes, eyes, teeth, tears) inside frames that are already baked"""
import sys,os,glob,time; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib')
for k in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMBA_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(k,'2')
import numpy as np
from multiprocessing import Pool
D={}
def init():
    import torch; torch.set_num_threads(1)
def job(a):
    f,who=a; import dress as DR, bake_shot as B
    z=np.load(f); o={k:z[k] for k in z.files}; t=float(o['t'])
    for q,w in (('P','PAPA'),('N','NORA')):
        if q not in who: continue
        if w not in D: D[w]=DR.Dress(w)
        n={}; B.pack(w,D[w].all(t,{'head'}),n)
        for k,v in n.items():
            if k in o and o[k].shape!=v.shape and k[2:] not in ('drop',): raise SystemExit(f'shape changed {f} {k} {o[k].shape} {v.shape}')
            o[k]=v
    np.savez(f+'.tmp.npz',**o); os.replace(f+'.tmp.npz',f); return f
if __name__=='__main__':
    import shots as SH
    names=sys.argv[1].split(','); pr=int(sys.argv[2]); t0=time.time(); fr=[int(x) for x in sys.argv[sys.argv.index('-t')+1].split(',')] if '-t' in sys.argv else None; J=[]
    for n in names:
        if SH.SHOTS[n].get('shift'): print('skip',n); continue
        L=sorted(glob.glob(f'work/bake/{n}/[0-9][0-9][0-9][0-9].npz')); L=[f for f in L if fr is None or int(os.path.basename(f)[:4])-1 in fr]; J+=[(f,SH.SHOTS[n]['who']) for f in L]
    with Pool(min(pr,len(J)),initializer=init) as p:
        for k,f in enumerate(p.imap(job,J,chunksize=1)):
            if k%100==99: print(k+1,'of',len(J),f[10:],round(time.time()-t0,1),'s',flush=True)
    print('heads done',len(J),'frames',round(time.time()-t0,1),'s')
