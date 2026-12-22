import sys; sys.path.insert(0,'src/lib')
import numpy as np, view as Vw, earfix
X,F,j,w=earfix.nose('PAPA'); s=np.load('work/static_PAPA.npz'); V=s['rest']*100; o=[]; C=(.8,.62,.52)
for q in ((40,-7.0,-2.2),(26,-30,-2.2),(0,-42,-6),(12,-38,-14)): o.append(Vw.render([dict(V=V,F=s['Q'],color=C,spec=.1),dict(V=X,F=F,color=C if '-c' not in sys.argv else (.3,.8,.4),spec=.1)],np.array(q,float),np.array([0,-3.0,-2.2]),fov=14,W=640,H=640,ss=1,bg=(.2,.35,.9)))
Vw.sheet(o,4).save('work/t_nose.png')
