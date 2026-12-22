"""cut.py [out] : joins whatever is ready into a complete film. finished pictures first, held frames where every other one is still rendering, previews where nothing is"""
import os,sys,glob,subprocess,numpy as np
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,'src'); import cv2,edit,title; from concurrent.futures import ThreadPoolExecutor
out=sys.argv[1] if len(sys.argv)>1 else 'out/film.mp4'; os.makedirs('out',exist_ok=True); L=[]; st=dict(done=0,held=0,preview=0)
for s in edit.shots():
    have=sorted(int(p[-8:-4]) for p in glob.glob(f'render/comp/{s.name}/f????.png')); e=f'data/shots/{s.name}/shot.json'
    if len(have)<.46*s.n: have=[]          # a shot that has only just started would flicker between the two looks
    for f in range(1,s.n+1):
        c=[q for q in have if q<=f and f-q<=3] or [q for q in have if q>f and q-f<=2]
        if f in have: L.append(f'render/comp/{s.name}/f{f:04d}.png'); st['done']+=1
        elif c: L.append(f'render/comp/{s.name}/f{(max(c) if c[-1]<=f else c[0]):04d}.png'); st['held']+=1
        else: L.append(f'data/prevframes/{s.name}/f{f:04d}.jpg'); st['preview']+=1
def load(p): m=cv2.imread(p); m=np.zeros((1080,1920,3),np.uint8) if m is None else m; return m if m.shape[0]==1080 else cv2.resize(m,(1920,1080),interpolation=cv2.INTER_CUBIC)
tmp=out[:-4]+f'.{os.getpid()}.tmp.mp4'; P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-i','data/mix.wav','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset',os.environ.get('PRESET','medium'),'-crf',os.environ.get('CRF','15'),'-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','320k','-ar','48000','-movflags','+faststart','-shortest',tmp],stdin=subprocess.PIPE)
with ThreadPoolExecutor(6) as ex:
    for i in range(0,len(L),48):
        for m in ex.map(load,L[i:i+48]): P.stdin.write(m.tobytes())
for i in range(int(round(title.DUR*24))): P.stdin.write((title.frame(i/24)[...,::-1]*255+.5).astype(np.uint8).tobytes())
P.stdin.close(); P.wait(); assert P.returncode==0; os.replace(tmp,out); print(out,st,round(os.path.getsize(out)/1e6,1),'MB')
