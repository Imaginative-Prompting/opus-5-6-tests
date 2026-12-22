# finds frames that cannot be right: unreadable, wrong size, or jumping out of line with both neighbours.  verify.py -> prints shot/frame lines
import sys, os, numpy as np, cv2; sys.path.insert(0,'src'); import shots as sh; from concurrent.futures import ProcessPoolExecutor
A='work/frames'
def rd(a):
    p=f'{A}/{a[0]}/{a[1]:04d}.png'; im=cv2.imread(p) if os.path.exists(p) else None; return None if im is None or im.shape!=(1080,1920,3) else cv2.resize(im,(240,135),interpolation=cv2.INTER_AREA).astype(np.float32)
def check(np_=4):
    bad=[]
    with ProcessPoolExecutor(np_) as ex:
        for s in sh.SHOTS:
            n=s['name']; I=list(ex.map(rd,[(n,i) for i in range(s['n'])],chunksize=8)); bad+=[(n,i) for i,a in enumerate(I) if a is None and os.path.exists(f'{A}/{n}/{i:04d}.png')]; d=np.zeros(len(I))
            for i in range(1,len(I)-1):
                if I[i] is not None and I[i-1] is not None and I[i+1] is not None: d[i]=np.abs(I[i]-(I[i-1]+I[i+1])/2).mean()
            for i in range(1,len(I)-1):
                w=np.r_[d[max(1,i-7):i-1],d[i+2:i+8]]; m=np.median(w) if len(w) else 0
                if d[i]>max(3.2*m,1.6): bad.append((n,i))
    return bad
if __name__=='__main__':
    for b in check(): print(*b)
