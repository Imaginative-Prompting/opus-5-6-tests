from film import *
import acts4 as d, acts5 as h
SH=[]
def S(*x,**k): SH.append(Shot(*x,**{**dict(mood='bright',bars=0),**k})); return SH[-1]
S('s410',h.lock,.12,1.35,lambda u,t,s: dict(eye=lerp((-3.86,-.90,1.20),(-3.88,-.89,1.19),u),at=(-4.17,-.675,1.092),lens=30,f=4.0,focus=(-4.17,-.66,1.13)),mood='dark',bars=1,lights=[dict(type='area',loc=(-3.55,-1.35,1.55),at=(-4.2,-.66,1.1),power=5,size=.35,color=(.55,.85,1.0)),dict(type='area',loc=(-3.6,-.1,.9),at=(-4.2,-.66,1.1),power=.55,size=.3,color=(1,.10,.04))],note='a key')
op=lambda a,b: (lambda u,w: (1-smooth((u-a-.07*w)/b),74*(1-smooth((u-a-.07*w)/(b*.7)))))
S('s430',d.duel,0,2.75,lambda u,t,s: dict(eye=np.array([-.98,-.28,.27])+hit(t,.96,.007)+hit(t,.875,.006),at=lerp((1.0,.20,.86),(.85,.27,.21),smooth((u-.25)/.75)),lens=34,f=5.6,focus=(.8,.1,.3)),tmap=[(0,.585),(.45,.66),(.85,.86),(2.75,2.18)],mood='open',mix=lambda u: [float(smooth((u-.10)/.35))]*3,blinds=op(.55,.7),bars=lambda u: 1-float(smooth((u-.55)/.45)),fog=lambda t,u: [(x,y,z,r,q*.18*float(1-smooth((u-.2)/1.6))) for x,y,z,r,q in d.HAZE(t,u)],fogcol=(.22,.24,.24),note='plop')
S('s450',h.home,.15,3.5,lambda u,t,s: dict(eye=lerp((-3.72,-1.02,1.52),(-3.60,-1.02,1.50),u/3.5),at=(.45,-.42,.30),lens=22,f=8,focus=(.5,-.6,.3)),note='half the house')
S('s460',h.home,3.45,3.6,lambda u,t,s: dict(eye=lerp((-.32,-.24,.47),(-.24,-.21,.46),u/3.6),at=(.42,.045,.315),lens=66,f=3.5,focus=s.head(t)),note='mrrow')
S('s470',h.reveal,.0,6.2,lambda u,t,s: dict(eye=lerp((1.66,-.12,.29),(1.58,-.11,.29),u/6),at=(-1.3,-.27,.235),lens=43,f=6.3,focus=lerp((.6,.06,.3),(-3.6,-1.07,1.0),ease(u,.5,1.0)) if u<2.4 else lerp((-3.6,-1.07,1.0),(-.3,-.8,.15),ease(u,2.4,2.8))),wild=('bookcase',),note='the owner')          # the fallen bookcase would fill the left of the frame
