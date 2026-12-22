import sys,os; sys.path.insert(0,'src'); import json,numpy as np,bpy,time,math; from bl import *; import actor
import importlib
a=os.environ; clean(); view=a.get('VIEW','calm'); PH=dict(calm='face-three-quarter-calm',smile='face-front-smiling',front='face-front-shaved-head',aside='face-three-quarter-looking-aside',prof='profile-right-standing',arms='arms-raised-side')[view]
C=dict(calm=(750,40,1320,720),smile=(150,60,1110,1300),front=(200,60,1130,1160),aside=(730,40,1290,710),prof=(700,75,1000,400),arms=(730,10,1150,470))[view]
if a.get('CROP'): C=tuple(int(x) for x in a['CROP'].split(','))
H=int(a.get('H','900')); sc=setup(int(H*(C[2]-C[0])/(C[3]-C[1])),H,int(a.get('SPP','96')),.03)
cam=json.load(open('work/face3d.json'))['cam'][PH]; r=cam[:3]; c,s=np.cos(r),np.sin(r); Rx=np.array([[1,0,0],[0,c[0],-s[0]],[0,s[0],c[0]]]); Ry=np.array([[c[1],0,s[1]],[0,1,0],[-s[1],0,c[1]]]); Rz=np.array([[c[2],-s[2],0],[s[2],c[2],0],[0,0,1]]); R=Rz@Rx@Ry; D=6000.; co=camera(); f=np.exp(cam[3])*D; W=C[2]-C[0]; co.data.sensor_fit='HORIZONTAL'; co.data.lens=f*36/W; co.data.shift_x=((C[0]+C[2])/2-cam[4]*100)/W; co.data.shift_y=(cam[5]*100-(C[1]+C[3])/2)/W
ax=[B(R[i])/S for i in range(3)]; loc=B(R[2]*D); co.matrix_world=Matrix(((ax[0][0],ax[1][0],ax[2][0],loc[0]),(ax[0][1],ax[1][1],ax[2][1],loc[1]),(ax[0][2],ax[1][2],ax[2][2],loc[2]),(0,0,0,1)))
V=lambda x,y,z: tuple(B(np.array([x,y,z],float)@R)) # view space (mm) -> world
world((.62,.66,.68),.9); area('key',V(-500,900,1300),V(0,0,0),55,float(a.get('KEY','9e4')),(1,.90,.78)); area('fill',V(900,250,1100),V(0,-20,0),90,2.6e4,(.85,.92,1)); area('rim',V(700,500,-900),V(0,0,0),60,4e4,(.95,.97,1.)); area('top',V(-60,1100,300),V(0,60,0),18,2.2e4,(1,.78,.5))
A=actor.Actor(); 
P=dict(calm=dict(close=.75,relax=.55),smile=dict(smile=1,squint=.45,jaw=2.5,relax=.3),front=dict(smile=1,squint=.45,relax=.3),aside=dict(close=.9),prof=dict(close=.5),arms=dict(close=.9))[view]; P.update(eval(a.get('POSE','{}'))); g=eval(a.get('GAZE','None') or 'None') or dict(calm=((-.20,.0),(-.17,.0))).get(view,((np.radians(cam[1]*0),0),)*2)
if view in('smile','front'): yaw=-r[1]; pit=r[0]; g=((yaw+.0,-pit*.6),(yaw+.0,-pit*.6))
A.pose(P,g); t=time.time(); sc.render.filepath=os.path.abspath(a.get('OUT',f'tests/bl_{view}.png')); bpy.ops.render.render(write_still=True); print('render %.1f s'%(time.time()-t))
