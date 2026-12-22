# flicker check: align each frame to its neighbour with optical flow, report and draw what is left.   flick.py shot a b [out.png]
import sys,cv2,numpy as np
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4] if len(sys.argv)>4 else '/tmp/dry_flick.png'; I=[cv2.imread(f'work/frames/{n}/{i:04d}.png') for i in range(a,b+1)]
def al(x,y):
    g=lambda z:cv2.cvtColor(z,cv2.COLOR_BGR2GRAY); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f=d.calc(g(x),g(y),None); h,w=f.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(y,X+f[...,0],Y+f[...,1],cv2.INTER_LINEAR),f
R=[]
for k in range(len(I)-1):
    w,f=al(I[k],I[k+1]); r=w.astype(np.float32)-I[k]; lo=cv2.GaussianBlur(r,(0,0),12); hi=r-cv2.GaussianBlur(r,(0,0),3); m=np.hypot(f[...,0],f[...,1]); print(a+k,'mean flow %.2f px  low-freq residual rms %.3f (p99 %.2f)  high-freq rms %.3f (p99 %.2f)'%(m.mean(),np.sqrt((lo**2).mean()),np.percentile(np.abs(lo),99),np.sqrt((hi**2).mean()),np.percentile(np.abs(hi),99))); R.append(np.clip(128+r*8,0,255).astype(np.uint8))
s=.5; cv2.imwrite(out,np.vstack([np.hstack([cv2.resize(x,None,fx=s,fy=s) for x in (I[0],R[0])]),np.hstack([cv2.resize(x,None,fx=s,fy=s) for x in (R[1] if len(R)>1 else R[0],R[2] if len(R)>2 else R[0])])]))
