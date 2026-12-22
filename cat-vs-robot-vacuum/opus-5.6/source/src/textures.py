"""Pictures that hang or lie in the house, drawn from scratch. data/tex/*.png"""
import numpy as np, os
from PIL import Image, ImageDraw, ImageFilter
os.makedirs('data/tex',exist_ok=True); r=np.random.default_rng(4)
def paper(im,amt=6): a=np.asarray(im).astype(float); n=r.normal(0,1,a.shape[:2]); n=np.asarray(Image.fromarray(((n*20)+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))).astype(float)-128; return Image.fromarray((a+n[...,None]*amt/12).clip(0,255).astype(np.uint8))
def blob(d,cx,cy,rx,ry,col,seed,n=240,rough=.10): q=np.random.default_rng(seed); t=np.linspace(0,2*np.pi,n,endpoint=False); R=1+sum(rough/k*np.sin(k*t+q.uniform(0,6.28)) for k in (2,3,4)); d.polygon([(cx+rx*a*np.cos(b),cy+ry*a*np.sin(b)) for a,b in zip(R,t)],fill=col)
def art0():
    W,H=1600,1080; im=Image.new('RGB',(W,H),(236,224,200)); d=ImageDraw.Draw(im); blob(d,500,560,360,350,(196,84,44),1); blob(d,1010,430,300,270,(28,74,78),2); blob(d,1190,760,230,170,(222,160,62),3); blob(d,760,740,160,150,(22,32,38),4)
    for i in range(9): y=180+i*22; d.line([(180+20*np.sin(i),y),(540+30*np.sin(i*1.7),y-6*i)],fill=(22,32,38),width=5)
    d.arc([880,180,1420,720],200,330,fill=(236,224,200),width=10); d.line([(500,210),(500,900)],fill=(236,224,200),width=6); paper(im).save('data/tex/art0.png')
def art1():
    W,H=900,640; im=Image.new('RGB',(W,H),(214,196,160)); d=ImageDraw.Draw(im); d.rectangle([0,0,W,330],fill=(226,176,110)); d.ellipse([560,110,700,250],fill=(244,226,180))
    for k,(y,c) in enumerate(((330,(120,132,112)),(400,(70,98,92)),(480,(34,62,66)),(570,(18,36,42)))): x=np.linspace(0,W,60); yy=y+40*np.sin(x/140+k*2)+18*np.sin(x/52+k); d.polygon([(0,H)]+list(zip(x,yy))+[(W,H)],fill=c)
    paper(im).save('data/tex/art1.png')
def art2():
    W,H=720,960; im=Image.new('RGB',(W,H),(238,230,214)); d=ImageDraw.Draw(im); d.line([(360,900),(350,500),(372,140)],fill=(48,72,58),width=9)
    for i in range(9):
        t=i/8; y=820-t*640; s=1 if i%2 else -1; L=230*(1-.55*t); a=np.linspace(0,1,30); up=[(355+s*L*q,y-L*.55*q-46*np.sin(np.pi*q)) for q in a]; lo=[(355+s*L*q,y-L*.55*q+30*np.sin(np.pi*q)) for q in a[::-1]]; d.polygon(up+lo,fill=(62,98,78) if i%3 else (150,110,58))
    paper(im).save('data/tex/art2.png')
