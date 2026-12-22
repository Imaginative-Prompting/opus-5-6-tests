# contact sheet: sheet.py DIR OUT cols scale frame [frame ...]  or a-b/step
import sys,cv2,numpy as np,os
d,out,nc,sc=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); F=[]
for a in sys.argv[5:]:
    if '-' in a: x,y=a.split('-'); st=1
    else: F.append(int(a)); continue
    if '/' in y: y,st=y.split('/')
    F+=list(range(int(x),int(y)+1,int(st)))
I=[]
for f in F:
    p=f'{d}/{f:04d}.png'
    if not os.path.exists(p): continue
    im=cv2.imread(p); im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); cv2.putText(im,str(f),(5,im.shape[0]-7),0,.5,(80,255,255),1,cv2.LINE_AA); I.append(im)
while len(I)%nc: I.append(np.zeros_like(I[0]))
cv2.imwrite(out,np.vstack([np.hstack(I[i:i+nc]) for i in range(0,len(I),nc)])); print(len(I))
