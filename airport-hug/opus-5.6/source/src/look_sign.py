"""his hands on the drawing: mannequin + real hands + sheet"""
import sys; sys.path.insert(0,'src/lib')
import numpy as np, perf as PF, view as Vw, cast, dress as DR, paper as PP, cv2
D=DR.Dress('PAPA'); tex=cv2.GaussianBlur(cv2.imread('work/drawing.png')[...,::-1]/255.0,(0,0),9); uv=PP.uvgrid(); px=(uv[:,0]*(tex.shape[1]-1)).astype(int); py=((1-uv[:,1])*(tex.shape[0]-1)).astype(int); ims=[]; T=[float(x) for x in sys.argv[1].split(',')]
for cam in ('front','edge','top','behind'):
    for t in T:
        RP=PF.pose('PAPA',t)[0]; O=cast.draw('PAPA',*RP); h=D.hands(t,RP,None); X=PP.sheet(t); c=X.mean(0)
        for s in 'LR': O.append(dict(V=h[s],F=D.H.Q if s=='L' else D.H.Q[:,::-1],color=(.8,.58,.46)))
        O.append(dict(V=X,F=PP.quads(),color=tex[py,px]))
        e,tg,f=dict(front=(c+[0,150,10],c,24),edge=(c+[-70,60,15],c+[-18,0,-4],20),top=(c+[0,40,95],c,30),behind=(c+[55,-60,30],c+[12,-6,-5],36))[cam]; ims.append(Vw.render(O,e,tg,f,480,360,ss=2))
Vw.sheet(ims,len(T),[f'{t}' for t in T]*4).save('work/sign.png')
