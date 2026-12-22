import cairocffi as c
import numpy as np, cv2, math, os, sys, random, functools
from math import sin,cos,pi,sqrt,atan2,hypot,exp,floor
from contextlib import contextmanager
cv2.setNumThreads(1)
T=pi*2
def sat(x,a=0,b=1):return min(b,max(x,a))
def smooth(x):
    x=sat(x)
    return x*x*(3-2*x)
def S(t,a,b):return smooth((t-a)/(b-a))
def L(t,a,b):return sat((t-a)/(b-a))
def bump(t,a,b,d):return S(t,a,b)*S(t,d,b)
def k(t,*v,curve=smooth):
    for i in range(2,len(v),2):
        if t<=v[i]:return mix(v[i-1],v[i+1],curve(sat((t-v[i-2])/(v[i]-v[i-2]))))
    return v[-1]
def mix(a,b,t):
    if isinstance(a,(list,tuple)):return tuple(mix(i,j,t)for i,j in zip(a,b))
    return a+(b-a)*t
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,f):return (a[0]*f,a[1]*f)
def length(a):return hypot(*a)
def direction(a,b):
    d=sub(b,a)
    return mul(d,1/max(.00001,length(d)))
def norm(d):return -d[1],d[0]
def ang(a,b):return atan2(b[1]-a[1],b[0]-a[0])
def vec(a,r=1):return (cos(a)*r,sin(a)*r)
def polar(p,a,r):return add(p,vec(a,r))
def rot(p,a):return (p[0]*cos(a)-p[1]*sin(a),p[0]*sin(a)+p[1]*cos(a))
def off(p,dx=0,dy=0):return p[0]+dx,p[1]+dy
def bez(a,b,c,d,t):
    s=1-t
    return (a[0]*s**3+3*b[0]*t*s*s+3*c[0]*t*t*s+d[0]*t**3,a[1]*s**3+3*b[1]*t*s*s+3*c[1]*t*t*s+d[1]*t**3)
