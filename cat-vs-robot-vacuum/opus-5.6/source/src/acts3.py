"""Act 3: the fight."""
import numpy as np
from functools import lru_cache
from film import Act, smooth, smoother, keyf
from poses import *
from catmotion import Path, walk_body, gallop_body, apply_small
from acts1 import RX, RY
from acts2 import MZ, ticks
import vacrig as vr, phys
from vacrig import LEG, ARM
def monster(T,x,y,yaw,z=MZ-.02,pitch=66,jaw=.45,**k):
    b=vr.Bot(T); b.keys(x=x,y=y,yaw=yaw,z=z,pitch=pitch,lift=1,jaw=jaw,eye=1,red=1,led=0,lens=1,seam=1.1,**k); b.ext(LEG,[(0,1)]); b.ext(ARM,[(0,1)]); b.spin('rol',500); b.spin('sid',400); return b
def feet(b,t=0,spread=1.05):
    for l in LEG: b.foot(l,t,b.neutral(l,t,spread))
    return b
def ready(b,t,s=1.0,curl=30):
    for a,q in (('L',1),('R',-1)): b.hand(a,t,(.16*s,.33*q,-.26),curl=curl)
    return b
def slip(k,off,legs=LEGS,a=0,b=1e9):
    """lets paws skate: off(t) is how far (cm vector) the ground has slipped away under the cat"""
    D=np.array([off(q) for q in k.t]); k.c['x']-=D[:,0]; k.c['y']-=D[:,1]
    for l in legs:
        for q in k.legs[l]:
            if q['space']=='world' and a<=q['t']<=b: d=np.asarray(off(q['t']),float); q['p']=q['p']-np.array([d[0],d[1],0])
    k.trunk(); return k
def run(k,path,S,a,b,f,z=17.0,amt=1.0,phase=0.0,lift=1.0,w=None,**kw):
    """gallop along a path"""
    Ph=np.cumsum(np.broadcast_to(np.asarray(f,float),(k.n,)))*k.dt; ia=int(a*k.hz); Ph=Ph-Ph[min(ia,k.n-1)]+phase; gallop_body(k,Ph,np.ones(k.n) if w is None else w,amt,z); k.trunk(); k.follow(path,S); apply_small(k); k.gait(a,b,'gallop',f,lift=lift,phase=phase,**kw); return k
