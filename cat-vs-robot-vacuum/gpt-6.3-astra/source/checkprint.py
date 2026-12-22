# Compare full-size RGB decoding of the H.264 print against the original frame sequence.
import cv2,numpy as np,sys
from render import fromframe, total
movie=cv2.VideoCapture('out/film.mp4')
movie.set(cv2.CAP_PROP_CONVERT_RGB,1)
log=[]
for f in range(total):
    ok,render=movie.read()
    if not ok or render.shape!=(1080,1920,3):
        raise RuntimeError(f)
    i,fn,j,n=fromframe(f)
    if f%4==0 or i in (10,11,13,26,27,32):
        src=cv2.imread('frames/%05d.jpg'%f)
        if render is None or render.shape!=src.shape:raise RuntimeError(f)
        # Check high-frequency image detail as well as low-frequency color fidelity.
        avg=cv2.absdiff(render,src).mean()
        small=tuple([320,180])
        fine=cv2.absdiff(cv2.resize(render,small,interpolation=cv2.INTER_AREA),cv2.resize(src,small,interpolation=cv2.INTER_AREA))
        log.append([f,avg,np.mean(fine),np.max(fine)])
        if np.mean(fine)>6:print('Check frame',log[-1])
    if (f+1)%240==0:print('frames',f+1,flush=True)
assert not movie.read()[0]
v=np.array(log)
print('frames decoded',total,'compared',len(v),'mean absolute error',v[:,1].mean(), 'worst frame',v[v[:,1].argmax()])
