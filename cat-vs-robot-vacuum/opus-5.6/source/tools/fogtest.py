"""fogtest.py out.png shot:frame:scale[:amb r,g,b][:gl] ... : tries flour densities on the test stills without exporting"""
import sys,os,json,cv2,numpy as np; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,'src'); import comp
T=[]
for a in sys.argv[2:]:
    n,f,k,*r=a.split(':'); f=int(f); J=json.load(open(f'data/shots/{n}/shot.json')); J['fog'][f]=[[x,y,z,q,d*float(k)] for x,y,z,q,d in J['fog'][f]]
    if r: J['fogcol']=[float(v) for v in r[0].split(',')]
    if len(r)>1: J['fogglow']=float(r[1])
    y=comp.one(f'render/st/{n}/f{f:04d}.exr',J,f,(960,540)); m=(y[...,::-1]*255+.5).astype(np.uint8).copy(); cv2.putText(m,a,(8,20),0,.55,(60,230,255),1,cv2.LINE_AA); T.append(m)
while len(T)%2: T.append(np.zeros_like(T[0]))
cv2.imwrite(sys.argv[1],np.concatenate([np.concatenate(T[i:i+2],1) for i in range(0,len(T),2)],0))