SX=30.                       # where the first blow lands
@lru_cache(None)
def slam():
    """arm comes down, cat goes straight up. then it slaps the claw, hard, many times"""
    T=4.4; A=Act('slam',T); b=monster(T,.98,RY,186); b.keys(pitch=[(0,64),(.30,54),(.54,84),(.8,82),(2.6,80),(2.95,60),(3.3,64),(T,64)],z=[(0,.48),(.30,.54),(.54,.33),(.8,.34),(2.6,.35),(2.95,.50),(T,.48)],x=[(0,.98),(.30,1.0),(.54,.60),(2.6,.60),(3.0,.86),(T,.90)],jaw=[(0,.45),(.30,.9),(.56,.5),(2.6,.45),(2.8,.8),(T,.6)]); feet(b); [b.step(l,.28+.05*i,.52+.02*i,b.F[l][0][1]+np.array([-.33 if l[0]=='F' else -.20,0,0]),.12) for i,l in enumerate(LEG)]; [b.foot(l,2.62,b.F[l][-1][1]) for l in LEG]; [b.step(l,2.66+.06*i,2.92+.06*i,b.F[l][-1][1]+np.array([.26,0,0]),.08) for i,l in enumerate(('BL','FR','BR','FL'))]; [b.foot(l,T,b.F[l][-1][1]) for l in LEG]
    h=np.array([SX/100-.058,-.79,.052]); b.hand('L',0,(.16,.33,-.26),curl=20); b.hand('L',.30,(.52,.34,.10),curl=6); b.hand('L',.43,(.80,-.72,.60),space='world',curl=0,dir=(-.5,0,-1)); b.hand('L',.54,h,space='world',flow=False,curl=8,dir=(-.12,0,-1)); b.hand('L',2.55,h,space='world',flow=False,curl=10,dir=(-.12,0,-1)); b.hand('L',2.68,h+[.05,.0,.07],space='world',curl=60,dir=(-.3,0,-1)); b.hand('L',3.0,(.20,.36,.02),curl=50); b.hand('L',T,(.16,.34,-.10),curl=20)
    b.hand('R',0,(.16,-.33,-.26),curl=30); b.hand('R',.5,(.05,-.44,-.10),curl=40); b.hand('R',2.6,(.10,-.40,-.20),curl=30); b.hand('R',T,(.16,-.36,-.20),curl=12)
    for t0 in (1.36,1.52,1.68,1.86,2.02,2.18): i=(b.t-t0); b.c['roll']+=np.where(i>0,1.3*np.exp(-i/.05)*np.sin(i*90),0)
    b.key('tur',[(0,0),(1.3,0),(1.5,40),(1.7,-40),(1.9,40),(2.2,-30),(T,0)]); A.bot=b
    k=Actor(T); y0=-79.; ar=mod(PO['arch'],npitch=16,hpitch=12,jaw=4,snarl=.6); k.put(0,ar,x=2,y=y0,yaw=-8); k.put(.36,mod(ar,z=21.5,arch=84,npitch=22,hpitch=20),x=2,y=y0,yaw=-8); k.put(.47,mod(PO['crouch'],z=13,arch=50,npitch=20,hpitch=16,eflatL=.50,eflatR=.50,puff=1,puffb=1,tup=40),x=1,y=y0,yaw=-8,feet=False)
    FL=lambda t,z,x,p,ar_,**q: k.put(t,mod(PO['arch'],z=z,pitch=p,arch=ar_,npitch=0,hpitch=2,jaw=18,tup=80,tcurl=-40,eflatL=.55,eflatR=.55,snarl=.6,**q),x=x,y=y0,yaw=-8,feet=False)
    FL(.60,33,-6,8,70); FL(.74,45,-15,4,64); FL(.88,41,-24,-4,60); FL(.99,29,-31,-8,46); k.put(1.10,mod(PO['defend'],z=13.2,arch=48,npitch=8,hpitch=0,tup=20,jaw=10),x=-34,y=y0,yaw=0,feet=False); k.put(1.27,mod(PO['defend'],z=16,arch=36,npitch=10,hpitch=-16,tup=-10,jaw=6),x=-30,y=y0,yaw=0,feet=False)
    SW=mod(PO['defend'],z=16.5,pitch=20,arch=34,npitch=2,hpitch=-22,tup=-16,jaw=7,eflatL=.48,eflatR=.48); k.put(1.42,SW,x=-16.5,y=y0,yaw=0,feet=False); k.put(2.35,mod(SW,pitch=22),x=-15.5,y=y0,yaw=0,feet=False); k.put(2.62,mod(PO['defend'],z=13,arch=50,npitch=14,hpitch=10,jaw=20),x=-33,y=y0,yaw=0,feet=False); k.put(3.1,mod(PO['defend'],z=12,arch=48,npitch=18,hpitch=16,jaw=26),x=-38,y=y0,yaw=0,feet=False); k.put(T,mod(PO['defend'],z=12,arch=48,npitch=18,hpitch=16,jaw=22),x=-40,y=y0,yaw=0,feet=False)
    G=lambda x,s,lat=3.4: np.array([x,y0+s*lat,GZ]); add=lambda l,t,p,air=True,**o: k.fk[l].append(dict(t=t,p=np.asarray(p,float),yaw=0,air=air,o=o))
    for l in LEGS: k.fk[l]=k.fk[l][:1]
    for l,s in (('LF',1),('RF',-1)):
        p0=k.fk[l][0]['p']; add(l,.46,p0,False); add(l,.58,p0+[-4,s*4,13],fold=40,toe=10); add(l,.74,[-15+22,y0+s*9,38],fold=46,toe=14); add(l,.90,[-24+20,y0+s*7,20],fold=10); add(l,1.02,G(-31+20+(2 if s>0 else 0),s,3.8),False)
    for l,s in (('LH',1),('RH',-1)):
        p0=k.fk[l][0]['p']; add(l,.50,p0,False,mt=30); add(l,.62,p0+[-2,s*3,12],mt=50,toe=30); add(l,.78,[-15-4,y0+s*8,34],mt=20,toe=24); add(l,.94,[-24-2,y0+s*6,16],mt=0); add(l,1.05,G(-31-3,s,4.2),False); add(l,2.50,G(-31-3,s,4.2),False); add(l,2.74+.05*s,G(-31-13,s,4.2),False,t0=2.52+.05*s) if False else k.fk[l].append(dict(t=2.76+.04*s,p=G(-45,s,4.2),yaw=0,air=False,o={},t0=2.56+.04*s)); add(l,T,G(-45,s,4.2),False)
    hx=SX+4.5; c0=np.array([hx-9,y0-2,20.]); hitp=np.array([hx-.6,y0-1.2,8.8]); add('RF',1.24,G(-11,-1),False)
    for i,t0 in enumerate((1.36,1.68,2.02)): add('RF',t0-.10,c0+[0,-3,3],fold=44,toe=16); add('RF',t0,hitp,fold=2,toe=-12); add('RF',t0+.055,hitp+[-1.5,1.5,-3],fold=14)
    add('RF',2.24,c0+[-4,-2,-4],fold=40); add('RF',2.46,G(-9,-1),False); k.fk['RF'].append(dict(t=2.80,p=G(-22,-1,4),yaw=0,air=False,o={},t0=2.62)); add('RF',T,G(-22,-1,4),False)
    add('LF',1.30,G(-9,1,3.8),False)
    for i,t0 in enumerate((1.52,1.86,2.18)): add('LF',t0-.10,c0+[0,6,3],fold=44,toe=16); add('LF',t0,hitp+[0,3.2,.4],fold=2,toe=-12); add('LF',t0+.055,hitp+[-1.5,1.2,-3],fold=14)
    add('LF',2.36,c0+[-6,6,-6],fold=36); add('LF',2.52,G(-8,1,3.8),False); k.fk['LF'].append(dict(t=2.86,p=G(-21,1,4),yaw=0,air=False,o={},t0=2.68)); add('LF',T,G(-21,1,4),False)
    k.done(sm=.012); t=k.t; sw=keyf([(1.26,0),(1.36,-1),(1.52,1),(1.68,-1),(1.86,1),(2.02,-1),(2.18,1),(2.40,0)],t); jab=sum(np.exp(-((t-q-.005)/np.where(t<q,.045,.075))**2) for q in (1.36,1.52,1.68,1.86,2.02,2.18))      # the shoulders roll into every slap
    k.c['roll']+=5.5*sw; k.c['yaw']+=4.5*sw; k.c['pitch']-=2.6*jab; k.c['x']+=1.5*jab; k.trunk()
    k.key('claw',[(0,1)]); k.gaze(lambda q: np.array([np.interp(q,[0,.3,.5,.9,1.10,1.32,2.42,2.7],[110,95,SX,SX,SX,60,60,100]),y0-np.interp(q,[1.1,1.34,2.3,2.6],[0,19,19,0]),np.interp(q,[0,.3,.5,1.10,1.32,2.42,2.7],[48,70,8,8,33,33,55])]),0,99,fi=.01,lag=.05,neck=.4)      # while it slaps the claw it keeps its head up and back, eyes on the face
    A.cat=k; return A
