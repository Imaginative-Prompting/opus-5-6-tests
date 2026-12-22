import sys; sys.path.insert(0,'src/lib')
import numpy as np, view as Vw
from PIL import Image
o=[]
for who in ('NORA','PAPA'):
    z=np.load(f'work/{who}_mesh.npz'); V=z['V'].astype(float); Q=z['Q']; c=np.array([7.6,8.6,-1.2])
    for e in ((22,-4,0),(20,16,2),(9,30,2),(9,26,-14)):
        o.append(Vw.render([dict(V=V,F=Q,color=(.80,.62,.52))],np.array(e,float),c,fov=20,W=520,H=520))
Vw.sheet(o,4).save('work/t_ear.png')
