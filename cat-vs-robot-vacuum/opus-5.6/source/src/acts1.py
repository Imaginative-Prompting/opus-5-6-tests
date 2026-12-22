"""Act 1: the nap, the dock, first contact. World units: cat in cm, robot in metres."""
import numpy as np
from functools import lru_cache
from film import Act, smooth, smoother, keyf
from poses import *
from catmotion import Path, walk_body, gallop_body, apply_small
import vacrig as vr
R1=.0475
def bot(T,x,y,yaw,**k): b=vr.Bot(T); b.keys(x=x,y=y,yaw=yaw,led=1,red=0,lens=0,seam=0,eye=0,**k); return b
def humming(b,a=0,e=1e9,amt=1.0):
    w=((b.t>a)&(b.t<e)).astype(float); b.spin('rol',[(0,0),(a,0),(a+.4,-900*amt),(min(e,b.T),-900*amt)]); b.spin('sid',[(0,0),(a,0),(a+.4,520*amt),(min(e,b.T),520*amt)]); b.spin('tur',[(0,0),(a,0),(a+.5,760),(min(e,b.T),760)]); b.c['z']=b.c['z']+w*.0004*np.sin(2*np.pi*31*b.t); return b
SEAT=45.2; NX,NY,NYAW=-74.,170.,-30.
@lru_cache(None)
def nap():
    """asleep on the sofa; the dock chimes; one ear, one eye, then the head comes up and follows the robot"""
    A=Act('nap',24); k=Actor(24); at=dict(x=NX,y=NY,yaw=NYAW,z0=SEAT); S,H=PO['sleep'],PO['sphinx']
    k.put(0,S,**at); k.put(10.9,S,**at); k.put(11.75,mod(H,lidu=.72,lidl=.75,pupil=.12,npitch=8),**at); k.put(12.4,mod(H,lidu=.9,lidl=.85,pupil=.2),**at); k.put(24,mod(H,lidu=.92,lidl=.88,pupil=.45),**at)
    k.done(); t=k.t
    k.c['breath']=.55+.55*np.sin(2*np.pi*.42*t); k.c['z']+=.18*np.sin(2*np.pi*.42*t)
    # the chime at 9.0: near ear flicks, swivels; the near eye opens first
    k.key('earL',[(0,18),(8.98,18),(9.10,-22),(9.24,24),(9.38,-14),(9.9,-10),(10.5,-16),(11.2,-8),(24,-6)],sm=.008); k.key('earR',[(0,18),(9.55,18),(9.70,-12),(10.9,-4),(24,-6)],sm=.008)
    for n,v in (('lidu',.92),('lidl',.88)): k.c[n+'L']=keyf([(0,0),(9.95,0),(10.12,.18),(10.3,.14),(10.75,.62 if n=='lidu' else .5),(11.5,.72),(12.2,v),(16.0,v),(16.06,0),(16.16,v),(24,v)],t); k.c[n+'R']=keyf([(0,0),(10.85,0),(11.25,.6),(12.2,v),(16.0,v),(16.06,0),(16.16,v),(24,v)],t)
    k.key('pupil',[(0,.1),(10.3,.10),(11.6,.12),(13,.32),(24,.5)]); k.key('wh',[(0,-8),(9.0,-8),(9.2,4),(12,8),(24,12)]); k.key('ttip',[(0,0),(12.8,0),(13.1,60),(13.5,-20),(14.2,50),(14.8,0),(24,0)],sm=.03)
    b=dock().bot; rx=lambda q: np.array([np.interp(q-12.4,b.t,b.c['x']),np.interp(q-12.4,b.t,b.c['y']),.05])*100
    k.gaze(lambda q: trundle_xy(q-12.4),12.5,24,fi=.5,lag=.10,pmin=-46); k.key('hroll',[(0,10),(10.9,10),(12,0),(17.35,0),(17.75,-24),(18.6,-24),(19.0,0),(24,0)]); A.cat=k
    b2=vr.Bot(24); tr=trundle().bot; 
    for n in b2.c: b2.c[n]=np.interp(b2.t-12.4,tr.t,tr.c[n])
    A.bot=b2; return A