@lru_cache(None)
def scrabble():
    """turns to run; the floor is polished; the legs go long before the cat does"""
    T=2.4; A=Act('scrabble',T); k=Actor(T); k.tailf=(6.5,2.6); t=k.t; k.keys(z=0,arch=0,npitch=-12,hpitch=-15,tup=10,tcurl=-10,eflatL=.51,eflatR=.51,lidu=1,lidl=1,pupil=.83,puffb=.8,puff=.35,claw=1,jaw=3,wh=-14); k.c['z'][:]=19.8
    f=keyf([(0,3.6),(.25,5.2),(1.05,5.4),(1.35,3.7),(T,3.4)],t); vf=f*78; Sf=np.cumsum(vf)*k.dt; va=keyf([(0,0),(.35,10),(.95,32),(1.12,150),(1.4,340),(T,390)],t); Sa=np.cumsum(va)*k.dt; pt=Path([(0,-82),(-60,-86),(-400,-96)]); w=smooth(t/.12)*.4+.6*smooth((t-.9)/.3); run(k,pt,Sf+12,0,T,f,z=15.5,amt=.9,w=np.clip(w,.35,1),lift=.75)
    dr=np.array([-1.,-.03]); slip(k,lambda q: dr*(np.interp(q,t,Sf)-np.interp(q,t,Sa))); k.c['roll']+=5*np.sin(2*np.pi*2.7*t)*(1-smooth((t-.9)/.2)); k.c['yaw']+=9*np.sin(2*np.pi*1.5*t+.4)*(1-smooth((t-.8)/.3)); k.trunk(); A.cat=k
    b=monster(T,.98,-.80,182); b.keys(x=[(0,1.02),(.4,.86),(.8,.70),(1.1,.55),(1.6,.10),(T,-1.5)],pitch=[(0,62),(.34,82),(.5,70),(.80,86),(1.0,70),(1.3,60),(T,58)],z=[(0,.50),(.34,.42),(.55,.48),(.80,.40),(1.1,.47),(T,.46)],jaw=[(0,1),(T,.8)]); b.gait(0,T,3.4,h=.10,spread=1.0)
    for a_,s,t0,x in (('L',1,.36,.50),('R',-1,.82,.30)): b.hand(a_,0,(.3,.35*s,.05),curl=6); b.hand(a_,t0-.14,(.50,.30*s,.12),curl=4); b.hand(a_,t0,(x,-.80-.10*s,.055),space='world',flow=False,curl=6,dir=(-.3,0,-1)); b.hand(a_,t0+.10,(x,-.80-.10*s,.055),space='world',flow=False,curl=12,dir=(-.3,0,-1)); b.hand(a_,t0+.34,(.34,.34*s,.02),curl=16); b.hand(a_,T,(.42,.26*s,-.02),curl=4)
    A.bot=b; return A
