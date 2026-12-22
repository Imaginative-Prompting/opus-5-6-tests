"""bake_shot.py SHOT [procs] [step] : geometry of every rendered frame (and one either side) -> work/bake/SHOT/%04d.npz, metres"""
import sys,os,time; sys.path.insert(0,'src/lib')
for k in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMBA_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(k,'2')
import numpy as np
from multiprocessing import Pool
D={}
def init():
    import torch; torch.set_num_threads(1)
def f32(a): return np.asarray(a,np.float32)
def pack(who,o,out):
    w=who[0]+'_'; cm=0.01
    for k in ('P','brow','lash','mou','tear','teeth','pony','neck','coat','pants','under','drop'):
        if k in o: out[w+k]=f32(np.asarray(o[k])*cm)
    if 'eyes' in o: out[w+'eyeR']=f32([e[0] for e in o['eyes']]); out[w+'eyeT']=f32([e[1]*cm for e in o['eyes']]); out[w+'Rh']=f32(o['Rh']); out[w+'ph']=f32(o['ph']*cm)
    for k in ('hands','shoes'):
        if k in o: 
            for s in 'LR': out[w+k+s]=f32(o[k][s]*cm)
    for n,V,F in o.get('trim',[]): out.setdefault(w+'trim_'+('button' if n=='button' else 'wool'),[]).append(f32(V*cm))
    for n in ('button','wool'):
        if w+'trim_'+n in out: out[w+'trim_'+n]=np.vstack(out[w+'trim_'+n])
def job(a):
    shot,i,who,path,parts=a
    import dress as DR, shots as SH, perf as PF, paper as PP, case as CS, handplay as HP, cast, rig as K
    t=SH.action(shot,i); out=dict(t=np.float32(t))
    for q,w in (('P','PAPA'),('N','NORA')):
        if q not in who: continue
        if w not in D: D[w]=DR.Dress(w)
        o=D[w].all(t,parts); pack(w,o,out); R,P=o['RP']; c=cast.BODY[w].capsules(R,P); pc=None
        if t>9.0: v='NORA' if w=='PAPA' else 'PAPA'; pc=cast.BODY[v].capsules(*PF.pose(v,t)[0])
        A=[c]+[HP.finger_caps(w,s,HP.fingers(w,s,t,(R,P),pc),(R,P)) for s in 'LR']; A=[np.concatenate([x[j] for x in A]) for j in range(5)]; m=np.isin(A[4],(1,2,3,6)); out[q+'_caps']=f32(np.c_[A[0][m],A[1][m],A[2][m],A[3][m]]*0.01); out[q+'_capg']=A[4][m].astype(np.int8)
    if 'P' in who:
        pp=PP.sheet(t,shot); 
        if pp is not None: out['paper']=f32(pp*0.01)
    if 'N' in who:
        cs=CS.frame(t)
        if cs is not None: out['caseR'],out['caseT']=f32(cs[0]),f32(cs[1]*0.01)
    sh=SH.SHOTS[shot].get('shift')          # a shot may set the walkers further back than the master take does
    if sh:
        sh=np.array(sh,np.float32)
        for k in list(out):
            if k in ('N_caps','P_caps'): out[k]=out[k].copy(); out[k][:,0:3]+=sh; out[k][:,4:7]+=sh
            elif k in ('caseT','paper') or (k[1:2]=='_' and k[2:] not in ('eyeR','Rh','capg','caps')): out[k]=out[k]+sh
    np.savez(path+'.tmp.npz',**out); os.replace(path+'.tmp.npz',path); return i
if __name__=='__main__':
    import shots as SH
    names=sys.argv[1].split(','); pr=int(sys.argv[2]) if len(sys.argv)>2 else 10; only=sys.argv[3] if len(sys.argv)>3 else 'all'; t0=time.time(); J=[]
    for q in names:
        n,_,fr=q.partition(':'); S=SH.SHOTS[n]; N=SH.nframes(n); d=f'work/bake/{n}'; os.makedirs(d,exist_ok=True); fr=fr or ('' if only=='all' else only)
        I=list(range(-1,N+1)) if not fr else sorted({j for i in map(int,fr.split('/')) for j in (i-1,i,i+1)})
        if S['who']: J+=[(n,i,S['who'],f'{d}/{i+1:04d}.npz',None) for i in I]
    if '-k' in sys.argv: J=[j for j in J if not os.path.exists(j[3])]
    if J:
        with Pool(min(pr,len(J)),initializer=init) as p:
            for k,_ in enumerate(p.imap_unordered(job,J,chunksize=1)):
                if k%100==99: print(k+1,'of',len(J),round(time.time()-t0,1),'s',flush=True)
    print('baked',len(J),'frames',round(time.time()-t0,1),'s')
