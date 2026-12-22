import math,random,os,re,functools
from math import sin,cos,pi,sqrt,atan2,hypot,floor,exp
import cairocffi as ca
import numpy as np
import cv2
from contextlib import contextmanager
cv2.setNumThreads(1)
def clamp(x,a=0,b=1): return min(b,max(a,x))
def lerp(x,y,t): return x+(y-x)*t
def u(t,a=0,b=1): return clamp((t-a)/(b-a))
def sm(t,a=0,b=1):
    z=u(t,a,b)
    return z*z*(3-2*z)
def pulse(t,c,w): return exp(-((t-c)/w)**2)
def keys(t,*args,linear=False):
    if t<=args[0]: return args[1]
    for i in range(2,len(args),2):
        if t<args[i]: return lerp(args[i-1],args[i+1],(u if linear else sm)(t,args[i-2],args[i]))
    return args[-1]
def blink(t,*times):
    return min([1]+[1-sm(t,d-.074,d)*sm(t,d+.145,d+.019) for d in times])
def vadd(a,b): return (a[0]+b[0],a[1]+b[1])
def vmul(a,k): return (a[0]*k,a[1]*k)
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def mix(a,b,t):return (lerp(a[0],b[0],t),lerp(a[1],b[1],t))
def pol(d,r):return (d*cos(r),d*sin(r))
def rot(a,r): return (a[0]*cos(r)-a[1]*sin(r),a[0]*sin(r)+a[1]*cos(r))
@functools.lru_cache(None)
def rgba(c):
    if len(c)==3:c=''.join(a*2 for a in c)
    if len(c)==6:c+='ff'
    return tuple(int(c[i:i+2],16)/255 for i in (0,2,4,6))
def color(c):
    if isinstance(c,str):ctx.set_source_rgba(*rgba(c))
    elif isinstance(c,tuple):ctx.set_source_rgba(*c)
    else:ctx.set_source(c)
def stops(g,cols):
    for i,c in enumerate(cols):
        f=i/(len(cols)-1)
        if isinstance(c,tuple):f,c=c
        g.add_color_stop_rgba(f,*rgba(c))
    return g
def L(x,y,X,Y,*cols):return stops(ca.LinearGradient(x,y,X,Y),cols)
def R(x,y,r,*cols):return stops(ca.RadialGradient(x,y,0,x,y,r),cols)
@contextmanager
def group(x=0,y=0,s=1,r=0,sy=None):
    ctx.save()
    ctx.translate(x,y)
    if r:ctx.rotate(r)
    ctx.scale(s,s if sy==None else sy)
    yield
    ctx.restore()
G=group
@contextmanager
def clipped(shape):
    ctx.save()
    path(shape)
    ctx.clip()
    yield
    ctx.restore()
@contextmanager
def alpha(a):
    if a>=1:yield
    else:
        ctx.push_group()
        yield
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(clamp(a))
@functools.lru_cache(2000)
def parse_path(st):
    args=[]
    for s in re.findall('[a-zA-Z]|-?(?:[0-9]*[.])?[0-9]+',st):
        if s.isalpha():
            cmd=s.upper()
            if cmd=='Z':args.append(())
            buffer=[]
        else:
            buffer.append(float(s))
            if len(buffer)=={'M':2,'L':2,'C':6,'Q':4}[cmd]:
                args.append(tuple(buffer) if cmd!='M' else ('M',*buffer))
                buffer=[]
    return args
def path(shape):
    if isinstance(shape,str):shape=parse_path(shape)
    for i,t in enumerate(shape):
        if not t:ctx.close_path()
        elif t[0]=='M':ctx.move_to(*t[1:])
        elif len(t)==2:
            if i:ctx.line_to(*t)
            else:ctx.move_to(*t)
        elif len(t)==6:ctx.curve_to(*t)
        elif len(t)==4:
            x,y=ctx.get_current_point()
            ctx.curve_to((x+2*t[0])/3,(y+2*t[1])/3,(t[2]+2*t[0])/3,(t[3]+2*t[1])/3,t[2],t[3])
        else:raise ValueError(t)
def paint(c,o=None,w=2):
    if c:
        color(c)
        if o:ctx.fill_preserve()
        else:ctx.fill()
    if o:
        color(o)
        ctx.set_line_width(w)
        ctx.stroke()
    elif not c:ctx.new_path()
def P(shape,c,o=None,w=2):
    path(shape)
    paint(c,o,w)
