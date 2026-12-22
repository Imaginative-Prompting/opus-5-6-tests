import effects
# Digital intermediate. Input is scene-linear half EXR. BGR order throughout.
import sys,os
from loadexr import readexr
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2 as cv, numpy as np, json, glob, time
from concurrent.futures import ThreadPoolExecutor
cv.setNumThreads(1)
def ease(f,a,b):
    x=min(1,max(0,(f-a)/(b-a)))
    return x*x*(3-2*x)
def soft(a,s,sy=0):
    return cv.GaussianBlur(a,(0,0),s,sigmaY=sy)
def C(b,g,r):return np.array([b,g,r],dtype='f')
def prepare(w,h):
    global aperture,xx,yy
    u=np.linspace(-1,1,w,dtype=np.float32)[None,:]
    v=np.linspace(-1,1,h,dtype=np.float32)[:,None]
    xx=np.tile(u,(h,1))
    yy=np.tile(v,(1,w))
    aperture=1-.364*(xx**2+.662*yy**2)**1.113
def finish(a,f):
    h,w=a.shape[:2]
    def full(b):return cv.resize(b,(w,h),interpolation=cv.INTER_LINEAR)
    def half(b):return cv.resize(b,(w//2,h//2),interpolation=cv.INTER_AREA)
    # Scatter rich highlights through a pyramid of diffusion radii
    down=half(a)
    bright=np.clip(down-1.12,0,28)
    glow=soft(bright,2.45)*.083
    small=bright
    for smoothness,amount in [(3.6,.071),(6.4,.056),(9.3,.042),(10,.041),(12,.037)]:
        small=cv.pyrDown(small)
        glow+=cv.resize(soft(small,smoothness),glow.shape[1::-1])*amount
    # cylindrical flare
    stripe=np.clip(down-4.3,0,27)
    narrow=cv.resize(stripe,(w//14,h//2),interpolation=cv.INTER_AREA)
    an=soft(narrow,6.3,1.1)*.068+soft(narrow,19,2.4)*.062
    glow+=cv.resize(an,glow.shape[1::-1])*C(1,.73,.46)
    a=np.clip(a,0,128)+full(glow)
    exposure=.768-.275*ease(f,65,116)+.032*ease(f,207,247)
    a*=exposure*aperture[:,:,None]
    # split tone
    a=cv.transform(a,np.float32([[1.012,.064,-.036],[-.021,1.042,-.024],[-.043,-.008,1.059]]))
    a=np.maximum(a,0)
    b=(a*(a*2.4+.117))/(a*(a*2.43+.668)+.168)
    b=cv.sqrt(b)
    b=cv.transform(b,np.float32([[.986,-.024,-.026,.046],[-.02,1.019,-.015,.018],[-.015,-.008,1.046,.003]]))
    b=cv.addWeighted(b,1.207,soft(b,1.23),-.207,0)
    # slight dispersion across the edges of the lens
    for i,k in [(0,.99955),(2,1.00045)]:
        b[:,:,i]=cv.warpAffine(b[:,:,i],np.float32([[k,0,w*(1-k)/2],[0,k,h*(1-k)/2]]),(w,h),borderMode=cv.BORDER_REPLICATE)
    grain=np.random.default_rng(25+f).standard_normal((h,w),dtype='f')
    b+=grain[:,:,None]*.005
    return (b*255+.5).clip(0,255).astype('uint8')
def main():
    src,dst=sys.argv[1:3]
    os.makedirs(dst,exist_ok=True)
    paths=sorted(glob.glob(src+'/*.exr'))
    if len(sys.argv)>3:
        want=set()
        for param in sys.argv[3:]:
            left,right=param.split('-') if '-' in param else (param,param)
            want.update(range(int(left),int(right)+1))
        paths=[p for p in paths if int(os.path.basename(p).split('.')[0]) in want]
    if not paths:return
    h,w=readexr(paths[0])[0].shape[:2]
    prepare(w,h)
    effects.build(src,w,h)
    def do(path):
        f=int(os.path.basename(path).split('.')[0])
        frame,depth=readexr(path)
        if depth is not None:frame=effects.filmgrain(frame,depth,f)
        result=finish(frame,f)
        cv.imwrite(dst+'/%04d.png'%f,result,[cv.IMWRITE_PNG_COMPRESSION,1])
    ts=time.time()
    with ThreadPoolExecutor(max_workers=5) as pool:
        for j,_ in enumerate(pool.map(do,paths)):
            if j%24==0:print(j,round(time.time()-ts,2),flush=True)
if __name__=='__main__':main()