def sample(path,t):
    v=sat(t)*((len(path)-1)//3)
    i=min(int(v),(len(path)-4)//3)
    return bez(*path[3*i:3*i+4],v-i)
@functools.lru_cache(None)
def rgba(hex):
    h=hex.lstrip('#')
    if len(h)==3:h=''.join(i+i for i in h)
    return tuple(int(h[i:i+2],16)/255 for i in range(0,len(h),2))
def fade(h,a=1):
    r=rgba(h) if type(h)==str else h
    return (*r[:3],(r[3] if len(r)>3 else 1)*sat(a))
def blend(a,b,f):return mix(fade(a),fade(b),f)
def pattern(p,cols):
    for i,h in enumerate(cols):
        if type(h) in (list,tuple) and len(h)==2:t,h=h
        else:t=i/(len(cols)-1)
        p.add_color_stop_rgba(t,*fade(h))
    return p
def grad(x,y,X,Y,*cols):return pattern(c.LinearGradient(x,y,X,Y),cols)
def rad(x,y,r,*cols):return pattern(c.RadialGradient(x,y,0,x,y,max(.01,r)),cols)
def start(w=1920,h=1080,scale=None):
    global C, W,H,surf
    W,H=w,h
    surf=c.ImageSurface(c.FORMAT_ARGB32,w,h)
    C=c.Context(surf)
    C.set_line_cap(c.LINE_CAP_ROUND)
    C.set_line_join(c.LINE_JOIN_ROUND)
    scale=scale or w/1600
    C.scale(scale,scale)
def pixels():
    surf.flush()
    return np.ndarray((H,W,4),np.uint8,buffer=surf.get_data())
def save(path):surf.write_to_png(path)
def pen(h):
    if type(h)==str:C.set_source_rgba(*rgba(h))
    elif type(h) in (tuple,list):C.set_source_rgba(*h)
    else:C.set_source(h)
def paint(h):
    pen(h); C.paint()
def done(h=None,o=None,w=1):
    if h is not None:
        pen(h)
        if o is None:C.fill()
        else:C.fill_preserve()
    if o is not None:
        pen(o);C.set_line_width(max(.01,w));C.stroke()
@contextmanager
def g(x=0,y=0,a=0,s=1,sy=None,sk=0):
    C.save()
    if x or y:C.translate(x,y)
    if a:C.rotate(a)
    if s!=1 or sy!=None:C.scale(s or .00001,(s if sy is None else sy) or .00001)
    if sk:C.transform(c.Matrix(1,0,sk,1,0,0))
    yield C
    C.restore()
def layer():
    C.push_group()
def merge(opacity=1,operator=None):
    C.pop_group_to_source()
    if operator is not None:C.set_operator(operator)
    C.paint_with_alpha(sat(opacity))
    if operator is not None:C.set_operator(c.OPERATOR_OVER)
def blur(sigma):
    if sigma<=.1:return
    ar=pixels()
    ar[:]=gaussian(ar,sigma*W/1600)
    surf.mark_dirty()
def gaussian(ar,sigma):
    if sigma<.38:return ar
    step=max(1,int(sigma/2.3))
    if step>1:
        small=cv2.resize(ar,(max(1,len(ar[0])//step),max(1,len(ar)//step)),interpolation=cv2.INTER_AREA)
        return cv2.resize(cv2.GaussianBlur(small,(0,0),sigma/step),(len(ar[0]),len(ar)),interpolation=cv2.INTER_LINEAR)
    return cv2.GaussianBlur(ar,(0,0),sigma)
def clip():C.clip()
def el(x,y,rx,ry,h=None,o=None,w=1,a=0):
    if rx<=0 or ry<=0:return
    C.save()
    C.translate(x,y)
    if a:C.rotate(a)
    C.scale(rx,ry);C.new_sub_path();C.arc(0,0,1,0,T);C.close_path()
    C.restore()
    done(h,o,w)
def dot(x,y,r,h,o=None,w=1):el(x,y,r,r,h,o,w)
def box(x,y,w,h,col=None,o=None,l=1,r=0):
    if r<=0:C.rectangle(x,y,w,h)
    else:
        r=min(r,w*.5,h*.5)
        C.new_sub_path()
        for X,Y,i in ((x+w-r,y+r,-1),(x+w-r,y+h-r,0),(x+r,y+h-r,1),(x+r,y+r,2)):
            C.arc(X,Y,r,i*pi/2,(i+1)*pi/2)
        C.close_path()
    done(col,o,l)
def path(pts,h=None,o=None,w=1,close=False):
    C.move_to(*pts[0])
    for p in pts[1:]:
        if len(p)==2:C.line_to(*p)
        elif len(p)==6:C.curve_to(*p)
        else:
            x,y=C.get_current_point()
            C.curve_to((x+2*p[0])/3,(y+2*p[1])/3,(2*p[0]+p[2])/3,(2*p[1]+p[3])/3,p[2],p[3])
    if close or h!=None:C.close_path()
    done(h,o,w)
def line(p,h,w=1):path(p,None,h,w)
def seg(a,b,h,w=1):line([a,b],h,w)
def cv(b,c,d):return (*b,*c,*d)
def spline(ps,closed=False,tension=1):
    if len(ps)<3:return ps
    n=len(ps)
    pts=ps+ps[:1] if closed else ps
    result=pts[:1]
    for i in range(len(pts)-1):
        a=pts[i];b=pts[i+1]
        p=ps[(i-1)%n] if closed or i else a;q=ps[(i+2)%n] if closed or i+2<n else b
        result.append(cv(add(a,mul(sub(b,p),tension/6)),add(b,mul(sub(a,q),tension/6)),b))
    return result
def tube(pts,rs,h,o=None,w=1,tension=1):
    # interpolated calligraphic contours
    ns=[norm(direction(pts[max(0,i-1)],pts[min(i+1,len(pts)-1)]))for i in range(len(pts))]
    a,b=[[add(p,mul(n,r*j))for n,r,p in zip(ns,rs,pts)]for j in (-1,1)]
    path(spline(a,False,tension)+spline(b[::-1],False,tension),h,o,w,True)
def flick(p,h,w=1,tail=0):
    pts=[sample(p,t/8)for t in range(9)]
    tube(pts,[mix(w,tail,i/8)*.5 for i in range(9)],h)
def shade(x,y,rx,ry,h='331e39',alpha=.45,a=0):
    with g(x,y,a,rx,ry):
        el(0,0,1,1,rad(0,0,1,fade(h,alpha),(.47,fade(h,alpha*.53)),fade(h,0)))
def spark(x,y,r,h='fff7c7',a=0,ratio=1):
    with g(x,y,a,r,r*ratio):
        path([(0,-1),(.05,-.06,1,0),(.05,.06,0,1),(-.05,.06,-1,0),(-.05,-.06,0,-1)],h)
def ground(x,y,rx,ry):
    el(x,y,rx,ry,fade('43233b',.27))
    shade(x,y,rx*1.26,ry*1.75,'2a1533',.55)
    shade(x,y,rx*.86,ry*.78,'251024',.65)
if __name__=='__main__':
    start();paint('ffe');box(2,34,500,357,'cef','433',2,40);save('test/i.png')
