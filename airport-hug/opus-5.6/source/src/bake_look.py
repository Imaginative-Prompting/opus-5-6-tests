import sys; sys.path.insert(0,'src/lib')
import numpy as np, people
X=dict(neutral={},soft=dict(uL=.95,uR=.93,lL=.2,lR=.2,biL=.5,biR=.45,czL=.15,czR=.12,part=.10),
 sad=dict(uL=.86,uR=.84,lL=.35,lR=.35,biL=1,biR=.95,bd=.35,czL=-.45,czR=-.5,chin=.6,press=.2),
 squeeze=dict(uL=0,uR=0,lL=.9,lR=.9,biL=.7,biR=.7,bd=.9,ckL=.9,ckR=.9,czL=-.1,czR=-.1,cxL=.4,cxR=.4,press=.4,chin=.6,sneer=.4))
who,ex=sys.argv[1],sys.argv[2]; L=people.Lead(who); o=L.eval(X[ex]); h=L.hair
d=dict(Q=L.Q,rest=L.V.astype(np.float32),col=L.col,wet=L.wet,eye=np.array([L.C['eye_x'],L.C['eye_y'],0,L.C['eye_r']]),**{k:np.asarray(v,np.float32) for k,v in o.items() if k not in('tear_f','yaw','pitch')},tear_f=o['tear_f'],gaze=np.array([o['yaw'],o['pitch']]))
for k in ('cap','cap_r','pony','pony_r','wisp','wisp_r'):
    if k in h: d[k]=h[k]
np.savez(f'work/look_{who}.npz',**d); print('ok',who,ex)