def trundle_xy(q): b=trundle().bot; return np.array([np.interp(q,b.t,b.c['x']),np.interp(q,b.t,b.c['y']),.06])*100
@lru_cache(None)
def dock():
    """wakes, blinks, rolls out past the camera"""
    A=Act('dock',7); b=bot(7,2.36,-2.315,90); b.key('led',[(0,.0),(.5,.0),(.75,1.4),(1.1,.25),(1.45,1.4),(1.8,.6),(2.1,1),(7,1)],sm=.03); b.key('press',0); S=keyf([(0,0),(2.35,0),(2.6,.012),(2.72,.006),(3.2,.10),(6.2,1.55),(7,1.9)],b.t); b.c['y']=-2.315+S; b.key('pitch',[(0,0),(2.35,0),(2.5,1.2),(2.8,-.6),(3.2,0),(7,0)]); b.c['yaw']=90+keyf([(0,0),(3.6,0),(6.5,16),(7,18)],b.t); humming(b,2.2); b.wheels(); A.bot=b; return A
@lru_cache(None)
def trundle():
    """crosses the room, bonks the coffee table leg, thinks, turns, goes on"""
    A=Act('trundle',12); b=vr.Bot(12); b.keys(led=1,red=0,lens=0); from catmotion import Path as Pt
    p=Pt([(2.3,-1.0),(1.5,-.72),(.6,-.42),(-.10,-.06),(-.245,.022)]); L=p.L; S=keyf([(0,0),(4.6,L),(4.75,L-.004),(5.35,L-.006),(6.0,L-.15),(12,L-.15)],b.t); b.drive(p,S); ang=b.c['yaw'][int(6.0*120)]; b.c['yaw']=np.where(b.t<6.0,b.c['yaw'],ang); sp=keyf([(0,0),(6.05,0),(6.5,44),(6.72,40),(6.95,46),(7.7,150),(12,150)],b.t); b.c['yaw']=b.c['yaw']+sp
    e=np.radians(ang+150); go=np.where(b.t>7.8,(b.t-7.8)*.27,0); go=np.maximum(0,go-.03*(1-np.exp(-np.maximum(0,b.t-7.8)/.2))); b.c['x']+=go*np.cos(e); b.c['y']+=go*np.sin(e); b.key('pitch',[(0,0),(4.6,0),(4.68,-2.2),(4.8,.8),(4.95,0),(12,0)],sm=.006); humming(b); b.wheels(); A.bot=b; return A
