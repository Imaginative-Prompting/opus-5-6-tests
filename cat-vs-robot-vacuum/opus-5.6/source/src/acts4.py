"""Act 3 continued: gravity as a weapon, the bookcase, the rodeo, the island, the fog, the duel."""
import numpy as np
from functools import lru_cache
from film import Act, smooth, smoother, keyf
from poses import *
import vacrig as vr, phys, acts3
from vacrig import LEG, ARM
from acts3 import monster, feet, fly, swipe, botkin, base_track, quat, run, slip
from catmotion import Path, walk_body, gallop_body, apply_small, gaussian_filter1d
from geo import Rx,Ry,Rz
rgi=np.random.default_rng; Ro=phys.Ro
ST=195.; PH=np.radians(50); PU=np.array([np.cos(PH),np.sin(PH),0.]); V0=np.array([1.38,-2.395,1.95]); TOFF=4.62
def pushd(t): return np.interp(t,[0,2.15,2.55,3.45,3.72,4.30,TOFF],[0,0,.055,.055,.105,.105,.185])
@lru_cache(None)
def shelf():
    """it looks everywhere except up"""
    T=7.6; A=Act('shelf',T,acts3.cred().end()); st=dict(A.state); q0=st['topVase'][1]
    b=monster(T,1.15,-1.45,-70); hits=[(5.28,1.0),(6.26,.7),(6.42,.6),(6.84,.7)]
    b.keys(x=[(0,1.0),(.7,1.10),(1.5,1.14),(2.1,1.50),(TOFF,1.54),(5.28,1.55),(5.53,1.58),(T,1.56)],y=[(0,-1.38),(1.5,-1.45),(2.1,-1.80),(TOFF,-1.88),(5.28,-1.90),(5.48,-1.74),(6.05,-1.82),(T,-1.80)],yaw=[(0,-30),(.35,-28),(.65,-118),(.95,-122),(1.25,-60),(1.5,-66),(2.0,-90),(T,-91)],z=[(0,.50),(1.4,.48),(1.75,.56),(2.1,.55),(TOFF,.55),(5.27,.50),(5.39,.38),(5.88,.52),(6.22,.52),(T,.48)],pitch=[(0,66),(.3,60),(.65,64),(1.0,58),(1.48,64),(1.80,112),(2.2,124),(4.4,126),(4.95,132),(5.27,132),(5.40,90),(5.80,116),(6.22,122),(T,104)],roll=[(0,0),(.4,8),(.9,-8),(1.4,0),(1.62,14),(2.2,0),(5.27,0),(5.39,-12),(5.88,2),(T,0)],jaw=[(0,.35),(1.4,.3),(1.8,.12),(3.7,.12),(4.5,.25),(4.8,1),(5.27,1),(5.38,.1),(5.88,.4),(T,.7)])
    for q,a in hits[1:]:
        i=b.t-q; w=np.where(i>0,np.exp(-i/.09),0); b.c['pitch']-=22*a*w*np.sin(np.clip(i*18,0,3.1)); b.c['z']-=.05*a*w*np.sin(np.clip(i*18,0,3.1)); b.c['roll']+=10*a*w*np.sin(i*30)*(1 if a>.65 else -1)
    fl=(b.t>5.28)&(b.t<5.93); b.c['eye'][fl]=np.clip(.25+.75*np.sign(np.sin(b.t[fl]*47)*np.sin(b.t[fl]*31+1)),.05,1); b.c['tur']+=np.cumsum(np.interp(b.t,[0,.2,1.45,1.5,T],[0,900,900,0,0]))*b.dt
    feet(b); L=[('FR',.10,.34,0),('BL',.30,.55,0),('FL',.52,.76,0),('BR',.72,.96,0)]
    for l,a,e,_ in L: b.step(l,a,e,b.neutral(l,.75,1.05),.07)
    for i,l in enumerate(('FR','BL','FL','BR')): b.step(l,1.55+.10*i,1.80+.10*i,b.neutral(l,2.3,1.05),.09)
    for i,l in enumerate(('BL','BR')): b.step(l,5.30+.10*i,5.48+.10*i,b.neutral(l,5.5,1.05),.05)
    [b.foot(l,T,b.F[l][-1][1]) for l in LEG]
    b.hand('L',0,(.20,.36,-.20),curl=20); b.hand('L',1.4,(.16,.36,-.24),curl=26); b.hand('L',2.2,(.10,.36,-.20),curl=30); b.hand('L',TOFF,(.10,.36,-.20),curl=30); b.hand('L',4.86,(.26,.22,-.42),curl=0); b.hand('L',5.27,(.26,.18,-.40),curl=0); b.hand('L',5.50,(.05,.46,-.10),curl=10); b.hand('L',6.0,(.30,.20,-.26),curl=0); b.hand('L',T,(.28,.20,-.24),curl=10)
    b.hand('R',0,(.20,-.36,-.20),curl=20); b.hand('R',1.4,(.16,-.36,-.24),curl=26); b.hand('R',2.3,(.12,-.36,-.20),curl=30); b.hand('R',2.95,(.30,-.30,-.34),curl=8)
    for i in range(6): b.hand('R',3.10+.20*i,(.32,-.30+(.10 if i%2 else -.10),-.36),curl=4,roll=(30 if i%2 else -30))
    b.hand('R',4.5,(.30,-.28,-.36),curl=6); b.hand('R',4.86,(.26,-.22,-.42),curl=0); b.hand('R',5.27,(.26,-.18,-.40),curl=0); b.hand('R',5.50,(.05,-.46,-.10),curl=10); b.hand('R',6.0,(.30,-.20,-.26),curl=0); b.hand('R',T,(.28,-.20,-.24),curl=10); A.bot=b
    # the cat: sitting at the vase, one paw doing the work, eyes on the robot
    k=Actor(T); at=dict(x=111.,y=-247.5,yaw=26,z0=ST); S=mod(PO['sit'],npitch=10,hpitch=-10,pupil=.45,tup=-30,tscurl=60,tside=20,lidu=.80,lidl=.8,wh=10); dn=lambda p,**k_: mod(p,**k_)
    k.put(0,S,**at); k.put(2.0,S,**at); k.put(2.55,dn(S,pitch=44),x=112,y=-247.2,yaw=27,z0=ST,feet=False); k.put(3.4,dn(S,pitch=45),x=112,y=-247.2,yaw=27,z0=ST,feet=False); k.put(3.72,dn(S,pitch=42),x=113.5,y=-246.8,yaw=28,z0=ST,feet=False); k.put(4.28,dn(S,pitch=42),x=113.5,y=-246.8,yaw=28,z0=ST,feet=False); k.put(TOFF,dn(S,pitch=39,z=7.6),x=116,y=-246.2,yaw=30,z0=ST,feet=False); k.put(5.2,dn(S,pitch=41),x=115,y=-246.5,yaw=29,z0=ST,feet=False); k.put(T,dn(S,pitch=43),x=113,y=-247,yaw=28,z0=ST,feet=False)
    c=lambda t: (V0+PU*pushd(t))*100; side=np.array([-PU[1],PU[0],0.]); tip=lambda t,h=12.,g=8.3: c(t)-PU*g*1.0+np.array([0,0,h])-side*1.0; p0=k.fk['LF'][0]['p']; K=[dict(t=0,p=p0,yaw=26,air=False,o={}),dict(t=1.25,p=p0,yaw=26,air=False,o={})]; ad=lambda t,p,**o: K.append(dict(t=t,p=np.asarray(p,float),yaw=40,air=True,o=o))
    ad(1.55,p0+[2,-1,9],fold=50,toe=16); ad(1.95,tip(1.95,14.5,11.5),fold=20,toe=2)
    for q in np.arange(2.15,TOFF+.01,.07): ad(q,tip(q),fold=4,toe=-10)
    ad(TOFF+.16,tip(TOFF)+PU*5+[0,0,-1.5],fold=0,toe=-14); ad(TOFF+.5,p0+[5,2,10],fold=34,toe=10); ad(5.6,p0+[4,1,9],fold=46); K.append(dict(t=6.2,p=p0+np.array([1,0,0]),yaw=26,air=False,o={})); K.append(dict(t=T,p=p0+np.array([1,0,0]),yaw=26,air=False,o={})); k.fk['LF']=K; k.done()
    tr=np.array([b.c['x'],b.c['y'],b.c['z']]).T*100; k.gaze(lambda q: np.array([np.interp(q,b.t,tr[:,0]),np.interp(q,b.t,tr[:,1]),np.interp(q,b.t,tr[:,2])+6]),0,99,fi=.01,lag=.08,neck=.5,pmin=-66,ymax=80); k.key('earL',[(0,0),(1.6,-6),(3.0,-6),(3.1,10),(3.3,-6),(T,-6)]); k.key('ttip',[(0,0),(2.6,40),(3.0,-40),(3.4,50),(3.9,-30),(4.4,50),(5,0),(T,0)],sm=.05); k.key('lidu' if 'lidu' in k.c else 'lidu',[(0,.8)]) if False else None; A.cat=k
    def vase(t):
        if t>=TOFF: return Ellipsis
        d=pushd(t); lean=np.radians(np.interp(d,[.12,.185],[0,9])); return V0+PU*d,(Ro.from_rotvec(np.array([-PU[1],PU[0],0])*lean)*Ro.from_quat(q0)).as_quat()
    A.anim['topVase']=vase; st['topVase']=(V0+PU*.185,(Ro.from_rotvec(np.array([-PU[1],PU[0],0])*np.radians(9))*Ro.from_quat(q0)).as_quat()); A.state=st; A.off=TOFF
    S_=phys.Sim(st,T-TOFF,seed=5); S_.room(skip=('coffee',)); S_.item('topVase',brk=60,burst=1.5,t0=.2); S_.imp.append(dict(t=.005,name='topVase',v=[.14,.34,-.15],w=(np.array([-PU[1],PU[0],0])*3.4).tolist()))
    for n,q,v_,w_ in (('topPot',5.55,(-.02,.98,.55),(-5,1,2)),('topBowl',5.90,(-.40,.98,.5),(-6,2,1)),('topBook',6.22,(.95,.98,.55),(-7,3,5))): S_.item(n,brk=60,burst=1.0,t0=q-TOFF+.2); S_.imp.append(dict(t=q-TOFF,name=n,v=list(v_),w=list(w_)))
    P,Q=base_track(b); i0=int(TOFF*b.hz); S_.kin('robot',[dict(ball=.145),dict(ball=.09,p=[.09,0,0]),dict(ball=.09,p=[-.09,0,0]),dict(ball=.09,p=[0,.09,0]),dict(ball=.09,p=[0,-.09,0])],P[i0:],Q[i0:]); S_.pieces(); A.sim=S_.run('shelf'); return A
