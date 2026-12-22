import sys,json,cv2,numpy as np; sys.path.insert(0,'src'); import comp
J=lambda n: json.load(open(f'data/shots/{n}/shot.json')); O=[]; D={}
for n,ps,(x,y) in (('s460',('render/final/s460/f0041.exr','render/tst/s460/f0041_30.exr','render/tst/s460/f0041_22.exr'),(720,250)),('s450',('render/final/s450/f0041.exr','render/tst/s450/f0041_30.exr','render/tst/s450/f0041_22.exr'),(900,330)),('s080',('render/tst/s080/f0041.exr','render/tst/s080/f0041_30.exr'),(1000,420))):
    I=[(comp.one(p,J(n),41)[...,::-1]*255).astype(np.uint8) for p in ps]; print(n,[round(float(np.abs(i.astype(float)-I[0]).mean()),2) for i in I],[round(float(np.abs(cv2.GaussianBlur(i,(0,0),2).astype(float)-cv2.GaussianBlur(I[0],(0,0),2)).max()),1) for i in I])
    I=[i[y:y+300,x:x+420] for i in I]; 
    while len(I)<3: I.append(np.zeros_like(I[0]))
    O.append(np.concatenate([cv2.resize(i,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC) for i in I],1))
cv2.imwrite('test/_v.png',np.concatenate(O,0))
