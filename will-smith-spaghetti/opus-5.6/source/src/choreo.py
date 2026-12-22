# Master action, story time T in seconds.  World = head space at rest (mm, x his left, y up, z towards the table/camera).
import numpy as np, math
FPS=24
TABLE_Y=-478.; PLATE=np.array([0.,TABLE_Y,322.]); 
SHO={-1:np.array([-192.,-226.,-100.]),1:np.array([192.,-226.,-100.])}; UPPER,FORE=318.,268.
def norm(v): v=np.asarray(v,float); return v/max(np.linalg.norm(v),1e-9)
def ease(x): x=np.clip(x,0,1); return x*x*x*(x*(6*x-15)+10)
def rx(a): c,s=math.cos(a),math.sin(a); return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a): c,s=math.cos(a),math.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a): c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
class Tr:
    # keyframed track: list of (t, value[, tension]); Hermite with monotone-ish tangents, flat at holds
    def __init__(s,*k):
        s.t=np.array([q[0] for q in k],float); s.v=np.array([np.atleast_1d(q[1]) for q in k],float); n=len(k); m=np.zeros_like(s.v); dt=np.diff(s.t)[:,None]; d=np.diff(s.v,axis=0)/np.maximum(dt,1e-6)
        for i in range(1,n-1):
            a,b=d[i-1],d[i]; same=(a*b>0); h0,h1=dt[i-1],dt[i]; w1,w2=2*h1+h0,h1+2*h0
            with np.errstate(divide='ignore',invalid='ignore'): m[i]=np.where(same,(w1+w2)/(w1/np.where(same,a,1)+w2/np.where(same,b,1)),0.)
        s.m=m
    def __call__(s,t):
        t=float(np.clip(t,s.t[0],s.t[-1])); i=int(np.clip(np.searchsorted(s.t,t,'right')-1,0,len(s.t)-2)); h=s.t[i+1]-s.t[i]; u=(t-s.t[i])/h if h>0 else 0; u2,u3=u*u,u*u*u; v=(2*u3-3*u2+1)*s.v[i]+(u3-2*u2+u)*h*s.m[i]+(-2*u3+3*u2)*s.v[i+1]+(u3-u2)*h*s.m[i+1]; return v if v.size>1 else float(v[0])
def wob(t,seed,f=.5,oct=3):
    r=np.random.default_rng(seed); return sum(math.sin(2*math.pi*f*(1.7**k)*t+r.uniform(0,6.28))*.6**k for k in range(oct))/1.96
# ------------------------------------------------------------------ fork
# tip point P (between the tine tips), axis d (handle -> tips), roll about the axis
BITE_T=10.75; GRAB=11.02; OUT=11.75
P_=Tr((-2.,(-60,-330,300)),(0.,(-34,-395,320)),(.75,(-3,-463,326)),(1.4,(0,-464.5,324)),(4.1,(1,-458,322)),(4.5,(1,-456,321)),(5.6,(0,-372,314)),(6.8,(-4,-190,276)),(7.5,(4,-140,236)),(8.9,(4,-128,224)),(9.6,(5,-117,200)),(10.4,(2,-98,92)),(10.75,(4,-93.5,22)),(11.02,(4,-92,18)),(11.38,(-22,-96,58)),(11.75,(-74,-116,104)),(12.6,(-116,-205,170)),(13.6,(-126,-262,205)),(16.,(-128,-292,220)),(26.8,(-128,-292,222)),(27.7,(-60,-350,300)),(28.5,(-14,-420,326)),(29.1,(-4,-462,326)),(33.,(0,-460,324)))
D_=Tr((-2.,(.52,-.80,.14)),(0.,(.42,-.88,.20)),(4.5,(.38,-.91,.17)),(5.6,(.50,-.85,.06)),(6.6,(.74,-.62,-.18)),(7.6,(.88,-.32,-.34)),(9.4,(.86,-.22,-.46)),(10.4,(.74,-.02,-.68)),(10.8,(.70,.02,-.71)),(11.4,(.72,.03,-.69)),(12.,(.78,-.12,-.60)),(13.6,(.80,-.38,-.45)),(26.8,(.80,-.40,-.42)),(28.2,(.56,-.80,.02)),(29.,(.40,-.90,.16)),(33.,(.38,-.91,.17)))
TURNS=5.0
def roll(t): 
    # twirl: gathers speed, eases out, ends with the bowl of the fork up
    u=np.clip((t-.95)/(4.25-.95),0,1); tw=TURNS*(u-.10*math.sin(2*math.pi*u)/math.pi*1.) ; extra=.10*ease((t-7.3)/1.6); u2=np.clip((t-29.2)/3.,0,1); return 2*math.pi*(tw+TURNS*0+extra*0+3*u2)
