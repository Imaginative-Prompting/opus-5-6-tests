"""Face performance over the reunion: expression keys, gaze at real targets, blinks. Action time as in perf.py."""
import numpy as np, math, rig as K, cast, perf as PF
from scipy.interpolate import PchipInterpolator
from facerig import CH
def E(**k):
    d={}
    for a,v in k.items():
        if a in ('u','l','bi','bo','ck','cz','cx'): d[a+'L']=v; d[a+'R']=v
        else: d[a]=v
    return d
def mixE(a,b,t): ks=set(a)|set(b); return {k:a.get(k,CH.get(k,0))*(1-t)+b.get(k,CH.get(k,0))*t for k in ks}
X=dict(
 tired=E(u=.80,l=.10,bi=.12,cz=-.12,press=.08), tired2=E(u=.72,l=.14,bi=.18,cz=-.16,press=.12,ck=.05),
 seek=E(u=.98,l=.05,bi=.30,bo=.12,cz=-.05,part=.12), halt=E(u=1.00,bi=.50,bo=.30,part=.30,jaw=.05,cz=-.04),
 know=E(u=.99,l=.16,bi=.85,bo=.25,part=.45,jaw=.10,cz=.05,cx=.05,ul=.08), melt=E(u=.92,l=.38,bi=1.0,bd=.30,part=.30,jaw=.06,cz=.18,cx=.30,ck=.34,chin=.35,ul=.12),
 cry=E(u=.66,l=.66,bi=1.05,bd=.50,ck=.62,cz=.28,cx=.55,part=.45,jaw=.12,ul=.24,chin=.30), laugh=E(u=.70,l=.60,bi=.90,bd=.18,ck=.80,cz=.72,cx=.45,part=.55,jaw=.14,ul=.22),
 bite=E(u=.74,l=.60,bi=1.05,bd=.45,ck=.42,cz=.02,cx=.32,press=.45,chin=.65), call=E(u=.86,l=.50,bi=1.05,bd=.25,ck=.55,cz=.36,cx=.34,part=.75,jaw=.34,ul=.25),
 crush=E(u=.0,l=.95,bi=.75,bd=.90,ck=.95,cz=.05,cx=.45,press=.30,chin=.55,sneer=.35), hold=E(u=.02,l=.62,bi=.90,bd=.48,ck=.62,cz=.12,cx=.22,press=.26,chin=.45,sneer=.12),
 sob=E(u=.0,l=.90,bi=1.1,bd=.65,ck=.80,cz=.02,cx=.50,part=.40,jaw=.10,ul=.24,chin=.55,sneer=.25), rest=E(u=.03,l=.40,bi=.62,bd=.14,ck=.42,cz=.34,cx=.12,press=.10,chin=.12),
 open=E(u=.46,l=.42,bi=.85,bd=.16,ck=.38,cz=.24,cx=.12,part=.10,chin=.15),
 # the father
 fond=E(u=.70,l=.22,bi=.42,bo=.05,cz=.12,ck=.16,press=.08), wait=E(u=.92,l=.12,bi=.42,bo=.15,cz=-.06,press=.10), sink=E(u=.74,l=.16,bi=.62,bo=.0,bd=.10,cz=-.26,press=.22,chin=.15),
 see=E(u=1.02,l=.10,bi=.80,bo=.40,part=.35,jaw=.08), glow=E(u=.88,l=.42,bi=.95,bo=.10,ck=.46,cz=.45,cx=.18,part=.25,jaw=.05,chin=.12), weep=E(u=.62,l=.66,bi=1.05,bd=.35,ck=.62,cz=.32,cx=.30,part=.34,jaw=.08,chin=.40))
TR=dict(
 NORA=[(-1,'tired'),(1.8,'tired2'),(2.5,'seek'),(3.6,'seek'),(3.95,'halt'),(4.45,'halt'),(5.0,'know'),(5.6,'melt'),(6.1,'bite'),(6.45,'cry'),(6.95,'laugh'),(7.35,'cry'),(7.9,'call'),(8.6,'laugh'),(9.1,'call'),(9.32,'laugh'),(9.46,'crush'),(10.2,'crush'),(10.75,'hold'),(10.95,'sob'),(11.7,'sob'),(12.4,'hold'),(13.7,'hold'),(13.95,'sob'),(14.6,'sob'),(15.4,'hold'),(16.4,'open'),(17.0,'open'),(17.5,'hold'),(18.6,'rest'),(26,'rest')],
 PAPA=[(-1,'fond'),(1.0,'fond'),(2.6,'sink'),(3.3,'wait'),(4.0,'wait'),(4.35,'see'),(5.0,'see'),(5.7,'glow'),(6.6,'glow'),(7.2,'weep'),(8.0,'glow'),(8.8,'weep'),(9.35,'weep'),(9.52,'crush'),(10.4,'crush'),(11.2,'hold'),(12.4,'sob'),(13.2,'hold'),(14.8,'open'),(15.8,'open'),(16.4,'hold'),(17.6,'rest'),(26,'rest')])