@lru_cache(None)
def topple():
    """if it cannot reach the cat it will bring the cat down"""
    T=2.8; TB=.42; A=Act('topple',T,shelf().end()); b=monster(T,1.42,-1.74,-90); b.keys(x=1.42,y=[(0,-1.80),(TB-.05,-1.80),(TB+.25,-1.58),(1.0,-1.34),(1.6,-.9),(T,-.5)],z=[(0,.52),(TB,.46),(TB+.2,.52),(1.1,.50),(T,.5)],pitch=[(0,100),(TB-.1,96),(TB+.1,80),(.9,70),(1.4,58),(T,60)],jaw=[(0,.7),(TB,1),(1.2,1),(T,.8)]); feet(b,spread=1.12); [b.step(l,a,a+.2,b.neutral(l,q,1.12),.07) for l,a,q in (('BL',.62,.95),('BR',.74,1.0),('FL',.88,1.2),('FR',1.0,1.3),('BL',1.2,1.7),('BR',1.32,1.8),('FL',1.46,2.0),('FR',1.6,2.2))]; [b.foot(l,T,b.F[l][-1][1]) for l in LEG]
    for a_,s in (('L',1),('R',-1)): x=1.42+.40*s; b.hand(a_,0,(x,-2.18,.96),space='world',curl=70,flow=False,dir=(0,-1,0)); b.hand(a_,TB,(x,-2.16,.96),space='world',curl=88,flow=False,dir=(0,-1,0)); b.hand(a_,TB+.28,(x,-1.98,.98),space='world',curl=70,dir=(0,-1,-.1)); b.hand(a_,TB+.55,(.25,.45*s,-.05),curl=6); b.hand(a_,1.3,(.05,.45*s,.12),curl=0); b.hand(a_,T,(.0,.38*s,.20),curl=20)
    A.bot=b; k=Actor(T); C=mod(PO['crouch'],pupil=.83,eflatL=.44,eflatR=.44,puffb=.8,puff=.4,claw=1,tup=20,jaw=6); yw=84; k.put(0,C,x=132,y=-250,yaw=yw,z0=ST); k.put(TB,mod(C,arch=36),x=132,y=-250,yaw=yw,z0=ST); k.put(TB+.16,mod(PO['launch'],pupil=.83,claw=1,eflatL=.42,eflatR=.42),x=132,y=-243,yaw=yw,z0=ST-1.5)
    tl=TB+.30; x0,y0,z0=132.,-226.,214.; vx,vy,vz=10.,175.,150.
    for q,ps in ((0,'leap'),(.16,'leap'),(.34,'leap'),(.52,'reach'),(.68,'cling'),(1.4,'cling')): fly(k,tl+q,mod(PO[ps],pupil=.83,claw=1,eflatL=.4,eflatR=.4,jaw=16,puffb=1,puff=.4,**({'pitch':26-30*q/.5} if ps=='leap' else {})),x0+vx*q,y0+vy*q,yw,max(30,z0+vz*q-490*q*q))
    k.done(); k.gaze(lambda q: np.array([145,-60 if q>TB else -170,50.]),0,99,fi=.01,lag=.05); A.cat=k; A.off=TB
    S=phys.Sim(A.state,T-TB,seed=3); S.room(skip=('coffee','bookcase')); m=phys.house()[1]; pv=np.array([1.4,-2.25,0]); p0,q0=A.state['bookcase']; TH=[(0,0),(.15,2.2),(.30,8),(.45,17),(.6,31),(.75,50),(.88,70),(.97,83),(1.03,80.5),(1.10,83),(9,83)]
    def pose(q): R=Ro.from_euler('x',-float(keyf(TH,np.array([np.clip(q,0,9)]))[0]),degrees=True); return pv+R.apply(p0-pv),(R*Ro.from_quat(q0)).as_quat()
    A.anim['bookcase']=lambda t: pose(t-TB); tk=[pose(q) for q in np.arange(0,T-TB+1e-9,1/120)]; S.kin('bookcase',phys.hulls('bookcase'),np.array([a for a,_ in tk]),np.array([c for _,c in tk]))
    for n in A.state:
        if '#' not in n and m[n]['tag'] in ('shelf',) and m[n]['dyn']: S.item(n,brk=90 if n in ('shVase','shPot','shHead') else None,burst=.8,t0=.5,awake=True)
    S.pieces(); P,Q=base_track(b); i0=int(TB*b.hz); S.kin('robot',[dict(ball=.16)],P[i0:],Q[i0:]); A.sim=S.run('topple'); return A
