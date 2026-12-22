"""The film's shots. Times are action time of the reunion take (perf.py); every shot runs at 24 fps.
warp: list of (screen seconds, action time) - straight pieces between them, eased by a monotone curve."""
import numpy as np, math
class PchipInterpolator:
    """monotone cubic through (x,y); f(s) value, f(s,1) slope"""
    def __init__(o,x,y):
        x,y=np.asarray(x,float),np.asarray(y,float); h=np.diff(x); d=np.diff(y)/h; m=np.zeros(len(x)); m[0],m[-1]=d[0],d[-1]
        for i in range(1,len(x)-1):
            if d[i-1]*d[i]>0: a=2*h[i]+h[i-1]; b=h[i]+2*h[i-1]; m[i]=(a+b)/(a/d[i-1]+b/d[i])
        o.x,o.y,o.m=x,y,m
    def __call__(o,s,nu=0):
        i=int(np.clip(np.searchsorted(o.x,s,side='right')-1,0,len(o.x)-2)); h=o.x[i+1]-o.x[i]; t=(s-o.x[i])/h; y0,y1,a,b=o.y[i],o.y[i+1],o.m[i]*h,o.m[i+1]*h
        if nu: return ((6*t*t-6*t)*y0+(3*t*t-4*t+1)*a+(-6*t*t+6*t)*y1+(3*t*t-2*t)*b)/h
        return (2*t**3-3*t*t+1)*y0+(t**3-2*t*t+t)*a+(-2*t**3+3*t*t)*y1+(t**3-t*t)*b
