# Takes the denoiser's slow "boil" out of the picture.  Each frame is compared with up to three rendered neighbours on either side, aligned by dense optical flow; only the soft part of the
# difference (blotches, not pores, hairs or strands) is averaged in, and only where the alignment can be trusted.  Works at half size: the correction holds nothing finer.
import numpy as np, cv2, os
cv2.setNumThreads(1); SG=1.35; W_={1:1.,2:.9,3:.7}
_x=None
def grid(h,w):
    global _x
    if _x is None or _x[0].shape!=(h,w): _x=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    return _x
LUT=(255*(np.arange(256)/255.)**.65+.5).astype(np.uint8)      # tone-lifted greys, so that the dark room still gives the flow something to hold on to
def gray(a): return cv2.LUT(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),LUT)
def half(a): return cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
def flow(a,b): d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); return d.calc(a,b,None)
def prep(a): h=half(a); return h,gray(h)
def steady(get,i,n,tol=6.5,pre=None):
    # get(k) -> uint8 BGR of frame k or None; pre(k) -> prep(get(k)) or None (cached by the caller); returns float32 0..255
    pre=pre or (lambda k:(lambda a:None if a is None else prep(a))(get(k))); c8=get(i); c2,g=pre(i); c=c2.astype(np.float32); h,w=c.shape[:2]; X,Y=grid(h,w); S=np.zeros_like(c); W=np.ones((h,w,1),np.float32)
    for d in(-1,1,-2,2,-3,3):
        if not 0<=i+d<n: continue
        q=pre(i+d)
        if q is None: continue
        f=flow(g,q[1]); mx,my=X+f[...,0],Y+f[...,1]; o=cv2.remap(q[0],mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); D=cv2.GaussianBlur(o-c,(0,0),SG); e=np.abs(D).max(2); e=cv2.GaussianBlur(cv2.dilate(e,np.ones((3,3),np.uint8)),(0,0),2.)
        k=np.exp(-(e/tol)**2)*np.clip(1.25-np.hypot(f[...,0],f[...,1])/30.,0,1)*W_[abs(d)]; k[(mx<0)|(mx>w-1)|(my<0)|(my>h-1)]=0; k=k[...,None].astype(np.float32); S+=k*D; W+=k
    return c8.astype(np.float32)+cv2.resize(S/W,(c8.shape[1],c8.shape[0]),interpolation=cv2.INTER_LINEAR)
if __name__=='__main__':
    import sys,time; n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); os.makedirs('/tmp/dry_st',exist_ok=True); get=lambda k:cv2.imread(f'work/frames/{n}/{k:04d}.png') if a<=k<=b else None
    for i in range(a,b+1): t=time.time(); cv2.imwrite(f'/tmp/dry_st/{i:04d}.png',np.clip(steady(get,i,b+1)+.5,0,255).astype(np.uint8)); print(i,'%.2f s'%(time.time()-t),end='  ')
    print()
