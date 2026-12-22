# blotch flicker of a region before and after src/steady.py.   boil.py shot a b x y w h
import sys,cv2,numpy as np
n,a,b,x,y,w,h=sys.argv[1],*map(int,sys.argv[2:9])
def al(p,q):
    g=lambda z:cv2.cvtColor(z,cv2.COLOR_BGR2GRAY); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f=d.calc(g(p),g(q),None); H,W=f.shape[:2]; X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32)); return cv2.remap(q,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR)
out=[]
for D in(f'work/frames/{n}','/tmp/dry_st'):
    I=[cv2.imread(f'{D}/{i:04d}.png') for i in range(a,b+1)]; v=[]; m=len(I)//2
    for k in range(max(0,m-2),min(len(I)-1,m+2)):
        r=al(I[k],I[k+1]).astype(np.float32)-I[k]; c=r[y:y+h,x:x+w]; lo=cv2.GaussianBlur(c,(0,0),3); v.append(np.sqrt((lo**2).mean()))
        if k==m-1: out.append(np.clip(128+c*8,0,255).astype(np.uint8)); out.append(I[k][y:y+h,x:x+w])
    print(D,'blotch rms',np.round(v,3))
cv2.imwrite('/tmp/dry_ab.png',np.vstack([np.hstack(out[:2]),np.hstack(out[2:])]))
