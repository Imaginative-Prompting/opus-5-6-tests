import sys,time; sys.path.insert(0,'src/lib')
import numpy as np, rig as K, view as Vw, cast, hugpose as HP
t=time.time(); import settle as ST; f,n=HP.hug(); f,n,M,Tm=ST.settle(f,n); print('settled',round(time.time()-t,2)); R1,P1=K.Pose(K.PAPA).solve(f); R2,P2=K.Pose(K.NORA).solve(n)
O=cast.draw('PAPA',R1,P1)+cast.draw('NORA',R2,P2)
print(ST.summary(M,Tm)); np.save('work/hug_pose.npy',np.array([f,n],object),allow_pickle=True)
V=[((-420,0,125),(0,0,95),24),((420,0,125),(0,0,95),24),((-60,-330,165),(0,0,118),20),((70,330,160),(0,0,118),20),((-190,-60,165),(0,0,138),24),((-120,-150,175),(0,0,140),24)]
ims=[Vw.render(O,e,c,fv,640,620,ss=1) for e,c,fv in V]
Vw.sheet(ims,3,['side -X','side +X','behind PAPA','behind NORA','close side','over shoulder']).save('work/hug.png'); print(round(time.time()-t,2))
