"""see.py OUT.jpg SHOT:i,i,.. [SHOT:..] [-w WIDTH] [-c COLS] [-x x0,y0,x1,y1] : graded film frames on one sheet (looks in work/frames)"""
import sys; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib')
import numpy as np, cv2, os, glob, shots as SH, post as P
from multiprocessing.pool import ThreadPool
def pic(n,i,tag=''):
    f=f'work/frames/{n}{tag}/{i:04d}.exr'; S=SH.SHOTS[n]; L=dict(P.LOOK[S['light']]); L.update(S.get('look',{})); return P.grade(P.read(f),L,i,1)[...,::-1]
if __name__=='__main__':
    A=sys.argv[1:]; g=lambda k,d: A[A.index(k)+1] if k in A else d; w=int(g('-w','960')); c=int(g('-c','2')); x=g('-x',None); J=[]
    for a in A[1:]:
        if ':' in a and not a.startswith('-'):
            n,fr=a.split(':'); I=[int(v) for v in fr.split(',')] if fr!='all' else [int(os.path.basename(f)[:4]) for f in sorted(glob.glob(f'work/frames/{n}/[0-9]*.exr'))]; J+=[(n,i) for i in I if os.path.exists(f'work/frames/{n}/{i:04d}.exr')]
    def one(j):
        q=np.ascontiguousarray(pic(*j))
        if x: x0,y0,x1,y1=map(int,x.split(',')); q=q[y0:y1,x0:x1]
        q=np.ascontiguousarray(cv2.resize(q,(w,int(round(q.shape[0]*w/q.shape[1]))),interpolation=cv2.INTER_AREA if w<q.shape[1] else cv2.INTER_CUBIC)); cv2.putText(q,f'{j[0]} {j[1]}',(8,20),0,.55,(0,0,0),3); cv2.putText(q,f'{j[0]} {j[1]}',(8,20),0,.55,(90,230,255),1); return q
    with ThreadPool(8) as p: R=p.map(one,J)
    while len(R)%c: R.append(np.zeros_like(R[0]))
    cv2.imwrite(A[0],np.vstack([np.hstack(R[k:k+c]) for k in range(0,len(R),c)]),[1,92]); print(len(J),'frames')
