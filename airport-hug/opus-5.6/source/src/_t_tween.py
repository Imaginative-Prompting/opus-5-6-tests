"""checks the in-between pictures against a real one: two stills moved by a known amount"""
import sys,time; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib')
import numpy as np, cv2, post as P
im=cv2.imread('work/still/S17_0040.png')[...,::-1].astype(np.float32)/255; im=np.clip(cv2.resize(im,(P.W,P.H),interpolation=cv2.INTER_CUBIC),0,1)**2.2
def mv(a,q): 
    M=cv2.getRotationMatrix2D((960,540),q*.5,1+.01*q); M[:,2]+=[6*q,-3*q]; return np.maximum(cv2.warpAffine(a,M,(P.W,P.H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0)
a,b,t=mv(im,0),mv(im,2),mv(im,1); t0=time.time(); m=P.tween(a,b,.5); dt=time.time()-t0; c=slice(60,-60),slice(60,-60); e=lambda x:float(np.sqrt(((np.clip(x,0,1)**.45-np.clip(t,0,1)**.45)[c]**2).mean())*255); print('tween rms %.2f /255, plain blend %.2f, nearest %.2f, %.2f s'%(e(m),e((a+b)/2),e(a),dt))
assert e(m)<.35*e((a+b)/2); print('pass')