def fork(t):
    p=np.array(P_(t)); d=norm(D_(t)); p=p+np.array([wob(t,1,.35),wob(t,2,.4),wob(t,3,.3)])*np.array([.9,.7,.9])*(1. if t>4.4 else .4)
    # roll 0: concave side faces up/back towards him when the fork is level
    up=np.array([0,1.,0.]) if abs(d[1])<.6 else np.array([0,0.,1.]); k=np.clip((abs(d[1])-.55)/.35,0,1); up=norm(np.array([0,1.,0])*(1-k)+np.array([0,0,1.])*k); x=norm(np.cross(up,-d)); y=np.cross(-d,x); R=np.stack([x,y,-d],1); r=roll(t); return p,R@rz(r),R   # columns: side, concave normal, towards the handle
# ------------------------------------------------------------------ head pose: pitch(+down), yaw(+his left), roll, offset
HP=Tr((-2,(6,-2,0,0,0,0)),(0,(17,-1,.5,0,-4,6)),(4.4,(19,-1,.5,0,-5,8)),(6.3,(9,-1,0,0,0,2)),(7.2,(5,-2,-1,0,2,0)),(8.4,(4,-3,-1.5,0,2,2)),(9.4,(3,-2,-1,0,0,6)),(10.35,(5,-1,0,0,-6,26)),(10.75,(7,0,0,0,-9,34)),(11.05,(6,0,0,0,-8,33)),(11.7,(3,1,.5,0,-3,18)),(12.4,(8,0,0,0,-4,14)),(13.25,(1,0,0,0,1,7)),(13.8,(0,0,0,0,0,5)),(15.2,(-1,2,2,0,0,4)),(16.6,(-6,3,3.5,0,1,0)),(18.2,(-4,-3,-3,0,1,0)),(19.4,(1,-1,-1,0,0,2)),(20.3,(0,0,0,0,0,4)),(21.1,(20,2,1,0,-5,8)),(23.2,(21,2,1,0,-5,8)),(24.1,(1,0,0,0,0,4)),(25.0,(0,1,4,0,3,2)),(25.9,(1,-1,2,0,2,3)),(26.8,(3,-3,-1,0,0,4)),(28.2,(15,-1,0,0,-4,8)),(33,(18,-1,0,0,-5,8)))
CHEW0,CHEW1=14.15,19.0; DOT_T=13.58
def chewphase(t): return (t-CHEW0)*1.45
def chew(t):
    # jaw path of a real chew: opens with a side drift, closes through the food.  returns opening (0..1), side (-1..1), envelope
    if t<CHEW0 or t>CHEW1+.5: return 0.,0.,0.
    e=ease((t-CHEW0)/.35)*(1-ease((t-CHEW1+.2)/.6)); p=chewphase(t)%1.; o=math.sin(math.pi*min(p/.62,1.))**1.3 if p<.62 else 0.; o*=.8+.2*math.sin(chewphase(t)*1.9); s=math.sin(2*math.pi*p-.6)*(1 if int(chewphase(t))%5<3 else -1); return o*e,s*e*o**.5,e
def headpose(t):
    h=np.array(HP(t)); o,s,e=chew(t); h[0]+=1.1*wob(t,11,.22)+1.3*o; h[1]+=1.6*wob(t,12,.17)+.8*s; h[2]+=.8*wob(t,13,.19)+.6*s; h[3]+=1.5*wob(t,14,.12); h[4]+=1.2*wob(t,15,.25)-.5*o; h[5]+=1.5*wob(t,16,.15); return h
