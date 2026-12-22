"""Render at 24fps, with extra temporal samples for the quick gestures."""
from export import *
def sample(i):
 t=i/24
 active=(4<=i<=18 or 23<=i<=34 or 42<=i<=54 or 58<=i<=91 or 113<=i<=119 or 125<=i<=164 or 186<=i<=195 or 264<=i<=278 or 288<=i<=296)
 def temporal(offset):
  # keep the shutter within the shot
  e=t+offset/24
  if i in [70,159,242]:e=t+(.5*offset+.1)/24
  return renderframe(e,1920,1.25)
 if active:
  b=temporal(0)
  endpoints=cv2.addWeighted(temporal(-.16),.5,temporal(.16),.5,0)
  im=cv2.addWeighted(b,.48,endpoints,.52,0)
 else:im=renderframe(t,1920,1.5)
 return grade(im,t,i)
if __name__=='__main__':
 import export as ex
 ex.frame=sample
 os.environ.setdefault('PRESET','medium')
 os.environ.setdefault('CRF','14')
 export()