@lru_cache(None)
def descend():
    """off the sofa, front paws first, then flat to the floor and forward"""
    A=Act('descend',4.2,None); k=Actor(4.2); ya=-68; x0,y0=-42.,170.; fw=np.array([np.cos(np.radians(ya)),np.sin(np.radians(ya))]); at=lambda d,z0=SEAT: dict(x=x0+fw[0]*d,y=y0+fw[1]*d,yaw=ya,z0=z0)
    k.put(0,mod(PO['crouch'],z=12.5,npitch=-10,hpitch=-24,F=(2,0,0),H=(6,.6,0),pupil=.5),**at(0)); k.put(.55,mod(PO['crouch'],z=13,pitch=-8,npitch=-20,hpitch=-30,F=(2,0,0),H=(6,.6,0),pupil=.5),**at(1.5))
    c=[(.85,8,13.5,-24,18),(1.10,22,12,-40,8),(1.30,38,4,-46,-4),(1.42,48,-8,-44,4),(1.58,60,-17,-30,30),(1.76,70,-24,-14,44),(1.95,77,-30,-2,40)]
    for t,d,z,p,a in c: k.put(t,mod(PO['reach'],z=z,pitch=p,arch=a,npitch=np.interp(t,[.85,1.4,2.2],[-4,26,4]),hpitch=np.interp(t,[.85,1.4,2.2],[-38,-26,-10]),tup=np.interp(t,[.85,1.5,2.2],[0,58,-10]),pupil=.5),feet=False,**at(d))
    k.put(2.2,mod(PO['crouch'],z=12.2,npitch=-4,hpitch=-8,pupil=.55),feet=False,**at(81,0)); k.put(3.1,mod(PO['crouch'],z=11.4,npitch=-4,hpitch=-4,pupil=.6),feet=False,**at(83,0)); k.put(4.2,mod(PO['crouch'],z=11.2,npitch=-3,hpitch=-3,pupil=.6),feet=False,**at(84,0))
    k.c['floor'][:]=0
    for l in ('LF','RF'):
        K=k.fk[l]; s=1 if l=='LF' else -1; side=np.array([-fw[1],fw[0]])*s; o=.05 if l=='RF' else 0; q=lambda d,z,lat=3.2: np.r_[np.array([x0,y0])+fw*d+side*lat,z]
        e=26.5; K.append(dict(t=.62+o,p=q(e+1.5,SEAT+GZ),yaw=ya,air=False,o={})); K.append(dict(t=.80+o,p=q(e+9,SEAT+3.5),yaw=ya,air=True,o=dict(fold=24))); K.append(dict(t=1.02+o,p=q(e+17,SEAT-14),yaw=ya,air=True,o=dict(fold=6))); K.append(dict(t=1.24+o,p=q(e+34,12),yaw=ya,air=True,o=dict(fold=-6,toe=-10))); K.append(dict(t=1.40+o,p=q(e+43+(3 if s<0 else 0),GZ),yaw=ya,air=False,o={}))
        if s>0: K+=[dict(t=1.60,p=q(e+43,GZ),yaw=ya,air=False,o={}),dict(t=1.86,p=q(e+66,GZ),yaw=ya,air=False,o={},t0=1.61),dict(t=2.38,p=q(e+66,GZ),yaw=ya,air=False,o={}),dict(t=2.62,p=q(e+80,GZ),yaw=ya,air=False,o={},t0=2.40),dict(t=4.2,p=q(e+80,GZ),yaw=ya,air=False,o={})]
        else: K+=[dict(t=1.69,p=q(e+46,GZ),yaw=ya,air=False,o={}),dict(t=1.98,p=q(e+75,GZ),yaw=ya,air=False,o={},t0=1.70),dict(t=4.2,p=q(e+75,GZ),yaw=ya,air=False,o={})]
    for l in ('LH','RH'):
        K=k.fk[l]; s=1 if l=='LH' else -1; side=np.array([-fw[1],fw[0]])*s; o=.04 if l=='RH' else 0; q=lambda d,z,lat=3.4: np.r_[np.array([x0,y0])+fw*d+side*lat,z]
        K.append(dict(t=1.12+o,p=q(5,SEAT+GZ),yaw=ya,air=False,o=dict(mt=30))); K.append(dict(t=1.27+o,p=q(17,SEAT+2),yaw=ya,air=True,o=dict(mt=50,toe=30))); K.append(dict(t=1.46+o,p=q(40,33),yaw=ya,air=True,o=dict(mt=10,toe=20))); K.append(dict(t=1.66+o,p=q(66,14),yaw=ya,air=True,o=dict(mt=-24))); K.append(dict(t=1.84+o,p=q(80+(3 if s<0 else 0),GZ),yaw=ya,air=False,o={})); K.append(dict(t=4.2,p=q(80+(3 if s<0 else 0),GZ),yaw=ya,air=False,o={}))
    k.done(); k.key('tup',[(0,-14),(.55,-12),(.95,8),(1.45,48),(1.75,46),(2.15,26),(2.7,2),(3.3,-10),(4.2,-14)],sm=.05); k.key('tcurl',[(0,0),(.8,-14),(1.4,-20),(1.9,-22),(2.6,-10),(3.4,6),(4.2,4)],sm=.05); k.key('earL',[(0,-6),(1.3,14),(2.2,-8),(4.2,-10)]); k.key('earR',[(0,-6),(1.3,14),(2.2,-8),(4.2,-10)]); k.gaze(lambda q: np.array([90.,-60,6]),1.9,9,fi=.5); A.cat=k      # the tail counterbalances the drop, then sinks slowly
    b=bot(4.2,.55,-.70,0); b.c['x']=.55+.10*b.t; humming(b); b.wheels(); A.bot=b; return A