PIV=np.array([0,-92.,-88.])
def head_rot(t): h=headpose(t); return ry(math.radians(h[1]))@rx(math.radians(h[0]))@rz(math.radians(h[2]))
def neck_xf(t):
    # returns function: head-space mm -> world, neck blends between the body and the head
    h=headpose(t); off=h[3:]; a=[math.radians(x) for x in h[:3]]
    def rot(k): return ry(a[1]*k)@rx(a[0]*k)@rz(a[2]*k)
    KS=np.linspace(0,1,13); RS=np.stack([rot(k) for k in KS])
    def f(V,rigid=False):
        V=np.asarray(V,float)
        if rigid: return (V-PIV)@rot(1.).T+PIV+off
        # weight: 1 above the jaw line, 0 at the collar; the line is tilted (jaw in front, hairline behind)
        lv=V[:,1]+.42*(V[:,2]+60); w=np.clip((lv+205)/(205-112),0,1); w=w*w*(3-2*w); 
        i=np.clip((w*12).astype(int),0,11); u=(w*12-i)[:,None]; q=V-PIV; q[:,0]*=1+.10*np.clip((-108-V[:,1])/55,0,1)**1.5; A=np.einsum('nij,nj->ni',RS[i],q); Bb=np.einsum('nij,nj->ni',RS[i+1],q); return A*(1-u)+Bb*u+PIV+off*w[:,None]
    return f
# ------------------------------------------------------------------ face controls and gaze (world look-at targets)
def tr(*k): return Tr(*[(a,b) for a,b in k])
FC=dict(
 relax=tr((-2,.8),(6.2,.95),(7.0,.35),(8.6,.3),(10.4,.5),(11.4,.5),(12.3,.2),(13.5,.1),(14.2,.6),(20,.7),(24.0,.3),(26,.6),(33,.8)),
 close=tr((-2,.7),(6.5,.7),(7.2,.65),(8.8,.75),(9.6,.35),(10.1,0),(10.95,0),(11.08,1.),(13.4,1.),(13.6,1.1),(20.,1.),(24.6,.8),(25.4,.2),(26.6,.3),(27.5,.6),(33,.7)),
 press=tr((-2,.0),(11.0,0),(11.12,.45),(11.7,.55),(12.2,.35),(13.35,.3),(13.7,.8),(14.2,.35),(19.2,.4),(19.7,.7),(20.3,.2),(24,.5),(24.6,.3),(25.2,0),(33,0)),
 pucker=tr((-2,0),(9.6,0),(11.0,.05),(11.2,.45),(11.7,.55),(12.3,.75),(12.6,.95),(13.3,1.0),(13.5,.5),(13.9,.15),(14.4,.1),(20,.08),(24,.0),(33,0)),
 jaw=tr((-2,.5),(6.7,.5),(7.3,1.5),(8.6,1.2),(9.55,3.),(10.1,13),(10.42,25.),(10.72,26.),(10.88,21),(11.05,8.),(11.3,5.),(11.8,4.),(12.4,4.5),(13.3,4.8),(13.7,3.),(14.15,3.2),(19.0,3.2),(19.5,1.5),(20.4,1.),(24.8,1.),(25.5,3.4),(26.4,2.),(27.5,.8),(33,.8)),
 upraise=tr((-2,0),(9.9,.0),(10.42,1.1),(10.75,1.15),(10.95,.5),(11.1,.05),(33,0)),
 lowdrop=tr((-2,0),(9.9,.0),(10.42,.4),(10.75,.35),(11.05,0),(33,0)),
 smile=tr((-2,.10),(4.4,.14),(6.6,.16),(7.6,.34),(8.7,.30),(9.8,.08),(10.4,0),(13.4,0),(14.4,.05),(15.6,.22),(16.8,.42),(18.4,.40),(19.3,.18),(20.2,.12),(21,.05),(23.3,.0),(24.2,.0),(24.8,.35),(25.4,1.04),(26.3,.93),(27.2,.45),(28.4,.3),(33,.2)),
 part=tr((-2,.0),(6.8,.05),(7.6,.12),(8.7,.12),(9.6,.35),(14,.0),(24.7,.1),(25.4,.9),(26.4,.8),(27.3,.2),(33,.1)),
 squint=tr((-2,.1),(6.8,.1),(7.6,.25),(9.6,.1),(10.4,.35),(11.1,.45),(11.8,.1),(12.8,.35),(13.3,.6),(13.6,.1),(15,.2),(16.4,.65),(18.4,.6),(19.4,.25),(21,.1),(24,.1),(25.4,.6),(26.6,.5),(28,.2),(33,.1)),
 browin=tr((-2,0),(4.4,.05),(6.6,.25),(7.5,.55),(8.8,.35),(10.4,.55),(11.1,.2),(11.8,.45),(12.5,.5),(13.3,.1),(13.62,.95),(14.1,.8),(14.7,.1),(16.4,.45),(17.4,.75),(18.6,.5),(19.6,.2),(20.6,.1),(21.2,.35),(23.2,.35),(24.1,.8),(24.7,.75),(25.3,.9),(26.2,.4),(27.2,.15),(33,.05)),
 browout=tr((-2,0),(4.4,.05),(6.6,.3),(7.5,.55),(8.8,.3),(10.4,.5),(11.1,.15),(11.8,.3),(13.3,.05),(13.62,.9),(14.1,.75),(14.7,.05),(16.4,.1),(18.6,.1),(20.6,.1),(24.1,.45),(24.7,.5),(25.3,.95),(26.2,.4),(27.2,.1),(33,.05)),
 furrow=tr((-2,.15),(4.4,.2),(6.8,.05),(8.6,.05),(10.4,.05),(12.5,.15),(13.2,.55),(13.6,0),(14.6,.1),(15.6,.3),(16.8,.55),(18.2,.4),(19.4,.1),(21.2,.25),(23.2,.3),(24.2,.05),(33,.1)),
 flare=tr((-2,0),(7.4,.0),(7.8,.55),(8.5,.1),(10.4,.4),(11.2,.1),(12.5,.2),(13.3,-.2),(13.8,.1),(16.2,.55),(17.2,.1),(18.,.5),(18.8,.1),(33,0)),
 hold=tr((-2,0),(10.98,0),(11.10,4.6),(12.45,4.4),(12.9,3.6),(13.2,2.4),(13.42,1.6),(13.62,.8),(13.76,0),(33,0)),
 sneer=tr((-2,0),(13.0,.0),(13.3,.25),(13.6,0),(16.4,.12),(18.4,.1),(19.4,0),(33,0)),
 cornerdown=tr((-2,.1),(14.,.1),(16.2,.25),(17.,.45),(18.2,.3),(19.2,.1),(23.6,.3),(24.4,.45),(24.9,0),(33,0)),
 swallow=tr((-2,0),(19.42,0),(19.66,1.),(19.9,.8),(20.25,0),(33,0)),
 bulge=tr((-2,0),(10.95,0),(11.1,.55),(12.4,.6),(13.4,1.0),(14.2,1.05),(16.,.9),(18.,.6),(19.2,.25),(19.6,0),(33,0)),
 widen=tr((-2,0),(6.9,.1),(7.5,.28),(8.8,.12),(9.8,.15),(11.6,.25),(12.3,.45),(12.8,.1),(13.5,.5),(13.62,.72),(14.0,.6),(14.5,.1),(20,0),(24,.35),(24.7,.3),(25.3,.1),(33,0)))
