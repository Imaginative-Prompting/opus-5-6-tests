# Where sauce is left on his mouth after the slurp: a per-vertex mask on the rest head.  -> work/smear.npy
import sys, numpy as np; sys.path.insert(0,'src'); import face; from groom import noise3
F=face.Face(); V=F.V.astype(np.float32); G=np.load('work/groom.npz'); lip=G['lip']; n1=(noise3(V.astype(float),4.2,3,3)-.5)*2.6; n2=(noise3(V.astype(float),1.6,5,3)-.5)*2.6; ss=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1)); fr=V[:,2]>-8; x,y=V[:,0],V[:,1]
m=lip*ss(-.35,.55,n1*.9+n2*.35+.75*(1-(np.abs(x)/19)**2))*.42
def blob(cx,cy,rx,ry,a,k=.55): q=np.hypot((x-cx)/rx,(y-cy)/ry)+k*n1*.55+.22*n2; return a*ss(1.12,.55,q)*fr
m=np.maximum(m,blob(4.5,-84.2,3.6,1.5,.80)); m=np.maximum(m,blob(-20.2,-71.6,2.3,1.6,.85)); m=np.maximum(m,blob(9.5,-93.,.85,.75,.95,.1)); m=np.maximum(m,blob(-6.5,-91.,.55,.5,.85,.1)); m[G['inner']>.5]*=.4
np.save('work/smear.npy',m.astype(np.float32)); print('smear verts',(m>.3).sum(),float(m.max()))
