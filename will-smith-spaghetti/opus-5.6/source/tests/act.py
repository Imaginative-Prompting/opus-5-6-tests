import os; os.environ['NUMBA_NUM_THREADS']='2'
import sys; sys.path.insert(0,'src'); import animatic as a, numpy as np, cv2, choreo as ch, shots as sh; from concurrent.futures import ProcessPoolExecutor
def one(j):
    n,i,z=j; a.init(); s=sh.BY[n]; T=sh.time_at(s,i); c,g,ln,fo=sh.cam_at(s,T); g=ch.neck_xf(T)(np.array([[0,-25,20]],float),True)[0]; im=a.view(a.parts(T),c,g,ln*z,430,430); cv2.putText(im,f'{n} {i} T{T:.2f}',(6,16),0,.5,(255,255,255),1); return im
if __name__=='__main__':
    n,z,fr,out=sys.argv[1],float(sys.argv[2]),[int(k) for k in sys.argv[3].split(',')],sys.argv[4]
    with ProcessPoolExecutor(4) as ex: I=list(ex.map(one,[(n,i,z) for i in fr]))
    while len(I)%6: I.append(I[0]*0)
    cv2.imwrite(out,np.vstack([np.hstack(I[k:k+6]) for k in range(0,len(I),6)]))