@lru_cache(None)
def stalk():
    """red light, green light. The robot rolls east and pauses; the cat only moves while it moves"""
    T=8.2; A=Act('stalk',T); b=bot(T,-.05,-.72,0); v=keyf([(0,.26),(1.75,.26),(1.95,0),(3.35,0),(3.6,.27),(5.35,.27),(5.5,0),(T,0)],b.t); b.c['x']=-.05+np.cumsum(v)*b.dt; b.key('yaw',[(0,0),(2.3,0),(2.5,14),(2.7,12),(2.95,-10),(3.2,0),(T,0)],sm=.01); humming(b); b.c['rol']=b.c['rol']; b.wheels(); b.key('led',[(0,1),(1.9,1),(2.0,.4),(3.3,.4),(3.45,1),(5.4,1),(5.5,.4),(T,.4)]); A.bot=b
    k=Actor(T); k.tailf=(4.2,1.7); t=k.t; vc=keyf([(0,30),(1.95,30),(2.18,0),(3.62,0),(3.9,40),(5.45,42),(5.72,0),(T,0)],t); S=np.cumsum(vc)*k.dt; f=np.maximum(vc/34.0,.0)
    k.headlock=.9; k.keys(z=15.0,arch=16,pitch=-3,npitch=-13,hpitch=-2,tup=-16,tcurl=8,lidu=1,lidl=.95,pupil=.72,wh=12,earL=-10,earR=-10); w=np.clip(vc/20,0,1)
    k.c['z']+=-.9*keyf([(0,0),(2.1,0),(2.4,1),(3.5,1),(3.9,.3),(5.6,.3),(5.9,1.6),(T,1.8)],t); k.wob('tscurl',46,.55,3); k.key('ttip',[(0,10),(2.4,10),(2.6,70),(2.85,-30),(3.1,60),(3.4,0),(5.8,0),(6.1,80),(6.4,-20),(6.8,70),(7.3,0),(T,0)])
    k.follow(Path([(-120,-72),(-60,-71),(80,-70),(200,-72)]),S+24); Ph=np.cumsum(f)*k.dt; k.gait(0,T,'stalk',np.maximum(f,1e-3),lift=1.15,phase=.36)
    # the forepaw that was in the air when the robot stopped stays there
    A.cat=k; freeze(k,2.12,3.68); freeze(k,5.66,T+.2); k.gaze(lambda q: np.array([np.interp(q,b.t,b.c['x'])*100,-72,7.]),0,T+9,fi=.01); return A
