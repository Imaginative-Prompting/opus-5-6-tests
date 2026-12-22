
import sys; sys.path.insert(0,'src')
import numpy as np, raster, catrig as cr, catbake as cb
from catskel import *; from PIL import Image
b=cb.CatBake(); L=cr.L
import json
def show(cs,out,views=((0,-150,14),(130,-60,30),(120,0,14),(-120,-70,30)),fov=17,tgt=(8,0,15),w=480,h=430):
    d=np.load('data/cat_fur.npz'); ims=[]
    for c,f in cs:
        x,bi,e,_=b.pose(c,f); 
        for v in views: ims.append(raster.render([(x*100,d['F'],np.clip(d['skinC']*1.5,0,1)),(bi*100,b.bF,(.95,.9,.85)),(e*100,b.eF,(.2,.3,.1))],np.array(v,float)+[tgt[0],tgt[1],0],tgt,fov=fov,W=w,H=h,light=np.array(v)/150+[0.2,0.1,.5]))
    Image.fromarray(raster.grid(ims,len(views))).save(out)
sit=dict(z=7.4,pitch=47,arch=26,npitch=16,hpitch=-3,tup=-40,tcurl=30,tside=20,tscurl=150,lidu=.95,lidl=.95,pupil=.5)
def fs(fx,fy,hx,hy,mt,kout): return {'LF':dict(p=L(FBALL,1)+[fx,-fy,0]),'RF':dict(p=L(FBALL,-1)+[fx,fy,0]),'LH':dict(p=L(HBALL,1)+[hx,hy,0],mt=mt,kout=kout),'RH':dict(p=L(HBALL,-1)+[hx,-hy,0],mt=mt,kout=kout)}
if __name__=='__main__':
    S=dict(sit,z=7.0,pitch=50,arch=36,npitch=20,hpitch=-2,tscurl=190,tside=30)
    show([(S,fs(-11.5,.9,8.6,.9,-70,8)),(dict(S,z=6.6,pitch=46,arch=50,npitch=26),fs(-11.0,.8,8.6,1.2,-72,14)),(dict(z=9.5,arch=22,pitch=3,npitch=-6,tup=-14),fs(1,0,4.5,.4,None,12))],'test/sit.png',tgt=(8,0,17),fov=19)
