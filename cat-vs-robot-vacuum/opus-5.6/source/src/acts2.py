"""Act 2: it wakes up wrong. Grooming, the servo turn, the blinds, the transformation, the stand-off."""
import numpy as np
from functools import lru_cache
from film import Act, smooth, smoother, keyf
from poses import *
from acts1 import bot, humming, RX, RY
import vacrig as vr
from vacrig import LEG, ARM
def ticks(t,steps,dur=.13):
    """servo motion: snap, overshoot a hair, hold. steps: [(time, angle)]"""
    v=np.zeros(len(t)); prev=0.0
    for t0,a in steps: u=np.clip((t-t0)/dur,0,None); s=np.where(u<1,smooth(u),1+.05*np.exp(-(u-1)*dur/.05)*np.cos((u-1)*dur*2*np.pi*14)*(u>=1)-.05*(u>=1)*0); s=np.where(u>=1,1+.045*np.exp(-(u-1)*dur/.045)*np.sin((u-1)*dur*2*np.pi*15),s); v+=(a-prev)*np.where(t<t0,0,s); prev=a
    return v
@lru_cache(None)
def groom():
    """victory lick. behind it, five clicks"""
    T=8.; A=Act('groom',T); b=bot(T,RX,RY,0); t=b.t; b.c['yaw']=ticks(t,[(2.15,38),(2.62,82),(3.05,126),(3.72,168),(4.50,213)]); b.key('led',[(0,0),(T,0)]); b.key('red',[(0,0),(1.42,0),(1.46,.8),(1.54,.05),(1.70,.05),(1.74,1),(1.84,.25),(1.95,1),(T,1)],sm=.004); b.key('lens',[(0,0),(2.55,0),(2.62,1),(T,1)],sm=.006); b.key('seam',[(0,0),(3.0,0),(3.6,.5),(T,.8)]); A.bot=b
    k=Actor(T); at=dict(x=62.,y=-92.,yaw=-97); L=PO['lick']; up=dict(npitch=9,hpitch=-26); dn=dict(npitch=-1,hpitch=-43); k.put(0,mod(L,**dn),**at)
    for i,t0 in enumerate((.18,.62,1.06,1.50,1.94,2.38)): k.put(t0,mod(L,**up),**at); k.put(t0+.24,mod(L,**dn),**at)
    k.put(2.80,mod(L,npitch=6,hpitch=-30,lidu=.45,lidl=.6),**at); k.put(3.08,mod(L,npitch=8,hpitch=-24,hroll=8,lidu=1,lidl=.95,jaw=7),**at); k.put(3.95,mod(L,npitch=8,hpitch=-22,hroll=6,lidu=1,lidl=.95,jaw=6),**at)
    k.put(5.05,mod(PO['sit'],RF=(-6,-2.0,13,dict(fold=70,toe=24)),npitch=20,hpitch=-4,lidu=1,lidl=.98),**at); k.put(6.3,mod(PO['sit'],RF=(-8,-1.4,6,dict(fold=50,toe=20)),npitch=22,hpitch=0,lidu=1,lidl=1),**at); k.put(T,mod(PO['sit'],RF=(-8,-1.4,6,dict(fold=50,toe=20)),npitch=22,hpitch=0,lidu=1,lidl=1),**at)
    k.done(); q=k.t; lk=np.zeros(k.n)
    for t0 in (.18,.62,1.06,1.50,1.94,2.38): lk+=np.exp(-((q-t0-.02)/.085)**2)
    lk=np.maximum(np.clip(lk,0,1),smooth((q-2.86)/.1)*(1-smooth((q-4.0)/.25))*.9); k.c['tong']=lk; k.key('jaw',[(0,8)]); k.c['jaw']=5+9*lk; k.c['jaw']*=1-smooth((q-4.1)/.3)
    k.c['z']+=-.25*lk; k.key('earL',[(0,4),(2.14,4),(2.24,74),(2.6,66),(3.05,80),(4.2,60),(5.0,-6),(T,-12)],sm=.008); k.key('earR',[(0,4),(2.62,4),(2.74,60),(3.4,52),(4.2,48),(5.0,-4),(T,-12)],sm=.008)
    k.key('pupil',[(0,.2),(3.0,.2),(3.2,.5),(5.0,.42),(5.95,.10),(6.42,.09),(6.52,1.02),(T,1.0)],sm=.012); k.c['lidu']=k.c['lidu']+.10*smooth((q-6.45)/.12); k.key('puffb',[(0,0),(5.2,0),(6.2,.7),(T,1)]); k.key('puff',[(0,0),(5.6,0),(6.6,.5),(T,.6)]); k.key('ttip',[(0,0),(1.0,40),(1.7,-20),(2.4,20),(2.9,0),(T,0)]); k.key('wh',[(0,-4),(4,-4),(5.2,10),(T,16)])
    k.gaze(lambda z: np.array([RX*100,RY*100,9.]),4.2,99,fi=.9,lag=.13,neck=.62,ymax=100); A.cat=k; return A
