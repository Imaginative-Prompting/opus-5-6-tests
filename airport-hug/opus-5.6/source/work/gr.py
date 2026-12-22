"""gr.py OUT WIDTH file.exr ... : grades exr files whose name starts with the shot (S15_0048.exr or .../S15/0048.exr)"""
import os,sys,re; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib'); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np, post as P, shots as SH
from PIL import Image
W=int(sys.argv[2]); o=[]
for f in sys.argv[3:]: n=re.search(r'S\d\d',f).group(0); o.append(Image.fromarray(P.grade(P.read(f),P.LOOK[SH.SHOTS[n]['light']],1)).resize((W,W*9//16),Image.LANCZOS))
c=1 if len(o)==1 else 2; r=(len(o)+c-1)//c; s=Image.new('RGB',(W*c,W*9//16*r))
for k,i in enumerate(o): s.paste(i,(k%c*W,k//c*(W*9//16)))
s.save(sys.argv[1],quality=92)