def catart(name,bg,W,H,pose):
    """flat two-tone portrait of the house cat, traced from my own model"""
    import sys; sys.path.insert(0,'src'); import raster, catbake, catrig as cr; from catskel import FBALL,HBALL
    b=catbake.CatBake(); d=np.load('data/cat_fur.npz'); L=cr.L
    if pose=='sit': f={'LF':dict(p=L(FBALL,1)+[-11,-.8,0]),'RF':dict(p=L(FBALL,-1)+[-11,.8,0]),'LH':dict(p=L(HBALL,1)+[8.6,1.2,0],mt=-72,kout=14),'RH':dict(p=L(HBALL,-1)+[8.6,-1.2,0],mt=-72,kout=14)}; c=dict(z=6.8,pitch=47,arch=46,npitch=24,hpitch=2,hyaw=-30,tup=-40,tcurl=30,tside=30,tscurl=190,pupil=.5)
    else: f=cr.stand(); c=dict(npitch=6,hpitch=3,hyaw=-20,pupil=.4)
    x,bi,e,_=b.pose(c,f); C=np.clip(d['skinC']*1.7,0,1); q=(C.mean(1)>.55).astype(float); M=[(x*100,d['F'],C),(bi*100,b.bF,(1,.95,.9)),(e*100,b.eF,(.16,.30,.10))]
    eye,t,fv=((120,-52,34),(14,0,20),19) if pose=='sit' else ((110,-46,28),(33,0,25.5),10.5)
    im=raster.render(M,eye,t,fov=fv,W=W,H=H,bg=(0,0,0),light=(.6,-.5,.7)); k=im.sum(2)==0; a=im.astype(float); lv=np.array([[44,34,34],[196,92,40],[232,150,84],[246,226,198]],float); lum=a@np.array([.35,.45,.2]); i=np.digitize(lum,[62,112,165]); o=lv[i]; o[k]=bg; g=(a[...,1]>a[...,0]*1.15)&~k; o[g]=(92,128,58)
    im=Image.fromarray(o.astype(np.uint8)).filter(ImageFilter.ModeFilter(7)).filter(ImageFilter.GaussianBlur(.8)); paper(im).save(f'data/tex/{name}.png')
def rug():
    W,H=2480,1680; bg=np.array([206,190,164]); im=Image.new('RGB',(W,H),tuple(bg)); d=ImageDraw.Draw(im); ink=(46,66,70); rust=(164,88,52); och=(196,150,84)
    for o,c,w in ((50,ink,26),(100,rust,10),(130,ink,8)): d.rectangle([o,o,W-o,H-o],outline=c,width=w)
    for i in range(6):
        for j in range(4):
            cx=330+i*364; cy=300+j*360
            for s,c in ((150,ink),(122,tuple(bg)),(96,rust if (i+j)%2 else och),(64,tuple(bg)),(34,ink)): d.polygon([(cx,cy-s*1.08),(cx+s*1.12,cy),(cx,cy+s*1.08),(cx-s*1.12,cy)],fill=c)
    im=im.filter(ImageFilter.GaussianBlur(1.6)); a=np.asarray(im).astype(float); y=np.arange(H)[:,None]; x=np.arange(W)[None]; a*=(1+.05*np.sin(y*2*np.pi/7)+.04*np.sin(x*2*np.pi/5))[...,None]; a+=r.normal(0,7,(H,W,1)); Image.fromarray(a.clip(0,255).astype(np.uint8)).save('data/tex/rug.png')
def globe():
    from catfur import noise
    W,H=1024,512; th=np.linspace(-np.pi,np.pi,W)[None]; ph=np.linspace(np.pi/2,-np.pi/2,H)[:,None]; P=np.stack(np.broadcast_arrays(np.cos(ph)*np.cos(th),np.cos(ph)*np.sin(th),np.sin(ph)),-1).reshape(-1,3); n=sum(noise(P+9,f,s)*a for f,s,a in ((1.6,1,1),(3.4,2,.55),(7,3,.3),(15,4,.15))); n=n.reshape(H,W); land=n>.12; o=np.where(land[...,None],np.array([198,168,104]),np.array([52,98,104])); o=np.where((land&(n>.55))[...,None],np.array([150,104,62]),o); o[:, ::85]=o[:, ::85]*.8; o[::64]=o[::64]*.8; Image.fromarray(o.astype(np.uint8)).save('data/tex/globe.png')
if __name__=='__main__':
    art0();art1();art2();rug();globe(); catart('artcat',(38,86,88),680,880,'head'); catart('artcat2',(224,168,74),720,960,'sit')
    v=['art0','art1','art2','artcat','artcat2','rug','globe']; o=Image.new('RGB',(7*270,300)); [o.paste(Image.open(f'data/tex/{n}.png').convert('RGB').resize((264,290)),(i*270,4)) for i,n in enumerate(v)]; o.save('test/tex.png')
