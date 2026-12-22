"""animatic.py OUT [step] [shots] : the whole cut as fast raster pictures with sound, to judge movement and timing"""
import sys,os,subprocess,time; sys.path.insert(0,'src/lib')
for k in ('OPENBLAS_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMBA_NUM_THREADS','OMP_NUM_THREADS'): os.environ.setdefault(k,'2')
import numpy as np
from multiprocessing import Pool
import edl, shots as SH
W,H=960,540; T=dict(pre=(.62,.70,.92),pre2=(.68,.74,.94),dawn=(.95,.90,.90),sun=(1.06,.96,.84),gold=(1.10,.95,.76))
def job(a):
    k,n,i=a
    if n is None: return k,np.zeros((H,W,3),np.uint8).tobytes()
    import quick as Q
    try: im=Q.picture(n,i,W,H).astype(np.float32)
    except Exception as e: print('missing',n,i,repr(e)[:80],flush=True); im=np.full((H,W,3),30,np.float32)
    return k,np.clip(im*np.array(T[SH.SHOTS[n]['light']],np.float32),0,255).astype(np.uint8).tobytes()
if __name__=='__main__':
    out=sys.argv[1]; st=int(sys.argv[2]) if len(sys.argv)>2 else 1; only=sys.argv[3].split(',') if len(sys.argv)>3 else None; tb,D=edl.table(); J=[]; t0=time.time()
    if not only: J+=[(None,0)]*int(round(edl.HEAD*24))
    for n,_,c in tb:
        if only and n not in only: continue
        J+=[(n,i-i%st) for i in range(c)]
    if not only: J+=[(None,0)]*int(round(edl.TAIL*24))
    U=sorted({j for j in J if j[0]}); idx={u:k for k,u in enumerate(U)}; print(len(J),'frames',len(U),'drawn',flush=True); buf={}
    au=['-i','work/sound.wav','-c:a','aac','-b:a','256k','-map','0:v','-map','1:a','-shortest'] if not only else []; tmp=out+'.part.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-',*au,'-vf','scale=1920:1080:flags=lanczos,format=yuv420p','-c:v','libx264','-preset','fast','-crf','20',tmp],stdin=subprocess.PIPE); blk=bytes(W*H*3)
    with Pool(int(os.environ.get('PROCS','14'))) as pool:
        it=pool.imap(job,[(k,)+u for k,u in enumerate(U)],chunksize=2); got=-1; last=None
        for n,i in J:
            if n is None: p.stdin.write(blk); continue
            k=idx[(n,i)]
            while got<k: got,last=next(it)
            p.stdin.write(last)
    p.stdin.close(); p.wait(); os.replace(tmp,out); print('wrote',out,round(time.time()-t0,1),'s')
