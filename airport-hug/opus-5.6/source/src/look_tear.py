import sys; sys.path.insert(0,'src/lib')
import numpy as np, view as Vw, dress as DR, cast
ims=[]
for w,T in (('NORA',(6.3,6.9,7.4)),('PAPA',(6.3,6.9,7.4))):
    D=DR.Dress(w)
    for t in T:
        o=D.all(t,('head',)); Rh,ph=o['Rh'],o['ph']; f=-Rh[:,1]; l=Rh[:,0]; O=[dict(V=o['P'],F=D.L.Q,color=np.clip(D.L.col[:,:3],0,1)**.6,spec=.1)]
        if 'drop' in o: O.append(dict(V=o['drop'],F=D.drop_f(),color=(.6,.85,1),spec=1.0)); print(w,t,'size',np.ptp(o['drop'],0).round(2))
        c=ph+Rh@np.array([2.5,0,-4.0]); ims.append(Vw.render(O,c+f*45+l*25,c,20,460,420,ss=2))
Vw.sheet(ims,3,['']*6).save('work/tear.png')