class Mounted:
    """a cat solved on a flat patch that is itself riding something"""
    def __init__(s,k,frame): s.k=k; s.f=frame; s.T=k.T; s.t=k.t; s.c=k.c; s._m={}
    def sample(s,times):
        o=[]
        for t,(c,R,T) in zip(times,s.k.sample(times)):
            q=round(float(t)*1e5)
            if q not in s._m: M,p=s.f(float(np.clip(t,0,s.T))); s._m[q]=(c,np.einsum('ij,njk->nik',M,R),T@M.T+p)
            o.append(s._m[q])
        return o
    solve=sample
@lru_cache(None)
def rodeo():
    """a cat on a robot vacuum, as nature intended"""
    T=3.4; A=Act('rodeo',T,topple().end()); b=monster(T,.7,-.8,-90,jaw=.9); t=b.t; bk=lambda f,p=0: np.sin(2*np.pi*f*t+p); en=smooth(t/.3)
    b.keys(x=[(0,.75),(1.0,.10),(2.0,-.35),(T,.05)],y=[(0,-.75),(1.0,-1.05),(2.0,-.80),(T,-1.0)],yaw=[(0,-60),(.7,30),(1.3,170),(1.9,250),(2.5,420),(T,560)]); b.c['z'][:]=.54+.09*en*np.abs(bk(1.15))+.02*bk(5.1); b.c['pitch'][:]=62+30*en*bk(2.3,.6); b.c['roll'][:]=17*en*bk(1.75,1.1); b.gait(0,T,3.3,h=.14,spread=1.08)
    for a_,s,ph in (('L',1,0),('R',-1,.21)):
        for i in range(12): q=i*.42+ph; b.hand(a_,q,(-.05+.18*(i%2),.42*s,.10),curl=0); b.hand(a_,q+.21,(.10*(1-i%3),.24*s,.27),curl=40)
    b.c['red']=b.c['red']*.34; b.c['seam']=b.c['seam']*.6      # its lights are under the cat now
    A.bot=b; Z=7.0; k=Actor(T); CL=mod(PO['cling'],z=9.5,npitch=-34,hpitch=-30,F=(3.0,1.4,0,dict(tilt=-24)),H=(3.0,1.0,0,dict(mt=-46)),jaw=26,pupil=.78,tup=34); k.put(0,CL,x=-13.5,y=0,yaw=0,z0=Z); k.put(T,CL,x=-13.5,y=0,yaw=0,z0=Z,feet=False); base={l:k.fk[l][0]['p'] for l in LEGS}
    for l,ph in (('LH',0),('RH',.5)):
        for i in range(1,int(T*6.4)): q=(i+ph)/6.4; k.fk[l]+= [dict(t=q,p=base[l]+np.array([7.5,0,5.5]),yaw=0,air=True,o=dict(mt=-20,toe=10)),dict(t=q+.075,p=base[l]+np.array([-3.5,0,.6]),yaw=0,air=True,o=dict(mt=-50))]
    for l in ('LF','RF'): k.fk[l].append(dict(t=T,p=base[l],yaw=0,air=False,o=dict(tilt=-24)))
    k.done(); w=smooth(k.t/.3); k.c['z']+=w*(3.0+3.2*np.sin(2*np.pi*2.3*k.t-.5)); k.c['pitch']+=w*(-5+9*np.sin(2*np.pi*2.3*k.t+.4)); k.c['roll']+=w*9*np.sin(2*np.pi*1.75*k.t+.2); k.c['arch']+=w*13*np.sin(2*np.pi*6.4*k.t); k.c['hroll']+=16*w*np.sin(2*np.pi*3.1*k.t); k.c['floor'][:]=-999; k.tailf=(6,2.2)
    P,Q=base_track(b); Rm=Ro.from_quat(Q).as_matrix()
    def frame(q): x=q*b.hz; i=int(min(x,b.n-2)); u=x-i; M=Rm[i]*(1-u)+Rm[i+1]*u; U,_,W=np.linalg.svd(M); return U@W,(P[i]*(1-u)+P[i+1]*u)*100
    A.cat=Mounted(k,frame); return A
