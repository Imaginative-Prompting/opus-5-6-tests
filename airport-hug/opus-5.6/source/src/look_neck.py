"""collar, neck and head in the take: look_neck.py WHO t1,t2.."""
import sys; sys.path.insert(0,'src/lib')
import numpy as np, view as Vw, dress as DR, cast
w=sys.argv[1]; T=[float(x) for x in sys.argv[2].split(',')]; D=DR.Dress(w); ims=[]
for t in T:
    o=D.all(t,('head','neck','cloth')); Rh,ph=o['Rh'],o['ph']; f=-Rh[:,1]; f=f*[1,1,0]; f/=np.linalg.norm(f); r=np.array([-f[1],f[0],0])
    O=[dict(V=o['P'],F=D.L.Q,color=np.clip(D.L.col[:,:3],0,1)**.6,spec=.1),dict(V=o['neck'],F=D.nq,color=(.8,.75,.65)),dict(V=o['coat'],F=D.cf,color=(.86,.58,.1) if w=='NORA' else (.16,.24,.42),spec=.04),dict(V=o['teeth'],F=D.teeth_f(),color=(.9,.9,.8),spec=.3)]+[dict(V=V,F=F,color=(.95,.65,.12) if n!='button' else (.1,.05,.03)) for n,V,F in o['trim']]
    for a in (f*95+[0,0,-4],f*70+r*62+[0,0,2]): ims.append(Vw.render(O,ph+a+[0,0,-8],ph+[0,0,-9],27,420,400,ss=2))
Vw.sheet(ims,4,[f'{t}' for t in T for _ in (0,1)]).save(f'work/neck_{w}.png')
