import sys,time; sys.path.insert(0,'src/lib')
import numpy as np, hand as HD, view as Vw
who=sys.argv[1]; t=time.time(); H=HD.Hand(who); print(who,'verts',len(H.V),round(time.time()-t,2)); ims=[];lab=[]
base=np.array((.62,.42,.33)); 
for n in ('flat','relax','clutch','pinch'):
    t1=time.time(); V,_=H.pose(HD.POSES[n]); dt=time.time()-t1; c=base[None]*(1-0.35*H.red[:,None])+np.array((.75,.33,.27))*0.35*H.red[:,None]; c=c*(1-H.nail[:,None])+np.array((.80,.58,.50))*H.nail[:,None]
    O=[dict(V=V,F=H.Q,color=c,spec=.15)]
    for e,l in (((3,-60,-22),'back'),((3,60,-20),'palm')): ims.append(Vw.render(O,e,(4,0,-1),21,440,440,ss=2,up=(0,0,-1) if 0 else (0,0,-1))); lab.append(f'{n} {l}')
print('pose',round(dt,3)); Vw.sheet(ims,4,lab).save(f'work/hand_{who}.png')
