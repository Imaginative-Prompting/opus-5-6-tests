"""t_tween.py SHOT a b u OUT : the in-between of two rendered frames, graded, with the difference to the nearer neighbour"""
import sys,os; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib'); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np, post as P, shots as SH, time
from PIL import Image
n,a,b,u,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
A=P.read(f'work/frames/{n}/{a:04d}.exr'); B=P.read(f'work/frames/{n}/{b:04d}.exr'); t=time.time(); T=P.tween(A,B,u); print('tween',round(time.time()-t,2),'s')
Image.fromarray(P.grade(T,P.LOOK[SH.SHOTS[n]['light']],1)).save(o)
