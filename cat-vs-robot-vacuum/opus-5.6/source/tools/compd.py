"""compd.py [once]: turns finished EXR frames into pictures as they arrive (render/comp/<shot>/f####.png), a few at a time"""
import os,sys,time,glob,json
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMBA_NUM_THREADS'): os.environ.setdefault(k,'1')
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,'src'); import cv2,numpy as np,comp; cv2.setNumThreads(1); from concurrent.futures import ProcessPoolExecutor
def todo():
    o=[]; g=os.path.getmtime('src/comp.py')
    for p in glob.glob('render/final/*/f????.exr'):
        n=p.split('/')[2]; f=int(p[-8:-4]); c=f'render/comp/{n}/f{f:04d}.png'; m=os.path.getmtime(p)
        if time.time()-m<2 or not os.path.exists(j:=f'data/shots/{n}/shot.json') or m<os.path.getmtime(j): continue
        if not os.path.exists(c) or os.path.getmtime(c)<max(m,g if '--regrade' in sys.argv else 0): o.append((p,n,f,c))
    return o
def go(a):
    p,n,f,c=a
    try: J=json.load(open(f'data/shots/{n}/shot.json')); y=comp.one(p,J,f); os.makedirs(os.path.dirname(c),exist_ok=True); cv2.imwrite(c[:-4]+'.tmp.png',(y[...,::-1]*255+.5).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,2]); ok=os.path.exists(p) and os.path.getmtime(p)>os.path.getmtime(f'data/shots/{n}/shot.json'); (os.replace(c[:-4]+'.tmp.png',c) if ok else os.remove(c[:-4]+'.tmp.png')); return int(ok)
    except Exception as e: print('comp failed',p,repr(e)[:200],flush=True); return 0
if __name__=='__main__':
    g0=os.path.getmtime('src/comp.py'); ex=ProcessPoolExecutor(int(os.environ.get("COMPN","4")))
    while True:
        if os.path.exists('data/stop_compd'): ex.shutdown(); break
        if os.path.getmtime('src/comp.py')!=g0: ex.shutdown(); time.sleep(2); os.execv(sys.executable,[sys.executable]+sys.argv)          # the finishing changed: start over with the new code
        T=todo(); k=sum(ex.map(go,T[:40])) if T else 0
        if T: print(time.strftime('%H:%M:%S'),'comped',k,'waiting',max(0,len(T)-40),flush=True)
        if 'once' in sys.argv and not todo(): break
        time.sleep(8 if not T else .5)
