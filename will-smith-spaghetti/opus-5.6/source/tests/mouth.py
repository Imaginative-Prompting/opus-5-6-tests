import os; os.environ['NUMBA_NUM_THREADS']='3'
import sys; sys.path.insert(0,'src'); import animatic as a, numpy as np, cv2, choreo as ch, shots as sh; from concurrent.futures import ProcessPoolExecutor
def one(j):
    n,i,z,tg=j; a.init(); s=sh.BY[n]; T=sh.time_at(s,i); c,g,ln,fo=sh.cam_at(s,T); g=ch.neck_xf(T)(np.array([tg],float),True)[0]; im=a.view(a.parts(T),c,g,ln*z,480,400); cv2.putText(im,f'{n} {i} T{T:.2f}',(6,16),0,.5,(255,255,255),1); return im
if __name__=='__main__':
    J=[('bite',i,1.5,(0,-95,20)) for i in(29,30,31,32,34,36,40,46)]+[('slurp',i,2.4,(0,-95,20)) for i in(0,10,20,26,30,33,36,40)]
    with ProcessPoolExecutor(6) as ex: I=list(ex.map(one,J))
    cv2.imwrite('tests/mouth.png',np.vstack([np.hstack(I[k:k+8]) for k in range(0,len(I),8)]))