IT=92.; TF=.62                                # when the flour goes
@lru_cache(None)
def island():
    """thrown; lands on the kitchen island at speed; plates, mugs, flour"""
    T=2.8; A=Act('island',T,rodeo().end()); k=Actor(T); D=mod(PO['defend'],z=9.6,arch=30,npitch=10,hpitch=4,F=(3.5,2.6,0,dict(air=True,tilt=-20)),H=(7.5,3.0,0,dict(air=True)),jaw=16,tup=24,pupil=.83); tl=.20; v0=330.; y0=-128.; Ts=1.05; sl=lambda q: y0+(v0*q-.5*v0/Ts*q*q if q<Ts else .5*v0*Ts)
    fly(k,0,mod(PO['reach'],pitch=-14,arch=20,claw=1,jaw=16,eflatL=.52,eflatR=.52,pupil=.83,puffb=1),294,-196,88,IT+34,claw=1); fly(k,.12,mod(PO['reach'],pitch=-12,arch=26,claw=1,jaw=16,eflatL=.52,eflatR=.52,pupil=.83,puffb=1),294,-155,92,IT+23)
    for q in np.arange(0,1.21,.10): k.put(tl+q,mod(D,pitch=6+4*np.sin(q*9),roll=7*np.sin(q*7)),x=294-6*q,y=sl(q),yaw=float(np.interp(q,[0,.3,.7,1.2],[92,100,128,152])),z0=IT)
    k.put(1.9,mod(PO['crouch'],pupil=.83,eflatL=.42,eflatR=.42,puffb=.8),x=287,y=sl(9)+1,yaw=150,z0=IT); k.put(T,mod(PO['crouch'],pupil=.83,eflatL=.3,eflatR=.3,puffb=.8),x=287,y=sl(9)+1,yaw=150,z0=IT); k.done(); k.gaze(lambda q: np.array([285,170,110.]) if q<1 else np.array([60,10,60.]),0,99,fi=.01,lag=.05); A.cat=k
    b=monster(T,.5,.1,10); feet(b); [b.foot(l,T,b.F[l][0][1]) for l in LEG]; b.hand('L',0,(.3,.3,.1)); b.hand('L',T,(.16,.33,-.2)); b.hand('R',0,(.3,-.3,.1)); b.hand('R',T,(.16,-.33,-.2)); A.bot=b
    S=phys.Sim(A.state,T,seed=8); S.room(skip=('coffee','bookcase')); r=rgi(21); yh=lambda y: tl+next((q for q in np.arange(0,Ts,.005) if sl(q)+20>=y*100),Ts)
    for n in [f'plate{i}' for i in range(7)]: i=int(n[-1]); q=yh(-.80)+.012*i; S.item(n,brk=45,burst=.7,t0=q+.15); S.imp.append(dict(t=q,name=n,v=[r.uniform(-1.4,1.2),2.2+.35*i,.9+.42*i],w=[r.uniform(-9,9),r.uniform(-9,9),12]))
    for n,y,v in (('mugK1',-.62,(-1.3,1.8,2.2)),('mugK2',-.72,(-.8,2.6,2.7)),('roll',.02,(.6,2.6,1.6)),('fruit',.30,(-.3,1.7,1.5))): q=yh(y); S.item(n,brk=45,burst=.7,t0=q+.15); S.imp.append(dict(t=q,name=n,v=list(v),w=r.normal(0,8,3).tolist()))
    for i in range(5): S.item(f'orange{i}'); S.imp.append(dict(t=yh(.30),name=f'orange{i}',v=[r.uniform(-1.4,.8),1.6+r.uniform(0,1.2),1.6+r.uniform(0,1.4)],w=r.normal(0,14,3).tolist()))
    q=yh(-.35); A.tf=q; S.item('flour',burst=1.5); S.imp.append(dict(t=q-.004,name='flour',v=[.1,1.2,1.0],w=[2,0,0])); S.brk.append(dict(t=q,name='flour',boost=1.6)); S.pieces(); A.sim=S.run('island'); return A
