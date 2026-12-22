import sys; sys.path.insert(0,'src'); import animatic as a, numpy as np, cv2
a.init(); ims=[]
for T,c,g,l in((10.72,(-300,160,700),(-110,-200,-60),110),(10.72,(545,-78,470),(-120,-200,-40),110),(0.,(-150,100,900),(-20,-200,-60),70),(8.5,(-100,0,1000),(-60,-200,-60),70)):
    ims.append(a.view(a.parts(T),np.array(c,float),np.array(g,float),l,860,560))
cv2.imwrite('tests/collar.png',np.vstack([np.hstack(ims[:2]),np.hstack(ims[2:])]))
