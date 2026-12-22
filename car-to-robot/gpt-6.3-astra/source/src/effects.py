# Depth-tested particle simulation and lens effects in scene-linear light.
from math import sin,cos,pi,sqrt
from splat import scatter
import cv2 as cv,numpy as np
from scipy.spatial.transform import Rotation
import glob,os,json
def C(*args):return np.array(args,dtype='f')
def blend(a,b,t):return a+(b-a)*t
def smooth(k):
    u=np.clip(k,0,1)
    return u*u*(3-2*u)
def interp(keys,values,f):
    return np.array([np.interp(f,keys,k) for k in values.T]).T
def build(folder,w,h):
    global cameras,tank,fog,tex,uv,contacts
    contacts=[]
    uv=np.meshgrid(np.linspace(-.5,.5,w//4,dtype='f'),np.linspace(.28125,-.28125,h//4,dtype='f'))
    meta={}
    files=sorted(glob.glob(folder+'/meta*.json'))
    for path in files:
        meta.update({int(k):v for k,v in json.load(open(path)).items()})
    if len(meta)<260:
        orig=json.load(open('render/development/first/meta0.json'))
        for k,v in orig.items():meta.setdefault(int(k),v)
    keys=np.array(sorted(meta))
    cameras={}
    for f,(c,q,l,poses) in meta.items():
        cameras[f]=(C(*c),Rotation.from_quat(q[1:]+q[:1]).as_matrix().astype('f'),w*l/36)
    rng=np.random.default_rng(947)
    R=rng.uniform
    tex=[]
    x,y=np.meshgrid(np.linspace(-1,1,192),np.linspace(-1,1,192))
    for i in range(24):
        k=sum(cv.resize(rng.normal(size=(n,n)),(192,192),interpolation=cv.INTER_CUBIC)*(.68**j) for j,n in enumerate([6,12,24,48,96,192]))
        tex.append((np.maximum(0,1-x*x-y*y)**2.4*(.65+k*.29).clip(.01,1.9)).astype('f'))
    tank=[]; fog=[]
    def point(name,f):
        ps=np.array([meta[k][3][name] for k in keys])
        p=interp(keys,ps,f)
        if np.isscalar(f):return p
        p[:,1]+=np.maximum(0,-1-f)*.977
        return p
    def addbin(dst,kind,T,p,v,dur,bri,size):
        n=len(T)
        dst.append(np.column_stack([np.full(n,kind),T,p,v,dur,bri,size]))
    # wet contact patches: vapor and larger droplets
    for s in [1,-1]:
        for tire,until in [('front',70),('rear',85)]:
            for mist,n in [(False,15308),(True,1404)]:
                birth=R(-24,until,n)
                patch=point(tire+'rim'+str(s),birth)
                patch[:,1]+=.106
                patch[:,0]+=R(-.132,.172,n)+s*.059
                patch[:,2]=R(.009,.085,n)
                heavy=smooth((birth-39)/34)
                scale=(.63 if tire=='front' else 1)*(.7+.46*heavy)
                if mist:
                    v=np.column_stack((s*R(.18,4.3,n),R(-5.5,1.7,n),R(.09,2.91,n)))
                    addbin(fog,0,birth,patch,v,R(.234,.912,n),scale*R(.158,.432,n),R(.19,.394,n))
                else:
                    v=np.column_stack((s*R(.01,5.35,n),R(-9.8,2.4,n),R(.14,3.61,n)))
                    addbin(tank,0,birth,patch,v,R(.092,.325,n),scale*R(.047,.446,n),R(.41,1.37,n))
    # weight impacts
    for f,s in [(118,-1),(132,1)]:
        origin=point('foot'+str(s),f)+C(.06*s,-.115,-.31)
        contacts.append(origin[:2])
        for mist,n in [(True,529),(False,2273)]:
            theta=R(0,pi*2,n)
            hor=np.column_stack((np.cos(theta),np.sin(theta),np.zeros(n)))
            p=origin+hor*R(.131,.4,(n,1))
            p[:,2]=R(.027,.075,n)
            if mist:
                v=hor*R(1.65,9,(n,1))
                v[:,2]=R(.014,1.56,n)
                addbin(fog,1,f+R(-.46,2.01,n),p,v,R(.32,1.89,n),R(.035,.149,n),R(.081,.233,n))
            else:
                v=hor*R(1,8,(n,1))
                v[:,2]=R(.216,3.537,n)
                addbin(tank,0,f+R(-.35,2.56,n),p,v,R(.183,.807,n),R(.085,1.63,n),R(.47,1.48,n))
    # flashing hot metal shearing across the road
    for s in [-1,1]:
        for base,key,dt,n,extra in [(74,'sill',10,272,(0,.42,-.125)),(85,'rearaxle',6,162,(0,.18,-.31)),(92,'arm',4,141,(.22,-.1,.061)),(99,'thigh',4,93,(.17,-.1,-.42)),(118 if s<0 else 132,'foot',2,219,(.1,-.278,-.26))]:
            birth=R(base,base+dt,n)
            p=point(key+str(s),birth)+C(extra[0]*s,extra[1],extra[2])+R(-.087,.087,(n,3))
            ground=key in ['foot','sill','rearaxle']
            if key=='sill':
                # The lower side blade kicks out against the base of the rear wheel well.
                contact=point('rearaxle'+str(s),birth)
                p[:,:2]=blend(p[:,:2],contact[:,:2],.864)
                p[:,0]-=.078*s
                p[:,1]+=.084
            if ground:p[:,2]=R(.035,.095,n)
            theta=R(-1.64,1.77,n)
            scale=R(1,10.31,n)
            v=np.column_stack((s*scale*np.cos(theta),scale*np.sin(theta),R(.197,4.18,n)))
            if base<90:
                v[:,1]+=2.95
                v[:,2]*=.867
            if not ground:v[:,2]-=2.5
            addbin(tank,1,birth,p,v,R(.19,.87,n),R(1.4,16.1,n),R(.386,1.586,n))
        # short puffs as the high pressure lines open
        for f,key,n in [(76,'frontaxle',31),(95,'arm',35),(108,'thigh',28),(151,'arm',23),(177,'fore',23)]:
            birth=R(f,f+3,n)
            p=point(key+str(s),birth)+C(.113*s,.186,.21)
            v=np.column_stack((s*R(.46,3.24,n),R(.68,4.5,n),R(-.8,2.,n)))
            addbin(fog,2,birth,p,v,R(.274,.933,n),R(.038,.139,n),R(.06,.181,n))
    # airborne fine grit moving across the lens
    n=1903
    p=np.column_stack((R(-6,6,n),R(-5,3,n),R(.064,6,n)))
    v=np.column_stack((R(.274,1.037,n),R(.086,.345,n),R(-.47,.171,n)))
    addbin(tank,2,R(112,269,n),p,v,R(.376,2.17,n),R(.066,1.964,n),R(.34,1.334,n))
    tank=np.concatenate(tank).astype('f')
    fog=np.concatenate(fog).astype('f')
def project(p,f):
    c,rot,k=cameras[f]
    x,y,z=((p-c)@rot).T
    return np.column_stack((-k*x/z,k*y/z,-z))
def ripple(a,d,f):
    h,w=d.shape
    c,r,lens=cameras[f]
    top=int(.619*h)
    u=(np.arange(w,dtype='f')+.5-w*.5)/lens
    v=(h*.5-np.arange(top,h,dtype='f')-.5)[:,None]/lens
    k=-c[2]/np.minimum(-.0001,r[2,0]*u+r[2,1]*v-r[2,2])
    x=c[0]+k*(r[0,0]*u+r[0,1]*v-r[0,2])
    y=c[1]+k*(r[1,0]*u+r[1,1]*v-r[1,2])
    # reflectance change at the front of each expanding wave
    plane=smooth(1-np.abs((d[top:]-k)*5.63))
    plane=cv.GaussianBlur(plane,(0,0),1.52)
    dy=np.zeros_like(plane)
    light=np.zeros_like(dy)
    for j,t in enumerate((118,132)):
        age=(f-t)/24
        if age<0 or age>1.793:continue
        ox,oy=contacts[j]
        dist=np.sqrt((x-ox)**2+(y-oy)**2)
        wave=dist-.261-(age*5.212)/(1+.272*age)
        fall=np.exp(-(wave*2.35)**2-1.535*age)*plane
        z=wave*27.3+np.sin(x*19+y*12.81)*.363+np.sin(x*9.14-y*15.02)*.327+np.cos(y*42.661)*.29
        dy+=fall*(np.sin(z)*4.4+1.85*np.sin(1.83*z))
        light+=fall*(np.cos(z)+.5)
    if np.any(plane):
        crop=a[top:]
        yy,xx=np.indices(plane.shape,dtype='f')
        shifted=cv.remap(crop,xx,yy+dy*w/1920,cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
        crop[:]=shifted*(1+light[:,:,None]*.247)+light[:,:,None]*.036
    return a

def filmgrain(a,d,f):
    if 118<=f<=176:a=ripple(a,d,f)
    h,w=d.shape
    c,r,lens=cameras[f]
    scale=w/1920
    size=(w//4,h//4)
    x,y=uv
    # layered haze obscures distant buildings. Lower angular heights have longer paths.
    udir=C(.69,.69,.19);udir/=np.linalg.norm(udir)
    sundir=udir@r
    dot=np.clip(-sundir[2]+(sundir[0]*x+sundir[1]*y)*w/lens,0,1.11)/np.sqrt(1+(x*x+y*y)*(w/lens)**2)
    forward=dot.clip(0,1)**9
    depth=cv.resize(d,size,interpolation=cv.INTER_NEAREST)
    atm=(1-np.exp(-np.clip(depth-9,0,108)*.0071))*(depth<1500)
    atm=cv.GaussianBlur(atm,(0,0),1.197)
    color=C(.397,.307,.244)+forward[:,:,None]*C(.102,.423,.881)
    a*=1-cv.resize(atm,(w,h))[:,:,None]
    a+=cv.resize(color*atm[:,:,None],(w,h))
    # low lying spray
    idx=np.flatnonzero((fog[:,1]<=f)&(f<fog[:,1]+24*fog[:,8]))
    pts=fog[idx]
    t=(f-pts[:,1])/24
    life=t/pts[:,8]
    damp=(1-np.exp(-t*3.16))/3.16
    world=pts[:,2:5]+pts[:,5:8]*damp[:,None]
    world[:,2]-=np.minimum(world[:,2]*.69,1.07*t*t)
    radius=pts[:,10]*(.414+t*4.06)
    proj=project(world,f)
    z=proj[:,2]
    radiuspx=radius*lens/(.01+z)
    alpha=pts[:,9]*smooth(t/.044)*(1-life)**1.47
    fscale=.5
    sh,sw=int(h*fscale),int(w*fscale)
    small=cv.resize(d,(sw,sh),interpolation=cv.INTER_NEAREST)
    field=np.zeros((sh,sw),np.float32)
    for j in range(len(idx)):
        if alpha[j]<.001 or z[j]<.4:continue
        u,v,dep=proj[j];u=(u+.5*w)*fscale;v=(v+.5*h)*fscale
        rad=int(radiuspx[j]*fscale+.5)
        rx=int(rad*1.49);ry=max(1,int(rad*.831))
        if rx<2 or rx>sw//2:continue
        left=int(u)-rx;top=int(v)-ry
        xl=max(0,left);xr=min(sw,left+rx*2);yl=max(0,top);yr=min(sh,top+ry*2)
        if xl>=xr or yl>=yr:continue
        falloff=np.clip((small[yl:yr,xl:xr]-dep)/radius[j]+.62,0,1)
        pix=cv.resize(tex[idx[j]%len(tex)],(rx*2,ry*2))[yl-top:yr-top,xl-left:xr-left]
        field[yl:yr,xl:xr]+=pix*falloff*alpha[j]
    if len(idx):
        mist=1-np.exp(-cv.GaussianBlur(field,(0,0),.82))
        col=C(.612,.586,.544)+forward[:,:,None]*C(.559,1.061,1.617)
        a*=1-cv.resize(mist,(w,h))[:,:,None]
        a+=cv.resize(col*cv.resize(mist,size)[:,:,None],(w,h))
    # ballistic droplets and orange chips, with a shutter-time segment
    pts=tank[(tank[:,1]<f)&(f<tank[:,1]+24*tank[:,8])]
    t=(f-pts[:,1])/24
    life=t/pts[:,8]
    spark=pts[:,0]==1; mote=pts[:,0]==2
    def travel(t):
        damp=(1-np.exp(-t*1.078))/1.078
        p=pts[:,2:5]+pts[:,5:8]*damp[:,None]
        p[:,2]-=4.91*t*t*(~mote)
        cross=(pts[:,7]+np.sqrt(np.maximum(0,pts[:,7]**2+19.61*pts[:,4])))/9.81
        lag=t-cross
        p[:,2]=np.where(spark&(p[:,2]<0),.07+lag*pts[:,7]*.37-4.9*lag*lag,p[:,2])
        return p
    w0=travel(t)
    p=project(w0,f)
    pa=project(travel(t-1/24),f-1)
    pb=project(travel(t+1/24),f+1)
    vel=(pb-pa)*.232
    xx=p[:,0]+w/2;yy=p[:,1]+h/2
    xi=np.clip(xx.astype(int),0,w-1);yi=np.clip(yy.astype(int),0,h-1)
    alpha=np.clip((d[yi,xi]-p[:,2]+.079)*8.43,0,1)*(smooth((1-life)*1.64))
    alpha[mote]*=smooth(life[mote]*4)
    intensity=alpha*pts[:,9]
    intensity[spark]*=smooth(t[spark]/.021)*(.62+.38*smooth((f-81)/8))
    good=(w0[:,2]>=0)&(xx>0)&(yy>0)&(xx<w)&(yy<h)&(p[:,2]>.52)&(intensity>.047)
    rgb=np.zeros_like(a)
    # Shutter-integrated anisotropic point spread function
    sizebias=pts[:,10]
    vf=vel[good,:2].copy()
    vf*=(.39+sizebias[good,None]*.477)
    vf[spark[good]]*=1.37 if f>89 else .839
    defocus=np.clip(abs(p[:,2]-np.linalg.norm(c))/np.maximum(1,p[:,2]),0,1)
    radius=np.maximum(.69,(sizebias+defocus*1.28)*scale)
    radius[mote]=np.maximum(.846,scale*(.6+sizebias[mote]*.419+2.933*defocus[mote]))
    lum=intensity*np.minimum(1.25,1.146/(radius**1.76))
    lum[mote]*=.696
    lum[(~spark)&(~mote)&(f<87)]*=.406
    colors=np.stack([lum*np.where(spark,.037,np.where(mote,.21,.878)),lum*np.where(spark,.283,np.where(mote,.552,.917)),lum],axis=1)
    strokes=np.column_stack([xx[good],yy[good],vf,radius[good],colors[good]]).astype('f')
    scatter(rgb,d,p[good,2],strokes)
    # mirror of hot particles grazes the wet apron
    ok=good&spark&(w0[:,2]<1.135)
    if ok.any():
        mirrorp=w0[ok].copy();mirrorp[:,2]*=-1
        reflection=project(mirrorp,f)
        layer=np.zeros((h//2,w//2),np.float32)
        for (x1,y1,z1),it in zip(reflection,intensity[ok]):
            i=int(w*.25+x1*.5);j=int(h*.25+y1*.5)
            if 0<=i<w//2 and 0<=j<h//2 and small[j,i]>.62*z1:
                cv.line(layer,(i-1,j-6),(i+1,j+5),float(it*.073),1)
        a+=cv.resize(cv.GaussianBlur(layer,(0,0),2,sigmaY=6),(w,h))[:,:,None]*C(.077,.33,1.)
    a+=cv.GaussianBlur(rgb,(0,0),.783)
    if f>=112:a+=cv.GaussianBlur(rgb,(0,0),2.03)*.125
    # transient warm glare from the solar disc and subtly displaced lens ghosts
    if sundir[2]<-.12:
        sx=-sundir[0]/sundir[2]*lens/w;sy=-sundir[1]/sundir[2]*lens/w
        ix=round((sx+.5)*w);iy=round((.5-sy)*w)
        if -.09<sx<.66 and abs(sy)<.34:
            fade=smooth((.662-sx)/.174)
            if 0<=ix<w and 0<=iy<h:
                crop=a[max(iy-26,0):iy+26,max(0,ix-26):ix+26,2]
                fade*=np.minimum(1,np.mean(crop)/15)
            dist=np.sqrt((x-sx)**2+(y-sy)**2)
            glow=np.exp(-dist*14)*.176+np.exp(-dist*3)*.064
            ghosts=glow[:,:,None]*C(.199,.56,1)
            for k,sz,col in [(.44,.032,C(.31,.61,.56)),(-.11,.027,C(.398,.481,.643)),(-.514,.081,C(.611,.616,.228)),(-.827,.132,C(.837,.33,.681)),(-1.12,.016,C(.38,.624,.541))]:
                fall=np.hypot(x-k*sx,y-k*sy)/sz
                ghosts+=(np.exp(-(fall-.895)**2*102)+.56*smooth((1-fall)*4))[:,:,None]*col*.018
            a+=cv.resize(ghosts,(w,h))*fade
    return a
