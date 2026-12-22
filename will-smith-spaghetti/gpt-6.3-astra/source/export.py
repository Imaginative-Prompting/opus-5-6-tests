import os,sys
import subprocess
from multiprocessing import get_context
from film import *
from pathlib import Path
def grade(frame,t,seed):
 h,w=frame.shape[:2]
 small=cv2.resize(frame,(w//4,h//4),interpolation=cv2.INTER_AREA)
 glow=cv2.GaussianBlur(cv2.subtract(small, (134.,145.,154.,0)),(0,0),5)
 frame=cv2.addWeighted(frame,1,cv2.resize(glow,(w,h)),.23,0)
 r=np.random.default_rng(seed)
 grain=r.integers(-3,4,(h,w),dtype=np.int16)
 vign=falloff(h,w)
 gain=(1-s(t,13.04,13.5))
 if t<.17: gain*=.08+.92*s(t,-.02,.17)
 if gain<1:vign=vign*gain
 return np.clip(frame.astype(np.float32)*vign[:,:,None]+grain[:,:,None],0,255).astype(np.uint8)
@lru_cache(None)
def falloff(h,w):
 x=np.linspace(-1,1,w,dtype=np.float32)
 y=np.linspace(-1,1,h,dtype=np.float32)
 return 1.02-.081*(x[None,:]**2+y[:,None]**2*.86)**1.6
def frame(i):
 t=i/FPS
 im=renderframe(t,1920,int(os.environ.get('AA',1)))
 return grade(im,t,i)
def export():
 args=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r',str(FPS),'-i','-']
 sound=Path('mix.wav').exists()
 if sound:args+=['-i','mix.wav','-c:a','aac','-b:a','288k']
 args+=['-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','8','-preset',os.environ.get('PRESET','fast'),'-crf',os.environ.get('CRF','15'),'-movflags','+faststart','tests/new.mp4']
 with get_context('spawn').Pool(int(os.environ.get('WORKERS',9))) as pool:
  proc=subprocess.Popen(args,stdin=subprocess.PIPE)
  for i,im in enumerate(pool.imap(frame,range(N))):
   if i%24==0:print(i,flush=True)
   proc.stdin.write(im.tobytes())
  proc.stdin.close()
  if proc.wait()!=0:raise RuntimeError('encode failed')
 os.replace('tests/new.mp4','out/film.mp4')
if __name__=='__main__':export()
