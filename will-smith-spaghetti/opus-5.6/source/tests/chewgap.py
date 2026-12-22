# chewing: chin travel, lip gap (must stay shut) and largest skin stretch over the shot
import sys; sys.path.insert(0,'src'); import numpy as np, choreo as ch, face
F=face.Face(); V=F.V; chin=int(np.argmin(V[:,1]+np.where((np.abs(V[:,0])<6)&(V[:,2]>-15),0,1e6))); ix=lambda n:int(np.argmin(np.linalg.norm(V-F.R[F.ix[n]],axis=1))); U=[ix('ui'+n) for n in('4R','2R','0','2L','4L')]; L=[ix('li'+n) for n in('4R','2R','0','2L','4L')]
P=[];G=[]
for t in np.arange(14.1,20.3,1/24.): X=F.pose(ch.controls(t),ch.gaze(t)); P.append(X[chin]); G.append(np.linalg.norm(X[U]-X[L],axis=1))
P=np.array(P); G=np.array(G); s=(np.arange(14.1,20.3,1/24.)>17.2)&(np.arange(14.1,20.3,1/24.)<19); print('chin travel in the clear chews (T 17.2-19): up/down %.1f mm, sideways %.1f mm'%(np.ptp(P[s,1]),np.ptp(P[s,0])),'| lip gap max over shot at 5 places (mm):',G.max(0).round(2).tolist(),'at rest',G[0].round(2).tolist())