BL=dict(NORA=[0.35,2.35,3.72,6.32,7.2],PAPA=[0.8,3.05,5.35,6.95,7.9])
_f={}
def curves(who):
    if who not in _f:
        ks=sorted(set(k for _,n in TR[who] for k in X[n])); T=np.array([t for t,_ in TR[who]]); V=np.array([[X[n].get(k,CH.get(k,0)) for k in ks] for _,n in TR[who]]); _f[who]=(ks,PchipInterpolator(T,V,axis=0))
    return _f[who]
def wob(t,seed,f=1.0):
    r=np.random.default_rng(seed); p=r.random(4)*6.28; return sum(math.sin(t*2*math.pi*f*q+a)/w for q,a,w in zip((0.7,1.3,2.9,4.7),p,(1,1.3,2.2,3)))/2.2
def blink(t,L):
    b=1.0
    for x in L:
        d=t-x
        if -0.07<d<0.17: b=min(b,PF.sm(-d/0.07) if d<0 else PF.sm((d-0.03)/0.14))
    return b
def gaze_target(who,t):
    """world point the eyes rest on"""
    if who=='NORA':
        r=PF.at(PF.raw()[1]['root'],t); S=np.array([0,-100,118.0]); F=np.array([0,-78,164.0])
        K_=[(-1,r+np.array([-20,-190,-90])),(1.7,r+np.array([10,-170,-85])),(2.2,np.array([-420,60,150.])),(2.9,np.array([-300,-120,150.])),(3.15,np.array([330,40,150.])),(3.65,np.array([220,-60,140.])),(3.85,S+[ -8,0,2]),(4.3,S+[8,0,0]),(4.75,S+[4,0,-6]),(5.05,F),(5.7,F),(5.82,S),(6.15,S),(6.28,F),(9.2,F)]
    else:
        n=PF.at(PF.raw()[1]['root'],t); p=PF.at(PF.raw()[0]['root'],t); F=np.array([n[0],n[1]-6,152.0+(n[2]-88)]); D=np.array([0,1040,140.]); pp=np.array([0,p[1]+34,112.])
        K_=[(-1,pp),(1.6,pp+[4,0,-3]),(2.9,pp+[-3,0,2]),(3.2,D),(3.9,F),(9.2,F)]
    q=K_[-1][1]
    for (a,x),(b,y) in zip(K_[:-1],K_[1:]):
        if a<=t<b: u=float(PF.sm((t-(b-0.09))/0.09)); q=np.asarray(x)*(1-u)+np.asarray(y)*u; break
    return np.asarray(q,float) if t>-1 else np.asarray(K_[0][1],float)
def expr(who,t,RP=None):
    ks,f=curves(who); v=f(np.clip(t,-1,25.9)); e=dict(zip(ks,[float(a) for a in v])); s=11 if who=='NORA' else 23
    # breath and tremble
    if who=='NORA': e['uL']=e['uL']*(1-.15*PF.sm((e['uL']-.45)/.4)); e['uR']=e['uR']*(1-.15*PF.sm((e['uR']-.45)/.4))        # her lids rest on the iris; wide-open eyes read as a doll's
    q=float(np.interp(t,[4.6,5.4,9.0,9.4,12,15,18],[0,1,1,.6,.8,.5,.2])); e['chin']=e.get('chin',0)+0.16*q*wob(t,s,2.6)*(e.get('chin',0)>0.1); e['part']=max(0,e.get('part',0)+0.05*q*wob(t,s+1,1.6)); e['biL']=e.get('biL',0)+0.05*wob(t,s+2,.6); e['biR']=e.get('biR',0)+0.05*wob(t,s+3,.6)
    e['czL']=e.get('czL',0)+0.05*q*wob(t,s+4,2.2)+0.03; e['czR']=e.get('czR',0)+0.05*q*wob(t,s+5,2.2); e['press']=max(0,min(1,e.get('press',0)))
    b=blink(t,BL[who]); 
    if t<9.4: e['uL']=e['uL']*b; e['uR']=e['uR']*b
    yaw=pitch=0.0
    if RP is not None and t<9.5:
        Rh,ph=cast.head_xf(who,*RP); d=Rh.T@(gaze_target(who,t)-ph); yaw=math.degrees(math.atan2(d[0],-d[1])); pitch=math.degrees(math.atan2(d[2],math.hypot(d[0],d[1]))); yaw=float(np.clip(yaw,-30,30)); pitch=float(np.clip(pitch,-26,20))
    k=int(math.floor(t/0.42)); r=np.random.default_rng(1000+k+s*7); e['yaw']=yaw+r.normal(0,0.7); e['pitch']=pitch+r.normal(0,0.5); return e
