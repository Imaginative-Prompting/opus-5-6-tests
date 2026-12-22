# strands only, front view, consecutive slurp frames: before (old/film_1850.out) above, after (sim/film.out) below
import sys; sys.path.insert(0,'src'); import numpy as np, cv2, shots as sh
N=11700; rec=N*25; def_=[('work/old/film_1850.out',0),('work/sim/film.out',1)]; a0,a1=int(sys.argv[1]),int(sys.argv[2]); R=[]
el=None
for f,_ in def_:
    b=np.memmap(f,np.uint8,'r'); n=len(b)//rec; el=np.frombuffer(b[(n-1)*rec+N*24:n*rec].tobytes(),np.uint8).reshape(150,78).any(1); row=[]
    for i in range(a0,a1+1):
        T=sh.time_at(sh.BY['slurp'],i); k=int(round((T+.5)*24))-1; x=np.frombuffer(b[k*rec:k*rec+N*12].tobytes(),np.float32).reshape(150,78,3); c=np.frombuffer(b[k*rec+N*24:(k+1)*rec].tobytes(),np.uint8).reshape(150,78); im=np.full((620,330,3),25,np.uint8); s=3.4
        for j in np.where(el)[0]:
            for m in range(77):
                if c[j,m] and c[j,m+1]: continue
                p,q=x[j,m],x[j,m+1]; cv2.line(im,(int(165+p[0]*s),int(-(p[1]+50)*s)),(int(165+q[0]*s),int(-(q[1]+50)*s)),(int(40+(j*53)%160),int(120+(j*37)%130),220),3,cv2.LINE_AA)
        cv2.putText(im,str(i),(6,24),0,.7,(255,255,255),1,cv2.LINE_AA); row.append(im)
    R.append(np.hstack(row))
cv2.imwrite('/tmp/dry_whip.png',np.vstack(R))
