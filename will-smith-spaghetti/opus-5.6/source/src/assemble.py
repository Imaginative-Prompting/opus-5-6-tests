# Puts the film together: best available picture for every frame (final render, else draft, else clay animatic), light grade, grain, fades, title, sound -> out/film.mp4
import sys, os, glob, subprocess, numpy as np, cv2, time; sys.path.insert(0,'src'); import shots as sh, steady as st; from functools import lru_cache; from concurrent.futures import ProcessPoolExecutor
W,H=1920,1080; SRC=[a for a in os.environ.get('SRC','work/frames,work/draft,work/anim').split(',')]; OUT=os.environ.get('OUTF','out/film.mp4'); TITLE=int(2.6*24)
def pick(name,i):
    for d in SRC:
        p=f'{d}/{name}/{i:04d}.png'
        if os.path.exists(p): return p,0
    for d in SRC:
        L=sorted(glob.glob(f'{d}/{name}/[0-9]*.png'))
        if L: k=min(L,key=lambda q:abs(int(os.path.basename(q)[:-4])-i)); return k,1
    return None,1
FR=[(s['name'],i) for s in sh.SHOTS for i in range(s['n'])]; NF=len(FR)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); R2=((xx/W-.5)**2*1.0+(yy/H-.5)**2*.75); VIG=(1-.34*np.clip(R2/.42,0,1)**1.35)[...,None].astype(np.float32)
def title(k):
    from PIL import Image, ImageDraw, ImageFont
    a=np.clip(k/14,0,1)*np.clip((TITLE-1-k)/14,0,1); im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); f=None
    for p in('/System/Library/Fonts/Supplemental/Baskerville.ttc','/System/Library/Fonts/Supplemental/Didot.ttc','/System/Library/Fonts/Times.ttc'):
        if os.path.exists(p): f=ImageFont.truetype(p,54); break
    t='LAST TABLE'; sp=26; w=sum(d.textlength(c,font=f) for c in t)+sp*(len(t)-1); x=(W-w)/2
    for c in t: d.text((x,H/2-34),c,font=f,fill=255); x+=d.textlength(c,font=f)+sp
    g=np.asarray(im,np.float32)/255; g=g+.25*cv2.GaussianBlur(g,(0,0),7); return np.clip(g[...,None]*np.array([.80,.90,.96],np.float32)*a,0,1)
STEADY=os.environ.get('STEADY','1')=='1'
@lru_cache(4)
def full(n,i): p=f'{SRC[0]}/{n}/{i:04d}.png'; return cv2.imread(p) if os.path.exists(p) else None
@lru_cache(10)
def small(n,i): a=full(n,i); return None if a is None else st.prep(a)
def frame(k):
    if k>=NF: im=title(k-NF)
    else:
        n,i=FR[k]; p,_=pick(n,i); im=(st.steady(lambda j:full(n,j),i,sh.BY[n]['n'],pre=lambda j:small(n,j)) if STEADY and p.startswith(SRC[0]+'/') and full(n,i) is not None and full(n,i).shape[1]==W else cv2.imread(p).astype(np.float32))/255
        if im.shape[:2]!=(H,W): im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC if im.shape[1]<W else cv2.INTER_AREA)
        if im.shape[1]==W and 'anim' not in p:
            L=im@np.array([.11,.59,.30],np.float32); hi=np.clip((L-.72)/.28,0,1)[...,None]*im; s=cv2.resize(hi,(W//4,H//4),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(s,(0,0),5)*.55+cv2.GaussianBlur(s,(0,0),18)*.45; b=cv2.resize(b,(W,H)); im=1-(1-im)*(1-np.clip(b*np.array([.10,.13,.20],np.float32),0,1)); im=im*VIG
        im=np.clip(im,0,1); a=1.
        if k<14: a=k/14.
        if k>=NF-20: a=(NF-1-k)/20.
        im=im*a
    r=np.random.default_rng(k); g=r.normal(0,1,(H//1,W//1)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),.75)*1.9; L=im.mean(2); im=im+(g*(.0035+.0135*np.sqrt(np.clip(L,0,1))*(1-.55*L)))[...,None]*np.array([1.,.96,1.02],np.float32); return (np.clip(im,0,1)*255+.5).astype(np.uint8).tobytes()
if __name__=='__main__':
    t=time.time(); os.makedirs('out',exist_ok=True); miss=[(n,i) for n,i in FR if pick(n,i)[0] is None]
    if miss: print('missing',miss[:5],len(miss)); sys.exit(1)
    src={}; 
    for n,i in FR: d=pick(n,i)[0].split('/')[1]; src[d]=src.get(d,0)+1
    dur=(NF+TITLE)/24.; tmp=OUT.replace('.mp4','.tmp.mp4')
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i','work/audio.wav','-map','0:v','-map','1:a','-c:v','libx264','-preset',os.environ.get('PRE','medium'),'-crf',os.environ.get('CRF','16'),'-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:out_range=tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-af',f'apad=whole_dur={dur}','-t',f'{dur}','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
    with ProcessPoolExecutor(int(os.environ.get('NP','5'))) as ex:
        for b in ex.map(frame,range(NF+TITLE),chunksize=int(os.environ.get('CH','20'))): p.stdin.write(b)
    p.stdin.close(); rc=p.wait(); 
    if rc==0: os.replace(tmp,OUT)
    print('assembled',OUT,'rc',rc,'%.1f s'%dur,src,'took %.0f s'%(time.time()-t))
