import cv2,numpy as np,sys
R=dict(calm=('face-three-quarter-calm',(750,40,1320,720)),smile=('face-front-smiling',(150,60,1110,1300)),front=('face-front-shaved-head',(200,60,1130,1160)),aside=('face-three-quarter-looking-aside',(730,40,1290,710)))
v=sys.argv[1]; fr=[float(x) for x in sys.argv[2].split(',')]; f=float(sys.argv[3]) if len(sys.argv)>3 else 1.5
b=cv2.imread(f'tests/bl_{v}.png'); n,c=R[v]; r=cv2.resize(cv2.imread(f'reference/{n}.jpg')[c[1]:c[3],c[0]:c[2]],(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC); H,W=b.shape[:2]; x0,y0,x1,y1=int(fr[0]*W),int(fr[1]*H),int(fr[2]*W),int(fr[3]*H); cv2.imwrite('tests/zoom.png',cv2.resize(np.hstack([r[y0:y1,x0:x1],b[y0:y1,x0:x1]]),None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC))
