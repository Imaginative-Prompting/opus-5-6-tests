"""Verify the delivery stream, frame cadence, audio samples and encode error."""
import sys, subprocess as sp, json
from pathlib import Path
import cv2
import numpy as np
from scipy.signal import resample_poly
cv2.setNumThreads(1)
film='out/film.mp4'
def probe(*args):
    return json.loads(sp.check_output(['ffprobe','-v','error',*args,'-of','json',film]))
info=probe('-show_streams')
v,a=info['streams']
assert v['codec_name']=='h264' and v['pix_fmt']=='yuv420p' and (v['width'],v['height'])==(1920,1080)
assert a['codec_name']=='aac' and int(a['sample_rate'])==48000 and a['channels']==2
assert float(v['duration'])==float(a['duration'])==36.75
assert float(v['start_time'])==float(a['start_time'])==0.
pts=np.array([int(i['pts']) for i in probe('-select_streams','v:0','-show_packets','-show_entries','packet=pts')['packets']])
num,den=map(int,v['time_base'].split('/'))
assert np.array_equal(np.sort(pts)*num*24,np.arange(882)*den)
print('H.264 1920x1080, all 882 timestamps verified. Audio and picture aligned.',flush=True)
data=sp.check_output(['ffmpeg','-v','error','-nostdin','-i',film,'-map','0:a','-f','f32le','-'])
y=np.frombuffer(data,np.float32).reshape(-1,2)
assert np.isfinite(y).all() and len(y)>=1764000
p=np.max(np.abs(resample_poly(y,4,1,axis=0)))
assert p<1
print('Oversampled true peak',20*np.log10(p),'dBFS',flush=True)
if Path('frames/f0881.jpg').exists():
    # inspect luminance at native resolution with Rec. 709 levels
    proc=sp.Popen(['ffmpeg','-v','error','-nostdin','-threads','5','-i',film,'-an','-vf','extractplanes=y','-f','rawvideo','-'],stdout=sp.PIPE)
    errors=[]
    for i in range(882):
        y=np.frombuffer(proc.stdout.read(1080*1920),np.uint8).reshape(1080,1920)
        ref=cv2.imread('frames/f%04d.jpg'%i)
        z=cv2.transform(ref,np.array([[.062,.614,.183,16]]))
        errors.append(cv2.norm(z,y,cv2.NORM_L2)/(1080*1920)**.5)
    assert proc.wait()==0
    result=np.array(errors)
    print('Median RMS luma deviation',np.median(result),'on 8-bit levels. Highest',max(result),'frame',np.argmax(result))
    assert np.max(result)<6.0
