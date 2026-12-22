"""The door. The owner. The evidence."""
import numpy as np
from functools import lru_cache
from film import Act, smooth, smoother, keyf
from poses import *
from catmotion import Path
import vacrig as vr, phys, acts4
from acts1 import humming
Ro=phys.Ro; OW=(-3.72,-1.07); DOOR=(-4.23,-1.56)
def swing(A,ang,parts=('door','lever','thumb'),turn=None):
    """the door and everything fixed to it, turning on the south hinge. ang(t): degrees open"""
    st=phys.fresh(); h=np.array([DOOR[0],DOOR[1],0])
    for n in parts:
        p0,q0=st[n]
        def f(t,p0=p0,q0=q0,n=n):
            R=Ro.from_euler('z',-ang(t),degrees=True); loc=Ro.from_euler('x',(turn(t) if turn and n=='thumb' else 0),degrees=True) if n!='lever' else Ro.from_euler('x',(lev(A,t)),degrees=True); return h+R.apply(p0-h),(R*loc*Ro.from_quat(q0)).as_quat()
        A.anim[n]=f
def lev(A,t): return A.lever(t) if hasattr(A,'lever') else 0
SITX,SITY=56.,6.
@lru_cache(None)
def lock():
    """a key, from the other side"""
    T=2.; A=Act('lock',T); A.lever=lambda t: float(np.interp(t,[0,1.02,1.18,2],[0,0,38,38])); swing(A,lambda t: float(np.interp(t,[0,1.22,1.6,2],[0,0,5,9])),turn=lambda t: float(np.interp(t,[0,.30,.36,.50,.60,.70,2],[0,0,14,8,88,92,92])))
    return A
def wreck(): return dict(acts4.island().end())
def opened(A,sw=False): swing(A,(lambda t: 96.) if not sw else sw)
@lru_cache(None)
def home():
    """a tidy little machine, minding its own business"""
    T=9.; A=Act('home',T,wreck()); opened(A); b=vr.Bot(T); b.keys(led=1,red=0,lens=0,seam=0,eye=0); p=Path([(1.30,.30),(1.05,.62),(.45,.80),(-.20,.55),(-.62,-.10),(-.55,-.85),(-.05,-1.30),(.45,-1.10),(.55,-.6)]); b.drive(p,.36*b.t+.05); humming(b); b.wheels(); A.bot=b
    k=Actor(T); C=mod(PO['crouch'],z=12.5,pupil=.55,puffb=.55,puff=.05,npitch=6); S=mod(PO['sit'],pupil=.30,puffb=.25,lidu=.95,lidl=.92,wh=6); at=dict(x=SITX,y=SITY,yaw=186); k.put(0,C,**at); k.put(.5,C,**at); k.put(1.5,S,x=SITX+7,y=SITY+.6,yaw=186); k.put(T,S,x=SITX+7,y=SITY+.6,yaw=186,feet=False); [k.fk[l].append(dict(k.fk[l][-1],t=T)) for l in LEGS]; k.done(); t=k.t
    k.c['breath']=.5+.5*np.sin(2*np.pi*.9*t); bl=np.interp(t,[0,4.55,4.80,5.05,5.35,T],[1,1,.12,.12,1,1]); [k.c.__setitem__(n+q,k.c[n]*bl) for n in ('lidu','lidl') for q in 'LR']; k.key('jaw',[(0,0),(6.0,0),(6.10,13),(6.28,11),(6.42,0),(T,0)]); k.key('earL',[(0,-6),(1.9,-6),(2.1,20),(2.5,18),(2.9,-6),(5.8,-8),(6.1,6),(6.6,-6),(T,-6)]); k.key('earR',[(0,-6),(2.4,-6),(2.6,16),(3.1,-6),(T,-6)]); k.key('hroll',[(0,0),(3.4,0),(3.9,7),(5.9,7),(6.2,3),(T,3)]); k.key('ttip',[(0,0),(2,30),(3,-30),(4,30),(5,-20),(6,20),(T,0)],sm=.08)
    def look(q): 
        w=np.array([[-372,-107,160],[80,-120,10],[-372,-107,162]]); return np.array([np.interp(q,[0,1.55,1.85,2.45,2.8,T],[w[0][j],w[0][j],w[1][j],w[1][j],w[2][j],w[2][j]]) for j in range(3)])
    k.gaze(look,0,99,fi=.01,lag=.07,neck=.4); A.cat=k; q=wreck(); 
    if 'artBig' in q:
        p0,q0=q['artBig']; tf=1.35
        def art(t):
            if t<tf: a=12*(1-np.exp(-t*1.2))*np.sin(t*5.5)*.6 if t>.2 else 0; return p0,(Ro.from_euler('y',a+6*min(t,1),degrees=True)*Ro.from_quat(q0)).as_quat()
            d=t-tf; z=max(p0[2]-4.905*d*d,.74); g=max(0,t-tf-.28); an=min(74.,g*g*330); y=p0[1]+min(d,.28)*.5; return np.array([p0[0],y+.02,z if g==0 else .725]),(Ro.from_euler('x',-an,degrees=True)*Ro.from_euler('y',6*max(0,1-d*5),degrees=True)*Ro.from_quat(q0)).as_quat()
        A.anim['artBig']=art
    return A
