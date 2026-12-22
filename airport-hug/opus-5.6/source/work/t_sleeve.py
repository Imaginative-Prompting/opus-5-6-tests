"""counts skin-coloured pixels that appear when the forearm is drawn in less: t_sleeve.py K ; new skin outside the cuff would be an arm showing through"""
import sys; sys.path.insert(0,'src/lib')
import numpy as np, quick as Q, sleeve, shots as SH
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def one(a):
    n,i=a; Q.FIXK.append(1); o=[]
    for k in (.60,float(sys.argv[1])): sleeve.K[0]=k; o.append(Q.picture(n,i,960,540).astype(int))
    return n,i,o
if __name__=='__main__':
    J=[(n,i) for n in ('S15','S16','S17','S18','S20','S21','S08','S04','S10','S01') for i in np.linspace(4,SH.nframes(n)-5,5).astype(int)]
    with ProcessPoolExecutor(9) as ex: R=list(ex.map(one,J))
    W=[]
    for n,i,(a,b) in R:
        m=np.abs(a-b).max(2)>18; print(n,i,'changed pixels',int(m.sum()),end='; ')
        if m.sum()>25: ys,xs=np.where(m); cy,cx=int(np.median(ys)),int(np.median(xs)); y0=min(max(cy-120,0),540-240); x0=min(max(cx-160,0),960-320); W.append((m.sum(),n,i,np.hstack([a[y0:y0+240,x0:x0+320],b[y0:y0+240,x0:x0+320]]).astype(np.uint8)))
    W.sort(key=lambda t:-t[0]); W=W[:12]; print('\nshown:',[(w[1],int(w[2])) for w in W])
    if W:
        T=[w[3] for w in W]; T+= [np.zeros_like(T[0])]*((-len(T))%3); Image.fromarray(np.vstack([np.hstack(T[k:k+3]) for k in range(0,len(T),3)])).save('work/t_sleeve.png')
