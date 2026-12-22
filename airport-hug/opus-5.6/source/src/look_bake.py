"""look_bake.py SHOT i1,i2.. [W H cols] : raster view of baked frames through the shot camera"""
import sys; sys.path.insert(0,'src/lib')
import quick as Q, view as Vw
from PIL import Image
n=sys.argv[1]; I=[int(x) for x in sys.argv[2].split(',')]; W,H=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (640,360); ims=[Image.fromarray(Q.picture(n,i,W,H)) for i in I]; Vw.sheet(ims,int(sys.argv[5]) if len(sys.argv)>5 else min(3,len(ims)),[f'{n} {i}' for i in I]).save(f'work/lb_{n}.png')