@lru_cache(None)
def chase():
    """flat out down the long side of the room"""
    T=2.6; A=Act('chase',T); k=Actor(T); k.tailf=(6.5,2.6); t=k.t; k.keys(npitch=0,hpitch=0,eflatL=.50,eflatR=.50,lidu=1,lidl=1,pupil=.83,puffb=.8,puff=.3,claw=.6,jaw=4,wh=-16,tup=6); f=3.15; S=375*t; run(k,Path([(330,-108),(0,-104),(-200,-100),(-420,-92),(-800,-80)]),S+20,0,T,f,z=16.6,phase=.12); A.cat=k
    b=monster(T,2.6,-1.05,182); p=Path([(4.40,-1.10),(1.0,-1.06),(-1.5,-1.0),(-6.0,-.85)]); b.drive(p,3.72*b.t+.10*np.sin(2*np.pi*1.4*b.t)); b.keys(z=.46,pitch=[(0,56),(.7,60),(1.4,52),(2.1,62),(T,56)],jaw=[(0,.8),(.5,1),(1.1,.6),(1.6,1),(T,.8)]); b.c['z']+=.018*np.sin(2*np.pi*9.2*b.t); b.c['roll']+=5*np.sin(2*np.pi*4.6*b.t); b.gait(0,T,4.6,h=.13,spread=1.12)
    for a_,s,ph in (('L',1,0),('R',-1,.55)):
        for i in range(7): q=ph+i*.55; (b.hand(a_,q,(.30,.40*s,.10),curl=2),b.hand(a_,q+.22,(.62,.16*s,-.10),curl=20),b.hand(a_,q+.33,(.50,.10*s,-.16),curl=80))
    A.bot=b; return A

# ---------------- shared helpers
def quat(R): from scipy.spatial.transform import Rotation as Ro_; return Ro_.from_matrix(R).as_quat()
def base_track(b):
    """the robot's body at 120 Hz, for the solver"""
    from geo import Rx,Ry,Rz; r=np.radians; P=np.stack([b.c['x'],b.c['y'],b.c['z']],1); Q=np.array([quat(Rz(r(y))@Ry(-r(p))@Rx(r(q))) for y,p,q in zip(b.c['yaw'],b.c['pitch'],b.c['roll'])]); return P,Q
