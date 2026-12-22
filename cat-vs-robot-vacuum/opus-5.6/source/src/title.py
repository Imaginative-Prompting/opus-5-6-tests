"""The end title: the culprit tidies away its own name."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W,H=1920,1080; DUR=4.4; FONT=('/System/Library/Fonts/Supplemental/Futura.ttc',4)
_t=_r=None
def smooth(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def text():
    global _t
    if _t is None:
        k=2; f=ImageFont.truetype(FONT[0],230*k,index=FONT[1]); s='DUST-UP'; tr=26*k; w=[f.getlength(c) for c in s]; tot=sum(w)+tr*(len(s)-1); im=Image.new('L',(W*k,H*k),0); d=ImageDraw.Draw(im); x=(W*k-tot)/2; b=f.getbbox('DUSTP'); y=H*k/2-(b[1]+b[3])/2
        for c,q in zip(s,w): d.text((x,y),c,fill=255,font=f); x+=q+tr
        _t=np.asarray(im.resize((W,H),Image.LANCZOS)).astype(np.float32)/255
    return _t
def robot():
    """seen from above, 300 px across"""
    global _r
    if _r is None:
        n=1280; im=Image.new('RGBA',(n,n),(0,0,0,0)); d=ImageDraw.Draw(im); c=n/2; q=lambda r,f,o=0: d.ellipse([c-r+o,c-r,c+r+o,c+r],fill=f); q(560,(58,58,62,255)); d.pieslice([c-560,c-560,c+560,c+560],-98,98,fill=(26,26,29,255)); q(520,(206,205,200,255)); q(505,(232,231,226,255)); q(385,(150,205,226,255)); q(368,(214,214,211,255)); q(160,(190,189,185,255),-150); q(146,(236,235,231,255),-150); q(62,(150,205,226,255),205); q(52,(232,231,226,255),205); q(22,(120,120,124,255),205); q(12,(232,231,226,255),205); _r=np.asarray(im.resize((330,330),Image.LANCZOS)).astype(np.float32)/255
    return _r
_rg=np.random.default_rng(3); DU=np.stack([_rg.uniform(300,1640,260),_rg.uniform(380,720,260),_rg.uniform(.6,2.4,260),_rg.uniform(0,6.28,260)],1)
def pos(t): u=(t-.95)/(3.75-.95); return -260+(W+520)*(u+.012*np.sin(u*20)),H/2+9*np.sin(u*9)
def frame(t):
    im=np.zeros((H,W,3),np.float32)+np.array([.030,.031,.036]); a=smooth((t-.02)/.16); X,Y=pos(t); T=text().copy(); xx=np.arange(W)[None]; m=np.clip((xx-X-10)/36,0,1) if t>.9 else np.ones((1,W)); T=T*m*a; im=im*(1-T[...,None])+T[...,None]*np.array([.93,.88,.78])
    if t>.9:
        for x,y,r,p in DU:                                  # crumbs, until it gets to them
            d=x-X
            if d<10: continue
            pull=np.clip(1-(d-120)/170,0,1)**2; xq=x-pull*(d-60)*.8; yq=y+(Y-y)*pull*.6; cv2.circle(im,(int(xq*16),int(yq*16)),int(r*16),(.70*a,.66*a,.58*a),-1,cv2.LINE_AA,4)
        R=robot(); h=R.shape[0]//2; ang=6*np.sin(t*5); M=cv2.getRotationMatrix2D((h,h),ang,1); Q=cv2.warpAffine(R,M,(2*h,2*h)); x0,y0=int(round(X))-h,int(round(Y))-h
        # soft shadow
        sh=cv2.GaussianBlur(Q[...,3],(0,0),14)*.55
        for L,dy,al in ((None,16,sh),(Q[...,:3],0,Q[...,3])):
            xa,xb=max(0,x0),min(W,x0+2*h); ya,yb=max(0,y0+dy),min(H,y0+dy+2*h)
            if xb<=xa: continue
            q=al[ya-y0-dy:yb-y0-dy,xa-x0:xb-x0][...,None]; col=0 if L is None else L[ya-y0-dy:yb-y0-dy,xa-x0:xb-x0]; im[ya:yb,xa:xb]=im[ya:yb,xa:xb]*(1-q)+q*col*.93
    else:
        for x,y,r,p in DU: cv2.circle(im,(int(x*16),int(y*16)),int(r*16),(.70*a,.66*a,.58*a),-1,cv2.LINE_AA,4)
    g=np.random.default_rng(int(t*24)).normal(0,.006,(H,W,1)).astype(np.float32); im=im*(1-smooth((t-DUR+.35)/.3)); return np.clip(im+g*(1-smooth((t-DUR+.35)/.3)),0,1)
if __name__=='__main__': cv2.imwrite('test/title.png',(np.concatenate([frame(.6),frame(2.1)],0)[...,::-1]*255).astype(np.uint8))
