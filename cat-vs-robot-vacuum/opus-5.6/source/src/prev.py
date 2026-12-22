"""Instant previews of a cat take (no GPU): contact sheets and small videos."""
import numpy as np, subprocess, raster, catbake
from PIL import Image, ImageDraw
from catskel import *
_B=None
def baker():
    global _B
    if _B is None: _B=catbake.CatBake(); d=np.load('data/cat_fur.npz'); _B.pF=d['F']; _B.pC=np.clip(d['skinC']*1.45,0,1)
    return _B
def ground(z=0,x0=-200,x1=400,y0=-60,y1=60,st=10):
    V=[];F=[];C=[]
    for i,x in enumerate(np.arange(x0,x1,st)):
        for j,y in enumerate(np.arange(y0,y1,st)):
            n=len(V); V+=[(x,y,z),(x+st,y,z),(x+st,y+st,z),(x,y+st,z)]; F+=[(n,n+1,n+2),(n,n+2,n+3)]; C+=[(.62,.66,.70) if (i+j)%2 else (.72,.76,.80)]*4
    return np.array(V,float),np.array(F),np.array(C)
def shade(fr,cam,W=480,H=270,extra=(),gr=True,fov=24,light=None):
    b=baker(); x,bi,e,(R,T,_)=b.pose_rt(*fr); eye,tgt=cam; M=[(x*100,b.pF,b.pC),(bi*100,b.bF,(.95,.9,.85)),(e*100,b.eF,(.15,.28,.08))]+list(extra)
    if gr: M.append(ground(0 if gr is True else gr,x0=np.floor(tgt[0]/20)*20-140,x1=np.floor(tgt[0]/20)*20+140))
    return raster.render(M,eye,tgt,fov=fov,W=W,H=H,light=(.1,-.6,.8) if light is None else light)
def label(im,s): p=Image.fromarray(im); d=ImageDraw.Draw(p); d.rectangle([0,0,9+6.2*len(s),13],fill=(0,0,0)); d.text((3,1),s,fill=(255,230,60)); return np.array(p)
def sheet(take,times,cam,out,cols=6,W=320,H=190,**k):
    """cam: function(t, frame)->(eye,target)"""
    fr=take.solve(times); ims=[label(shade(f,cam(t,f),W,H,**k),f'{t:.2f}s f{int(round(t*24))}') for t,f in zip(times,fr)]; Image.fromarray(raster.grid(ims,cols)).save(out); return fr
def video(take,out,cam,W=480,H=270,fps=24,**k):
    ts=np.arange(0,take.T,1/fps); fr=take.solve(ts); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',out],stdin=subprocess.PIPE)
    for t,f in zip(ts,fr): p.stdin.write(shade(f,cam(t,f),W,H,**k).tobytes())
    p.stdin.close(); p.wait(); return fr
side=lambda d=150,z=15,h=16,off=14: (lambda t,f: ((f[2][0][0]+off,-d,h),(f[2][0][0]+off,0,z)))