DOWN=[(.32,.13),(.72,.13),(1.06,.12)]         # when each blind snaps shut (window 1, 2, 3), and how fast
def shut(u,w,t0=0): a,d=DOWN[[0,1,2].index(w)]; x=np.clip((u-t0-a)/d,0,1); return (1.0,float(-12+86*smooth(x)+(5*np.exp(-(u-t0-a-d)/.07)*np.sin((u-t0-a-d)*70) if u-t0>a+d else 0)))
MZ=.50
@lru_cache(None)
def turn():
    """hood up, legs out, arms out, eyes on, roar. Cat backs off, puffs, hisses"""
    T=16.; A=Act('turn',T); b=bot(T,RX,RY,186); t=b.t; b.key('led',0); b.key('red',1); b.key('lens',1); b.key('seam',[(0,.6),(1.9,.6),(2.15,1.6),(T,1.2)])
    b.key('lift',[(0,0),(1.95,0),(2.06,.45),(2.3,.42),(2.42,1.06),(2.6,1),(T,1)],sm=.008)
    b.key('z',[(0,.0475),(3.72,.0475),(3.86,.075),(4.3,.10),(4.8,.13),(5.3,.17),(6.3,MZ-.06),(6.6,MZ),(7.1,MZ-.03),(7.35,MZ+.05),(9.0,MZ+.03),(9.6,MZ-.02),(T,MZ-.02)],sm=.02); b.key('pitch',[(0,0),(5.05,0),(6.35,74),(6.62,68),(7.05,82),(7.3,52),(8.9,56),(9.5,68),(T,68)],sm=.02); b.key('jaw',[(0,0),(5.95,0),(6.25,.45),(7.0,.45),(7.22,1),(8.75,1),(9.1,.45),(T,.45)]); b.key('eye',[(0,0),(5.20,0),(6.25,1.0),(T,1)],sm=.004,kind='lin')
    roar=smooth((t-7.15)/.15)*(1-smooth((t-8.8)/.3)); b.spin('rol',[(0,0),(6.9,0),(7.2,2600),(8.8,2600),(9.4,300),(T,300)]); b.spin('sid',[(0,0),(6.9,0),(7.2,1900),(8.8,1900),(9.4,260),(T,260)]); b.c['roll']+=roar*1.3*np.sin(2*np.pi*13*t); b.c['pitch']+=roar*1.0*np.sin(2*np.pi*17*t+1); idle=smooth((t-9.2)/.8); b.c['x']+=idle*.022*np.sin(2*np.pi*.45*(t-9.2)); b.c['yaw']+=idle*4*np.sin(2*np.pi*.36*(t-9.2)); b.c['z']+=idle*.012*np.sin(2*np.pi*.8*(t-9.2))
    for l,t0 in dict(FL=2.74,FR=3.04,BL=3.30,BR=3.50).items():
        n=b.neutral(l,t0,1.05); y=np.array([RX,RY,0]); mid=y+(n-y)*.80+np.array([0,0,.30]); b.ext((l,),[(0,0),(t0,0),(t0+.20,.62),(t0+.30,.9),(t0+.36,1),(T,1)]); b.foot(l,t0,y+(n-y)*.6+np.array([0,0,.10])); b.foot(l,t0+.22,mid,True); b.foot(l,t0+.30,n+np.array([0,0,.10]),True); b.foot(l,t0+.36,n); b.foot(l,T,n)
    for a,t0,s in (('L',4.22,1),('R',4.56,-1)):
        b.ext((a,),[(0,0),(t0,0),(t0+.16,.5),(t0+.42,1),(T,1)]); H=lambda q,p,c,**k: b.hand(a,q,np.array([p[0],p[1]*s,p[2]]),curl=c,**k); H(t0,(.24,.14,.05),92); H(t0+.40,(.36,.34,.12),92); H(t0+.52,(.38,.35,.12),6); H(t0+.70,(.38,.35,.11),46); H(6.2,(.20,.30,-.18),34); H(7.0,(.10,.26,-.20),60); H(7.32,(.30,.52,-.16),0); H(8.8,(.28,.50,-.18),6); H(9.5,(.16,.34,-.26),30); H(12.5,(.18,.32,-.28),42); H(T,(.14,.34,-.26),28)
    A.bot=b
    k=Actor(T); C=PO['crouch']; c0=dict(x=27.,y=-73.,yaw=2); k.put(0,mod(PO['stand'],z=17.5,arch=20,npitch=8,hpitch=2,pupil=.9,lidu=1,lidl=1,tup=-20,puffb=.6,puff=.3),**c0); k.put(5.4,mod(C,z=12.5,npitch=8,hpitch=8,pupil=.95,tup=-24,puffb=.8,puff=.4,earL=16,earR=16),**c0); k.put(6.3,mod(C,z=11,npitch=22,hpitch=24,pupil=1,tup=-26,puffb=1,puff=.5,earL=20,earR=20),x=25.,y=-73.,yaw=2)
    k.put(7.0,mod(C,z=10.2,npitch=26,hpitch=28,pupil=1,tup=-28,puffb=1,puff=.55,earL=24,earR=24),x=20.,y=-73.5,yaw=2); k.put(7.35,mod(C,z=8.8,npitch=20,hpitch=20,pupil=1,tup=-20,puffb=1,puff=.6,eflatL=.8,eflatR=.8,lidu=.55,lidl=.7),x=15.,y=-74,yaw=2); k.put(8.8,mod(C,z=8.8,npitch=20,hpitch=20,pupil=1,tup=-14,puffb=1,puff=.7,eflatL=.9,eflatR=.9,lidu=.6,lidl=.7),x=10.,y=-74,yaw=2)
    AR=PO['arch']; k.put(9.45,mod(AR,z=22.6,npitch=18,hpitch=12,jaw=0,snarl=.3),x=8.,y=-75,yaw=-16); k.put(9.75,mod(AR,npitch=20,hpitch=16,jaw=31),x=8.,y=-76,yaw=-20); k.put(10.7,mod(AR,npitch=20,hpitch=15,jaw=27),x=7.,y=-77,yaw=-22); k.put(11.2,mod(AR,npitch=16,hpitch=12,jaw=6,snarl=.7),x=6.,y=-78,yaw=-26); k.put(13.4,mod(AR,z=24,npitch=16,hpitch=13,jaw=4,snarl=.6),x=0.,y=-80,yaw=-34); k.put(T,mod(AR,npitch=14,hpitch=10,jaw=4,snarl=.6),x=-6.,y=-82,yaw=-38)
    k.done(); w=smooth((k.t-7.2)/.15)*(1-smooth((k.t-8.8)/.3)); k.c['wind']=w; k.c['earL']+=w*8*np.sin(2*np.pi*12*k.t); k.c['earR']+=w*8*np.sin(2*np.pi*13*k.t+1); k.c['wh']-=w*(26+7*np.sin(2*np.pi*15*k.t)); k.c['z']+=w*.15*np.sin(2*np.pi*14*k.t); k.key('ttip',[(0,0),(9.6,0),(10.6,30),(11.4,-34),(12.2,40),(13.0,-36),(13.8,36),(T,-20)]); k.wob('tscurl',22,.5,2,10.5,99); z=k.t>9.5; hs=((k.t>9.72)&(k.t<10.75))*1.0; k.c['z']+=hs*.12*np.sin(2*np.pi*19*k.t)
    k.gaze(lambda q: np.array([RX*100-16,RY*100,np.interp(q,b.t,b.c['z'])*100]),0,99,fi=.01,neck=.45,pmax=40); A.cat=k; return A
