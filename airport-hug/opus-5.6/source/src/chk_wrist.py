import sys; sys.path.insert(0,'src/lib')
import numpy as np, perf as PF, rig as K, handplay as HP
print('t      P.L ext/dev   P.R    N.L    N.R  (angle between forearm and hand, deg)')
for t in list(np.arange(-.4,8.6,.75))+list(np.arange(8.7,12.6,.3))+[14,16,18,20,21]:
    o=[]
    for w in ('PAPA','NORA'):
        R,P=PF.pose(w,t)[0]
        for s in 'LR':
            A,_,_,_=HP.frame_of(w,s,R,P); f=K.n_(P[K.JI['ha'+s]]-P[K.JI['fa'+s]]); h=A[:,0]; pn=A[:,1]
            ang=np.degrees(np.arccos(np.clip(f@h,-1,1))); fl=np.degrees(np.arcsin(np.clip(-(f@pn),-1,1))); dv=np.degrees(np.arcsin(np.clip(-(f@A[:,2]),-1,1))); o.append(f'{ang:4.0f}({fl:+3.0f},{dv:+3.0f})')
    print(f'{t:5.2f}',' '.join(o))
