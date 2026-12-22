import sys,time; sys.path.insert(0,'src/lib')
import numpy as np, sdf as S, view as Vw, head as H
from look_common import ball
who=sys.argv[1]; C=getattr(H,who); t=time.time()
f=lambda p:H.head_sdf(p,C)
V,Q=S.mesh(f,(0.0,-6.5,-3.2),(7.2,2.5,4.0),0.045)
O=[dict(V=V,F=Q,color=H.paint(V,C),spec=0.12),ball(C['eye_x'],C)]
x=C['eye_x']
ims=[Vw.render(O,(x-0.2,-40,0.2),(x-0.2,0,0.2),8.2,700,620),Vw.render(O,(x+20,-34,2),(x,0,0.2),8.2,700,620),Vw.render(O,(x-22,-33,4),(x,0,0.2),8.2,700,620)]
Vw.sheet(ims).save(f'work/eye_{who}.png'); print(who,len(V),round(time.time()-t,2))
