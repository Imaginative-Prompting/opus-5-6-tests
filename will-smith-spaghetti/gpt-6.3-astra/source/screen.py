"""Headless full-resolution playback, motion inspection, and frame strips."""
import ast
import cv2,numpy as np, sys, time,os
cv2.setNumThreads(1)
def play(movie='out/film.mp4',speed=1,repeats=2):
 os.makedirs('tests/frames',exist_ok=True)
 for j in range(repeats):
  c=cv2.VideoCapture(movie)
  rate=c.get(cv2.CAP_PROP_FPS);n=0
  prev=None;changes=[]
  s=time.monotonic()
  while True:
   ok,frame=c.read()
   if not ok:break
   assert frame.shape==(1080,1920,3)
   mono=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
   if n>0:
    diff=cv2.absdiff(prev,mono)
    changes.append([n,round(diff.mean(),2),round(np.mean(diff>32),4),round(np.mean(diff>120),5)])
   prev=mono
   if j==0:cv2.imwrite(f'tests/frames/{n:03d}.jpg',frame,[1,96])
   n+=1
   time.sleep(max(0,n/rate/speed-(time.monotonic()-s)))
  print(n,time.monotonic()-s,sorted(changes,key=lambda x:-x[1])[:19],flush=True)
  np.savetxt('tests/delta.csv',np.array(changes),fmt='%d %.4f %.5f %.6f')
def seq(a,b,nc,w,step=1,crop=None):
 files=[f'tests/frames/{i:03d}.jpg' for i in range(a,b,step)]
 out=[]
 for i,f in enumerate(files):
  frame=cv2.imread(f)
  if crop:
   x,y,x1,y1=crop;frame=frame[y:y1,x:x1]
  r=cv2.resize(frame,(w,int(w*frame.shape[0]/frame.shape[1])),interpolation=cv2.INTER_AREA)
  cv2.putText(r,str(a+i*step),(6,16),cv2.FONT_HERSHEY_SIMPLEX,.46,(255,255,255))
  out.append(r)
 while len(out)%nc:out.append(out[-1]*0)
 cv2.imwrite('tests/seq%d.jpg'%a,np.vstack([np.hstack(out[i:i+nc]) for i in range(0,len(out),nc)]),[1,96])
if __name__=='__main__':
 if len(sys.argv)==1:play()
 else:seq(*ast.literal_eval(sys.argv[1]))
