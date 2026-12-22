import sys; sys.path.insert(0,'src/lib')
import numpy as np, rig as K, view as Vw, time
t=time.time()
def rest(b,x):
    R,P=b.fk([np.eye(3)]*len(K.J),b.rest[0]+np.array([x,0,0])); return K.mannequin(b,R,P,(.45,.55,.75) if b is K.PAPA else (.85,.65,.25))
O=[rest(K.PAPA,-55),rest(K.NORA,55)]
ims=[Vw.render(O,(0,-520,95),(0,0,88),22,900,760),Vw.render(O,(-430,-300,130),(0,0,88),22,700,760)]
Vw.sheet([i.resize((800,760)) for i in ims]).save('work/pose.png'); print(round(time.time()-t,2))
