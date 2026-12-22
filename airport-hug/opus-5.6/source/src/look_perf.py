import sys,time; sys.path.insert(0,'src/lib')
import numpy as np, perf as PF, view as Vw, cast
from concurrent.futures import ThreadPoolExecutor
a=sys.argv[1].split(','); cam=sys.argv[2] if len(sys.argv)>2 else 'side'; st=len(sys.argv)<4; t=time.time(); PF.raw(); print('raw',round(time.time()-t,2)); ims=[];lab=[]
for x in a:
    x=float(x); (R1,P1),_=PF.pose('PAPA',x,st); (R2,P2),_=PF.pose('NORA',x,st); O=cast.draw('PAPA',R1,P1)+cast.draw('NORA',R2,P2); O.append(dict(V=np.array([[-200,-250,0],[200,-250,0],[200,900,0],[-200,900,0]],float),F=np.array([[0,1,2,3]]),color=(.32,.33,.35)))
    cy=(P1[0][1]+P2[0][1])/2; w=abs(P1[0][1]-P2[0][1]); 
    e,c,f=dict(side=((560,cy,120),(0,cy,88),max(24,16+w*0.085)),nora=((330,P2[0][1]-90,115),(0,P2[0][1],88),30),papa=((330,P1[0][1]+90,115),(0,P1[0][1],88),30),close=((300,20,150),(0,-2,118),24),back=((-70,-300,165),(0,0,118),24),far=((-330,-30,140),(0,-2,100),30))[cam]
    ims.append(Vw.render(O,e,c,f,460 if cam!='side' else 560,460,ss=1)); lab.append(f't={x}')
Vw.sheet(ims,4 if len(ims)>3 else len(ims),lab).save(f'work/perf_{cam}.png'); print('total',round(time.time()-t,2))