def puff(t,tf,scale=1.0):
    """the flour cloud: a burst that grows, rolls and hangs"""
    a=t-tf
    if a<=0: return []
    g=1-np.exp(-a*3.2); o=[]; r=rgi(3)
    for i in range(9): d=r.normal(0,1,3); d/=np.linalg.norm(d); d[2]=abs(d[2])*.8+.1; o.append((2.98+d[0]*.75*g,-.30+d[1]*.9*g+.25*g,1.02+d[2]*.62*g-.10*a,(.10+.55*g)*scale,(9*np.exp(-a*1.7)+2.2)*min(1,a/.05)))
    return o
HAZE=lambda t,u: [(1.2,.1,.55,1.5,.85),(2.6,.1,.9,1.2,1.0),(.2,-.5,.4,1.3,.55),(1.9,.6+.05*np.sin(t),.5,1.1,.7),(1.4+.2*np.sin(t*.6),-1.3,.3,.9,.8)]
@lru_cache(None)
def fogact():
    """white silence. it cannot see the cat. the cat can see it"""
    T=5.0; A=Act('fog',T,island().end()); b=monster(T,1.25,.25,30,z=.50); b.keys(x=[(0,1.05),(T,1.42)],y=[(0,.15),(T,.30)],yaw=[(0,70),(.7,62),(1.2,8),(1.9,2),(2.4,40),(T,20)],pitch=[(0,72),(1.0,80),(2.0,70),(T,74)],roll=[(0,0),(1.2,-10),(2.2,7),(T,0)],jaw=[(0,.35),(1.2,.45),(2.2,.3),(T,.4)]); b.gait(0,T,.62,h=.09,spread=1.05); b.hand('L',0,(.20,.34,-.24),curl=15); b.hand('L',1.6,(.26,.28,-.30),curl=2); b.hand('L',T,(.20,.34,-.24),curl=20); b.hand('R',0,(.26,-.28,-.30),curl=2); b.hand('R',2.0,(.18,-.34,-.22),curl=24); b.hand('R',T,(.24,-.30,-.28),curl=4); A.bot=b
    k=Actor(T); W=mod(PO['wiggle'],npitch=2,hpitch=2,jaw=0,claw=1,pupil=.83); at=dict(x=300,y=-12,yaw=184,z0=IT); k.put(0,mod(W,z=11,arch=24),**at); k.put(1.6,mod(W,z=11,arch=24),**at); k.put(2.2,W,feet=False,**at); k.put(3.4,mod(W,z=13.4),feet=False,**at); k.put(3.75,mod(PO['launch'],npitch=6,hpitch=2,pupil=.83),feet=False,x=294,y=-12,yaw=184,z0=IT); k.put(T,mod(PO['launch'],npitch=6,hpitch=2,pupil=.83),feet=False,x=293,y=-12,yaw=184,z0=IT); [k.fk[l].append(dict(k.fk[l][0],t=T)) for l in LEGS]; k.done(); t=k.t; w=smooth((t-1.75)/.4)*(1-smooth((t-3.45)/.15)); s=np.sin(2*np.pi*2.9*t); k.c['roll']+=w*7*s; k.c['yaw']+=w*6*np.sin(2*np.pi*2.9*t+.5); k.c['y']+=w*1.5*s; k.c['bend']-=w*9*np.sin(2*np.pi*2.9*t+.5); k.key('shine',[(0,.9),(T,.9)]); k.key('ttip',[(0,0),(.8,60),(1.2,-60),(1.7,60),(2.2,-50),(2.7,60),(3.2,-50),(3.6,0),(T,0)],sm=.04)
    k.gaze(lambda q: np.array([np.interp(q,b.t,b.c['x'])*100,np.interp(q,b.t,b.c['y'])*100,97.]),0,99,fi=.01,lag=.08,neck=.3); A.cat=k; return A
