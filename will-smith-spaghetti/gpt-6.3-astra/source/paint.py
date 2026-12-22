"""Ink, gouache and camera primitives."""
import sys, os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'.packages'))
import skia as sk
from math import *
from functools import lru_cache
from random import Random
import numpy as np
cv=None
warp=None
def setup(w=1920,h=1080):
 global cv,sf,warp
 sf=sk.Surface(w,h)
 cv=sf.getCanvas()
 cv.clear(0xff141227)
 warp=None
 return sf
def save():cv.save()
def back():cv.restore()
def go(x,y,s=1,t=None,r=0):
 save();cv.translate(x,y)
 if r:cv.rotate(r)
 if s!=1 or t!=None:cv.scale(s,s if t==None else t)
def tr(x,y):
 if warp:return warp(x,y)
 return x,y
def color(c):
 if type(c)!=str:return c
 if len(c)==6:return 0xff000000+int(c,16)
 return int(c[-2:]+c[:6],16)
def linear(x,y,u,v,*cols):
 return sk.GradientShader.MakeLinear([tr(x,y),tr(u,v)],[color(z) for z in cols])
def rad(x,y,r,*cols):
 return sk.GradientShader.MakeRadial(tr(x,y),r,[color(z) for z in cols])
def paint(c,w=0,blur=0,mode=None):
 b=sk.Paint(AntiAlias=True)
 if type(c)==sk.Shader:b.setShader(c)
 else:b.setColor(color(c))
 if w:
  b.setStyle(sk.Paint.kStroke_Style);b.setStrokeWidth(w);b.setStrokeJoin(sk.Paint.kRound_Join);b.setStrokeCap(sk.Paint.kRound_Cap)
 if blur:b.setMaskFilter(sk.MaskFilter.MakeBlur(sk.BlurStyle.kNormal_BlurStyle,blur))
 if mode:b.setBlendMode(mode)
 return b
def make(*args):
 p=sk.Path();i=0;n=len(args);op=0
 while i<n:
  a=args[i]
  if isinstance(a,str):
   i+=1
   if a=='Z':p.close();continue
   op={'C':3,'Q':2,'L':1,'M':0}[a]
   continue
  if op==3:p.cubicTo(*tr(a,args[i+1]),*tr(args[i+2],args[i+3]),*tr(args[i+4],args[i+5]));i+=6
  elif op==2:p.quadTo(*tr(a,args[i+1]),*tr(args[i+2],args[i+3]));i+=4
  elif op==0:p.moveTo(*tr(a,args[i+1]));op=1;i+=2
  else:p.lineTo(*tr(a,args[i+1]));i+=2
 return p
def draw(c,p,w=0,blur=0,mode=None):
 cv.drawPath(p,paint(c,w,blur,mode))
 return p
def f(c,*args,**kw):return draw(c,make(*args),**kw)
def l(c,w,*args,**kw):return draw(c,make(*args),w,**kw)
def e(c,x,y,rx,ry=None,w=0,blur=0,mode=None):
 x,y=tr(x,y)
 if ry is None:ry=rx
 cv.drawOval(sk.Rect.MakeXYWH(x-rx,y-ry,rx*2,ry*2),paint(c,w,blur,mode))
def rect(c,x,y,a,b):
 cv.drawRect(sk.Rect.MakeLTRB(x,y,a,b),paint(c))
def clip(p):
 save();cv.clipPath(p,doAntiAlias=True)
def img(im,x=0,y=0,s=1,alpha=1,mode=None,flt=None):
 pt=sk.Paint(Alphaf=alpha)
 if mode:pt.setBlendMode(mode)
 if flt:pt.setImageFilter(flt)
 cv.drawImageRect(im,sk.Rect.MakeXYWH(x,y,s*im.width(),s*im.height()),sk.SamplingOptions(sk.FilterMode.kLinear),pt)
def glint(x,y,r,a=1,angle=0,c='fffedf'):
 go(*tr(x,y),r,r*a,angle)
 p=sk.Path()
 p.moveTo(0,-1);p.quadTo(.05,-.04,1,0);p.quadTo(.05,.04,0,1);p.quadTo(-.05,.04,-1,0);p.quadTo(-.05,-.04,0,-1)
 draw(c,p)
 back()
def mix(a,b,t):return a+(b-a)*t
def clamp(a):return max(0.,min(1.,a))
def smooth(x):
 x=clamp(x)
 return x*x*(3-2*x)
def s(t,a,b):return smooth((t-a)/(b-a))
def key(t,*keys):
 for ((a,x),(b,y)) in zip(keys,keys[1:]):
  if t<b:return mix(x,y,s(t,a,b))
 return keys[-1][1]
def pulse(t,a,b,c):return s(t,a,b)*s(t,c,b)
def rgba(c,a):return c[:6]+('%02x'%round(clamp(a)*255))
def dots(c,points,w):
 if points:cv.drawPoints(sk.Canvas.kPoints_PointMode,points,paint(c,w))
def hatch(c,x1,y1,x2,y2,sp,dx,w):
 p=sk.Path()
 for x in range(int(x1-max(0,dx)),int(x2-min(dx,0)),sp):
  p.moveTo(*tr(x,y1));p.lineTo(*tr(x+dx,y2))
 draw(c,p,w)
def raster(im):
 return im.toarray(colorType=sk.ColorType.kBGRA_8888_ColorType)
def fromBGR(im):
 return sk.Image.fromarray(im,colorType=sk.ColorType.kBGRA_8888_ColorType,alphaType=sk.AlphaType.kUnpremul_AlphaType)
