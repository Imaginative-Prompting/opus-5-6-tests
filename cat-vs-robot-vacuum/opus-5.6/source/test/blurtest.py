import sys,json,cv2,numpy as np,time; sys.path.insert(0,'src'); sys.path.insert(0,'test'); import comp,comp_new
O=[]
for a in sys.argv[2:]:
    n,f,x0,y0,w,h=a.split(':'); f=int(f); x0,y0,w,h=map(int,(x0,y0,w,h)); J=json.load(open(f'data/shots/{n}/shot.json')); p=f'render/final/{n}/f{f:04d}.exr'
    t=time.time(); A=comp.one(p,J,f); t1=time.time(); B=comp_new.one(p,J,f); print(a,round(t1-t,1),round(time.time()-t1,1)); O.append(np.concatenate([cv2.resize(v[y0:y0+h,x0:x0+w],(900,int(900*h/w)),interpolation=cv2.INTER_CUBIC) for v in (A,B)],1))
cv2.imwrite(sys.argv[1],(np.clip(np.concatenate(O,0),0,1)[...,::-1]*255).astype(np.uint8))