def hand_track(b,a): t=np.arange(0,b.T+1e-9,1/60); O=b.solve(t); M=np.array([o[1][vr.IX['palm_'+a]] for o in O]); P=np.array([m[:3,3]+m[:3,2]/max(np.linalg.norm(m[:3,2]),1e-6)*.05 for m in M]); x=np.interp; P=np.stack([x(b.t,t,P[:,j]) for j in range(3)],1); return P,np.tile([0,0,0,1.],(len(P),1))
def botkin(S,b,hands=True):
    P,Q=base_track(b); S.kin('robot',[dict(ball=.15),dict(ball=.10,p=[.09,0,0]),dict(ball=.10,p=[-.09,0,0]),dict(ball=.10,p=[0,.09,0]),dict(ball=.10,p=[0,-.09,0])],P,Q)
    if hands: [S.kin('claw'+a,[dict(ball=.05)],*hand_track(b,a)) for a in ARM]
    return S
def fly(k,t,pose,x,y,yaw,hz,feet=True,**o): p=PO[pose] if isinstance(pose,str) else pose; k.put(t,p,x=x,y=y,yaw=yaw,z0=hz-p['c'].get('z',19.8),feet=feet,floor=-999,**o); return k
def swipe(b,a,t0,A,B,wind=.16,cut=.10,out=.22,space='world',curl=(4,14)):
    """raise, slash from A to B, carry through"""
    A,B=np.asarray(A,float),np.asarray(B,float); b.hand(a,t0-wind,A+(A-B)*.35+[0,0,.16],space=space,curl=0); b.hand(a,t0,A,space=space,curl=curl[0]); b.hand(a,t0+cut,B,space=space,curl=curl[1]); b.hand(a,t0+cut+out,B+(B-A)*.35+[0,0,.05],space=space,curl=30); return b
rgi=lambda s: np.random.default_rng(s)
@lru_cache(None)
def table():
    """under the coffee table; the table does not survive"""
    T=2.2; A=Act('table',T,phys.fresh()); k=Actor(T); k.tailf=(6.5,2.6); t=k.t; k.keys(npitch=0,hpitch=0,eflatL=.54,eflatR=.54,lidu=1,lidl=1,pupil=.83,puffb=.9,puff=.3,claw=.6,jaw=5,wh=-16,tup=-12); f=3.15; run(k,Path([(-330,30),(-200,38),(0,40),(60,46),(130,66),(330,90)]),355*t+70,0,T,f,z=14.8,phase=.30,amt=.82); A.cat=k
    b=monster(T,-2.6,.38,0,z=.52); b.keys(x=[(0,-2.95),(.30,-1.95),(.50,-1.42),(.9,-1.36),(1.4,-1.25),(T,-.75)],z=[(0,.50),(.30,.66),(.50,.60),(.62,.52),(1.0,.50),(T,.50)],pitch=[(0,58),(.30,40),(.50,86),(.7,84),(1.1,66),(T,62)],jaw=[(0,.7),(.3,1),(.55,.6),(1.2,1),(T,.8)]); b.gait(0,T,3.2,h=.12,spread=1.35)
    for a_,s in (('L',1),('R',-1)): b.hand(a_,0,(.25,.34*s,.05),curl=10); b.hand(a_,.28,(.40,.26*s,.26),curl=0); b.hand(a_,.42,(-1.10,.38+.17*s,1.02),space='world',curl=0); b.hand(a_,.50,(-.98,.38+.14*s,.36),space='world',curl=20,flow=False,dir=(.1,0,-1)); b.hand(a_,.57,(-.95,.38+.13*s,.12),space='world',curl=30,dir=(.1,0,-1)); b.hand(a_,.95,(-.93,.38+.15*s,.14),space='world',curl=30,dir=(.1,0,-1)); b.hand(a_,1.3,(.25,.36*s,.0),curl=20); b.hand(a_,T,(.35,.32*s,-.05),curl=4)
    A.bot=b; S=phys.Sim(A.state,T); S.room(skip=('coffee',)); S.item('coffee',mass=8,burst=.9); S.brk.append(dict(t=.505,name='coffee',boost=2.2))
    for n in ('plantC','mugC'): S.item(n,brk=60,burst=.8,t0=.60)
    for n in ('mag0','mag1'): S.item(n)
    r=rgi(4)
    for n,v in dict(plantC=(1.6,.5,2.9),mugC=(1.2,-1.2,3.4),mag0=(-.2,.9,2.6),mag1=(.7,-.8,3.0)).items(): S.imp.append(dict(t=.51,name=n,v=list(v),w=(r.normal(0,9,3)).tolist()))
    D,PM=phys.pieces()
    for n in PM:
        if PM[n]['item']=='coffee': c=np.array(PM[n]['c']); S.imp.append(dict(t=.515,name=n,v=[1.3+1.9*c[0]+r.normal(0,.4),2.6*c[1]+r.normal(0,.5),1.5+r.uniform(0,2.0)],w=r.normal(0,6,3).tolist()))
    botkin(S,b); A.sim=S.run('table'); return A