FPS=24
def S(**k): return k
# cam: keys (screen s, position m, target m, lens mm); f: f-stop; foc: focus point name or m
SHOTS=dict(
 S01=S(dur=6.0,warp=[(0,0.3),(6,3.1)],who='P',light='pre',cam='paper',pcam=[(0,(-.045,-.075,.290),(.006,.020),60),(6,(.030,-.050,.640),(.004,-.004),60)],f=9,foc='paper'),
 S02=S(dur=5.0,warp=[(0,0.2),(5,2.6)],who='P',light='pre',cam=[(0,(9.0,-14.2,1.9),(-1.6,2.0,2.15),24),(5,(8.1,-13.0,1.9),(-1.6,2.0,2.05),24)],f=8,foc=(0,-.7,1.4)),
 S03=S(dur=3.0,warp=[(0,0),(3,1)],who='',board=1,light='pre',cam=[(0,(4.7,1.0,2.2),(6.50,10.3,4.03),70),(3,(4.75,1.45,2.25),(6.52,10.3,4.03),70)],f=4,foc=(6.5,10.28,4.0)),
 S04=S(dur=6.0,warp=[(0,0.7),(6,3.80)],who='P',light='pre',cam=[(0,(.62,1.75,1.53),(-.03,-.70,1.475),70),(6,(.50,1.45,1.54),(-.03,-.70,1.50),72)],f=3.4,foc='papa'),
 S05=S(dur=4.5,warp=[(0,0.9),(4.5,3.0)],who='P',light='pre2',cam=[(0,(.55,-7.6,1.25),(.0,6,1.70),32),(4.5,(.42,-7.0,1.25),(.0,6,1.70),32)],f=5.6,foc=(0,-.7,1.3)),
 S06=S(dur=3.4,warp=[(0,-0.6),(3.4,1.5)],who='N',light='pre2',cam=[(0,(-.62,5.95,.42),(.02,10.6,1.18),35),(3.4,(-.55,5.70,.45),(.02,9.6,1.12),35)],f=4,foc='nora',doors=[(0,0),(.12,0),(1.15,1),(9,1)],shift=(0,3.1,0)),
 S07=S(dur=4.6,warp=[(0,1.55),(1.9,3.45),(4.6,5.0)],who='N',light='dawn',cam=[(0,(.85,1.7,1.50),(-.06,5.2,1.30),70),(4.6,(.70,1.55,1.50),(-.03,4.0,1.42),70)],f=3.2,foc='nora',doors=[(0,1),(1.2,1),(2.8,0),(9,0)]),
 S08=S(dur=4.2,warp=[(0,3.75),(4.2,6.95)],who='P',light='dawn',cam=[(0,(.12,2.85,1.52),(.0,-.5,1.395),70),(1.7,(.10,2.55,1.50),(.0,-.5,1.385),84),(4.2,(.06,2.38,1.50),(.0,-.5,1.415),89)],f=2.8,foc=[(0,'paper'),(2.35,'paper'),(3.0,'papa'),(9,'papa')]),
 S09=S(dur=4.6,warp=[(0,4.55),(4.6,7.25)],who='N',light='dawn',cam=[(0,(.32,2.95,1.53),(.0,3.97,1.505),75),(4.6,(.25,3.08,1.53),(.0,3.97,1.51),78)],f=3.4,foc='nora'),
 S10=S(dur=3.2,warp=[(0,5.15),(3.2,7.5)],who='P',light='dawn',cam=[(0,(-.42,.40,1.62),(-.015,-.76,1.605),75),(3.2,(-.36,.26,1.62),(-.01,-.76,1.61),78)],f=3.4,foc='papa'),
 S11=S(dur=1.6,warp=[(0,6.65),(1.6,7.75)],who='N',light='dawn',cam=[(0,(-1.45,3.15,.72),(-.27,4.15,.62),45),(1.6,(-1.40,3.10,.62),(-.27,4.2,.42),45)],f=2.8,foc=(-.27,4.15,.7)),
 S12=S(dur=1.9,warp=[(0,7.42),(1.9,8.95)],who='N',light='sun',cam='run',f=2.8,foc='nora'),
 S13=S(dur=1.5,warp=[(0,7.95),(1.5,9.15)],who='PN',light='sun',cam=[(0,(1.55,-2.05,.30),(-.05,-.1,.62),38),(1.5,(1.5,-1.95,.30),(-.02,0,.72),38)],f=2.8,foc='papa'),
 S14=S(dur=4.8,warp=[(0,8.86),(.36,9.22),(3.0,9.98),(4.8,11.0)],who='PN',light='sun',cam=[(0,(3.85,-.15,1.34),(0,.02,1.18),46),(1.3,(3.78,-.27,1.35),(0,.02,1.19),46),(4.8,(3.0,-1.35,1.45),(0,.0,1.25),46)],f=2.8,foc=(0.18,0,1.4)),
 S15=S(dur=3.6,warp=[(0,9.72),(3.6,12.1)],who='PN',light='sun',cam=[(0,(.56,-2.08,1.61),(.04,-.1,1.34),50),(3.6,(.47,-1.82,1.58),(.045,-.1,1.35),53)],f=3.2,foc=(.05,-.32,1.35)),
 S16=S(dur=4.6,warp=[(0,10.75),(4.6,13.9)],who='PN',light='sun',cam=[(0,(.74,-1.12,1.62),(.120,.0,1.505),92),(4.6,(.66,-1.06,1.60),(.115,.0,1.512),96)],f=3.4,foc='noraface'),
 S17=S(dur=3.6,warp=[(0,10.05),(3.6,12.3)],who='PN',light='sun',cam=[(0,(.95,1.75,1.58),(-.02,.12,1.30),62),(3.6,(.80,1.62,1.58),(-.02,.12,1.34),64)],f=2.8,foc=(.02,.30,1.34)),
 S18=S(dur=4.6,warp=[(0,12.1),(4.6,15.4)],who='PN',light='sun',cam=[(0,(-.74,1.10,1.47),(-.085,-.03,1.487),82),(4.6,(-.66,1.04,1.45),(-.085,-.03,1.487),86)],f=3.4,foc='papaface'),
 S19=S(dur=3.4,warp=[(0,14.65),(3.4,17.3)],who='PN',light='sun',cam=[(0,(2.02,1.50,.33),(.34,.24,.20),42),(3.4,(1.92,1.46,.31),(.38,.26,.15),42)],f=3.2,foc=[(0,(.05,.20,.15)),(1.1,(.05,.20,.15)),(2.0,'floor'),(9,'floor')]),
 S20=S(dur=7.0,warp=[(0,14.2),(7,20.6)],who='PN',light='gold',cam=[(0,(2.05,-2.55,1.52),(0,0,1.24),38),(3.2,(3.30,-.10,1.48),(0,0,1.22),37),(7,(1.95,2.75,1.56),(0,0,1.24),38)],f=4,foc=(0,0,1.4)),
 S21=S(dur=7.0,warp=[(0,16.6),(7,21.0)],who='PN',light='gold',cam=[(0,(1.98,1.02,.92),(1.13,.585,.02),40),(1.1,(1.99,1.03,.96),(1.12,.58,.03),40),(5.6,(3.12,1.64,2.64),(.47,.235,.665),27.5),(7,(3.20,1.68,2.74),(.47,.235,.665),27)],f=2.8,foc=[(0,'floor'),(2.0,'floor'),(3.8,(.05,0,1.2)),(9,(.05,0,1.2))]),
)
def arc(dur,a0,a1,r0,r1,z0,z1,t0,t1,l0,l1,k):
    """a camera on a curved rail round the pair: angle (degrees), distance, height, aim height, lens; k = how much of the speed is eased at both ends (the rest is even), so it never stalls on the way"""
    o=[]
    for t in np.linspace(0,dur,int(dur*8)+1): u=t/dur; e=(1-k)*u+k*u*u*(3-2*u); g=math.radians(a0+(a1-a0)*e); r=r0+(r1-r0)*e; m=lambda x,y:x+(y-x)*e; o.append((float(t),(r*math.cos(g),r*math.sin(g),m(z0,z1)),(0.,.02*(1-e),m(t0,t1)),m(l0,l1)))
    return o