# voluntary lid closing + blinks
LID=tr((-2,0),(15.55,0),(16.05,1.),(18.35,1.),(18.75,0),(33,0)); BLINKS=(-1.2,3.1,6.35,9.25,11.62,14.32,19.95,21.6,23.75,26.55,28.9)
def blink(t):
    b=LID(t)
    for k in BLINKS:
        d=t-k; b=max(b,ease(d/.075) if 0<=d<.075 else (1. if .075<=d<.11 else (1-ease((d-.11)/.17) if .11<=d<.28 else 0.)))
    return b
CAM_EYE=np.array([30.,-6.,900.])
def G_(*k): return Tr(*k)
LOOK=[(-2,'plate'),(5.0,'plate'),(5.15,'fork'),(9.6,'fork'),(11.55,'fork2'),(11.68,'strand'),(12.95,'strand'),(13.45,'cam'),(14.6,'cam'),(14.75,'far'),(19.8,'far'),(20.0,'cam'),(20.55,'cam'),(20.7,'dot'),(23.35,'dot'),(23.5,'cam'),(24.75,'cam'),(24.85,'side'),(25.35,'side'),(25.45,'cam'),(26.95,'cam'),(27.05,'plate'),(33,'plate')]
def target(name,t):
    if name=='plate': return PLATE+[0,30,0]
    if name=='fork': return np.array(P_(min(t,9.9)))+[0,6,0]
    if name=='fork2': return np.array([-24,-112,170.])
    if name=='strand': return np.array([4,-165,150.])
    if name=='cam':
        import shots as sh   # straight into the lens of whichever shot is running
        s=next((q for q in reversed(sh.SHOTS) if q['cam'] is not None and not q.get('ext') and q['T0']<=t<=q['T1']),None); return CAM_EYE if s is None else np.array(s['cam'](t),float)
    if name=='far': return np.array([-160,20,900.])
    if name=='dot': return np.array([30,-240,40.])
    if name=='side': return np.array([-420,60,700.])