TM=.52                                         # the moment that hangs in the air
@lru_cache(None)
def duel():
    """both of them, off the ground, at once - and then a key"""
    T=2.2; A=Act('duel',T,island().end()); k=Actor(T); vx,vz,z0,x0=-255.,190.,IT+20,262.; y=20.
    k.put(0,mod(PO['launch'],pupil=.83,claw=1),x=290,y=y,yaw=184,z0=IT); k.put(.10,mod(PO['launch'],pupil=.83,claw=1,z=11),x=284,y=y,yaw=184,z0=IT); H=lambda q: z0+vz*q-490*q*q; te=.16
    for q,ps,o in ((0,'leap',dict(pitch=30,arch=-14)),(.14,'leap',dict(pitch=24)),(.30,'leap',dict(pitch=14)),(.42,'leap',dict(pitch=6,arch=-10)),(.56,'reach',dict(pitch=-16)),(.70,'reach',dict(pitch=-26))): fly(k,te+q,mod(PO[ps],pupil=.83,claw=1,jaw=30 if q<.45 else 0,eflatL=.51 if q<.4 else .2,eflatR=.51 if q<.4 else .2,snarl=1 if q<.45 else 0,puffb=1,puff=.5,LF=(15,.5,19,dict(fold=-6,toe=-16)),RF=(12,.5,23,dict(fold=10,toe=-10)),**o) if ps=='leap' else mod(PO[ps],pupil=.83,puffb=1,puff=.4,**o),x0+vx*q,y-18*q,184,H(q))
    qa=.80; xl=x0+vx*qa; k.put(te+qa,mod(PO['land'],pupil=.78,puffb=.9,puff=.3),x=xl+6,y=y-18*qa,yaw=184,z0=0,feet=False); k.put(te+qa+.16,mod(PO['crouch'],pupil=.78,puffb=.9,puff=.3),x=xl-3,y=y-18*qa,yaw=184,z0=0); k.put(1.7,mod(PO['crouch'],z=11.5,pupil=.8,puffb=.8,puff=.2),x=xl-4,y=y-18*qa,yaw=184,z0=0); k.put(T,mod(PO['crouch'],z=12.5,pupil=.8,puffb=.7,puff=.1),x=xl-4,y=y-18*qa,yaw=184,z0=0)
    for l in ('LF','RF'): s=1 if l=='LF' else -1; k.fk[l].append(dict(t=te+qa-.02,p=np.array([xl-3-20,y-18*qa-3.4*s,GZ]),yaw=184,air=False,o={}))
    k.done(); w=smooth((k.t-.526)/.034)          # the snarl melts into "who, me?"
    for n_,v_ in (('jaw',1.5),('snarl',0),('eflatL',0),('eflatR',0),('earL',-6),('earR',-6),('wh',8),('lidu',1),('lidl',1)): k.c[n_]=k.c[n_]*(1-w)+v_*w
    k.c['floor'][k.t<te+qa]=-999; k.c['floor'][k.t>=te+qa]=0; g=lambda q: np.array([60,4,100.]) if q<TM-.012 else np.array([-75,-150,107.]) if q<.645 else np.array([-420,-107,110.]); k.gaze(g,0,99,fi=.01,lag=.012,neck=.45); A.cat=k; A.land=(xl,y-18*qa)
    b=monster(T,.45,.0,8,jaw=1); zc=lambda q: .50+3.5*(q-.14)-4.905*(q-.14)**2; tr=.62
    b.keys(x=[(0,.36),(.14,.46),(.52,.86),(.62,.93),(.80,1.02),(.96,1.06),(1.25,1.06),(T,1.75)],y=[(0,.0),(.52,.12),(.62,.20),(.875,.58),(1.25,.60),(1.6,.66),(T,.95)],z=[(0,.40),(.10,.36),(.14,.50)]+[(q,zc(q)) for q in (.22,.30,.38,.46,.54)]+[(.62,1.02),(.72,.74),(.80,.38),(.875,.0475),(.93,.075),(.99,.0475),(T,.0475)],pitch=[(0,52),(.14,50),(.40,66),(.62,60),(.78,14),(.875,0),(T,0)],yaw=[(0,8),(TM-.02,8),(TM+.035,34),(.62,40),(.80,16),(1.25,14),(1.6,24),(T,30)],lift=[(0,1),(.60,1),(.70,0),(T,0)],jaw=[(0,1),(TM-.01,1),(TM+.03,.25),(.60,.2),(.68,0),(T,0)],eye=[(0,1),(.60,1),(.66,0),(T,0)],red=[(0,1),(TM+.034,1),(TM+.040,0),(T,0)],led=[(0,0),(TM+.034,0),(TM+.040,1.6),(TM+.06,1),(T,1)],seam=[(0,1.1),(.62,1.1),(.7,0),(T,0)],lens=[(0,1),(.62,1),(.7,0),(T,0)],roll=[(0,0),(.3,-6),(.62,-3),(.78,0),(.93,3),(1.0,0),(T,0)]); b.ext(LEG,[(0,1),(tr,1),(tr+.13,0),(T,0)]); b.ext(ARM,[(0,1),(tr-.03,1),(tr+.09,0),(T,0)])
    b.c['rol']*=0; b.c['sid']*=0; b.spin('rol',[(0,500),(.6,500),(.7,0),(1.05,0),(1.2,-900),(T,-900)]); b.spin('sid',[(0,400),(.6,400),(.7,0),(1.05,0),(1.2,520),(T,520)]); b.spin('tur',[(0,0),(1.0,0),(1.2,760),(T,760)])
    P=lambda q: np.array([np.interp(q,b.t,b.c['x']),np.interp(q,b.t,b.c['y']),np.interp(q,b.t,b.c['z'])])
    for l in LEG:
        s=1 if l[1]=='L' else -1; f=l[0]=='F'; n=b.neutral(l,0,1.1); b.foot(l,0,n); b.foot(l,.13,n)
        for q in (.24,.36,.50,.62,.75): p=P(q); b.foot(l,q,p+Rz(np.radians(8))@np.array([.20 if f else -.34,.26*s,-.34 if f else -.24]),True)
        b.foot(l,T,P(T))
    for a_,s in (('L',1),('R',-1)): b.hand(a_,0,(.0,.40*s,.05),curl=20); b.hand(a_,.16,(.10,.40*s,.10),curl=0); b.hand(a_,.40,(.24+(.20 if s<0 else 0),.26*s,-.40+(.06 if s<0 else 0)),curl=2); b.hand(a_,.50,(.22+(.24 if s<0 else 0),.24*s-(.05 if s<0 else 0),-.43+(.10 if s<0 else 0)),curl=0); b.hand(a_,.62,(.22+(.24 if s<0 else 0),.26*s,-.40+(.10 if s<0 else 0)),curl=30); b.hand(a_,T,(.1,.3*s,-.1),curl=40)
    b.wheels(); A.bot=b; return A