def freeze(k,a,b,leg=None,h=5.4):
    """hold a paw up through a pause: whichever forepaw is in flight, or the given one"""
    for l in ((leg,) if leg else ('LF','RF')):
        K=sorted(k.legs[l],key=lambda q:q['t']); air=[q for q in K if q['plant']==0 and a-.30<q['t']<a+.10]
        if not air and leg is None: continue
        prev=[q for q in K if q['t']<=a and q['plant']==1]; nxt=[q for q in K if q['t']>=b-.02 and q['plant']==1]; p0=prev[-1]; p1=nxt[0] if nxt else None; mid=(p0['p']*.35+(p1['p'] if p1 else p0['p']+np.array([14.,0,0]))*.65); k.legs[l]=[q for q in K if not (p0['t']<q['t']<(p1['t'] if p1 else 1e9))]; up=mid+np.array([0,0,h])
        kw=dict(yaw=p0['yaw'],fold=58,toe=18,slift=-.5); k.knot(l,a-.04,up+[0,0,.6],flow=False,**kw); k.knot(l,(a+b)/2,up+[0,0,.1],flow=False,**kw); k.knot(l,b-.06,up,flow=False,**kw)
        if p1: k.knot(l,min(b+.10,p1['t']-.02),p1['p']+[0,0,1.4],flow=True,yaw=p1['yaw'],fold=8)
        return k
    return k
