import sys; sys.path.insert(0,'src/lib')
import numpy as np, quick as Q
s=Q.st('NORA'); m=len(s['rest'])-len(s['ear_v'])-(len(s['nose_v']) if 'nose_v' in s else 0); X=s['rest'][:m]*100
d=np.load('work/bake/S09/0065.npz'); Y=((d['N_P'][:m]-d['N_ph'])@d['N_Rh'])*100
for z in (-.6,-1.0,-1.4):
    j=np.where((np.abs(X[:,2]-z)<.035)&(X[:,0]>4.4)&(X[:,0]<6.2)&(X[:,1]<4))[0]; j=j[np.argsort(X[j,0])]; print('z',z,len(j))
    k=j[::max(1,len(j)//26)]; print(' x',np.round(X[k,0],2).tolist()); print(' rest y',np.round(X[k,1],2).tolist()); print(' posed y',np.round(Y[k,1],2).tolist()); print(' posed x-rest x',np.round(Y[k,0]-X[k,0],2).tolist())
