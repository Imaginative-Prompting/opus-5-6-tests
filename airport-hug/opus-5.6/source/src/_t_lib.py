import sys,time; sys.path.insert(0,'src/lib')
import sdf as S, view as Vw, numpy as np
f=lambda p: S.smin(S.sphere(p,(0,0,0),5),S.ellipsoid(p,(4,0,3),(2,3,4)),1.5)
t=time.time(); V,Q=S.mesh(f,(-8,-8,-8),(10,8,10),0.1); print(len(V),len(Q),'mesh',time.time()-t)
t=time.time(); im=Vw.render([dict(V=V,F=Q)],(0,-40,5),(0,0,0),30); print('view',time.time()-t); im.save('work/_t.png')
d,g,m=S.grad(f,V); print('resid',abs(d).max()); n=Vw.vnormals(V,Vw.tris(Q)); print('normal agreement',(n*g).sum(1).min())
