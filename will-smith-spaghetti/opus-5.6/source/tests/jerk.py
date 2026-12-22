# free strand points that jump between slurp frames
import sys; sys.path.insert(0,'src'); import numpy as np, shots as sh
N=11700; rec=N*25; b=np.memmap('work/sim/film.out',np.uint8,'r'); n=len(b)//rec; el=np.where(np.frombuffer(b[(n-1)*rec+N*24:n*rec].tobytes(),np.uint8).reshape(150,78).any(1))[0]
def fr(i): T=sh.time_at(sh.BY['slurp'],i); k=int(round((T+.5)*24))-1; return np.frombuffer(b[k*rec:k*rec+N*12].tobytes(),np.float32).reshape(150,78,3),np.frombuffer(b[k*rec+N*24:(k+1)*rec].tobytes(),np.uint8).reshape(150,78)
A=[fr(i) for i in range(2,48)]
for s in el:
    X=np.stack([a[0][s] for a in A]); C=np.stack([a[1][s] for a in A]); f=(C[1:-1]==0)&(C[2:]==0)&(C[:-2]==0); j=np.linalg.norm(X[2:]-2*X[1:-1]+X[:-2],axis=2)*f; k=np.unravel_index(np.argmax(j),j.shape)
    if j.max()>22: print('strand',s,'worst frame',3+k[0],'point',k[1],'jerk %.0f mm'%j.max())