SHOTS['S14'].update(cam=arc(4.8,-2.2,-25.5,3.85,3.28,1.34,1.45,1.18,1.25,46,46,.80),smooth=False)          # settles on them for the impact, then drifts round behind his shoulder: both heads stay in view
SHOTS['S20'].update(cam=arc(7.0,-51,56,3.28,3.32,1.52,1.56,1.23,1.24,37.5,38,.45),smooth=False)          # half way round them: he disappears behind her and comes back
# soft film lights per shot: position, aim, size, watts, colour. Cool/neutral before dawn, warm with the sun
CK=(.80,.90,1.0); NK=(1.0,.95,.88); WK=(1.0,.80,.58); GK=(1.0,.72,.44)
KEY=dict(S01=[((-.75,.60,1.78),(0,-.38,1.27),.45,11,NK),((1.2,.7,1.7),(0,-.38,1.27),.9,3,CK)],S04=[((-1.7,.9,2.35),(0,-.7,1.5),.9,46,CK),((1.5,-2.2,2.1),(0,-.7,1.6),.6,16,NK)],S06=[((-1.7,6.7,2.1),(0,9.4,1.45),1.0,36,NK)],S07=[((-1.6,3.2,2.2),(0,4.5,1.45),.9,40,WK),((1.3,6.2,2.2),(0,4.4,1.5),.6,9,CK)],S08=[((-1.9,.9,2.0),(0,-.7,1.4),1.1,44,WK),((1.4,-2.0,2.2),(0,-.7,1.6),.6,12,CK)],
 S09=[((-1.25,2.9,1.95),(0,3.95,1.5),.8,34,WK),((1.0,5.2,2.1),(0,3.95,1.55),.5,2.2,CK)],S10=[((-1.35,.35,1.95),(0,-.75,1.6),.8,34,WK),((1.0,-2.0,2.2),(0,-.75,1.65),.5,12,CK)],S14=[((3.0,1.9,2.4),(0,0,1.3),1.6,60,NK)],S15=[((1.7,-2.0,2.3),(0,-.2,1.2),1.1,34,NK)],S16=[((1.6,-.2,1.9),(.13,.02,1.47),.7,16,NK)],S17=[((1.8,1.6,2.3),(0,.1,1.3),1.0,30,NK)],S18=[((-.2,1.9,2.0),(-.1,0,1.5),.7,12,WK)],S19=[((2.7,1.0,1.7),(.15,.2,.25),1.2,26,NK)],S20=[((3.2,-1.2,2.6),(0,0,1.2),1.8,55,NK)],S21=[((2.6,-.6,2.0),(0,0,1.0),1.6,40,NK)])
for _n,_k in KEY.items(): SHOTS[_n]['key']=_k
ORDER=[f'S{i:02d}' for i in range(1,22)]
LIGHT=dict(pre=dict(dawn=.10,sun=0.0,lamps=1.0),pre2=dict(dawn=.22,sun=0.0,lamps=.82),dawn=dict(dawn=.62,sun=.35,lamps=.62),sun=dict(dawn=.92,sun=1.0,lamps=.42),gold=dict(dawn=1.0,sun=1.25,lamps=.34))
def nframes(n): return int(round(SHOTS[n]['dur']*FPS))
def action(n,i):
    """action time at frame i (may run a little outside the shot)"""
    w=SHOTS[n]['warp']; x=np.array([a for a,_ in w],float); y=np.array([b for _,b in w],float); s=i/FPS
    if len(x)==2: return float(y[0]+(y[1]-y[0])*(s-x[0])/(x[1]-x[0]))
    f=PchipInterpolator(x,y); 
    if s<x[0]: return float(y[0]+f(x[0],1)*(s-x[0]))
    if s>x[-1]: return float(y[-1]+f(x[-1],1)*(s-x[-1]))
    return float(f(s))
def ease(keys,s,smooth=True):
    """interpolate tuples along keys (time, value...)"""
    if s<=keys[0][0]: return [np.asarray(v,float) for v in keys[0][1:]]
    for a,b in zip(keys[:-1],keys[1:]):
        if s<=b[0]:
            u=(s-a[0])/(b[0]-a[0]); u=u*u*(3-2*u) if smooth and len(keys)>2 else u; return [np.asarray(p,float)*(1-u)+np.asarray(q,float)*u for p,q in zip(a[1:],b[1:])]
    return [np.asarray(v,float) for v in keys[-1][1:]]
def tweak(n,i,d):
    """small corrections to one baked frame: the falling case is pushed a hand's width away from her leg"""
    if n=='S11' and 'caseT' in d: u=min(1,max(0,(i-7)/7)); d['caseT']=np.asarray(d['caseT'])+np.array([-.115*u*u*(3-2*u),0,0],np.float32)
    return d
def sleeve_k(n):
    """see lib/sleeve.py"""
    return .60 if n in ('S11','S12','S13','S14') else .12