CT=72.
@lru_cache(None)
def cred():
    """the length of the credenza, at speed. nothing stays on it"""
    T=2.8; A=Act('cred',T,table().end()); k=Actor(T); k.tailf=(6.5,2.6); t=k.t; k.keys(npitch=0,hpitch=0,eflatL=.54,eflatR=.54,lidu=1,lidl=1,pupil=.83,puffb=1,puff=.35,claw=.8,jaw=8,wh=-16,tup=10); k.c['z'][:]=19.8+CT; v=290.; x0=-215.; te=(62-x0)/v; k.c['floor'][:]=np.where(t<te,CT,0); f=2.9; run(k,Path([(-420,-246),(-215,-245),(60,-243),(120,-230),(420,-150)]),v*t+205,0,T,f,z=16.4,phase=.18,lift=1.0); d=np.maximum(t-te+.12,0); k.c['z']+=np.where(d>0,185*d-.5*981*d*d,0).clip(-CT,60); k.c['floor'][t>te-.1]=-999; k.trunk(); A.cat=k; cx=lambda q: (x0+v*q)/100
    b=monster(T,-2.4,-1.60,-38,z=.55); b.keys(x=[(q,cx(q)-.50+.05*np.sin(q*9)) for q in np.arange(0,1.3,.1)]+[(1.5,.75),(T,.95)],y=[(0,-1.60),(.5,-1.55),(1.0,-1.58),(T,-1.5)],yaw=[(0,-42),(.5,-50),(1.1,-46),(1.7,-60),(T,-62)],z=.55,pitch=[(0,72),(.35,80),(.6,70),(.85,82),(1.2,72),(T,72)],jaw=[(0,.7),(.4,1),(.8,.6),(1.1,1),(T,.6)]); b.gait(0,1.5,3.6,h=.12,spread=1.1)
    b.hand('L',0,(.35,.30,.0),curl=6); b.hand('R',0,(.35,-.30,.0),curl=6); I=[]
    for i,q in enumerate((.18,.42,.66,.90)): a_='RL'[i%2]; X=cx(q); swipe(b,a_,q,(X-.42,-2.30,1.05),(X-.10,-2.18,.80)); 
    b.hand('L',1.5,(.30,.36,.0),curl=10); b.hand('R',1.5,(.30,-.36,.0),curl=10); b.hand('L',T,(.20,.36,-.15),curl=20); b.hand('R',T,(.20,-.36,-.15),curl=20); A.bot=b
    S=phys.Sim(A.state,T,seed=11); S.room(skip=('coffee',)); r=rgi(9); m=phys.house()[1]
    V=dict(vaseTall=((.5,2.3,.6),(-3.2,.6,0)),frameA=((1.8,1.9,1.6),None),candle1=((1.4,2.4,1.9),None),candle2=((2.2,1.4,2.2),None),lampT=((1.5,2.2,1.1),(-4,2,1)),flat0=((.9,1.5,.7),None),flat1=((1.3,2.0,1.3),None),flat2=((1.9,1.6,1.8),None),bowl=((1.7,2.5,2.3),(5,3,9)),cactus=((1.6,2.0,2.4),(4,-6,2)),globe=((2.4,1.5,1.5),(3,8,2)),frameB=((2.0,2.0,1.9),None),jarB=((2.3,1.7,2.0),(6,4,3)))
    for n,(v_,w_) in V.items():
        q=(m[n]['loc'][0]-.10-x0/100)/(v/100); q=max(.02,q+(.05 if n=='vaseTall' else 0)); S.item(n,brk=95,burst=.9,t0=q+.12); S.imp.append(dict(t=q,name=n,v=list(v_),w=list(w_) if w_ else r.normal(0,8,3).tolist()))
    S.pieces(); botkin(S,b); A.sim=S.run('cred'); return A
