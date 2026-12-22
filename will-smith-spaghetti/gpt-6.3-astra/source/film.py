from acting import *
from wardrobe import jacket,grip
from terrace import backdrop,table,air
from pasta import plate,utensil,cover,steam
import cv2
cv2.setNumThreads(1)
def renderframe(t,w=1920,aa=1):
 a=stage(t)
 W=int(w*aa); H=round(W*9/16)
 sf=setup(W,H)
 X,Y,L=a.cam
 z=W/L
 go(W/2-X*z,H/2-Y*z,z)
 backdrop(a)
 if a.shot!=0:
  jacket(a)
  go(a.cx,a.cy,a.scale,r=a.rotation)
  P.cv.translate(-295,-345)
  face(a)
  back()

 table(a)
 plate()
 steam(t)
 grip(a,False)
 utensil(a,max(1.6,z*1.31))
 grip(a,True)
 cover(a)
 air(a)
 back()
 frame=raster(sf.makeImageSnapshot())[:,:,:3].copy()
 if aa>1:frame=cv2.resize(frame,(w,round(w*9/16)),interpolation=cv2.INTER_AREA)
 return frame
if __name__=='__main__':
 for i in sys.argv[1:]:
  im=renderframe(float(i),1024)
  cv2.imwrite('tests/t'+i+'.jpg',im,[1,95])