@lru_cache(None)
def reveal():
    """behind the cat. the owner in the doorway. the culprit rolls by"""
    T=8.; A=Act('reveal',T,wreck()); opened(A); A.state['owner']=(np.array([OW[0],OW[1],0.]),np.array([0,0,0,1.])); b=vr.Bot(T); b.keys(led=1,red=0,seam=0,eye=0); p=Path([(-.75,-2.35),(-.62,-1.65),(-.50,-.98),(-.52,-.30),(-.62,.30),(-.8,1.0)]); s=keyf([(0,0),(2.35,1.08),(2.75,1.17),(3.75,1.17),(4.3,1.32),(T,2.6)],b.t); b.drive(p,s+.12); humming(b); b.key('lens',[(0,0),(3.02,0),(3.06,1.6),(3.50,1.6),(3.56,0),(T,0)],sm=.0); b.key('yaw',[(0,0),(2.45,0),(2.85,-88),(3.65,-88),(4.15,0),(T,0)],add=True); b.wheels(); A.bot=b
    k=Actor(T); S=mod(PO['sit'],pupil=.35,puffb=.2,tscurl=-150,tside=-20); at=dict(x=SITX+7,y=SITY+.6,yaw=186); k.put(0,S,**at); k.put(T,S,feet=False,**at); [k.fk[l].append(dict(k.fk[l][0],t=T)) for l in LEGS]; k.done(); t=k.t; k.key('puffb',[(0,.2),(3.05,.2),(3.35,1),(T,.9)]); k.key('eflatL',[(0,0),(3.05,0),(3.25,.6),(T,.45)]); k.key('eflatR',[(0,0),(3.05,0),(3.25,.6),(T,.45)]); k.key('ttip',[(0,0),(1,40),(2,-30),(2.9,30),(3.1,0),(T,0)],sm=.06)
    B=lambda q: np.array([np.interp(q,b.t,b.c['x'])*100,np.interp(q,b.t,b.c['y'])*100,8.]); O=np.array([-372,-107,160.])
    def look(q): w=smooth((q-2.55)/.30)*(1-smooth((q-4.45)/.35)); return O*(1-w)+B(q)*w
    k.gaze(look,0,99,fi=.01,lag=.07,neck=.4); A.cat=k
    r=.0355; q0=np.array([OW[0]+.30,OW[1]+.10,1.18]); t0=1.05; tl=t0+np.sqrt(2*(q0[2]-r)/9.81)
    def orange(t,dx=0.,dy=0.,dt=0.,v=1.15):
        t=t-dt; u=t-t0
        if u<0: return None
        if t<tl: x=.25*u; z=q0[2]-4.905*u*u
        else: a=t-tl; x=.25*(tl-t0)+v*(1-np.exp(-a*.75))/.75; b1=.36; z=r+max(0,.42*np.sin(np.pi*min(a/b1,1))*.35 if a<b1 else .06*np.sin(np.pi*min((a-b1)/.18,1)))
        return np.array([q0[0]+x,q0[1]+dy*x+dx,z]),Ro.from_euler('y',x/r).as_quat()
    A.anim['orange0']=lambda t: orange(t); A.anim['orange1']=lambda t: orange(t,dy=.32,dt=.16,v=.85); A.anim['orange2']=lambda t: orange(t,dy=-.40,dt=.30,v=.62); return A
