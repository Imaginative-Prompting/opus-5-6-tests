import ctypes as ct
from paint import *
lib=ct.CDLL('./cucina.dylib')
def render(f,x,y,w,h,s,*args):
 arr=np.zeros((int(h*s),int(w*s),4),np.uint8)
 f.restype=None
 f(ct.c_void_p(arr.ctypes.data),arr.shape[1],arr.shape[0],*[ct.c_double(i) for i in [x,y,s,*args]])
 return arr
def nest(sc=4):
 return render(lib.banquet,-400,-226,800,370,sc)
if __name__=='__main__':
 import cv2
 cv2.imwrite("tests/pasta.png",nest(2.5))
def utensil(a,quality=1):
 import paint as P
 fx,fy=a.fx,a.fy
 t=a.t
 scale=quality
 deg=radians(a.angle)
 unit=sqrt(1-a.depth*a.depth)
 mx,my=a.mx,a.my
 args=(fx,fy,deg,a.depth,a.roll,a.wind)
 def part(mode,left,top,w,h):
  X=floor(left);Y=floor(top)
  im=fromBGR(render(lib.forkful,X,Y,w,h,scale,*args,mode,t,mx,my,a.attach,0,a.squash,a.liftfork))
  if .6<t<2.62 or (5.54<t<7.95):
   save()
   if t<3:
    p=make(-328,-3,-156,-93,-82,-145,-3,-155,112,-141,316,-26,272,67,-300,61)
    P.cv.clipPath(p,doAntiAlias=True)
   else:
    p=sk.Path.Oval(sk.Rect.MakeXYWH(mx-79,my-72,209,212))
    P.cv.clipPath(p,doAntiAlias=True)
   img(im,X,Y,1/scale,flt=sk.ImageFilters.DropShadowOnly(5,6,3.6,3.6,color('27081b89')))
   back()
  img(im,X,Y,1/scale)
 save()
 # Lip contact plane; curtain across the tips as they enter
 if 5.27<t<6.54:
  x=mx+mix(43,-12,s(t,5.6,6.07))
  p=make(-1800,-1700,x+10,-1700,x+10,my-40,'Q',x-11,my,x+8,my+40,'L',x+8,700,-1800,700)
  P.cv.clipPath(p,doAntiAlias=True)
 tiph=580*sin(deg)*unit
 part(0,fx-624*unit*cos(deg)-70,fy-max(0,tiph)-68,624*unit*cos(deg)+130,abs(tiph)+142)
 if a.wind>0 and t<5.48:part(3,fx-244,fy-181,474,615)
 if 0<a.wind and 5.48<=t<6.12:part(1,fx-172,fy-164,268,294)
 back()
 if a.wind>.02 and 5.48<=t<=7.96:
  if 5.65<t<6.05:
   save()
   # No strands through the top lip
   p=make(-1800,-1500,mx-60,-1500,mx-60,my-24,mx+100,my-8,mx+100,70,-1800,70)
   P.cv.clipPath(p,doAntiAlias=True)
  x=mix(fx,mx,a.attach);y=mix(fy,my,a.attach)
  part(2,x-230,y-121,368,516)
  if 5.65<t<6.05:back()
 sauce(t)
 if 7.847<t<8.049:
  b=s(t,7.848,8.045)
  drop(mx+8+53*b,my-29*sin(pi*b)-6*b,.68,1-.3*sin(pi*b))
 if .13<t<.71:
  x=fx-94*cos(deg)*unit;y=fy-94*sin(deg)*unit
  b=pulse(t,.16,.42,.67)
  glint(x,y,36*b,1.3,17+t*54)
@lru_cache(None)
def plated():
 return fromBGR(nest(4))
def plate():
 e('150e23b0',0,72,501,114,blur=16)
 e('422137',0,104,368,69)
 e('d59678',0,83,317,81)
 f(linear(-414,134,315,151,'d15b3e','792635','943443','491e39','392549'),-475,0,'Q',-435,162,18,160,'Q',403,161,475,0)
 l('ffcd71',5,-401,79,'C',-277,143,267,173,401,79)
 e(linear(-433,-40,390,93,'ffe58f','ffedc4','f8bc91','ffc891','ffe6b5'),0,0,475,118)
 e(linear(-302,0,397,20,'ffaa64','872839','df7658'),0,-1,407,94)
 e('89192b',0,2,369,81)
 e('e33b12',0,8,373,79)
 e('ee6a38',0,1,449,107,w=3)
 e('a34d45',0,1,442,104,w=2)
 f('ffe5ba',-469,10,'C',-414,139,374,146,469,10,'C',423,161,-433,156,-469,10)
 img(plated(),-400,-226,1/4,flt=sk.ImageFilters.DropShadowOnly(5,7,6,4,color('800e19b0')))
 img(plated(),-400,-226,1/4)
def cover(a):
 import paint as P
 if a.t<1.48:
  clip(make(-370,-26,-146,-54,-107,-67,-51,-68,10,-51,116,-44,254,-18,328,138,-345,165))
  img(plated(),-400,-226,1/4,alpha=1-s(a.t,.83,1.23))
  back()
lib.threadEnd.restype=ct.c_double
def sauce(t):
 # The puddle collecting on the shortest strand falls back onto the dish
 if 3.87<t<5.17:
  h=s(t,3.87,4.695)
  if t<4.71:
   x=lib.threadEnd(6);y=lib.threadEnd(7)
   l('c9220c',8*h,x,y-5,x+1,y+13*h)
   e('ff9138',x-1.5,y-1,1.1*h,3*h)
   y+=10*h
  else:
   f=t-4.71;x=-133+100*f;y=-288+2110*f*f
  if t<5.0:
   drop(x,y,h,1.2+.6*s(t,4.66,4.93))
  if 4.77<t<4.98:
   drop(x-2,y-23,h*.5,1.2)
  if t>4.98:
   tt=t-4.98
   for i in range(4):
    drop(-105+tt*190*sin(i*2+1),-133-tt*(527-i*63)+tt*tt*3253,(1-s(t,5,5.17))*(.24+i*.08),1)
 # Last fleck flicks to the corner of his smile
def drop(x,y,h,stretch):
 go(x,y,h,h*stretch)
 e('851320',0,0,9.5,9.8)
 e('ed300b',-1,-1,8.1,8.4)
 e('fe6414',-1.7,-3,7.6,5)
 e('ffeda5',-4,-4,2.6,1.84)
 back()
def steam(t):
 for j in range(7):
  k=j*3.65
  phase=(.5*k+t*(.36+.045*j))%1
  X=(-198,-72,166,103,-36,17,11)[j]
  height=154+phase*102
  def sample(u):
   v=u*height
   x=X+sin(phase*7+k-2.4*u)*v*.22+cos(phase*10+k-u*7)*v*.093
   y=-137+abs(X)*.34-140*phase-v
   return x,y
  alpha=(sin(phase*pi)**2)*(.104-.057*s(t,2.74,3.42))
  if alpha<.002:continue
  p=sk.Path()
  for i in range(27):
   u=i/26;x,y=sample(u)
   if i==0:p.moveTo(x,y)
   else:p.lineTo(x,y)
  for i in range(26,-1,-1):
   u=i/26;x,y=sample(u)
   p.lineTo(x+(4+u*21)*sin(pi*u)**.77,y)
  draw(rgba('ffecbf',alpha*.5),p,blur=13,mode=sk.BlendMode.kPlus)
  draw(rgba('fffde9',alpha*.93),p,blur=3.5+phase*1.6,mode=sk.BlendMode.kPlus)
