"""post.py [out.mp4] [tag-list] [shots] : reads rendered linear frames in edit order, grades them, adds sound, encodes.
Missing frames are bridged from their neighbours so the result is always a whole film. Tags are searched in order (best first)."""
import sys,os,time,math,glob,subprocess; sys.path.insert(0,'src/lib'); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np, cv2
from multiprocessing import Pool
import edl, shots as SH
W,H=1920,1080; TAGS=['','_mid','_draft']
MI=np.array([[0.842479062253094,0.0784335999999992,0.0792237451477643],[0.0423282422610123,0.878468636469772,0.0791661274605434],[0.0423756549057051,0.0784336,0.879142973793104]],np.float32)
MO=np.array([[1.19687900512017,-0.0980208811401368,-0.0990297440797205],[-0.0528968517574562,1.15190312990417,-0.0989611768448433],[-0.0529716355144438,-0.0980434501171241,1.15107367264116]],np.float32)
# exposure (stops), white balance, contrast power, saturation, shadow tint, highlight tint
LOOK=dict(pre=dict(ev=.95,wb=(.93,1.0,1.13),pw=1.22,sat=1.22,sh=(-.012,.000,.022),hi=(.010,.002,-.012)),pre2=dict(ev=.95,wb=(.92,1.0,1.15),pw=1.24,sat=1.22,sh=(-.014,.000,.026),hi=(.008,.002,-.010)),
 dawn=dict(ev=.70,wb=(1.0,1.0,1.03),pw=1.22,sat=1.24,sh=(-.010,.000,.020),hi=(.020,.005,-.018)),sun=dict(ev=.45,wb=(1.03,1.0,.96),pw=1.22,sat=1.24,sh=(-.006,.000,.016),hi=(.026,.008,-.022)),gold=dict(ev=.45,wb=(1.04,1.0,.94),pw=1.20,sat=1.26,sh=(-.004,.000,.014),hi=(.030,.010,-.026)))
def read(fn):
    a=cv2.imread(fn,cv2.IMREAD_UNCHANGED); 
    if a is None: raise IOError(fn)
    a=a[...,:3][...,::-1].astype(np.float32); a=np.nan_to_num(a,nan=0,posinf=50,neginf=0); 
    if a.shape[:2]!=(H,W): a=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC if a.shape[1]<W else cv2.INTER_AREA)
    return np.maximum(a,0)