RX,RY=1.20,-.72           # where the robot stands from here on
@lru_cache(None)
def contact():
    """the cat faces it across the shell: sniff, recoil at a beep, tap, tap-tap-tap, then the button"""
    T=13.; A=Act('contact',T); b=bot(T,RX,RY,48); b.key('led',[(0,.7),(2.85,.7),(2.9,2.0),(3.1,.7),(8.9,.7),(9.35,.7),(9.42,1.8),(9.55,.9),(10.6,.0),(T,0)],sm=.015); b.key('press',[(0,0),(8.95,0),(9.32,1),(9.7,1),(9.95,0),(T,0)]); b.spin('tur',[(0,300),(9.4,300),(10.8,0),(T,0)]); b.key('pitch',[(0,0),(5.52,0),(5.56,.5),(5.64,0),(9.2,0),(9.32,.5),(9.8,.5),(10,0),(T,0)],sm=.006); A.bot=b
    k=Actor(T); cx,cy=119.,-12.; at=dict(x=cx,y=cy,yaw=-90); SN=PO['sniff']; low=dict(z=16.8,arch=12,pitch=-9)
    k.put(0,mod(SN,npitch=-6,hpitch=-20,pupil=.7,**low),**at); k.put(1.0,mod(SN,npitch=-8,hpitch=-26,pupil=.7,**low),x=cx,y=cy-4,yaw=-90,feet=False); k.put(1.7,mod(SN,npitch=-19,hpitch=-34,pupil=.62,wh=30,**low),x=cx,y=cy-9,yaw=-90,feet=False); k.put(2.8,mod(SN,npitch=-20,hpitch=-35,pupil=.55,wh=32,**low),x=cx,y=cy-9.6,yaw=-90,feet=False)
    k.put(3.02,mod(SN,z=14.5,arch=34,pitch=2,npitch=20,hpitch=-24,pupil=.95,wh=-10,earL=26,earR=26,eflatL=.45,eflatR=.45,tup=-36,puffb=.35,lidu=1,lidl=1),x=cx,y=cy+7,yaw=-90,feet=False); k.put(3.7,mod(SN,z=15,arch=30,pitch=0,npitch=16,hpitch=-26,pupil=.85,wh=0,earL=10,earR=10,eflatL=.15,eflatR=.15,puffb=.25,lidu=1,lidl=1),x=cx,y=cy+6,yaw=-90,feet=False)
    k.put(4.7,mod(SN,npitch=-2,hpitch=-32,pupil=.72,**low),x=cx,y=cy-2,yaw=-90,feet=False)
    TP=mod(SN,z=17.2,arch=10,pitch=-5,npitch=2,hpitch=-38,pupil=.72,wh=14,roll=-3); k.put(5.3,TP,x=cx+.5,y=cy-5,yaw=-90,feet=False); k.put(6.4,mod(TP,npitch=-2),x=cx+.6,y=cy-6,yaw=-90,feet=False); k.put(7.6,mod(TP,npitch=-4,hpitch=-40),x=cx+.6,y=cy-7,yaw=-90,feet=False); k.put(8.6,mod(TP,npitch=0,hpitch=-42,pitch=-7),x=cx+.6,y=cy-9.5,yaw=-90,feet=False); k.put(9.35,mod(TP,npitch=2,hpitch=-42,pitch=-10,z=16.8),x=cx+.6,y=cy-11.5,yaw=-90,feet=False); k.put(10.2,mod(TP,npitch=4,hpitch=-36,pitch=-6,pupil=.5),x=cx+.5,y=cy-9,yaw=-90,feet=False); k.put(11.4,mod(PO['stand'],npitch=8,hpitch=-14,pupil=.35,tup=30,tcurl=-20,lidu=.75,lidl=.75),x=cx,y=cy-4,yaw=-90,feet=False); k.put(T,mod(PO['stand'],npitch=9,hpitch=-8,pupil=.3,tup=44,tcurl=-34,lidu=.7,lidl=.7),x=cx,y=cy-4,yaw=-90,feet=False)
    F=lambda dx,dy,z=GZ: np.array([cx+dx,cy-24.7+dy,z])
    for l,x,y in (('LF',3.6,-3),('LH',3.4,26.6),('RH',-3.4,27.4)): k.fk[l]=[dict(t=0,p=np.array([cx+x,cy+(-24.7+y if l[1]=='F' else y-24.7),GZ]),yaw=-90,air=False,o={}),dict(t=T,p=np.array([cx+x,cy+(-24.7+y if l[1]=='F' else y-24.7),GZ]),yaw=-90,air=False,o={})]
    k.fk['LF']=[dict(t=0,p=F(3.6,-3),yaw=-90,air=False,o={}),dict(t=T,p=F(3.6,-3),yaw=-90,air=False,o={})]
    q=[]; top=9.45; tapp=F(-3.4,-23,top); up=F(-4.2,-14,14.5)
    def pt(t,p,air=True,**o): q.append(dict(t=t,p=np.asarray(p,float),yaw=-90,air=air,o=o))
    rf0=F(-3.6,-1); pt(0,rf0,False); pt(4.75,rf0,False); pt(4.95,F(-3.8,-6,8),fold=66,toe=20); pt(5.2,F(-4,-13,15),fold=60,toe=16); pt(5.42,F(-3.8,-19,14),fold=30,toe=4); pt(5.54,tapp,fold=0,tilt=-14,toe=0); pt(5.60,tapp+[0,0,.1],fold=0,tilt=-14); pt(5.74,up,fold=52,toe=16); pt(6.35,up+[0,-1,1],fold=54,toe=16)
    for t0 in (6.55,6.83,7.11): pt(t0,tapp+[.4,-1,0],fold=0,tilt=-14); pt(t0+.13,tapp+[.2,4,4.6],fold=30,toe=8)
    pt(7.6,up+[1,-3,1.6],fold=50,toe=16); pt(8.25,F(-3,-24,14.5),fold=34,toe=8); pt(8.95,np.array([RX*100+6.0,RY*100+1.0,9.75]),fold=0,tilt=-16); pt(9.32,np.array([RX*100+6.0,RY*100+1.0,9.5]),fold=0,tilt=-20); pt(9.75,np.array([RX*100+6.0,RY*100+1.0,9.5]),fold=0,tilt=-20); pt(10.05,F(-4,-16,15),fold=50,toe=16); pt(10.75,F(-3.8,-6,6),fold=50,toe=16); pt(10.95,F(-3.6,-3),False); pt(T,F(-3.6,-3),False); k.fk['RF']=q
    k.done(); k.key('earL',[(0,-10),(2.88,-10),(2.98,34),(3.8,12),(4.8,-12),(9.4,-12),(9.6,10),(10.4,-6),(T,-4)],sm=.008); k.key('earR',[(0,-10),(2.88,-10),(2.98,34),(3.7,8),(4.8,-12),(9.4,-12),(9.6,12),(10.4,-6),(T,-4)],sm=.008); k.wob('ttip',26,.6,4); A.cat=k; return A
