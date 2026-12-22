#!/usr/bin/env python3
"""Contact sheet from a video: sheet.py IN OUT.png --ss 0 --d 5 --c 5 --r 5 --w 380 [--crop x:y:w:h]"""
import argparse, subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont
import numpy as np
ap=argparse.ArgumentParser(); ap.add_argument('inp'); ap.add_argument('out')
ap.add_argument('--ss',type=float,default=0); ap.add_argument('--d',type=float,default=None)
ap.add_argument('--c',type=int,default=5); ap.add_argument('--r',type=int,default=5); ap.add_argument('--w',type=int,default=380)
ap.add_argument('--crop',default=None); ap.add_argument('--every',type=int,default=0,help='take every Nth source frame from ss')
a=ap.parse_args()
pr=json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,r_frame_rate:format=duration','-of','json',a.inp],capture_output=True,text=True).stdout)
st=pr['streams'][0]; W,H=st['width'],st['height']; num,den=map(int,st['r_frame_rate'].split('/')); fps=num/den
dur=float(pr['format']['duration'])
if a.d is None: a.d=dur-a.ss
n=a.c*a.r
if a.crop:
    x,y,w,h=map(int,a.crop.split(':')); vf=f'crop={w}:{h}:{x}:{y},'
else: vf=''; w,h=W,H
hh=int(round(a.w*h/w/2)*2)
times=[]
if a.every: times=[a.ss+i*a.every/fps for i in range(n)]
else: times=[a.ss+i*a.d/n for i in range(n)]
# decode the range once, then pick the nearest frames
dd=times[-1]-times[0]+2/fps
raw=subprocess.run(['ffmpeg','-v','error','-ss',str(a.ss),'-t',str(dd),'-i',a.inp,'-vf',f'{vf}scale={a.w}:{hh}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
fr=np.frombuffer(raw,np.uint8); k=a.w*hh*3; m=len(fr)//k; fr=fr[:m*k].reshape(m,hh,a.w,3)
sheet=Image.new('RGB',(a.c*a.w,a.r*hh)); d=ImageDraw.Draw(sheet)
try: f=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',max(11,a.w//26))
except Exception: f=None
for i,t in enumerate(times):
    j=int(round((t-a.ss)*fps))
    if j>=m: break
    p=((i%a.c)*a.w,(i//a.c)*hh); sheet.paste(Image.fromarray(fr[j]),p)
    s=f'{t:.2f}s f{int(round(t*fps))}'; d.rectangle([p[0],p[1],p[0]+8+7*len(s),p[1]+17],fill=(0,0,0)); d.text((p[0]+3,p[1]+1),s,fill=(255,235,60),font=f)
sheet.save(a.out); print(a.out,sheet.size,'src fps',round(fps,3),'dur',round(dur,2))