def gaze(t):
    # saccades: hold a target, jump in ~50 ms, plus tiny drift
    ts=[k[0] for k in LOOK]; i=int(np.clip(np.searchsorted(ts,t,'right')-1,0,len(ts)-2)); a,b=target(LOOK[i][1],t),target(LOOK[i+1][1],t); u=ease((t-ts[i])/max(ts[i+1]-ts[i],1e-6)) if LOOK[i][1]!=LOOK[i+1][1] else 0.; tg=a*(1-u)+b*u; h=headpose(t); R=head_rot(t); q=(tg-PIV-h[3:])@R+PIV; out=[]
    k=math.floor(t*2.3); r=np.random.default_rng(1000+k); mi=r.normal(0,.007,2)
    for s in(1,-1): e=q-np.array([33.8*s,-3.2,-6.9]); y=math.atan2(e[0],e[2]); p=math.atan2(e[1],math.hypot(e[0],e[2])); out.append((float(np.clip(y,-.55,.55))+mi[0],float(np.clip(p,-.52,.4))+mi[1]))
    return tuple(out)
GRIN=Tr((-2,0.),(24.85,0.),(25.4,.75),(26.2,.62),(27.1,.15),(27.6,0.),(33,0.))
def grin(t): return GRIN(t)
def controls(t):
    c={k:f(t) for k,f in FC.items()}; o,s,e=chew(t); bl=c.pop('bulge')
    if e>0: c['jaw']=c['jaw']+8.2*o; c['jawside']=4.2*s; c['press']+=.35*e*(1-o); c['close']=max(c['close'],1.02+.80*o); c['smileL']=c['smile']+.10*s*e; c['smileR']=c['smile']-.10*s*e; c['pucker']+=.10*e*o
    side=1 if t<16.2 else -1; k=ease((t-16.0)/.5); L=(1-k) if t<17.6 else ease((t-17.6)/.4)*.7; c['bulgeL']=bl*(.25+.75*L)*(1-.30*o); c['bulgeR']=bl*(.30+.70*(1-L))*(1-.30*o)
    c['seal']=Tr((-2,0.),(10.98,0.),(11.10,1.),(24.75,1.),(25.05,0.),(33,0.))(t); cl_=e*(1-o)**2*.9; c['clenchL']=cl_*(.45+.55*L); c['clenchR']=cl_*(.45+.55*(1-L)); c['blink']=blink(t); c['wide']=.12*e*(1-o)+grin(t); g=grin(t); c['smileL']=c.get('smileL',c['smile'])+.16*g; c['smileR']=c.get('smileR',c['smile'])-.10*g; return c
# ------------------------------------------------------------------ arms: hand solved around the fork (pencil grip), elbow by two-bone IK
# hand frame (right hand): x radial (thumb side), y distal, z palmar; origin at the wrist
GRIP=128.; PINCH_H=np.array([30.,94.,46.]); AXIS_H=norm([.10,.74,.66])
def ik(S,W,pole,a=UPPER,b=FORE):
    d=W-S; L=np.linalg.norm(d); L2=min(L,(a+b)*.995); u=d/L; c=(a*a+L2*L2-b*b)/(2*a*L2); h=math.sqrt(max(1-c*c,0))*a; q=norm(pole-(pole@u)*u); return S+u*(c*a)+q*h
def shrug(t): return Tr((-2,0.),(24.5,0.),(25.05,1.),(25.6,.9),(26.2,0.),(33,0.))(t)
def breath(t): return .5-.5*math.cos(2*math.pi*(t+.4)/3.9)
def shoulder(t,side): S=SHO[side].copy(); S[1]+=16*shrug(t)+1.6*breath(t); S[0]-=side*4*shrug(t); return S
POLE_R=norm([-.93,-.30,-.18])
def _hand_at(t,phi):
    p,Rf,R0=fork(t); d=-R0[:,2]; h=np.array([0,1.,0]); a=norm(np.cross(d,h) if abs(d[1])<.95 else np.cross(d,[0,0,1.])); b=np.cross(d,a); ax=AXIS_H; ha=norm(np.cross(ax,[0,0,1.])); hb=np.cross(ax,ha); M=np.stack([ax,ha,hb],1); c,s_=math.cos(phi),math.sin(phi); Wd=np.stack([d,a*c+b*s_,-a*s_+b*c],1); R=Wd@M.T; return p-d*GRIP-R@PINCH_H,R
