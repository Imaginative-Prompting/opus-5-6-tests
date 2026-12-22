import numpy as np, os
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2 as cv
np.random.seed(4483)
def save(f,im):
    cv.imwrite('render/'+f+'.exr',np.ascontiguousarray(im[:,:,::-1].astype(np.float32)),[cv.IMWRITE_EXR_TYPE,cv.IMWRITE_EXR_TYPE_HALF])
def rand(n):
    return np.random.standard_normal((n,n)).astype(np.float32)
def wrapsize(a,n):
    return cv.resize(a,(n,n),interpolation=cv.INTER_CUBIC)
def fbm(n,k,beta,end=1):
    res=np.zeros((n,n),np.float32);j=1
    while k<=n*end:
        res+=wrapsize(rand(k),n)*j
        k*=2;j*=beta
    return res
def sky(n):
    # Several altitudes of animated-looking broken stratocumulus in a fixed panorama.
    size=4096
    clouds=fbm(size,28,.665)
    cover=fbm(size,12,.64)
    def sample(t,x,y):
        return cv.remap(t,x.astype(np.float32),y.astype(np.float32),cv.INTER_LINEAR,borderMode=cv.BORDER_WRAP)
    def color(value,c):
        return value[:,:,None]*np.array(c,np.float32)
    phi=(.5-np.arange(n,dtype='f')/n)*2*np.pi
    el=(.5-np.arange(n//2,dtype='f')/(n//2))*np.pi
    x,y,z=np.cos(phi)[None,:]*np.cos(el)[:,None],np.sin(phi)[None,:]*np.cos(el)[:,None],np.sin(el)[:,None]+np.zeros_like(phi)
    sun=np.array([.69,.69,.19]);sun/=np.linalg.norm(sun)
    dot=(x*sun[0]+y*sun[1]+z*sun[2]).clip(-1,1)
    ang=np.arccos(dot)
    h=z.clip(0,1)
    hori=np.exp(-h*4)
    glow=(.5+.5*dot)**6
    base=color(1-hori,(.124,.28,.52))+color(hori,(1.3,1.42,1.55))+color(glow*np.exp(-h*2),(2.3,1.08,.41))
    base+=color(.005/(ang**2+.0009)+.1/(ang+.04),(1,.66,.31))
    u=135*x/(h+.025)+1787;v=188*y/(h+.025)+2722
    field=sample(clouds,u,v)+sample(cover,u*.53,v*.53)*.66
    field+=np.clip(h*3.1,0,1)-.42-2.8*glow*np.exp(-h*4)
    den=(field*1.25+.41).clip(0,1)*(1-np.exp(-np.maximum(0,h-.02)*21))
    shade=np.zeros_like(u)
    for i in (1,3,6,11,19,31,58,90,122,180):
        adj=sample(clouds,u+i*.79,v+i)+sample(cover,(u+i*.79)*.53,(v+i)*.53)*.66
        shade+=(adj+i*.005+1.2).clip(0,2)
    edge=np.exp(-field.clip(0,None)*1.86)
    illum=np.exp(-shade*.123)
    storm=color(1.13-h*.65,(.11,.17,.243))+color(illum,(.88,.81,.69))+color((edge*.36+illum*2)*np.maximum(dot,0)**3,(1.94,1.06,.44))+color(np.exp(-h*10)*glow,(2.55,1.18,.33))
    storm+=color(sample(clouds,u*2,v*2)*.023,(.65,.8,1))
    pic=base*(1-den[:,:,None])+storm*den[:,:,None]
    pic+=color(np.exp(-ang*12)*3+np.exp(-ang*49)*16+95*np.exp(-np.power(ang/.015,2)),(1,.66,.32))
    pic=pic*(1-np.clip(-z[:,:,None]*7,0,1))+.07*np.clip(-z[:,:,None]*7,0,1)
    save('sky',pic)
def ground(n):
    rock=fbm(n,512,.98)
    fine=rand(n)
    low=fbm(n,10,.8,.5)
    frost=fbm(n,54,.78,.25)
    puddle=((low*.5+frost*.13+rock*.016+.024)*4+.45).clip(0,1)
    pits=(fine*.48+rock*.24).clip(-1,1)
    v=(.45+rock*.075+fine*.056+frost*.061+low*.04).clip(.01,.98)
    heights=.6+rock*.052+fine*.036+pits*.1+frost*.035
    cracks=np.ones((n,n),np.float32)
    def crack(x,y,d,f,sz):
        path=[(int(x),int(y))]
        while f>0:
            a=d+np.random.normal()*.56
            x+=np.cos(a)*7;y+=np.sin(a)*7
            f-=7
            if sz>1 and np.random.rand()<.052:crack(x,y,d+np.random.choice([-1,1])*.89,f*.43,sz-1)
            path.append((int(x),int(y)))
        cv.polylines(cracks,[np.array(path)],False,0,sz)
    for i in range(12):
        crack(*np.random.rand(2)*n,np.random.rand()*6.28,np.random.uniform(180,1146),np.random.randint(2,6))
    for i in range(0,n,1024):
        cv.line(cracks,(i,0),(i,n),.05,3)
        cv.line(cracks,(0,i),(n,i),.05,3)
    cracks=cv.GaussianBlur(cracks,(5,5),1.1)
    heights*=cracks
    heights=heights*(1-puddle*.97)+.53*puddle
    save('tarmac',np.stack((v*cracks,.16+.7*(1-puddle)+pits*.083,heights),2))
sky(4096)
ground(4096)