def blur(a,s):
    f=max(1,int(s/3)); q=cv2.resize(a,(W//f,H//f),interpolation=cv2.INTER_AREA) if f>1 else a; q=cv2.GaussianBlur(q,(0,0),s/f); return cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR) if f>1 else q
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); R2=((xx-W/2)/(W/2))**2*.72+((yy-H/2)/(H/2))**2*.42
def grade(a,L,seed=0,fade=1.0,vig=.20):
    a=a*np.array(L['wb'],np.float32)*(2.0**L['ev'])
    hl=np.minimum(np.maximum(a-.85,0),6.0); g=blur(hl,5)*.10+blur(hl,20)*.055+blur(hl,70)*.040; hal=blur(hl.max(2),9)[...,None]*np.array([.040,.012,.004],np.float32); a=a+g+hal; a=a*(1-vig*np.clip(R2,0,1.4)[...,None])
    x=a@MI.T; x=np.log2(np.maximum(x,1e-10)); x=np.clip((x+12.47393)/(12.47393+4.026069),0,1); x2=x*x; x4=x2*x2; x=15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232
    x=np.clip(x,0,1)**L['pw']; l=(x@np.array([.2126,.7152,.0722],np.float32))[...,None]; x=l+(x-l)*L['sat']; x=x@MO.T; l=np.clip(l,0,1); x=x+np.array(L['sh'],np.float32)*(1-l)**2*np.minimum(l*8,1)+np.array(L['hi'],np.float32)*l*l
    r=np.random.default_rng(seed); n=cv2.GaussianBlur(r.standard_normal((H,W,1),dtype=np.float32),(0,0),.62)[...,None]*1.9+cv2.GaussianBlur(r.standard_normal((H,W,3),dtype=np.float32),(0,0),.75)*.7; x=x+n*.0088*(.35+1.1*np.sqrt(np.clip(l*(1-l),0,1))*2*.9)
    return (np.clip(x*fade,0,1)*255+.5).astype(np.uint8)
def tone8(a): l=a@np.array([.2126,.7152,.0722],np.float32); l=np.clip(np.log2(l*8+1)/5.0,0,1); return (cv2.resize(l,(W//2,H//2),interpolation=cv2.INTER_AREA)*255).astype(np.uint8)
def tween(a,b,u):
    """the picture between two rendered neighbours: both are carried along the motion found between them, then joined; what one side cannot see comes from the other"""
    ga,gb=tone8(a),tone8(b); d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(1); f=d.calc(ga,gb,None); g=d.calc(gb,ga,None); f=cv2.GaussianBlur(f,(0,0),1.6); g=cv2.GaussianBlur(g,(0,0),1.6); h,w=ga.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32)
    t0=-(1-u)*u*f+u*u*g; t1=(1-u)**2*f-u*(1-u)*g; rm=lambda im,fl:cv2.remap(im,X+fl[...,0],Y+fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    ea=np.linalg.norm(rm(f,t0)+rm(g,t0+rm(f,t0)),axis=2); eb=np.linalg.norm(rm(g,t1)+rm(f,t1+rm(g,t1)),axis=2); wa=(1-u)*np.exp(-ea/1.5)+1e-3; wb=u*np.exp(-eb/1.5)+1e-3; k=cv2.resize(cv2.GaussianBlur(wa/(wa+wb),(0,0),1.2),(W,H))[...,None]
    up=lambda fl:cv2.resize(fl,(W,H),interpolation=cv2.INTER_LINEAR)*2; YY,XX=np.mgrid[0:H,0:W].astype(np.float32); f0,f1=up(t0),up(t1); A=cv2.remap(a,XX+f0[...,0],YY+f0[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); B=cv2.remap(b,XX+f1[...,0],YY+f1[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return np.maximum(A*k+B*(1-k),0)
def find(n,i,tags):
    """nearest available frame(s): exact, else blend of the neighbours"""
    for t in tags:
        d=f'work/frames/{n}{t}'; f=f'{d}/{i:04d}.exr'
        if os.path.exists(f): return [(f,1.0)]
        have=HAVE.get((n,t)); 
        if have: 
            lo=[j for j in have if j<i]; hi=[j for j in have if j>i]
            if lo and hi and hi[0]-lo[-1]<=16: u=(i-lo[-1])/(hi[0]-lo[-1]); return [(f'{d}/{lo[-1]:04d}.exr',1-u),(f'{d}/{hi[0]:04d}.exr',u)] if hi[0]-lo[-1]>2 or True else 0
            if len(have)>SH.nframes(n)*.4: j=min(have,key=lambda q:abs(q-i)); return [(f'{d}/{j:04d}.exr',1.0)]
    return None
HAVE={}
TL={}
TINT=dict(pre=(.62,.70,.92),pre2=(.68,.74,.94),dawn=(.95,.90,.90),sun=(1.06,.96,.84),gold=(1.10,.95,.76))
def sketch(n,i,fade):
    """stand-in for a shot that has no rendered frames yet: the software picture through the same camera"""
    import quick as Q
    im=Q.picture(n,i,960,540).astype(np.float32)*np.array(TINT[SH.SHOTS[n]['light']],np.float32)*fade; return np.clip(cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC),0,255).astype(np.uint8)
def title(i,k):
    """closing title on black, one word, while the last chord rings"""
    if 'm' not in TL:
        from PIL import Image,ImageDraw,ImageFont
        f=ImageFont.truetype('/System/Library/Fonts/Avenir Next.ttc',54*2,index=5); w='ARRIVALS'; im=Image.new('L',(W*2,H*2),0); d=ImageDraw.Draw(im); gap=.46*54*2; L=[d.textlength(c,font=f) for c in w]; x=W-(sum(L)+gap*(len(w)-1))/2
        for c,l in zip(w,L): d.text((x,H),c,font=f,fill=255,anchor='lm'); x+=l+gap
        TL['m']=np.asarray(im.resize((W,H),Image.LANCZOS),np.float32)/255
    t=i/24; q=lambda a,b:(lambda u:u*u*(3-2*u))(min(1,max(0,(t-a)/(b-a)))); al=q(.25,.95)*(1-q(1.95,2.5)); m=TL['m']; a=(m+.35*cv2.GaussianBlur(m,(0,0),9))[...,None]*np.array([.93,.89,.82],np.float32)*al*.92
    n=cv2.GaussianBlur(np.random.default_rng(k).standard_normal((H,W,1),dtype=np.float32),(0,0),.62)[...,None]*.006; return (np.clip(a+n*np.minimum(1,a.max(2,keepdims=True)*6),0,1)*255+.5).astype(np.uint8)
def job(a):
    k,n,i,src,fade=a; cv2.setNumThreads(1)
    if n=='TITLE': return k,title(i,k).tobytes(),False
    if n is None or src is None: return k,np.zeros((H,W,3),np.uint8).tobytes(),n is not None
    if src[0][0]=='sketch': return k,sketch(n,i,fade).tobytes(),False
    try: im=read(src[0][0]) if len(src)==1 else tween(read(src[0][0]),read(src[1][0]),src[1][1])
    except Exception as e: return k,np.zeros((H,W,3),np.uint8).tobytes(),True
    S=SH.SHOTS[n]; L=dict(LOOK[S['light']]); L.update(S.get('look',{})); return k,grade(im,L,k,fade).tobytes(),False
def main():
    out=sys.argv[1] if len(sys.argv)>1 else 'out/film.mp4'; tags=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='-' else TAGS; tags=[t if t.startswith('_') or not t else '_'+t for t in tags]; only=sys.argv[3].split(',') if len(sys.argv)>3 else None; T,D=edl.table(); t0=time.time()
    for n,_,k in T:
        for t in tags: HAVE[(n,t)]=sorted(int(os.path.basename(f)[:4]) for f in glob.glob(f'work/frames/{n}{t}/*.exr'))
    J=[]; k=0; 
    if only is None: J+=[(i,None,0,None,1) for i in range(int(round(edl.HEAD*24)))]; k=len(J)
    end=[x for x in T][-1]
    for n,_,c in T:
        if only and n not in only: continue
        for i in range(c):
            f=1.0
            if n==T[0][0]: f=min(1,(i+1)/26)**1.2
            if n==end[0]: f=min(1,(c-i)/40)**1.1
            J.append((k,n,i,find(n,i,tags) or [('sketch',1.0)],f)); k+=1
    if only is None:
        for i in range(int(round(edl.TAIL*24))): J.append((k,'TITLE',i,None,1)); k+=1
    miss=sum(1 for j in J if j[1] and j[1]!='TITLE' and j[3] is None); sk=sorted({j[1] for j in J if j[3] and j[3][0][0]=='sketch'}); print('frames',len(J),'missing',miss,'sketch shots',sk,flush=True)
    if miss and only is None and os.path.abspath(out)==os.path.abspath('out/film.mp4') and os.path.exists(out): print('kept the film that is there: this one would still have',miss,'empty frames',sorted({j[1] for j in J if j[1] and j[1]!='TITLE' and j[3] is None})); return
    au=['-i','work/sound.wav','-c:a','aac','-b:a','320k'] if only is None and os.path.exists('work/sound.wav') else []; tmp=out+'.part.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-',*au,'-map','0:v',*(['-map','1:a'] if au else []),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf','15','-profile:v','high','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',*(['-shortest'] if au else []),tmp],stdin=subprocess.PIPE); bad=0
    with Pool(int(os.environ.get('POST_PROCS','10'))) as pool:
        for k,b,m in pool.imap(job,J,chunksize=2): p.stdin.write(b); bad+=m
    p.stdin.close(); r=p.wait(); 
    if r==0: os.replace(tmp,out); print('wrote',out,'black',bad,round(os.path.getsize(out)/1e6,1),'MB',round(time.time()-t0,1),'s')
    else: print('ffmpeg failed',r); sys.exit(1)
if __name__=='__main__': main()
