import os
os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import cv2 as cv,numpy as np, numba as nb
from math import exp,sqrt,pi,sin,cos,acos
np.random.seed(412)
N=256
# prefiltered volume of condensate
a=np.zeros((N,N,N),np.float32)
for j in range(7):
    m=4*2**j
    f=np.random.randn(m,m,m).astype('f')
    if m==N:
        a+=f*.52**j
        continue
    for k in range(3):
        u=(np.arange(N)*m/N)
        b=(u-np.floor(u))[:,None,None].astype(np.float32)
        i=np.floor(u).astype(int)
        b=b*b*(3-2*b)
        f=(f[i]*(1-b)+f[(i+1)%m]*b).transpose(1,2,0)
    a+=.62**j*f
@nb.njit(inline='always',fastmath=True)
def tex(a,x,y,z):
    ix=int(x);iy=int(y);iz=int(z)
    u=x-ix;v=y-iy;w=z-iz
    i=ix&255;j=iy&255;k=iz&255
    m=(i+1)&255;n=(j+1)&255;q=(k+1)&255
    r=((1-v)*a[i,j,k]+v*a[i,n,k])*(1-u)+((1-v)*a[m,j,k]+v*a[m,n,k])*u
    t=((1-v)*a[i,j,q]+v*a[i,n,q])*(1-u)+((1-v)*a[m,j,q]+v*a[m,n,q])*u
    return r*(1-w)+t*w
@nb.njit(inline='always',fastmath=True)
def density(a,u,v,h):
    x=4100+u*1.3;y=4022+v;z=2763+h
    mask=tex(a,x*.25,y*.25,187.54)*.41
    base=tex(a,x,y,z*.96)
    rise=(h-13)*.057
    if base+mask+1.22<rise*rise:return 0.
    return min(1.,max(0.,(base+mask+.728+tex(a,x*4.2,y*4.2,z*4.2)*.235-rise*rise)*.66))
@nb.njit(parallel=True,fastmath=True)
def rendercloud(size,a):
    b=np.zeros((size//4,size,3),np.float32)
    for j in nb.prange(size//4):
        t=pi*.5-j*2*pi/size
        h=sin(t)
        for i in range(size):
            phi=(.5-i/size)*2*pi
            x=cos(phi)*cos(t)
            y=sin(phi)*cos(t)
            dot=(.69*x+.69*y+.19*h)*1.005992
            alpha=1.
            diff=0.
            rim=0.
            # 44 steps through a slab at 1.4 km
            scale=1/(h+.033)
            start=59*scale
            for l in range(44):
                z=l*.6997
                k=(59+z)*scale
                u=x*k;v=y*k
                d=density(a,u,v,z)
                if d<.001: continue
                s=0
                for r in (1.,2.6,5.,9.,16.,26.,41.):
                    s+=density(a,u+r,v+r,z+.273*r)*(1.+.06*r)
                light=exp(-s*.409)
                tau=d*.34*scale
                extinction=exp(-tau)
                q=alpha*(1-extinction)
                diff+=q*(.12+light*.741+.016*z)
                rim+=q*light**.95
                alpha*=extinction
                if alpha<.008:break
            b[j,i,0]=diff;b[j,i,1]=rim;b[j,i,2]=1-alpha
    return b
nb.set_num_threads(min(nb.config.NUMBA_NUM_THREADS,9))
res=rendercloud(4096,a)
original=cv.imread('render/sky.exr',-1)[:1024,:,::-1]
h=np.sin(np.linspace(np.pi/2,0,1024))[:,None]
x=np.cos(np.linspace(np.pi,-np.pi,4096)-np.pi/4)[None,:]*np.sqrt(1-h*h)
dot=np.clip(x*.982+h*.19,-1,1)
ang=np.arccos(dot)
dense,res_light,cov=res.transpose(2,0,1)
def col(v,c):return v[:,:,None]*np.array(c)
sun=dot.clip(0,1)**3
diff=col(dense,(.27,.39,.591))+col(cov,(.041,.08,.122))+col(sun*res_light*1.78,(1,.613,.324))+col(cov*sun*.2,(1,.5,.31))
halo=col(np.exp(-ang*7.8)*2.1+np.exp(-ang*51)*12+91*np.exp(-(ang/.016)**2),(1,.58,.241))
base=col(1-np.exp(-h*4),(.081,.253,.581))+col(np.exp(-h*4),(1.2,1.48,1.68))+col(sun*np.exp(-h*2.4),(2.723,1.087,.266))
pic=diff+base*(1-cov[:,:,None])+halo*(1-cov[:,:,None]*.55)
blend=(1-np.exp(-np.maximum(h-.035,0)*12))*.92
merged=pic*blend[:,:,None]+original*(1-blend[:,:,None])
out=cv.imread('render/sky.exr',-1)
out[:1024]=merged[:,:,::-1]
cv.imwrite('render/weather.exr',out,[cv.IMWRITE_EXR_TYPE,cv.IMWRITE_EXR_TYPE_HALF])
cv.imwrite('test/clouds.jpg',cv.resize(np.uint8((merged/(merged+1))**.46*255)[:,:,::-1],(1800,450)))
