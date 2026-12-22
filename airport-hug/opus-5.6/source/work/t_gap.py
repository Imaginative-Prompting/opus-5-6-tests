import sys; sys.argv=['x']; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib')
import numpy as np, cv2, post as P
from multiprocessing import Pool
W,H=P.W,P.H
def pic(j):
    import quick as Q
    a=Q.picture(j[0],j[1],1920,1080).astype(np.float32)/255; return a**2.2
def one(a):
    n,i,g=a; A,B,T=pic((n,i)),pic((n,i+g)),pic((n,i+g//2)); X=P.tween(A,B,.5); d=np.abs(X**(1/2.2)-T**(1/2.2))*255; bl=np.abs(((A+B)/2)**(1/2.2)-T**(1/2.2))*255
    y,x=np.unravel_index(cv2.blur(d.max(2),(25,25)).argmax(),d.shape[:2]); y0=min(max(0,y-150),H-300); x0=min(max(0,x-220),W-440); f=lambda q:(np.clip(q[y0:y0+300,x0:x0+440],0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1]
    r=np.hstack([f(A),f(X),f(T)]).copy(); cv2.putText(r,f'{n} {i}..{i+g}: mean err {d.mean():.2f} (blend {bl.mean():.2f}), 99.9% {np.percentile(d,99.9):.0f}   [left: frame A | middle: in-between | right: truth]',(8,18),0,.5,(0,255,255),1); return (n,g,round(float(d.mean()),2),round(float(bl.mean()),2),round(float(np.percentile(d,99.9)),1)),r
if __name__=='__main__':
    J=[('S09',56,4),('S09',56,8),('S10',40,4),('S16',40,4),('S16',40,8),('S20',60,4),('S20',60,8),('S08',60,4)]
    with Pool(8) as p: R=p.map(one,J,chunksize=1)
    for r,_ in R: print(r)
    cv2.imwrite('work/t_gap.jpg',np.vstack([q for _,q in R]),[1,90])