def line(shape,c,w=2):P(shape,None,c,w)
def E(x,y,a,b,c,o=None,w=2,r=0):
    if a<=.001 or b<=.001:return
    ctx.save()
    ctx.translate(x,y)
    ctx.rotate(r)
    ctx.scale(a,b)
    ctx.arc(0,0,1,0,2*pi)
    ctx.close_path()
    ctx.restore()
    paint(c,o,w)
def B(x,y,a,b,c,o=None,w=2,rad=0):
    if rad:
        d=min(a/2,b/2,rad)
        for i,(xx,yy) in enumerate(((x+a-d,y+d),(x+a-d,y+b-d),(x+d,y+b-d),(x+d,y+d))):
            ctx.arc(xx,yy,d,i*pi/2-pi/2,i*pi/2)
        ctx.close_path()
    else:ctx.rectangle(x,y,a,b)
    paint(c,o,w)
def wash(x,y,a,b,c,r=0):
    with G(x,y,a,r,b):E(0,0,1,1,R(0,0,1,c,c[:6]+'00'))
def rod(x,y,a,b,c,w=2):line([(x,y),(a,b)],c,w)
def dash(sh,c,w=1,d=(7,5)):
    ctx.set_dash(d)
    line(sh,c,w)
    ctx.set_dash([])
def txt(t,x,y,size,c,face='Helvetica Neue',bold=0,center=0):
    ctx.select_font_face(face,ca.FONT_SLANT_NORMAL,ca.FONT_WEIGHT_BOLD if bold else ca.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    if center:x-=ctx.text_extents(t)[4]*center
    color(c)
    ctx.move_to(x,y)
    ctx.show_text(t)
    ctx.new_path()
def init(W=1920,H=None):
    global surf,ctx,width,height,S
    width=W
    height=H or int(W*9/16)
    S=W/1920
    surf=ca.ImageSurface(ca.FORMAT_ARGB32,W,height)
    ctx=ca.Context(surf)
    ctx.scale(S,S)
    ctx.set_line_cap(ca.LINE_CAP_ROUND)
    ctx.set_line_join(ca.LINE_JOIN_ROUND)
def arr():
    surf.flush()
    return np.frombuffer(surf.get_data(),dtype=np.uint8).reshape(height,width,4)
def frame():return cv2.cvtColor(arr(),cv2.COLOR_BGRA2BGR)
def save(p='test/a.png'):surf.write_to_png(p)
def blur(s):
    if S*s<.35:return
    surf.flush()
    a=arr()
    if s*S>=4:
        k=max(2,round(s*S/2.8))
        m=cv2.resize(a,None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA)
        a[:]=cv2.resize(cv2.GaussianBlur(m,(0,0),S*s/k),(width,height),interpolation=cv2.INTER_CUBIC)
    else:cv2.GaussianBlur(a,(0,0),S*s,dst=a)
    surf.mark_dirty()
def layer(p,fn,opacity=1):
    global surf,ctx
    if not p and opacity==1:fn();return
    back,old=surf,ctx
    init(width,height)
    ctx.set_matrix(old.get_matrix())
    fn()
    blur(p)
    top=surf
    surf,ctx=back,old
    ctx.save()
    ctx.identity_matrix()
    ctx.set_source_surface(top)
    ctx.paint_with_alpha(opacity)
    ctx.restore()

def backlit(fn,glow=1):
    # Warm rim scattered through the silhouette of the figures.
    global surf,ctx
    back,old=surf,ctx
    init(width,height)
    ctx.set_matrix(old.get_matrix())
    fn()
    top=surf
    z=arr()
    mask=z[:,:,3].copy()
    x,y,w,h=cv2.boundingRect(mask)
    if w*h:
        sl=np.s_[y:y+h,x:x+w]
        a=mask[sl].astype(np.float32)/255
        m=np.minimum(1,a*.5+.5)
        def penumbra(size):
            res=max(.48,S*size)
            shift=max(1,int(res*.83))
            m=cv2.GaussianBlur(a,(0,0),res)
            return 1-np.roll(m,shift,axis=0)
        l=penumbra(2.9)
        inner=penumbra(11)
        k=np.maximum(0,l-.1)*1.07+np.maximum(0,inner-.13)*.42
        k=np.clip(k*glow,0,.87)
        tone=np.array([112,194,255],dtype=np.float32)
        pixels=z[sl][:,:,:3]
        pixels[:]=np.minimum(255,pixels*(1-k[:,:,None])+tone*(k*a)[:,:,None]).astype('uint8')
        top.mark_dirty()
    surf,ctx=back,old
    ctx.save()
    ctx.identity_matrix()
    ctx.set_source_surface(top)
    ctx.paint()
    ctx.restore()
