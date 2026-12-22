import sys,time; sys.path.insert(0,'src/lib'); sys.path.insert(0,'src')
import numpy as np, sdf as S, view as Vw, head as H, facerig as FR, os
from look_common import ball
who=sys.argv[1]; C=getattr(H,who); t=time.time()
fn=f'work/{who}_mesh.npz'
if '-b' in sys.argv or not os.path.exists(fn):
    V,Q=H.build(C); np.savez(fn,V=V.astype(np.float32),Q=Q.astype(np.int32),col=H.paint(V,C)); print('mesh',len(V),round(time.time()-t,2))
z=np.load(fn); V,Q,col=z['V'].astype(float),z['Q'],z['col']
rig=FR.neutral_normals(FR.FaceRig(C,V),Q)
X=dict(neutral={},blink=dict(uL=0,uR=0),wide=dict(uL=1.25,uR=1.25,biL=.8,biR=.8,boL=.6,boR=.6,part=.5,jaw=.12),
 smile=dict(uL=.85,uR=.85,lL=.5,lR=.5,czL=.9,czR=.9,ckL=.8,ckR=.8),
 sad=dict(uL=.8,uR=.8,lL=.35,lR=.35,biL=1,biR=1,bd=.35,czL=-.7,czR=-.7,chin=.7,press=.3),
 cry=dict(uL=.45,uR=.45,lL=.9,lR=.9,biL=1.,biR=1.,bd=.6,ckL=.7,ckR=.7,czL=.25,czR=.25,cxL=.7,cxR=.7,part=.5,jaw=.18,ul=.3,chin=.3),
 squeeze=dict(uL=0,uR=0,lL=1,lR=1,biL=.7,biR=.7,bd=1,ckL=1,ckR=1,czL=-.2,czR=-.2,cxL=.5,cxR=.5,press=.5,chin=.6,sneer=.5),
 gasp=dict(uL=1.1,uR=1.1,biL=.9,biR=.9,jaw=.45,part=.6))
ims=[]
for k,e in X.items():
    t1=time.time(); P=rig.pose(e); dt=time.time()-t1
    O=[dict(V=P,F=Q,color=col,spec=0.12),ball(C['eye_x'],C),ball(-C['eye_x'],C)]
    ims.append(Vw.render(O,(-14,-60,0),(0,0,-2.4),16.5,480,520,ss=2))
print('pose',round(dt,3),'total',round(time.time()-t,2))
Vw.sheet(ims,4,list(X)).save(f'work/face_{who}.png')
