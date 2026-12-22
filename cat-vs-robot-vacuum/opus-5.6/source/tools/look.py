"""look.py out.png cols width shot:frame ... : grades finished EXR frames right away and tiles them (letterbox cut off)"""
import os,sys
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMBA_NUM_THREADS'): os.environ.setdefault(k,'2')
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,'src'); import cv2,json,numpy as np; from concurrent.futures import ProcessPoolExecutor
def go(a):
    import comp; n,f=a.split(':'); J=json.load(open(f'data/shots/{n}/shot.json')); p=f'render/final/{n}/f{int(f):04d}.exr'
    if not os.path.exists(p): return None
    return (comp.one(p,J,int(f))[...,::-1]*255+.5).astype(np.uint8)
if __name__=='__main__':
    out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); 
    with ProcessPoolExecutor(6) as ex: I=[(a,i) for a,i in zip(sys.argv[4:],ex.map(go,sys.argv[4:])) if i is not None]
    h=int(round(w*9/16)); T=[]; b=int(round(h*(1-(16/9)/2.39)/2))
    for a,i in I: i=cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA); i=i[b:h-b] if i[:b//2].max()<3 else i; T.append((a,i))
    H=max(i.shape[0] for _,i in T); T=[np.vstack([i,np.zeros((H-i.shape[0],w,3),np.uint8)]) for _,i in T]
    while len(T)%cols: T.append(np.zeros_like(T[0]))
    cv2.imwrite(out,np.concatenate([np.concatenate(T[i:i+cols],1) for i in range(0,len(T),cols)],0)); print([a for a,_ in I])
