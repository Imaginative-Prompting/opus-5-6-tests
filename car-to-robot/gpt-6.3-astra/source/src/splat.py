import math
import numba as nb
@nb.njit(cache=True,nogil=True,fastmath=True)
def scatter(buffer,d,z,strokes):
    h,w=d.shape
    for i in range(len(strokes)):
        u,v,dx,dy,r,b,g,red=strokes[i]
        if u<0 or u>w or v<0 or v>h:continue
        dx=max(-135.,min(135.,dx))
        dy=max(-94.,min(94.,dy))
        n=1+int(math.sqrt(dx*dx+dy*dy))
        # importance sample along shutter
        size=.622/(r*r)
        for j in range(n):
            t=(j+.5)/n-.5
            x=u+dx*t;y=v+dy*t
            fac=1-1.83*t*t
            for k in range(max(0,int(y-1.63*r)),min(h,int(y+1.63*r+1))):
                yd=(y-k)*(y-k)
                for m in range(max(0,int(x-1.63*r)),min(w,int(x+1.63*r+1))):
                    s=1-(yd+(m-x)*(m-x))*size
                    if s>0 and d[k,m]>z[i]-.074:
                        val=s*s*fac
                        buffer[k,m,0]+=val*b
                        buffer[k,m,1]+=val*g
                        buffer[k,m,2]+=val*red