_H=None
def _solve():
    # roll of the hand about the fork, chosen so the hand continues the forearm; smoothed in time
    ts=np.arange(-2.,33.01,1/8.); ph=np.linspace(-math.pi,math.pi,91)[:-1]; C=np.zeros((len(ts),len(ph))); ax=AXIS_H; ha=norm(np.cross(ax,[0,0,1.])); hb=np.cross(ax,ha); M=np.stack([ax,ha,hb],1); c,s_=np.cos(ph),np.sin(ph); a,b=UPPER,FORE; aim=norm([.35,-.75,-.35])
    for i,t in enumerate(ts):
        S=shoulder(t,-1); p,_,R0=fork(t); d=-R0[:,2]; u=norm(np.cross(d,[0,1.,0]) if abs(d[1])<.95 else np.cross(d,[0,0,1.])); v=np.cross(d,u); Wd=np.stack([np.tile(d,(len(ph),1)),np.outer(c,u)+np.outer(s_,v),-np.outer(s_,u)+np.outer(c,v)],2); R=Wd@M.T; W=p-d*GRIP-R@PINCH_H
        q=W-S; L=np.linalg.norm(q,axis=1); L2=np.minimum(L,(a+b)*.995); n=q/L[:,None]; k=(a*a+L2*L2-b*b)/(2*a*L2); h=np.sqrt(np.maximum(1-k*k,0))*a; g=POLE_R-(n@POLE_R)[:,None]*n; g/=np.linalg.norm(g,axis=1,keepdims=True); E=S+n*(k*a)[:,None]+g*h[:,None]; f=W-E; f/=np.linalg.norm(f,axis=1,keepdims=True)
        wb=np.arccos(np.clip((f*R[:,:,1]).sum(1),-1,1)); C[i]=1.6*(wb/1.2)**2+.10*(1-R[:,:,2]@aim)+2.*(L>a+b-8)+np.maximum(0,(TABLE_Y+30-W[:,1])/20.)
    # viterbi for a continuous choice
    n=len(ph); D=np.minimum(np.abs(ph[:,None]-ph[None]),2*math.pi-np.abs(ph[:,None]-ph[None])); T=C[0].copy(); bk=[]
    for i in range(1,len(ts)): M=T[:,None]+4.*D**2*6; k=M.argmin(0); bk.append(k); T=M[k,np.arange(n)]+C[i]
    q=[int(T.argmin())]
    for k in bk[::-1]: q.append(int(k[q[-1]]))
    f=np.unwrap(ph[np.array(q[::-1])]); g=np.exp(-.5*(np.arange(-10,11)/3.)**2); g/=g.sum(); f=np.convolve(np.pad(f,10,'edge'),g,'valid'); return ts,f,C.min(1)
def hand(t):
    global _H
    if _H is None:
        import os
        k='work/hand_roll.npz'
        if os.path.exists(k) and os.path.getmtime(k)>os.path.getmtime(__file__): d=np.load(k); _H=(d['t'],d['f'])
        else: a,b,c=_solve(); np.savez(k,t=a,f=b,c=c); _H=(a,b)
    return _hand_at(t,float(np.interp(t,*_H)))
def arm(t,side):
    S=shoulder(t,side)
    if side<0: W,R=hand(t); E=ik(S,W,POLE_R)
    else:
        W=np.array([238.,TABLE_Y+25,200.]); E=ik(S,W,np.array([.80,-.50,-.25])); d=norm([-.42,.215,.88]); z=np.array([.10,-1.,.20]); z=norm(z-(z@d)*d); R=np.stack([np.cross(d,z),d,z],1)   # left hand: mirrored rest hand, palm on the cloth
    return S,E,W,R
if __name__=='__main__':
    for t in(0,2,4.5,6,7.5,9.5,10.4,10.75,11.35,11.75,13,20,28.5):
        p,R,_=fork(t); S,E,W,Rh=arm(t,-1); fa=norm(W-E); print('T%5.2f tip'%t,p.round(0),'d',(-R[:,2]).round(2),'wrist',W.round(0),'elbow',E.round(0),'reach %.0f'%np.linalg.norm(W-S),'wristbend %.0f'%np.degrees(math.acos(np.clip(fa@Rh[:,1],-1,1))),'palm',Rh[:,2].round(2),'head',headpose(t).round(0)[:3],'gaze',np.round(gaze(t)[0],2))
