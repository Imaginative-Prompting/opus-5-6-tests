import sys,json,cv2,numpy as np; sys.path.insert(0,'src'); import comp
def fix(y,am):
    r,g,b=y[...,0],y[...,1],y[...,2]; mx=np.maximum(np.maximum(r,g),1e-4); warm=np.clip((np.minimum(r,g)-b)/mx/.35,0,1)      # yellow and orange things only
    q=g/np.maximum(r,1e-4); k=np.clip((q-.62)/.24,0,1)*np.clip((1.12-q)/.12,0,1)*warm*am; o=y.copy(); o[...,1]=g*(1-.17*k); o[...,0]=np.clip(r*(1+.10*k),0,1); return o
F=[('render/final/s345/f0001.exr','s345',1),('render/final/s345/f0013.exr','s345',13),('render/tst/s220/f0016.exr','s220',16),('render/tst/s420/f0026.exr','s420',26)]
O=[]
for p,n,f in F:
    J=json.load(open(f'data/shots/{n}/shot.json')); y=comp.one(p,J,f).astype(np.float32); O.append(np.concatenate([cv2.resize(v,(960,540),interpolation=cv2.INTER_AREA)[68:472] for v in (y,fix(y,1.0))],1))
cv2.imwrite('test/_v.png',(np.concatenate(O,0)[...,::-1]*255).astype(np.uint8))
