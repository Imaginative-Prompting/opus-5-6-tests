import sys; sys.path.insert(0,'./src'); import os; os.chdir('.')
import face, numpy as np, json
G=json.load(open('work/face3d.json'))['X']; print('z of lid curve',np.array(G['c_lid_up'])[:,2].round(1))
F=face.Face(); a_=F.pose(dict(blink=0.)); b=F.pose(dict(blink=1.)); d=np.linalg.norm(b-a_,axis=1); V=F.V; N=F.N
for y0,y1 in((-2,2),(2,6),(8,12),(14,18),(22,26)): print('y %d..%d'%(y0,y1),[ (x,round(float(d[m].mean()),2)) for x in range(18,60,3) for m in [ (V[:,0]>=x)&(V[:,0]<x+1.)&(V[:,1]>y0)&(V[:,1]<y1)&(N[:,2]>.0)] if m.any()])
import animatic as a, cv2, choreo as ch, shots as sh
a.init(); I=[]
for n,i in(('chew',7),('chew',11),('down',26),('chew',9),('chew',70),('want',30)):
    s=sh.BY[n]; T=sh.time_at(s,i); c,g,ln,fo=sh.cam_at(s,T); g=ch.neck_xf(T)(np.array([[0,-5,20.]]),True)[0]; im=a.view(a.parts(T),c,g,ln*2.3,860,330); cv2.putText(im,f'{n} {i}',(8,20),0,.6,(255,255,255),1); I.append(im)
cv2.imwrite('tests/gaze.png',np.vstack([np.hstack(I[k:k+3]) for k in(0,3)]))
