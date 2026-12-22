"""t_flick.py SHOT a b : how much two neighbouring graded frames differ where nothing moves (grain excluded), and a picture of the difference"""
import os,sys; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib'); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np, post as P, shots as SH, cv2
from PIL import Image
n,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); L=P.LOOK[SH.SHOTS[n]['light']]; A,B=[np.clip(P.read(f'work/frames/{n}/{i:04d}.exr'),0,8) for i in (a,b)]
t=lambda x:cv2.GaussianBlur(np.clip(x/(1+x),0,1)**.45,(0,0),2.0); d=np.abs(t(A)-t(B)).max(2); print(n,a,b,'difference of the smoothed pictures: median %.4f, 90%% %.4f, 99%% %.4f, max %.3f'%(np.median(d),np.percentile(d,90),np.percentile(d,99),d.max()))
Image.fromarray((np.clip(d*12,0,1)*255).astype(np.uint8)).resize((960,540)).save(f'work/t_flick_{n}.png')
