# Progress versions only: fills frames that are not rendered yet by warping between the nearest rendered neighbours (dense optical flow).  work/frames -> work/draft
import sys, os, numpy as np, cv2, time, shutil; sys.path.insert(0,'src'); import shots as sh; from concurrent.futures import ProcessPoolExecutor
A='work/frames'; Bd='work/draft'; cv2.setNumThreads(1)
def rd(n,i): return cv2.imread(f'{A}/{n}/{i:04d}.png')
def warp(im,fl):
    h,w=fl.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(im,X+fl[...,0],Y+fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def flow(a,b):
    g=lambda x:cv2.cvtColor(cv2.resize(x,(960,540),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f=d.calc(g(a),g(b),None); f=cv2.GaussianBlur(f,(0,0),2.); return cv2.resize(f,(a.shape[1],a.shape[0]))*(a.shape[1]/960.)
def span(a):
    n,i,j=a; x,y=rd(n,i),rd(n,j)
    if j==i: 
        return 0
    f,b=flow(x,y),flow(y,x); os.makedirs(f'{Bd}/{n}',exist_ok=True)
    for k in range(i+1,j):
        t=(k-i)/(j-i); p=warp(x,-t*warp(f,-t*f)).astype(np.float32); q=warp(y,-(1-t)*warp(b,-(1-t)*b)).astype(np.float32); w=np.clip((t-.5)*1.6+.5,0,1); cv2.imwrite(f'{Bd}/{n}/{k:04d}.png',np.clip(p*(1-w)+q*w+.5,0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1])
    return j-i-1
if __name__=='__main__':
    t=time.time(); J=[]; H=0
    if os.path.isdir(Bd): shutil.rmtree(Bd)
    for s in sh.SHOTS:
        n=s['name']; L=[i for i in range(s['n']) if os.path.exists(f'{A}/{n}/{i:04d}.png')]
        if not L: print('no frame yet for',n); continue
        J+=[(n,a,b) for a,b in zip(L[:-1],L[1:]) if b-a>1]; os.makedirs(f'{Bd}/{n}',exist_ok=True)
        for k in list(range(0,L[0]))+list(range(L[-1]+1,s['n'])): os.link(f'{A}/{n}/{min(L,key=lambda q:abs(q-k)):04d}.png',f'{Bd}/{n}/{k:04d}.png'); H+=1
    with ProcessPoolExecutor(int(os.environ.get('NP','6'))) as ex: r=list(ex.map(span,J,chunksize=1))
    print('in-betweens',sum(r),'held',H,'%.0f s'%(time.time()-t))
