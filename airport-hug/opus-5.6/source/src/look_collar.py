import sys; sys.path.insert(0,'src/lib')
import numpy as np, view as Vw
ims=[]
for w in ('NORA','PAPA'):
    z=np.load(f'work/{w}_coat.npz'); n=np.load(f'work/{w}_neck.npz'); k=138 if w=='NORA' else 148
    for a in ((0,-110,12),(70,-90,18),(0,110,20)): ims.append(Vw.render([dict(V=z['V'],F=z['F'],color=(.86,.58,.1) if w=='NORA' else (.16,.24,.42),spec=.04),dict(V=n['V'],F=n['Q'],color=(.8,.75,.65))],np.array([0,0,k])+a,(0,0,k-3),28,480,360,ss=2))
Vw.sheet(ims,3,['']*6).save('work/collar.png')
